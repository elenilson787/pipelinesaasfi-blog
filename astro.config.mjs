// @ts-check
import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';
import { readdirSync, readFileSync } from 'node:fs';

// Poda AdSense (27/12/2026): notícias com `noindex: true` no frontmatter
// ficam fora do sitemap (sinal limpo, sem contradição com a meta robots).
const noindexSlugs = new Set(
  readdirSync('./src/content/news')
    .filter((f) => f.endsWith('.md'))
    .filter((f) => /^noindex:\s*true/m.test(readFileSync(`./src/content/news/${f}`, 'utf8').split('---')[1] || ''))
    .map((f) => f.replace(/\.md$/, ''))
);

// https://astro.build/config
export default defineConfig({
  site: 'https://pipelineasafi.com', // Obrigatório para o sitemap funcionar
  integrations: [
    sitemap({
      filter: (page) => ![...noindexSlugs].some((slug) => page.includes(`/news/${slug}/`)),
    }),
  ],
});
