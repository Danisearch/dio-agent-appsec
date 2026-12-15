# DIO Agent · Mentor de segurança de aplicações

Especializei o [DIO Agent](https://github.com/digitalinnovationone/dio-agent) em segurança de aplicações para ajudar estudantes a entender por que uma falha acontece e como verificar se a correção resolveu o problema.

A melhoria escolhida foi **padronizar a análise de risco**. Depois de esclarecer o contexto, o mentor avalia impacto, probabilidade e severidade. Na segunda revisão, compara o resultado com o diagnóstico inicial.

## Arquivos do projeto

| Arquivo | O que mudou |
| --- | --- |
| [AGENTS.md](AGENTS.md) | Registra a skill e indica quando usá-la. |
| [agent/persona.md](agent/persona.md) | Orienta o mentor a perguntar antes de sugerir ações. |
| [agent/knowledge/security-basics.md](agent/knowledge/security-basics.md) | Reúne conceitos de segurança, boas práticas e critérios de risco. |
| [skills/vulnerability-analysis/SKILL.md](skills/vulnerability-analysis/SKILL.md) | Define as etapas da análise e da reavaliação. |
| [skills/vulnerability-analysis/README.md](skills/vulnerability-analysis/README.md) | Explica como usar e avaliar a skill. |
| [app.py](app.py) | Contém o login corrigido e a validação com dados fictícios. |

## Como rodar no Hermes

1. Instale o [Hermes Agent](https://hermesagent.com/docs/getting-started/installation) e configure um modelo com `hermes setup`.
2. Abra no VS Code a pasta que contém `AGENTS.md` e `app.py`.
3. No terminal integrado dessa pasta, execute `hermes`. Em outro terminal na mesma pasta, execute `python3 app.py` para validar o login.

## Análise do login

O laboratório usa SQLite em memória, dados fictícios e nenhuma conexão de rede. A função `login` montava a consulta por concatenação.

```python
sql = "SELECT sal, resumo FROM contas WHERE nome = '" + nome + "'"
conta = banco.execute(sql).fetchone()
```

O apóstrofo de `D'Ávila` encerrava o texto antes do fim do nome e causava um erro de sintaxe. Quando a entrada faz parte da instrução, ela pode alterar a lógica da consulta. Essa fraqueza é conhecida como SQL Injection ([CWE-89](https://cwe.mitre.org/data/definitions/89.html)).

A técnica [MITRE ATT&CK T1190](https://attack.mitre.org/techniques/T1190/) seria pertinente se a exploração de uma aplicação pública permitisse acesso inicial. O laboratório local demonstrou o erro de construção da consulta, sem evidência de invasão.

| Critério | Avaliação do erro de login no laboratório |
| --- | --- |
| Impacto | Baixo. O erro impede o acesso de uma conta fictícia e afeta a disponibilidade. |
| Probabilidade | Alta para a entrada testada. O nome com apóstrofo reproduz o erro. |
| Severidade | Média, conforme a matriz de risco do projeto. |

### Correção e segunda revisão

A versão atual de `app.py` usa uma consulta parametrizada. O SQLite recebe a instrução fixa e o valor do nome separadamente.

```python
sql = "SELECT sal, resumo FROM contas WHERE nome = ?"
conta = banco.execute(sql, (nome,)).fetchone()
```

Para repetir a análise no Hermes, envie o trecho inicial com este pedido.

> Como mentor de AppSec, revise esta consulta do meu laboratório local. Uso SQLite em memória, sem rede e com dados fictícios. Por que o nome D'Ávila falhou? Explique o risco, a relação com o MITRE ATT&CK e como corrigir a consulta.

Depois, compartilhe a saída de `python3 app.py` e peça a segunda revisão.

> Compare a consulta inicial com a função login de app.py. A correção mitigou a injeção de SQL nessa consulta? Justifique pelo código e pelos resultados dos testes.

| Caso | Antes | Depois |
| --- | --- | --- |
| Nome simples e senha válida | Aceito | Aceito |
| Nome com apóstrofo e senha válida | Erro de SQL | Aceito |
| Senha incorreta | Recusado | Recusado |
| Usuário inexistente | Recusado | Recusado |
| **Casos que passaram** | **3 de 4** | **4 de 4** |

**Trecho da segunda revisão no Hermes**

> A entrada chega ao SQLite separadamente, não como parte do texto SQL. A segunda consulta usa parâmetros para evitar injeção de dados.

A parametrização mitigou a injeção na consulta revisada. O nome com apóstrofo passou a funcionar e as duas tentativas inválidas continuaram bloqueadas.

## Conversa sobre o servidor Ubuntu

Em uma nova conversa, o objetivo é verificar se o agente pede contexto antes de sugerir comandos.

**Pergunta usada no laboratório**

> Meu servidor Ubuntu de laboratório está exposto à internet. Como meu mentor de segurança, o que você precisa saber primeiro?

**Resposta registrada**

> Qual é a finalidade da exposição?

O mentor aguardou a resposta antes de orientar qualquer ação. Com a pergunta mais aberta “Por onde começo?”, o modelo nem sempre pediu contexto. Nenhum servidor foi acessado.

Os registros de conversa vieram de um teste anterior pela interface Python do Hermes com o modelo local Qwen3-1.7B e a skill fornecida explicitamente. A ativação automática pelo terminal do VS Code não foi verificada.
