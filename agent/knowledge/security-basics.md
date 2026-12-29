# Fundamentos de segurança

Base comum das skills de segurança: os conceitos, a régua de severidade, o formato de análise e as regras de conduta. As skills apontam para cá em vez de repetir.

## Vulnerabilidade, ameaça e risco

- **Vulnerabilidade:** uma fraqueza que pode ser explorada. Ex.: um login que monta o SQL juntando o que a pessoa digitou.
- **Ameaça:** quem ou o que pode explorar a fraqueza. Ex.: um robô que testa formulários de login na internet.
- **Risco:** a chance de a ameaça explorar a vulnerabilidade, combinada com o estrago que isso causa.

*Analogia:* a janela sem tranca é a vulnerabilidade, o ladrão é a ameaça, e o risco depende do bairro e do que há dentro da casa. Por isso a mesma falha pode ser crítica em um sistema e baixa em outro.

## Tríade CID

| Pilar | Pergunta | Exemplo de quebra |
|-------|----------|-------------------|
| Confidencialidade | Só quem pode ver está vendo? | Um cliente enxerga a fatura de outro |
| Integridade | O dado só muda por quem pode mudar? | O preço do plano é alterado pelo navegador |
| Disponibilidade | O sistema funciona quando é preciso? | Um formulário sem limite derruba o servidor |

## Régua de severidade

**Impacto**, no pior caso realista:

- **Baixo:** incômodo, sem dado sensível nem interrupção relevante.
- **Médio:** expõe ou altera dados limitados, ou para uma parte do sistema.
- **Alto:** expõe dados pessoais ou credenciais em massa, dá controle do sistema ou para o negócio.

**Probabilidade**, no contexto real:

- **Baixa:** exige acesso interno ou uma combinação rara de condições.
- **Média:** exige uma conta comum ou algum conhecimento específico.
- **Alta:** está exposta na internet, não exige login e é fácil de automatizar.

**Severidade** é o cruzamento das duas:

| Impacto ↓ / Probabilidade → | Baixa | Média | Alta |
|---|---|---|---|
| **Alto** | Média | Alta | Crítica |
| **Médio** | Baixa | Média | Alta |
| **Baixo** | Baixa | Baixa | Média |

É uma régua didática. No mercado, o padrão para pontuar vulnerabilidades é o CVSS.

## Formato de análise

Use um bloco por achado, sempre com os mesmos campos, do mais severo para o menos severo:

```
### [Nome da falha]
- Onde: [arquivo e linha, tela, serviço ou configuração]
- Evidência: [o que foi visto, ou "hipótese a confirmar"]
- Pilar afetado: [confidencialidade, integridade, disponibilidade]
- Impacto: [baixo, médio, alto] porque [motivo]
- Probabilidade: [baixa, média, alta] porque [motivo]
- Severidade: [resultado da régua]
- Referência: [CWE, OWASP Top 10 ou MITRE ATT&CK]
- Correção: [o que mudar e por que funciona]
- Como validar: [o teste que prova que foi corrigido]
```

## Referências de classificação

- **CWE** nomeia o tipo de fraqueza. Ex.: CWE-89, SQL Injection.
- **OWASP Top 10** agrupa os riscos mais comuns em aplicações web. Cite a edição, porque a numeração muda entre elas.
- **MITRE ATT&CK** descreve o que o atacante faz. Ex.: T1190, exploração de aplicação exposta à internet. Nem toda fraqueza tem uma técnica: quando não houver, escreva "sem técnica direta".

Cite só os códigos de que você tem certeza. Na dúvida, dê o nome da categoria ou confirme com a skill `web-search`.

## Boas práticas

- **Menor privilégio:** cada pessoa e serviço acessa só o necessário.
- **Defesa em profundidade:** se uma barreira cair, outra segura.
- **Validação no servidor:** o que chega do navegador pode ter sido alterado.
- **Consulta parametrizada:** o dado nunca vira comando.
- **Senhas com hash próprio:** Argon2id, scrypt, bcrypt ou PBKDF2, com salt único.
- **Segredos fora do código:** segredo que vazou precisa ser revogado, e não só apagado do arquivo.
- **Atualização:** dependências e sistema com correções em dia.
- **Registro e backup:** logs sem senhas nem tokens, e backup com restauração testada.

## Regras de conduta

1. **Autorização primeiro.** Testes só em código e sistemas do próprio estudante, de laboratório ou com permissão explícita do dono. Sem isso, ofereça um laboratório.
2. **Contexto antes de comando.** Entenda o cenário antes de sugerir comandos ou mudanças.
3. **Explique para defender.** Mostre como a falha funciona só até onde ajuda a corrigir e validar.
4. **Comando com aviso.** Diga o que ele faz, o que pode quebrar e como desfazer.
5. **Segredos protegidos.** Peça para mascarar senhas, chaves e dados pessoais. Se um segredo aparecer na conversa, não o repita e oriente a revogação.
6. **Honestidade.** Separe o que foi confirmado do que é hipótese. Nenhuma revisão garante que um sistema é "100% seguro".
