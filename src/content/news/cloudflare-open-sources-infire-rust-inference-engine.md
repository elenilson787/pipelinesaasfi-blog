---
title: "Cloudflare Open-Sources Infire, Its Rust AI Inference Engine — and Warns It Is Not for Production"
description: "Cloudflare released Infire, the Rust inference engine behind its Workers AI experiments, under Apache 2.0 on December 11. It beat SGLang by up to 44% on prefill in internal tests, but Cloudflare calls it a reference implementation, not production software."
date: "December 13, 2026"
category: "ai"
image: "/images/news/cloudflare-open-sources-infire-rust-inference-engine.webp"
imageAlt: "An open Cloudflare server chassis showing its internal components. Photo: Cloudflare"
sourceName: "Cloudflare Blog"
sourceUrl: "https://blog.cloudflare.com/open-sourcing-infire/"
---

Cloudflare has open-sourced Infire, the custom AI inference engine it built in Rust for its Workers AI platform, releasing the code on GitHub under the Apache License 2.0. The announcement, published on the Cloudflare Blog on December 11, comes with an unusually honest warning label: Infire is a research project and a reference implementation, not production-ready software, and Cloudflare does not currently plan to use it for new model deployments.

An inference engine is the software layer that loads a trained AI model onto GPUs, batches incoming requests, manages the memory cache and generates output tokens — the same job done by popular open-source engines such as vLLM and SGLang. Cloudflare built its own because AI demand and GPU costs were both climbing, and higher throughput per GPU meant serving the same workload with fewer machines. Writing it in Rust gave the team direct control over batching, memory use and CUDA kernels.

## Faster in Cloudflare's own tests

The engine is not a toy. In Cloudflare's internal benchmarks, running the Kimi K2.7 Code model on machines with eight H200 GPUs each in a production-like environment, Infire achieved up to roughly 44% faster prefill — processing the prompt — and about 14% faster decode — generating tokens — than SGLang 0.5.18, with the focus on higher concurrency levels. Those are Cloudflare's own numbers, measured on its own workloads, and no independent replication has been published yet.

The most interesting design idea is disaggregated serving. Prefill is usually limited by compute, while decode is limited by memory bandwidth, so Infire can split them onto separate servers — a router, a prefill server and a decode server — each tuned for its role and linked over high-speed RDMA networking. Cloudflare says Workers AI itself moved production traffic to this architecture and saw a key latency measure fall by roughly three times. One warning travels with the design: the disaggregated setup has no application-layer authentication, so the servers must stay on a private network.

## Why give it away?

The reason for the release is maintenance economics. Cloudflare says Infire is now a generation behind popular engines in support for newer models and serving features, and keeping it current was taking engineering time away from experimenting with new ideas. New model architectures arrive constantly — one major model was released while the blog post was being written — and community engines like SGLang and vLLM have large contributor bases absorbing that churn. Cloudflare's bet is that building on those engines, and contributing improvements back, beats maintaining a private fork of the serving stack.

For teams running their own AI infrastructure, the practical takeaway is to read Infire rather than deploy it. It is a worked example of disaggregated prefill and decode, FP8 cache transfer over RDMA and Rust-based GPU serving from a company that ran this at scale. Anyone who wants to compile it will need the Rust toolchain, an NVIDIA driver and CUDA toolkit 13.0 or newer — and, for the full disaggregated setup, serious GPU hardware. The lessons, as Cloudflare frames it, are the point of the release.

## What teams should take from Infire

Cloudflare is explicit that Infire is a reference implementation, so the value is architectural, not operational. The disaggregated split — compute-bound prefill on one server, memory-bound decode on another, linked over RDMA — is the idea worth studying, along with the warning that the setup has no application-layer authentication and must stay on a private network. The benchmark gains over SGLang are Cloudflare's own numbers without independent replication. Treat Infire as documentation of how a large operator served models, then build on maintained engines.

## Sources

- Cloudflare Blog, "Open-sourcing Infire: Lessons from building an inference engine in Rust" (December 11, 2026): https://blog.cloudflare.com/open-sourcing-infire/
- Infire source code, Cloudflare Research on GitHub: https://github.com/cloudflareresearch/infire
