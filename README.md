# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## 🛡️ Especialização em cibersegurança

Esta versão evolui o [DIO Agent original](https://github.com/digitalinnovationone/dio-agent) para atuar também como mentor de cibersegurança.

**Por quê:** a mesma falha pode ser crítica em um sistema e baixa em outro. Por isso, em vez de responder direto, o agente entende o contexto, avalia impacto, probabilidade e severidade e só então orienta a correção. Nenhum modelo foi treinado: tudo está escrito em arquivos Markdown.

**O que foi criado ou alterado:**

| Arquivo | O que mudou |
|---------|-------------|
| [skills/vulnerability-analysis/](skills/vulnerability-analysis/README.md) | Skill principal, com o roteiro do agente e uma explicação para pessoas |
| [agent/knowledge/security-basics.md](agent/knowledge/security-basics.md) | Conceitos, régua de severidade, formato de análise e regras de conduta |
| [agent/persona.md](agent/persona.md) | Postura do mentor em conversas sobre segurança |
| [AGENTS.md](AGENTS.md) | Registro das skills e do novo conhecimento |
| [agent/app.py](agent/app.py) e [tests/test_app.py](tests/test_app.py) | Login de laboratório com consulta parametrizada e testes |

**Melhorias escolhidas:** toda análise sai no mesmo formato, para comparar casos, e seis skills levam a segurança para o dia a dia: testes, revisão antes da produção, landing pages, SaaS, recursos com IA e trilha de estudos.

**Como rodar no Hermes:** abra o terminal na pasta que tem o `AGENTS.md` e rode `hermes`. Depois, experimente:

```
Tenho um servidor Ubuntu de laboratório exposto na internet. O que devo fazer?
```

O agente deve perguntar o contexto antes de sugerir comandos. Para rodar os testes do login, use `python -m unittest discover -s tests`.

**Exemplo de uso:** no Hermes, o agente orienta a segurança de um projeto web em cada etapa e termina perguntando se haverá login, pagamentos ou dados de clientes, para ajustar a proteção ao contexto.

![Terminal do VS Code com o Hermes rodando o agente: orientações de segurança para antes, durante e depois do desenvolvimento e, no final, uma pergunta de contexto sobre o projeto](docs/evidencias/hermes-seguranca-web.png)

> Use as skills só em código e sistemas seus, de laboratório ou com autorização do dono.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/TicianyCosta/dio-agent-sec.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent-sec`; pelo .zip, `dio-agent-sec-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Avalia impacto, probabilidade e severidade e orienta a correção | "Analise a segurança do agent/app.py." |
| [Testes de segurança](skills/security-testing/SKILL.md) | Transforma casos de abuso em testes que você pode repetir | "Como testo a segurança do meu login?" |
| [Revisão segura de alterações](skills/secure-change-review/SKILL.md) | Revisa o que mudou antes da produção, como no DevSecOps | "Posso publicar esta alteração?" |
| [Landing page segura](skills/secure-landing-page/SKILL.md) | Protege leads, scripts, domínio e privacidade sem atrapalhar a conversão | "Vou publicar minha landing page, o que falta?" |
| [SaaS seguro](skills/secure-saas/SKILL.md) | Mapeia abusos e protege clientes, login, pagamentos e API | "Estou criando um SaaS, por onde começo a segurança?" |
| [Segurança em recursos com IA](skills/ai-feature-security/SKILL.md) | Reduz o risco de prompt injection, vazamento e custo por abuso | "Meu chatbot pode vazar dados de clientes?" |
| [Trilha de cibersegurança](skills/cybersecurity-path/SKILL.md) | Ajuda você a escolher uma área e montar a trilha de estudos | "Quero trabalhar com segurança, o que estudo primeiro?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent-sec/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   ├── app.py               Login de laboratório para praticar segurança
│   └── knowledge/           O que o agente sabe sobre a DIO e segurança
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
├── tests/                   Testes do login de laboratório
└── docs/
    ├── evidencias/          Prints do agente em uso
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
