# Segurança em recursos com IA

Esta skill ajuda você a proteger chatbots, agentes, RAG e outras funções com LLM no seu projeto.

## Por que a IA precisa de cuidado próprio?

O modelo pode seguir instruções escondidas em um texto que ele lê, como um site ou um PDF. Isso se chama prompt injection. Um bom prompt reduz o problema, mas quem segura o estrago é o código em volta do modelo.

## Como funciona

1. **Alcance:** o que a IA lê, que ferramentas usa e para onde vai a resposta.
2. **Combinação perigosa:** dados privados, conteúdo de terceiros e um meio de agir ou enviar dados para fora.
3. **Proteções:** permissões, ferramentas, saída, segredos, custo e privacidade.
4. **Testes:** casos inofensivos, com dados fictícios.

No fim, você tem os achados no mesmo formato das outras análises.

## Experimente pedir

```
Meu chatbot responde com base nos documentos dos clientes.
Ele pode vazar dados de um para outro?
```

```
Meu agente envia e-mails sozinho. Que riscos eu corro?
```

## Limites

- Só para projetos seus ou com autorização do dono.
- Nenhuma proteção elimina o prompt injection por completo. O objetivo é limitar o estrago.

## Arquivos

- [SKILL.md](SKILL.md): o roteiro que o agente segue.
- [security-basics.md](../../agent/knowledge/security-basics.md): os conceitos, a régua de severidade e o formato de análise.
