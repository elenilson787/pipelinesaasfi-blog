---
title: "Actively AI's ACT-1 Tops Its Sales Benchmark at 58%, Ahead of GPT, Claude and Gemini"
description: "Actively AI released ACT-1 on December 24, a specialized model for sales and customer-facing work that scored 58% on SalesBench, with design-partner testing now and general availability planned in the coming weeks."
date: "December 26, 2026"
category: ai
image: /images/news/actively-ai-act-1-sales-model-58-percent-salesbench.webp
imageAlt: "A sales team working at laptops in a modern office, with the Actively AI logo"
sourceName: "Actively AI via PR Newswire — ACT-1 release announcement"
sourceUrl: "https://www.prnewswire.com/news-releases/actively-ai-releases-act-1-the-first-specialized-model-for-sales-and-customer-facing-work-that-outperforms-frontier-models-302974918.html"
noindex: true
---

Actively AI has released ACT-1, a model built specifically for sales and customer-facing work rather than general-purpose chat. The company announced the release on December 24 and describes ACT-1 as the first specialized sales model to outperform frontier models on its benchmark. Design partners are testing the model now, and Actively says general availability will follow in the coming weeks, first directly from the company and through inference providers, with model gateways and hyperscale clouds to come later.

The headline result is on SalesBench, an evaluation Actively released with Vals AI and Fireworks covering tasks such as writing customer emails, reviewing deals and creating sales materials. ACT-1 scored 58% overall and ranked first among 30 models tested, ahead of every GPT, Claude and Gemini model in the comparison, according to the company. Actively also estimates that ACT-1 runs at about one twenty-ninth of the inference cost of GPT-6.3 Astra, which it identifies as the next-highest-scoring model. Those figures are the company's own measurements on a benchmark it helped create, so they should be read as a vendor claim awaiting independent replication, not as a neutral ranking.

The training approach is where the announcement gets more specific. Actively says its research team worked with hundreds of sales experts and Applied Compute's training platform, and took an open-weight model from 25th place on the benchmark to first. Reporting on the release identifies that starting point as the open-weight GLM-5.3-Flash model, trained on Applied Compute's AC2 platform, with synthetic deal rooms built from records such as customer communications and call transcripts. Sales professionals validated those rooms and helped write scoring rubrics, and judge models from different labs graded the answers.

The largest reported gains were in writing quality. Actively says post-training reduced what it calls AI slop in emails by 72% relative to the base model, and that the model improved at reasoning about audience, buyer pain and organizational dynamics. One example the company gives is distinguishing responsiveness from advocacy: frontier models, it argues, often label the most engaged contact as a deal's champion, while ACT-1 weighs whether that contact can actually influence senior decision-makers and suggests a next step to test that influence. Actively also reports transfer to a task absent from its training data — drafting briefs for executives joining high-stakes customer meetings.

The commercial context is a company that has already raised money for go-to-market software. Actively, founded by Stanford AI researchers, says it has raised $68 million from TCV, First Harmonic, Bain Capital Ventures and First Round Capital, and names Samsara, Zillow, AppFolio and Klaviyo among the enterprises using its platform. ACT-1 is described as the first release from a "model factory" in which sales experts evaluate outputs and the research team builds training environments around the gaps. A successor, ACT-2, is already in training, with a stated focus on understanding what motivates each person in a deal.

## Why a sales-only model is worth watching

The interesting bet here is not that a smaller, specialized model can beat frontier models on a narrow test — that pattern is familiar in legal, finance and robotics — but that sales judgment can be trained at all, given how much of it depends on reading people and internal politics rather than verifiable answers. If ACT-1's cost claim holds up in production, the economics of always-on sales agents change: cheaper inference makes it viable to run a model over every account, email thread and deal review instead of reserving frontier models for occasional tasks. The limits are equally clear. SalesBench is Actively's own benchmark, the 58% score still means a large share of tasks were not handled to standard, and no customer results have been published yet. What to watch next is general availability pricing, independent evaluations, and whether design partners report pipeline or win-rate changes rather than benchmark scores.

## Sources

- [Actively AI via PR Newswire — Actively AI releases ACT-1 (December 24, 2026)](https://www.prnewswire.com/news-releases/actively-ai-releases-act-1-the-first-specialized-model-for-sales-and-customer-facing-work-that-outperforms-frontier-models-302974918.html)
- [AI.info — Actively AI releases ACT-1 sales model for partner testing](https://ai.info/news/actively-ai-act-1-sales-model-partner-testing)

*Cover photo: Pexels, cropped.*
