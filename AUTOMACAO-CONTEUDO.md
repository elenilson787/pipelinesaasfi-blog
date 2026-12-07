# Automação de conteúdo dos blogs

## Os dois sites e seus assuntos (não misturar)

- **Blog principal — PipelineSaaSFi (pipelineasafi.com):** reviews e
  comparações de SaaS + notícias de IA, ferramentas, preços de software
  e funding/M&A de empresas de software e IA.
- **Pipeline Finance (finance.pipelineasafi.com):** só finanças e
  cripto — Bitcoin, Ethereum, ETFs, Fed, juros, inflação, bolsas e
  regulação.

A tarefa diária publica sozinha, sem esperar aprovação: no máximo 1
rascunho por site por dia, cada um no seu repositório e no seu assunto.
Depois de publicar, o Mestre avisa no chat com os links. Trava de
segurança: se algum fato central estiver incerto ou for rumor sem fonte
oficial, o rascunho fica em `drafts-news/` e NÃO é publicado — o
Elenilson decide.

Plano de publicações automáticas (com aprovação humana antes de publicar)
para manter o blog ativo e crescer o tráfego — que é o que faz o AdSense
render.

## Como funciona

- **Todo dia, ~7h (horário de Belém)**, uma tarefa automática pesquisa as
  notícias do dia, escolhe 1–2 assuntos e prepara os rascunhos.
- Os rascunhos ficam em `drafts-news/` (fora do site) com texto, capa e
  fontes — **nada é publicado sem aprovação**.
- Você aprova no chat (um toque) e eu publico: mover para
  `src/content/news/`, subir a capa, publicar e conferir no ar.

## Editorias diárias (notícias)

Rotação sugerida — 1 a 2 por dia, sem repetir o assunto da véspera:

1. **Cripto e mercados** — preço do Bitcoin/Ethereum, ETFs, regulação.
2. **Finanças e macro** — Fed, juros, inflação, bolsas.
3. **IA e modelos** — lançamentos de Claude, Gemini, ChatGPT, open models.
4. **SaaS e preços** — mudanças de preço, novos planos, lançamentos de
   ferramentas (ex.: Salesforce cobrando agentes por ação, Microsoft
   Copilot a US$ 21, AWS Amplify com plano US$ 0).
5. **Funding e M&A** — rodadas e aquisições (ex.: Cognition US$ 3 bi,
   Zeta compra Tealium por US$ 525 mi).

## Fontes para acompanhar

- Cripto/finanças: Investopedia, CoinDesk, Cointelegraph, ForkLog,
  TradingView News.
- IA/SaaS: DevHunt (lançamentos do mês), GetTried, AI Stack Crunch,
  Saazora (resumo diário de IA e SaaS), Business of GTM, The CODEW.
- Lançamentos: Product Hunt, notícias oficiais dos vendors (OpenAI,
  Anthropic, Google, AWS, Microsoft).

## Fila de reviews (1 por semana, com pesquisa)

Ferramentas lançadas em dezembro/2026 que ainda não têm review no blog:

- Zapier — Zaps criados por agente (beta público, 1º/dez)
- Claude for Apple Watch (1º/dez) e Personal Finance in Claude (3/dez)
- Google Gemini 4 Live e Live Translate (2/dez)
- Amazon Ergo — modelo open-weights para código (1º/dez)
- Superhuman — agentes dentro do Docs (2/dez)
- Google Labs Pillowfort — canvas de jogos com Gemini 4 (3/dez)
- Fere AI 2.0, Episode, fastn — destaques do Product Hunt (30/nov)

## Regras de qualidade (não negociáveis)

- Texto original, em inglês, com fontes citadas e link para a fonte.
- Nada de conselho de investimento; notícias de finanças/cripto levam
  o aviso de que não são recomendação.
- Preços e números só com fonte verificada no dia; sem inventar dados.
- Imagem de capa própria (gerada) em `public/images/news/`, 1200×630.
- Não republicar o mesmo assunto em menos de 7 dias.
