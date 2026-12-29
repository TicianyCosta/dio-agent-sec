---
name: secure-saas
description: Use quando o estudante for planejar, construir ou revisar um SaaS ou aplicação web com login, clientes separados, planos pagos ou API. Mapeia os abusos possíveis e define as proteções de cada etapa.
---

# Skill: SaaS seguro

Ajuda a construir um SaaS pensando em abuso desde o desenho, e não depois do primeiro incidente.

Antes de começar, leia `agent/knowledge/security-basics.md`.

## Processo

### 1. Entenda o produto

Pergunte, uma coisa por vez: o que o SaaS faz e em que fase está? Quem são os usuários e os papéis? Como os clientes são separados? Que dados e pagamentos passam por ele? Qual é a stack?

### 2. Monte o mapa de abuso

Escolha as 3 funções mais valiosas do produto. Para cada uma, pergunte ao estudante: "como alguém mal-intencionado usaria isso?". Complete olhando por quatro personagens:

| Personagem | O que tenta |
|------------|-------------|
| Visitante | Entrar sem conta ou sobrecarregar o cadastro |
| Cliente curioso | Trocar o ID na URL e ver dados de outra empresa |
| Cliente esperto | Usar recurso pago sem pagar ou criar testes grátis sem fim |
| Pessoa de dentro | Consultar dados de clientes sem deixar rastro |

Registre no formato: função, abuso, proteção, teste que comprova.

### 3. Revise as camadas

**Isolamento entre clientes** (comece por aqui)
- O cliente vem da sessão no servidor, nunca de um campo enviado pelo navegador.
- Toda consulta, arquivo, cache, busca e tarefa em segundo plano respeita o cliente.
- Quando o banco oferecer regras por linha, use como segunda barreira.
- Há um teste automático em que o cliente A tenta acessar o recurso do cliente B.

**Login e sessão**
- Prefira uma solução de autenticação consolidada a criar a sua.
- Cookies com `HttpOnly`, `Secure` e `SameSite`, limite de tentativas e recuperação de senha com link curto e de uso único.
- Verificação em duas etapas obrigatória para administradores.

**Autorização**
- Verificada no servidor em cada ação e negada por padrão. Esconder o botão não é proteção.
- Campos como papel, plano e dono não são aceitos direto do corpo da requisição.

**Pagamentos**
- Use a página ou o componente do provedor, para o cartão não passar pelo seu servidor.
- Preço e plano são definidos no servidor.
- O webhook tem a assinatura verificada, e o mesmo evento recebido duas vezes não libera nem cobra duas vezes.

**API, uploads e integrações**
- Limite de uso por conta e por IP, paginação e tamanho máximo.
- Uploads com tipo e tamanho validados, fora da área pública, servidos por link temporário.
- Se o servidor busca URLs informadas pelo cliente, bloqueie endereços internos (SSRF).

**Operação**
- Ambientes separados, segredos fora do código e contas com menor privilégio.
- Registro de ações sensíveis: quem, o quê, quando e em qual cliente.
- Backup com restauração testada, e exclusão e exportação de dados dos clientes.
- Um plano de incidente de uma página: quem decide, como conter e como avisar.

### 4. Priorize pela fase

- **Protótipo:** só dados fictícios, segredos protegidos e login pronto.
- **Primeiros clientes:** isolamento testado, autorização, pagamentos e backup.
- **Crescimento:** auditoria, alertas, revisão no pipeline e teste externo.

Entregue no máximo 5 próximas ações, cada uma com o motivo e a forma de validar. Marque como "não verificado" o que não deu para conferir.

### 5. Siga com a skill certa

- Falha encontrada: `vulnerability-analysis`.
- Testes do mapa de abuso: `security-testing`.
- Recurso com IA no produto: `ai-feature-security`.
- Alteração pronta para produção: `secure-change-review`.
