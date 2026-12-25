---
title: "Tencent Open-Weights Hy4.1 Flash: 220B Parameters, 12B Active, and a 1M-Token Context"
description: "Tencent released Hy4.1 flash open weights on December 24 in BF16 and INT4, keeping Hy4 flash pricing while targeting office work, frontend code and computer use. The licence, however, restricts large API hosts."
date: "December 25, 2026"
category: ai
image: /images/news/tencent-hy4-1-flash-open-weights-220b-12b-active.webp
imageAlt: "Entrance of Tencent headquarters in Shenzhen, with the Tencent logo"
sourceName: "Tencent — Hy4.1-flash model card on Hugging Face"
sourceUrl: "https://huggingface.co/tencent/Hy4.1-flash"
---

Tencent released open weights for Hy4.1 flash on December 24, publishing both a full BF16 instruct model and a quantized INT4 version on Hugging Face, ModelScope and AtomGit, according to the company's own model card. Tencent calls it its most cost-effective Hy model to date: 220 billion total parameters, including about 64 billion Engram parameters, with just 12 billion active per token. It accepts text and image inputs, generates text, and supports a context window of up to one million tokens.

The architecture is a mixture-of-experts design. The model card breaks the total down into a 155.5-billion-parameter language backbone, 63.5 billion Engram n-gram embedding parameters, a 0.43-billion vision encoder and a 0.85-billion speculative-decoding drafter called DFly2.1. Each token activates 16 of 512 routed experts plus a shared expert, and the backbone mixes sparse attention with sliding-window attention. Tencent says the gains over Hy4 flash come mainly from scaled-up post-training: it brought its WorkBuddy agent harness into the reinforcement-learning loop and expanded training data across common work tasks, claiming significantly stronger editing of slides, documents and spreadsheets, and better single-prompt frontend development.

The headline number is computer use. Tencent reports a 74.9% task success rate on OSWorld 2.1, up 6.8 points from Hy4 flash, with the capability available in its WorkBuddy app — while also noting that multi-app coordination and specialized professional workflows remain areas of improvement. Neural Brew, which covered the launch on December 24, adds independent context from Arena.ai: Hy4.1 Flash scored 1,106 points on the Agent Arena Index, ranking seventh among open models, but its median cost per task doubled to $0.06 versus Hy4 Flash, because higher capability came with higher token consumption per task.

Pricing is unchanged from Hy4 flash. Neural Brew reports $0.07 per million input tokens and $0.281 per million output tokens, roughly twelve times cheaper on input than Tencent's flagship Hy4, with the API live across OpenRouter, OpenCode, Hermes Agent and Tencent Cloud TokenHub. Deployment is server-class: Tencent ships day-zero vLLM and SGLang images, but its official recipes for even the INT4 checkpoint use eight GPUs in tensor parallelism, and official GGUF files for local users were not yet out at launch.

The licence is the main catch. The weights sit under the Tencent Hy License, Version 1.0, not Apache 2.0. Neural Brew reports that its additional commercial terms require model-as-a-service providers to obtain a separate written licence from Tencent if they exceed $50 million in aggregate worldwide gross revenue over any consecutive twelve months, or any product or service passes 100 million monthly active users. Strictly internal use remains exempt.

## What to watch next

For most developers, the interesting question is not the parameter count but the cost per finished task. A seven-cent input price looks unbeatable until a model burns twice as many tokens to complete the same job, which is exactly the trade-off the Arena numbers suggest. Teams evaluating Hy4.1 flash for document editing, spreadsheet work or computer-use agents should benchmark completed tasks, not token prices, against the small models they already run. The licence split matters just as much: internal deployments and smaller products can build freely, while large API hosts face a negotiation with Tencent before they can resell access. Whether the promised GGUF builds make self-hosting practical outside a GPU cluster is the next thing to verify.

## Sources

- [Tencent — Hy4.1-flash model card (Hugging Face)](https://huggingface.co/tencent/Hy4.1-flash)
- [Neural Brew — Hy4.1 flash: Tencent open-weights a $0.07/M MoE model, but task cost doubles and its license restricts API hosts](https://neuralbrew.ai/en/articles/2026/12/tencent-hy4-1-flash-open-weights-pricing-task-cost-maas-license/)

*Cover photo: そらみみ via Wikimedia Commons (CC BY-SA 4.0).*
