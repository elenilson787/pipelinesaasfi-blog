---
title: "Perplexity for Engineering Turns the Search Company Into a Coding Agent"
description: "Perplexity launched a coding agent on December 17 that switches frontier models mid-task, runs on connected machines and keeps persistent Teammates working after the laptop closes."
date: "December 18, 2026"
category: "ai"
image: "/images/news/perplexity-for-engineering-coding-agent-pro-max.webp"
imageAlt: "Engineers gathered around laptops showing code and charts at a shared desk."
sourceName: "Perplexity"
sourceUrl: "https://www.perplexity.ai/hub/blog/introducing-perplexity-for-engineering"
---

Perplexity, the company best known for AI search with cited answers, launched Perplexity for Engineering on December 17, a coding agent that runs across local development environments, remote machines and the cloud. It is available now in the Mac app and the Perplexity CLI on macOS and Linux for all Pro and Max plans, according to the company's announcement. SiliconANGLE reported the same availability on December 17 and noted Enterprise subscribers are included as well.

The pitch is orchestration rather than a single model. Engineers pick a frontier model for each task from one workspace, and can switch to a model from a different provider between two messages inside the same task without losing its history. Two models can also be paired, with one writing code and the other reviewing it. Every task runs on the same harness, which Perplexity calls Code Mode: the software layer that gives a model its tools, files and instructions, and where the conversation, codebase knowledge and product decisions live.

## Machines, not just models

A feature called Connected Devices links a laptop, a workstation and remote Linux or GPU servers to the Mac app and CLI, and existing SSH configurations can be imported. Perplexity's examples are practical ones: a unit test that only needs the checkout can run on a laptop, an integration test that needs a staging database with no public address can run on the machine that can reach it, and GPU load tests can run on an NVIDIA DGX.

Persistent agents called Teammates take standing assignments, follow up on their own and keep working after the laptop closes. Perplexity says they check in and report on their work, do not take consequential actions without approval, and keep a history of what they did and when. Engineers coming from Claude Code or Codex can migrate their chats, skills and remote MCP servers into the product.

## The benchmark claim, and its limits

Perplexity says its CLI ranks at the top of the Artificial Analysis Coding Agent Index v2.1, dated December 17, with a score of 60.2. That score comes from a multi-model configuration: Gemini 4 Carbon writes the code and Claude Opus 5.5 reviews it. In their providers' own tools, Perplexity notes, Gemini 4 Carbon scores 55 and Claude Opus 5.5 scores 58 on the same index, which averages three benchmarks covering 322 tasks.

The company also ran Terminal-Bench 4.1, a benchmark of 66 command-line tasks, on frontier models from Anthropic, OpenAI and Google, each in its own Computer harness and in the provider's native tool. It reports pass rates within two percentage points of the native harness on every model, at cost parity with Antigravity, 21% lower API cost than Codex and 28% lower than Claude Code. Those cost figures are Perplexity's own measurements, not an independent audit. Chief executive Aravind Srinivas said on X, via SiliconANGLE, that the launch waited until Perplexity's own engineers had adopted the tool: by the first week of December, 80% of the company's pull requests were being created with it. Windows and browser versions are described as coming soon.

## Why the harness is the product

The interesting bet here is that context, not the model, is the asset worth owning. If the conversation, codebase knowledge and approval history live in Perplexity's harness, swapping Gemini for Claude or the next frontier release becomes a settings change instead of a migration — and the subscription, not any single model provider, becomes the thing engineers renew. That is a direct challenge to Claude Code, Codex and Cursor, each tied to one vendor's stack. The counterweights are equally clear: the headline score depends on a hand-picked two-model pairing, the cost comparison is company-run, Windows users are still waiting, and no outside team has published results yet. Watch for independent replication, the Windows launch, and whether Teammates' approval gates hold up in real repositories.

## Sources

- [Perplexity, "Introducing Perplexity for Engineering" (December 17, 2026)](https://www.perplexity.ai/hub/blog/introducing-perplexity-for-engineering)
- [SiliconANGLE, "Perplexity moves into vibe coding with its rival to Claude Code and Cursor" (December 17, 2026)](https://siliconangle.com/2026/12/17/perplexity-moves-into-vibe-coding-with-its-rival-to-claude-code-and-cursor/)

Cover photo: Wladimir Raizberg (WMDE), CC BY-SA 4.0, via Wikimedia Commons. Perplexity logo via Wikimedia Commons.
