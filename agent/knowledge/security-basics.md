# Fundamentos de segurança

## Do problema ao risco

- **Vulnerabilidade** é uma fraqueza. Misturar a entrada do usuário com a instrução SQL permite que dados interfiram na estrutura da consulta.
- **Ameaça** é uma possível causa de dano. Uma pessoa com acesso ao formulário pode tentar alterar a lógica de uma consulta.
- **Risco** combina a chance desse evento com o dano que ele causaria no ambiente analisado. Uma demonstração local e um serviço com clientes reais têm consequências diferentes.

## O que pode ser afetado

| Dimensão | Pergunta de análise | Exemplo |
| --- | --- | --- |
| Confidencialidade | Quem poderia ver dados sem autorização? | Exposição de informações de outra conta. |
| Integridade | Quem poderia alterar dados ou decisões indevidamente? | Uma decisão de acesso incorreta. |
| Disponibilidade | Quem deixaria de usar o serviço? | Uma pessoa legítima não consegue entrar. |

## Critérios de classificação

Escolha um evento concreto e avalie as consequências dele. Use os critérios mais próximos das evidências.

- **Impacto baixo** quando o efeito é local, reversível e restrito a dados fictícios. **Médio** quando afeta uma parte dos usuários ou requer recuperação limitada. **Alto** quando envolve dados sensíveis, privilégios indevidos com consequências relevantes ou interrupção crítica.
- **Probabilidade baixa** quando o acesso é restrito ou depende de pré-condições difíceis. **Média** quando há um caminho plausível sujeito a barreiras parciais. **Alta** quando a condição é frequente ou reproduzível pelos usuários afetados e os controles efetivos são insuficientes.

| Impacto e probabilidade | Baixa | Média | Alta |
| --- | --- | --- | --- |
| Baixo | Baixa | Baixa | Média |
| Médio | Baixa | Média | Alta |
| Alto | Média | Alta | Alta |

Esta matriz qualitativa é uma convenção didática do projeto. A severidade expressa o risco contextual e não equivale a uma pontuação CVSS. Se um eixo for desconhecido, pergunte antes de classificar. Se a evidência continuar indisponível, marque o eixo e a severidade como indeterminados. Para uma falha mitigada, registre o estado e explique os limites da validação. Não atribua severidade a um achado ausente.

## Boas práticas de revisão

- Em SQL, mantenha a instrução fixa e envie valores pelo mecanismo de parâmetros do driver. Com SQLite, use `?` e uma tupla de parâmetros. Validação de formato cumpre outra função e não substitui essa separação.
- Verifique quem precisa de acesso, conceda o menor privilégio necessário, mantenha os componentes atualizados e restrinja a exposição de serviços à finalidade declarada.
- Reduza dados sensíveis em logs e capturas de tela. Preserve evidências sem credenciais. Teste mudanças em ambiente isolado e tenha um caminho de reversão.
- A [CWE-89](https://cwe.mitre.org/data/definitions/89.html) identifica a fraqueza de injeção de SQL. A técnica [MITRE ATT&CK T1190](https://attack.mitre.org/techniques/T1190/) trata da exploração de aplicação exposta ao público para obter acesso inicial. Uma consulta incorreta em um script local não demonstra essa técnica. Se fizer uma comparação hipotética, declare as condições que faltam.

## Para consultar

- [OWASP — Prevenção de SQL Injection](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- [Python — Passagem de valores a consultas SQLite](https://docs.python.org/pt-br/3/library/sqlite3.html#how-to-use-placeholders-to-bind-values-in-sql-queries)
