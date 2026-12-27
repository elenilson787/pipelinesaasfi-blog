---
title: "Goodfire Raises $200M at $2.1B"
description: "Goodfire raised a $200 million Series C led by NEA at a reported $2.1 billion valuation to make AI models interpretable, including reverse-engineering an open-weight Qwen model."
date: "December 15, 2026"
category: "ai"
image: "/images/news/goodfire-200-million-series-c-2-1-billion-valuation.webp"
imageAlt: "A developer working at a laptop displaying lines of code."
sourceName: "Goodfire"
sourceUrl: "https://www.goodfire.com/blog/our-series-c"
noindex: true
---

Goodfire announced on December 15 that it has raised a $200 million Series C to work on interpretability, the field that tries to explain what happens inside AI models rather than only judging their outputs. The round was led by NEA, with returning investor Juniper Ventures taking part alongside new investors Battery Ventures, Sound Ventures and Zanbato, the company said. Returning backers also included B Capital, South Park Commons, Lightspeed Venture Partners, Menlo Ventures, DFJ Growth, Salesforce Ventures, Wing Venture Capital and Work-Bench.

The Circuitry, reporting figures from the company, put the post-money valuation at $2.1 billion, up from $1.25 billion when Goodfire announced a $150 million Series B in February 2026. Total funding now tops $400 million, after a $7 million seed round in August 2024 and a $50 million Series A in April 2025, according to the same report. Goodfire itself did not state a valuation in its announcement, so the $2.1 billion figure rests on that secondary reporting.

## What the money is meant to buy

Goodfire said the capital supports its push for every highly capable model, at frontier labs and in the open ecosystem, to be secure, aligned and interpretable. The Circuitry reports the money will go to more compute and hiring, including at least $10 million to fully reverse-engineer an open-weight model from Alibaba's Qwen family. The company has framed that effort as a "Human Genome Project for AI": mapping a model's internal workings thoroughly enough to answer questions about how it produces its behavior, instead of probing it only from the outside.

That choice of target matters for practical reasons. An open-weight model gives researchers full access to the weights, which closed frontier models do not. A complete teardown of a Qwen model would therefore test whether mechanistic interpretability can scale from small, controlled systems to a model people actually deploy, even if the findings do not automatically transfer to proprietary systems.

## Work inside the labs

Goodfire says its researchers are already embedding inside frontier labs, including OpenAI, to improve model safety, and that it partners with safety, preparedness and alignment teams to debug training runs and test models before release. In its announcement, the company argued that models are still trained by trial and error and that chain-of-thought reasoning is increasingly opaque, making loss of control a present-day concern rather than a distant one.

If the research keeps going well, Goodfire says, solving interpretability would let developers monitor for undesired behavior by reading a model's internal signals, debug misalignment at its source during training, and design models that are aligned on purpose. Those are the company's stated goals, not demonstrated results at frontier scale, and the announcement does not claim the problem is solved.

## The context behind the headline

Interpretability has moved from a niche research taste to a funded safety discipline because evaluation alone has a blind spot: a model can pass tests while its internal reasoning stays opaque, and chain-of-thought output is not a reliable window into that reasoning. Goodfire's bet is that reading internal signals becomes a standard layer of model development, sold to labs that need to debug training and satisfy safety teams before release. The open questions are transfer and cost. A $10 million teardown of one open-weight Qwen model proves depth on a single specimen; whether the methods generalize across architectures, and whether labs will pay for them at scale, is what the Series C now has to show. The valuation jump since February says investors are not waiting for that proof.

## Sources

- [Goodfire, "We raised $200M to solve interpretability" (December 15, 2026)](https://www.goodfire.com/blog/our-series-c)
- [The Circuitry, "Goodfire raises $200 million at a $2.1 billion valuation" (December 15, 2026)](https://thecircuitry.to/article/goodfire-raises-200-million-at-a-21-billion-valuation-mxp0g2l7)
