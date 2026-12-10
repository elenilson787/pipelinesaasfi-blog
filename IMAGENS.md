# Imagens nas postagens

## Como colocar uma imagem de capa (thumbnail)

1. Salve a imagem em `public/images/reviews/` — de preferência em `.webp`,
   com **1200 × 630 px** (tamanho ideal para thumbnail e para compartilhamento
   em redes sociais) e menos de ~300 KB.
2. No topo do arquivo da postagem, em `src/content/reviews/*.md`, adicione
   no frontmatter:

```yaml
image: "/images/reviews/nome-da-imagem.webp"
imageAlt: "Descrição curta da imagem"
```

3. Pronto. A mesma imagem aparece em 3 lugares automaticamente:
   - como **thumbnail no card** da página inicial;
   - como **thumbnail no card** da página da categoria;
   - como **imagem de capa grande** no topo da postagem;
   - como **imagem de compartilhamento** (Open Graph / Twitter) quando o
     link da postagem é colado no Facebook, WhatsApp ou X.

Sem o campo `image:`, a postagem continua funcionando normalmente, só sem
imagem — e o compartilhamento usa a capa padrão do site.

## Como colocar imagens dentro do texto

Em qualquer lugar do corpo da postagem (Markdown), use:

```markdown
![Legenda da imagem](/images/reviews/nome-da-imagem.webp)
```

A imagem fica centralizada, responsiva, com bordas arredondadas no tema
escuro do site.

## Atenção: arquivos quebrados na pasta

Estes 3 arquivos em `public/images/reviews/` estão **vazios (1 byte)** e não
são imagens válidas — não foram ligados a nenhuma postagem:

- `apollo-hero.webp`
- `clay-hero.webp`
- `zapier-make.webp`

Substitua cada um por uma imagem real com o mesmo nome (ou apague o arquivo
e use outro nome no frontmatter) antes de referenciá-lo.

## Checklist rápido

- [ ] Imagem em `public/images/reviews/`, 1200 × 630 px, `.webp`
- [ ] `image:` + `imageAlt:` no frontmatter da postagem
- [ ] `npm run build` sem erros e conferir a página no ar

## Notícias

As notícias usam o mesmo sistema, com os arquivos em
`src/content/news/*.md` e as capas em `public/images/news/`. O frontmatter
de uma notícia tem `title`, `description`, `date`, `category`, `image`,
`imageAlt`, `sourceName` e `sourceUrl` — a capa aparece na home, na página
`/news/`, dentro da notícia e no compartilhamento.

## Foto real na capa (notícias)

A partir de agora, a capa usa de preferência uma FOTO REAL relacionada à notícia — e não arte gerada.

- **Fontes:** busca de imagens (`image-search`), Unsplash, Pexels, Pixabay, Wikimedia Commons e foto oficial de imprensa da empresa. A foto deve ser relevante, sem marca d'água, com boa resolução (mínimo ~1200px de largura) e licença livre para uso editorial/comercial — prefira as que não exigem atribuição. Nunca use foto de agência (Reuters, AP, Getty).
- **Se não houver foto real boa:** gera a arte de fundo como antes (ilustração editorial azul-marinho, sem texto).
- O `fundo.webp` do script pode ser a foto real ou a arte gerada.

## Logo da empresa na capa (notícias)

A partir das próximas notícias, a capa leva o logo real da empresa ou
instituição citada, num selo no canto inferior esquerdo — mesma foto
ou arte chamativa de fundo, sem texto.

- **Nunca gerar o logo por IA:** IA deforma logos e texto. O logo é
  sempre o arquivo real: de preferência do Wikimedia Commons ou do press
  kit / site oficial da empresa, em PNG com transparência.
- **Montagem com o script:** `python3 tools/make-cover.py fundo.webp
  logo.png saida.webp` — ele deixa a capa em 1200×630 e escolhe o selo
  sozinho (logo escuro → selo claro, logo claro → selo escuro).
- **Sem alterar o logo:** sem mudar cores, sem esticar, sem cortar.
- **Sem texto na capa:** o título vai no texto do post, não na imagem
  — o Facebook e o Google já mostram o título no link.
- **Se não houver logo limpo:** publica só com a arte de fundo, sem
  improvisar. O selo do Fed (domínio público, obra do governo dos EUA)
  e o da Cognition/Devin já foram validados nesse formato.
- O uso do logo é editorial, para identificar o assunto da notícia —
  não sugere que a empresa endossa o blog.
