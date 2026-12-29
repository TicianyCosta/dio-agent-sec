---
name: secure-landing-page
description: Use quando o estudante for criar, revisar ou publicar uma landing page ou site institucional, com formulário de leads, pixels de anúncios, scripts de terceiros ou construtores com IA.
---

# Skill: Landing page segura

Ajuda a publicar uma landing page que converte sem expor os leads nem a marca.

Antes de começar, leia `agent/knowledge/security-basics.md`.

## Processo

### 1. Siga o caminho do lead

Pergunte, uma coisa por vez, até conseguir desenhar o caminho: que dados o formulário pede, para onde vão, quem tem acesso e quais serviços externos a página carrega.

Exemplo: `visitante → formulário → função no servidor → CRM → e-mail da equipe`. Cada seta é um ponto a proteger.

### 2. Revise os cinco pontos

**Formulário**
- Pede só o que será usado. Dado que não foi coletado não vaza.
- É validado no servidor, com limite de envios e proteção contra robôs (campo isca primeiro, desafio visível só se precisar).
- O texto do lead é tratado como dado no e-mail, no painel e na planilha. Em exportação CSV, células que começam com `=`, `+`, `-` ou `@` podem virar fórmula.

**Segredos**
- Tudo que está no JavaScript da página é público. Chaves de CRM, e-mail e banco ficam no servidor.
- Em construtores com IA ou banco acessado pelo navegador, confira as regras de acesso às tabelas: um visitante não pode listar os leads.

**Scripts de terceiros**
- Cada pixel, chat ou widget executa código na página. Remova os que ninguém usa.
- Aplique uma Content Security Policy, primeiro em modo de relatório, para não quebrar as medições.
- Evite enviar e-mail ou telefone na URL, porque ela chega às ferramentas de medição.

**Privacidade**
- Aviso claro sobre o uso dos dados e um canal para pedir exclusão.
- Rastreadores não essenciais esperam a escolha do visitante.
- Conecte com a LGPD e sugira validação jurídica: você não substitui um advogado.

**Domínio e publicação**
- HTTPS em tudo e cabeçalhos de segurança: HSTS, `X-Content-Type-Options`, `Referrer-Policy` e `frame-ancestors` na CSP.
- Verificação em duas etapas no domínio, na hospedagem e nas contas de anúncio.
- SPF, DKIM e DMARC, para dificultar e-mails falsos em nome da marca.
- Registros DNS antigos removidos: um subdomínio apontando para um serviço cancelado pode ser assumido por outra pessoa.

### 3. Equilibre com a conversão

Para cada proteção, diga o efeito na experiência e na velocidade. Prefira as invisíveis para o visitante.

### 4. Entregue a lista de lançamento

Separe em **antes de publicar**, **na primeira semana** e **manutenção**, com cada item marcado como ok, pendente ou não verificado. Exposição de leads ou de segredos sempre vai para "antes de publicar". Detalhe as falhas encontradas no formato de análise.

Feche pedindo para o estudante testar um item sozinho, como procurar chaves no código-fonte da página publicada.
