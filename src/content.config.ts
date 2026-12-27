import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const reviews = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/reviews' }),
  schema: z.object({
    title: z.string(),
    description: z.string(),
    badge: z.string().optional(),
    updatedDate: z.string().optional(),
    readTime: z.string().optional(),
    category: z.string().optional(),
    toolName: z.string().optional(),
    price: z.string().optional(),
    image: z.string().optional(), // capa/thumbnail da postagem (ex.: "/images/reviews/n8n-vs-make.png")
    imageAlt: z.string().optional(), // texto alternativo da capa (acessibilidade/SEO)
    faqs: z.array(
      z.object({
        question: z.string(),
        answer: z.string(),
      })
    ).optional(),
  }),
});

const news = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/news' }),
  schema: z.object({
    title: z.string(),
    description: z.string(),
    date: z.string(), // data da notícia, ex.: "December 7, 2026"
    category: z.string().optional(),
    image: z.string().optional(),
    imageAlt: z.string().optional(),
    sourceName: z.string().optional(), // ex.: "Investopedia"
    sourceUrl: z.string().optional(),
    noindex: z.boolean().optional(), // poda AdSense 27/12/2026: fora do índice, no ar
  }),
});

export const collections = { reviews, news };