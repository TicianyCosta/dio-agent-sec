# Testes de segurança

Esta skill ajuda você a trocar o "acho que está seguro" por testes que qualquer pessoa pode repetir.

## Por que testar o abuso?

Um teste comum confere se o sistema funciona quando tudo dá certo. O teste de segurança confere o que acontece quando alguém tenta usar o sistema do jeito errado.

## Como funciona

1. **Escopo:** o que será testado, em que ambiente e com que autorização.
2. **Casos de abuso:** o uso normal virado do avesso.
3. **Automação:** cada caso vira um teste, e o primeiro é feito junto com você.
4. **Prova:** o teste precisa falhar na versão vulnerável e passar na corrigida.
5. **Varredura:** dependências, segredos e análise estática, conferindo cada alerta.

No fim, você tem uma tabela com cada caso, o resultado esperado, o obtido e a situação.

## Experimente pedir

```
Quero testar a segurança do login em agent/app.py.
Quais casos de abuso eu deveria cobrir?
```

```
Corrigi um SQL Injection. Como provo que ele não volta?
```

## Limites

- Só para sistemas seus, de laboratório ou com autorização, e com dados fictícios.
- Testes que passam mostram que aqueles casos estão cobertos, e não que o sistema é invulnerável.

## Arquivos

- [SKILL.md](SKILL.md): o roteiro que o agente segue.
- [security-basics.md](../../agent/knowledge/security-basics.md): os conceitos, a régua de severidade e o formato de análise.
