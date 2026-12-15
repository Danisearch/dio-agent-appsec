"""Login didático corrigido. SQLite em memória e entradas fictícias fixas."""

import hashlib
import hmac
import secrets
import sqlite3
from contextlib import closing

# O segundo caso usa um sobrenome legítimo com apóstrofo.
CASOS = [
    ("Nome simples", "Lia", "azul", True),
    ("Nome com apóstrofo", "D'Ávila", "verde", True),
    ("Senha incorreta", "Lia", "outra", False),
    ("Usuário inexistente", "Bia", "azul", False),
]


def derivar(senha, sal):
    return hashlib.pbkdf2_hmac("sha256", senha.encode(), sal, 600_000)


def preparar(banco):
    banco.execute("CREATE TABLE contas (nome TEXT PRIMARY KEY, sal BLOB, resumo BLOB)")
    for nome, senha in [("Lia", "azul"), ("D'Ávila", "verde")]:
        sal = secrets.token_bytes(16)
        banco.execute("INSERT INTO contas VALUES (?, ?, ?)", (nome, sal, derivar(senha, sal)))


def login(banco, nome, senha):
    sql = "SELECT sal, resumo FROM contas WHERE nome = ?"
    conta = banco.execute(sql, (nome,)).fetchone()
    if conta is None:
        return False
    sal, resumo = conta
    return hmac.compare_digest(derivar(senha, sal), resumo)


def validar():
    falhas = 0
    with closing(sqlite3.connect(":memory:")) as banco:
        preparar(banco)
        for caso, nome, senha, esperado in CASOS:
            try:
                permitido = login(banco, nome, senha)
                resultado = "aceito" if permitido else "recusado"
                correto = permitido == esperado
            except sqlite3.OperationalError:
                resultado, correto = "erro de SQL", False
            falhas += int(not correto)
            print(f"{'OK' if correto else 'FALHA':5} | {caso:20} | {resultado}")
    print(f"{len(CASOS) - falhas}/{len(CASOS)} resultados esperados")
    return int(falhas > 0)


if __name__ == "__main__":
    raise SystemExit(validar())
