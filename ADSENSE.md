# Google AdSense — como ativar

O blog já está preparado: o código do AdSense entra automaticamente em
todas as páginas principais (home, reviews, notícias e categorias) assim
que o ID de editor for configurado. Falta só a conta.

## Passo 1 — criar a conta (você)

1. Abra https://adsense.google.com com a conta Google de sua preferência.
2. Clique em **Começar** e cadastre o site: `https://pipelineasafi.com`
3. O Google vai mostrar um código de verificação — **não é preciso colar
   nada no site**: o código de verificação é o mesmo script do AdSense, e
   ele já está ligado ao ID abaixo.
4. Aguarde a análise do Google (normalmente de alguns dias a 2 semanas).
   O site precisa estar no ar, com conteúdo original e as páginas de
   privacidade, sobre, contato e termos — todas já existem.

## Passo 2 — me enviar o ID de editor (você)

Depois da aprovação, o AdSense mostra o **ID de editor**, no formato
`ca-pub-XXXXXXXXXXXXXXXX`. Envie esse ID aqui no chat.

## Passo 3 — ativar os anúncios (Muse)

Eu coloco o ID em `src/config/site.ts` (constante `ADSENSE_CLIENT_ID`),
publico e confiro se o script `adsbygoogle.js` está carregando no site.
Depois disso, ative os **Anúncios automáticos** no painel do AdSense —
o Google passa a escolher onde exibir os anúncios sozinho.

## O que já está pronto

- `src/config/site.ts` — um só lugar para o ID, vazio = anúncios desligados.
- `src/components/AdSense.astro` — carrega o script só quando o ID existe.
- Incluído no `<head>` de: home, review, notícia, lista de notícias e
  categorias.
- `privacy-policy.html` — já informa sobre Google AdSense e cookies de
  publicidade, com link para desativar anúncios personalizados.
- `ads.txt`: quando o AdSense aprovar o site, ele pedirá um arquivo
  `ads.txt` com uma linha `google.com, pub-XXXXXXXXXXXXXXXX, DIRECT,
  f08c47fec0942fa0` (o número final é fixo do Google). Me avise quando
  chegar essa etapa que eu crio o arquivo.

## Expectativa realista

O AdSense paga por clique e por mil impressões, e no começo os valores
são baixos. Ele só vira receita relevante com tráfego constante — por
isso a automação de notícias diárias (ver `AUTOMACAO-CONTEUDO.md`) é a
outra metade deste plano.
