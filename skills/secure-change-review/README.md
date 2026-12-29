# Revisão segura de alterações

Esta skill revisa o que mudou no seu projeto antes de um commit, pull request ou deploy. É a ideia do DevSecOps: segurança dentro do fluxo de desenvolvimento.

## Por que revisar só a mudança?

Revisar um projeto inteiro toda semana é inviável. Revisar cada alteração é rápido, e corrigir antes da produção sai mais barato.

## Como funciona

1. **Mudança:** o agente lê o diff ou os arquivos alterados.
2. **Sete perguntas:** entradas, acessos, dados pessoais, segredos, dependências, configuração e banco.
3. **Veredito:** 🔴 bloquear, 🟡 ajustar ou 🟢 seguir.
4. **Automação:** se você quiser, o que se repete vai para o pipeline, uma verificação por vez.

No fim, você tem o veredito, os achados e o que ficou fora da revisão.

## Experimente pedir

```
Revise as alterações que fiz antes de eu publicar.
```

```
Como coloco verificações de segurança no meu pipeline?
```

## Limites

- A revisão cobre a mudança e o código ligado a ela, e não o projeto inteiro.
- O sinal verde vale só para o que foi revisado.

## Arquivos

- [SKILL.md](SKILL.md): o roteiro que o agente segue.
- [security-basics.md](../../agent/knowledge/security-basics.md): os conceitos, a régua de severidade e o formato de análise.
