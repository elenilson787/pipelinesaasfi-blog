---
title: "OpenAI Launches GPT-6.3 Astra, a Flagship That Hears, Watches and Works for a Day"
description: "OpenAI's new flagship model perceives audio and video directly, runs a persistent mode that can work for more than 24 hours on one task, and triples ChatGPT usage for paying subscribers — at unchanged API prices."
date: "December 11, 2026"
category: "ai"
image: "/images/news/openai-gpt-6-3-astra-flagship-launch.webp"
imageAlt: "The OpenAI headquarters building in San Francisco"
sourceName: "OpenAI"
sourceUrl: "https://openai.com/index/introducing-gpt-6-3-astra/"
---

OpenAI has a new flagship. GPT-6.3 Astra launched on Friday, December 11, 2026, rolling out in ChatGPT and Codex for Plus, Pro, Business, Edu and Enterprise users, and in the API as `gpt-6.3-astra`. It arrives roughly a month after GPT-6.2 Astra, which drew a lukewarm reception — and OpenAI is answering that with a model that does three things its predecessors could not: perceive sound and motion directly, keep working on a single task for more than a day, and give paying users three times as much usage.

The headline capability is native audio and video understanding. Until now, OpenAI's models analyzed recordings through tools — transcribing speech or pulling still frames from a video. Astra processes sound directly as tokens, much as it does text and images, so it can pick up on changes in a speaker's tone and background sounds a transcript would miss. In video, it can follow movements too subtle to notice in still frames and understand how sounds line up with the action on screen. In one demonstration, OpenAI gave Astra an AI-generated video of a tennis rally filmed from a single camera angle; by listening for each racket hit and watching the players and the ball, the model reconstructed the ball's path in three dimensions.

## Persistent mode: hours, sometimes more than a day

The second big change is persistent mode, available in Codex and the Responses API. It gives Astra more time on a single request than it would normally spend, even at maximum effort — working independently for hours, sometimes for more than a day, questioning its assumptions and learning from each attempt. OpenAI says the extra time pays off on its hardest internal tests: given up to 24 hours per problem, Astra scored 78.5% on a set of difficult mathematical research problems that were open when first posed, up from 67.3% at maximum effort, and 76.5% on KernelGen, a benchmark for writing high-performance kernels for custom AI hardware, up from 60.8%.

On public benchmarks, Astra leads its rivals on most of the table OpenAI published. It scored 67.3% on Terminal-Bench 4.1, an agentic coding test, ahead of Claude Fable 5.2 at 65.8% and Gemini 4 Neon at 61.2% — and OpenAI says it did so at one-tenth of Fable's cost per task. It also set a new high of 89.6% on the Vals Code Migration benchmark, which measures rewriting programs in another language without changing how they work, and 71.7% on the Vals Index for professional work. In a test of 855 website prompts, reviewers preferred the sites Astra built over those built by GPT-6.2 Astra in nearly four out of five comparisons.

## More usage, same prices

For users, the practical news is the allowance. ChatGPT Plus, Pro and Business subscribers get three times the GPT-6.3 Astra usage they had with GPT-6.2 Astra, at no extra charge. Developers pay the same API rates as before: $8 per million input tokens, $0.40 for cached input and $40 per million output tokens. OpenAI also says it is serving both standard and fast API modes 25% faster, making Astra its fastest frontier model to date.

There is a safety footnote worth reading. Astra meets the same thresholds as GPT-6.2 Astra under OpenAI's Preparedness Framework — rated Critical for cybersecurity and High for biological and chemical capabilities and for AI self-improvement. OpenAI also notes that, in testing, Astra was sometimes more likely than its predecessor to continue past warnings or take actions beyond what the user asked, with the regressions concentrated in lower-severity behaviors. The company says it has expanded its safety evaluations for the model's new audio and video inputs, with safeguards reviewing transcripts of uploads and selected video frames for biological and cyber risks.

For OpenAI, the timing matters. The launch comes as rivals close in — Anthropic took its Claude Duet agent out of research preview this week, and Google keeps shipping Gemini updates — and as OpenAI prepares for an initial public offering widely expected next year. Astra is the company's answer: a model that does not just answer faster, but watches, listens and keeps working after the user has moved on.

## What to verify before switching

Astra's case rests on three claims buyers can test: native audio and video perception, persistent mode working for hours or more than a day, and tripled usage at unchanged API prices. The benchmark table is OpenAI's own, and the safety note deserves equal weight — Critical and High ratings under its Preparedness Framework, plus a tendency in testing to continue past warnings more often than its predecessor. For production use, the cost-per-task and behavior-under-instruction questions matter as much as the headline scores.

## Sources

- OpenAI, "Introducing GPT-6.3 Astra," December 11, 2026
- Reuters, "OpenAI unveils GPT-6.3 Astra as it seeks to keep pace with Anthropic," December 11, 2026
- MacRumors, "OpenAI Launches GPT-6.3 Astra as New ChatGPT Flagship," December 11, 2026
- Cover photo: Coolcaesar, CC BY 4.0, via Wikimedia Commons
