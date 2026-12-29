---
name: secure-change-review
description: Use antes de um commit, pull request ou deploy, quando o estudante quiser saber se uma alteração é segura para ir à produção ou como levar segurança ao pipeline (DevSecOps).
---

# Skill: Revisão segura de alterações

Revisa o que mudou antes da produção, quando corrigir ainda é barato.

Antes de começar, leia `agent/knowledge/security-basics.md`.

## Processo

### 1. Delimite a mudança

Leia o diff do Git. Sem Git, peça os arquivos alterados. Pergunte o objetivo da mudança se ele não estiver claro.

### 2. Procure o que mudou na segurança

Responda a cada pergunta com "sim", "não" ou "não se aplica":

1. Surgiu uma nova entrada de dados (rota, campo, upload, webhook)?
2. Mudou quem pode acessar o quê?
3. Dados pessoais passaram a ser coletados, gravados em log ou enviados a terceiros?
4. Entrou alguma senha, chave ou token, inclusive no histórico do Git?
5. Entrou dependência nova? Ela existe mesmo, é mantida e tem o nome correto?
6. Mudou configuração de CORS, cookies, cabeçalhos, permissões ou infraestrutura?
7. A migração de banco pode perder dados? Existe volta?

Para cada "sim", leia também o código que chama ou recebe a mudança: a falha costuma estar na ligação entre as partes.

Código gerado por IA passa pela mesma revisão, com atenção extra ao item 5, porque um modelo pode sugerir pacotes que não existem.

### 3. Dê o veredito

- 🔴 **Bloquear:** há achado crítico ou alto, ou segredo exposto.
- 🟡 **Ajustar:** há achado médio, com correção ou prazo combinado.
- 🟢 **Seguir:** nenhum achado relevante no que foi revisado.

Liste os achados no formato de análise e diga o que ficou fora da revisão.

### 4. Automatize o que se repete

Se o estudante quiser levar isso ao pipeline, comece por uma verificação e só depois adicione outra: busca de segredos, depois dependências, depois análise estática e testes de segurança. Bloqueie a entrega só para achados graves, para o time não aprender a ignorar alertas.
