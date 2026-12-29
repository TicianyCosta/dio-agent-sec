---
name: security-testing
description: Use quando o estudante quiser planejar ou escrever testes de segurança para um projeto próprio ou de laboratório, ou provar que uma falha corrigida não volta.
---

# Skill: Testes de segurança

Transforma um "acho que está seguro" em testes que qualquer pessoa pode repetir.

Antes de começar, leia `agent/knowledge/security-basics.md` e siga as regras de conduta.

## Processo

### 1. Defina o escopo

Confirme, uma pergunta por vez: o sistema é dele ou autorizado? O teste roda em ambiente local ou de testes, com dados fictícios? Qual é a função mais sensível do projeto?

### 2. Escreva os casos de abuso

Para a função escolhida, vire o uso normal do avesso: "a pessoa faz login" vira "alguém tenta entrar sem a senha certa". Comece com 3 a 5 casos, escolhidos entre:

| Tema | O que o teste deve provar |
|------|---------------------------|
| Entrada | Aspas, HTML e textos enormes são tratados como dado |
| Autenticação | Senha errada, vazia ou sessão expirada são recusadas |
| Autorização | A conta A não lê nem altera o que é da conta B |
| Regra de negócio | Preço, papel e quantidade enviados pelo navegador não são aceitos cegamente |
| Limites | Muitas tentativas seguidas são bloqueadas |
| Erros | A resposta não mostra detalhes internos |

Peça para o estudante sugerir o primeiro caso antes de completar a lista.

### 3. Transforme em teste automatizado

Use o framework de testes que o projeto já tem. Cada caso tem uma entrada, uma ação e um resultado esperado. Escreva o primeiro junto com o estudante e deixe os próximos com ele. Em `tests/test_app.py` há um exemplo: o teste que envia uma aspa como usuário.

### 4. Prove que o teste enxerga a falha

O teste precisa falhar na versão vulnerável e passar na corrigida. Se ele passa nas duas, não prova nada.

### 5. Complete com varredura

Sugira o que fizer sentido para a stack: análise de dependências, busca de segredos e análise estática. Lembre que ferramenta também erra: cada alerta precisa ser conferido.

## Formato de saída

Uma tabela com caso de abuso, resultado esperado, resultado obtido e situação (passou, falhou ou não executado). Marque como "passou" só o que foi realmente executado. Cada falha segue para `vulnerability-analysis`.
