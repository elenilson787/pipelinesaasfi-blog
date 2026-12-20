---
title: "Meta Releases Muse Glimmer 1.5, a 30B Open-Weights Model Built to Run on One Consumer GPU"
description: "Meta released Muse Glimmer 1.5 on December 18, a 30-billion-parameter dense multimodal model under Apache 2.0 for local agentic coding, and Artificial Analysis ranks it the strongest open-weights model under 40B parameters."
date: "December 20, 2026"
category: "ai"
image: "/images/news/meta-muse-glimmer-1-5-30b-open-weights-single-consumer-gpu.webp"
imageAlt: "A large black and silver computer graphics card with three cooling fans."
sourceName: "Meta"
sourceUrl: "https://research.meta.ai/blog/muse-glimmer-1-5"
---

Meta released Muse Glimmer 1.5 on December 18, a 30-billion-parameter dense multimodal model designed to run locally on a Mac or PC with a single consumer graphics card. The weights are available in full precision on dev.meta.ai and Hugging Face under the Apache 2.0 license, alongside two quantized variants and DFlash-2 drafters for faster local decoding. Meta is not serving the model through its own API at launch, according to Artificial Analysis, so the intended route is download and self-host rather than renting access by the token.

The model keeps the same efficient architecture as Muse Glimmer 1.0, Meta says, but with new training that delivers a large jump in agentic and coding capability. It accepts text, image and video input, produces text, and carries over controllable reasoning effort from low to xhigh.

## What the independent numbers say

Artificial Analysis, which evaluates models independently, gave Muse Glimmer 1.5 a score of 31 on its Intelligence Index v5.1 at the xhigh reasoning setting. That is the highest score of any open-weights model under 40 billion parameters, seven points ahead of the next model in that class, Qwen4 35B A3B at 24, and ahead of two open models more than thirty times its size: MiMo-V2.6-Pro at 27 with 1.02 trillion parameters and Mistral Large 4 at 24 with 1.05 trillion.

The gains are concentrated in agentic work. Artificial Analysis measured Terminal-Bench 4.1 at 34.8%, up from 0.5% for the predecessor, and FrontierCode-AA 2.0 at 26.2%, up from 1.3%. Meta's own table reports 74.1 on DeepSWE v1.1, against 4.4 for Glimmer 1.0, though those figures are vendor-reported rather than independently measured. Knowledge is the clear weakness: accuracy on the AA-Omniscience test fell from 28% to 21%, among the lowest Artificial Analysis compared, partly because the model now declines to answer 51% of questions, up from 5%, which also cut its hallucination rate from 84% to 34%.

## Fitting a million tokens on consumer hardware

Meta ships two 4-bit quantized checkpoints trained to preserve quality: INT4 for Apple Silicon, pre-Blackwell NVIDIA, AMD and Intel GPUs and CPUs, and NVFP4 for NVIDIA Blackwell and later cards such as the RTX 50-series. With 4-bit KV-cache quantization, Meta says 32 GB of RAM is enough for a million tokens of context, enough to hold a large codebase or a long agent run in memory. The quantized weights plus that million-token cache come to roughly 22 GiB, with measured average accuracy degradation of 2.0% for INT4 and 1.3% for NVFP4 across 16 benchmarks. A 24 GB card fits a 512K context, or the full million with the vision encoder offloaded to the CPU.

Meta also open-sourced muse-inference, a local inference package built on PyTorch, ExecuTorch and Helion that starts a local HTTP server with tool calling and multi-session support. The model also runs in llama.cpp and ExecuTorch and can be served at scale with vLLM and SGLang.

## Why the local route matters

The interesting part is where the compute sits. A hosted frontier model charges per token and sees every prompt; a capable open-weights model on a workstation removes both the meter and the data-sharing question, at the cost of owning the hardware and the failure modes. An independent index now placing a 30B local model ahead of trillion-parameter open releases narrows that gap in a way that is hard to ignore, even with the knowledge weakness Artificial Analysis measured. The limits are real: there is no hosted Meta offer, speed depends on the user's hardware, and a model that declines half of knowledge questions is an agent tool, not an encyclopedia. What to watch is whether third-party providers host it at prices that undercut API models.

## Sources

- [Meta, "Muse Glimmer 1.5: Pushing the Frontier of Local Agentic Models" (December 18, 2026)](https://research.meta.ai/blog/muse-glimmer-1-5)
- [Artificial Analysis, "Muse Glimmer 1.5 is the highest scoring open weights model under 40B parameters" (December 18, 2026)](https://artificialanalysis.ai/articles/meta-muse-glimmer-1-5)

Cover photo by Thomas Foster via Unsplash. Meta logo via Wikimedia Commons.
