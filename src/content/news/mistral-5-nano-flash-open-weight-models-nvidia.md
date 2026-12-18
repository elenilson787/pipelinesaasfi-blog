---
title: "Mistral 5 Nano and Flash Bring Open-Weight Models Down to a Single GPU"
description: "Mistral previewed Mistral 5 Nano and Flash on December 17, open-weight models built with NVIDIA that the company says match much larger rivals — with Nano running on one Hopper GPU."
date: "December 18, 2026"
category: "ai"
image: "/images/news/mistral-5-nano-flash-open-weight-models-nvidia.webp"
imageAlt: "Rows of black server racks in a data center aisle."
sourceName: "Mistral AI"
sourceUrl: "https://mistral.ai/news/mistral-5/"
---

Mistral announced the preview of its Mistral 5 family on December 17, releasing two open-weight models — Mistral 5 Nano and Mistral 5 Flash — developed in close partnership with NVIDIA and the Nemotron Coalition. The company nicknames the pair the "NemoChonks" and positions them as efficiency plays against far larger frontier systems.

Nano has 95 billion parameters with 7 billion active at a time, which Mistral describes as about one-tenth the size of an average frontier model. The headline practical claim is deployment: Nano can run on a single NVIDIA Hopper GPU, or be consumed through Mistral's API. Flash is the larger sibling at 422 billion parameters with 24 billion active, and Mistral says it matches the performance of the latest models from DeepSeek, GLM and Qwen at a significantly smaller size.

## Scores, pricing and availability

On the Artificial Analysis Intelligence Index, Mistral reports a score of 40.4 for Flash, and says the two models together take two of the top five spots among open-weight models on that composite of knowledge work, coding, science and general intelligence evaluations. Those figures come from Mistral's own announcement and were reported the same way by FoneArena on December 18; they have not yet been independently reproduced in the coverage checked for this article.

Both models were pre-trained jointly by the Mistral and NVIDIA Nemotron teams on NVIDIA's DSX AI Factory Platform, with post-training handled by Mistral alone. Weights are downloadable from Hugging Face, and the models are also available on OpenRouter, on the Mistral platform and to all paid users in Mistral Vibe.

Preview API pricing is set at $0.21 per million input tokens, $0.025 per million cached input tokens and $0.60 per million output tokens for Flash. Nano costs exactly half on each line: $0.105 input, $0.0125 cached input and $0.30 output per million tokens. Both models ship under the Mistral Ecosystem Open-Weight 5 license, a modified MIT license that Mistral summarizes as free to use unless the user is a model hoster or a large company making a lot of money from them; testing and benchmarking are permitted.

## Coding and cyber claims

Much of the announcement is built on internal evaluations. Mistral says it turned 200 merged pull requests from its own monorepo, held out from training, into verifiable coding tasks: Flash solved 77% of them, up from 60% for Mistral Large 4 in October and 6% for Devstral 2 a year earlier, while Nano outperformed Mistral Large 4 running more than 15 times faster. In third-party agentic coding evaluations by Surge AI, Mistral reports win rates of 68% for Flash against Kimi K3.1 and 64% against DeepSeek-Flash-4.1-1214.

On safety, Mistral says both models refuse more malicious cyber requests than any other open-weight frontier model in internal testing and external benchmarks including CyberSecEval 4, StrongREJECT and JailbreakBench, and that Nano ties for the highest open-model score on the defensive tasks of the Artificial Analysis Cyber Index. Legitimate offensive work such as red teaming goes through a Cyber Program requiring a Know Your Customer process. These are preview releases, with more improvement promised.

## What to watch next

The interesting shift here is not another point on a benchmark table; it is where the model can physically run. A 95-billion-parameter model that fits on one Hopper GPU moves open-weight deployment from a cluster decision to a single-server decision, which matters for teams that need models inside their own datacenter or VPC for sensitive data. The counterweights are real: the strongest numbers are Mistral's own, the license carves out hosters and large companies, and a preview can change before it settles. Watch for independent benchmark replication, the external safety results, and whether the final release keeps the same pricing and license terms.

## Sources

- [Mistral AI, "Mistral 5. Nano and Flash" (December 17, 2026)](https://mistral.ai/news/mistral-5/)
- [FoneArena, "Mistral 5 Nano and Flash open-weight AI models unveiled with 95B and 422B parameters" (December 18, 2026)](https://www.fonearena.com/blog/498997/mistral-5-nano-flash.html)

Cover photo: Brett Sayles, via Pexels. Mistral logo via Wikimedia Commons.
