---
title: "Anthropic's Next Opus Will Block LLM Pretraining Research for Every Claude User"
description: "Starting with its next Opus model, Anthropic will block Claude help with pretraining data, tokenizers, architectures, optimizers and scaling, with visible fallback to an earlier model."
date: "December 19, 2026"
category: "ai"
image: "/images/news/anthropic-next-opus-blocks-llm-pretraining-research.webp"
imageAlt: "Inside Anthropic's San Francisco office during a 2024 visit."
sourceName: "Anthropic"
sourceUrl: "https://www.anthropic.com/news/expanding-safeguards-ai-research"
---

Anthropic said on December 18 that starting with its next Opus model, Claude will block research on pretraining, the first stage of building large language models. The announcement, by co-founder and Responsible Scaling Officer Sam McCandlish, is unusual in plain terms: a frontier lab is deliberately limiting what its released model can do in one research area, for all users by default, while its internal research models keep no such limits.

The blocked areas are specific. Work on LLM pretraining data, tokenizers, model architectures, optimizers and scaling will be blocked at all model sizes. Anthropic says it is starting there because it judges those areas to carry the greatest risk. Most reinforcement learning and kernel work will not be blocked on the next Opus, although the company expects to add more blocks to future models, possibly including reinforcement learning.

## Visible blocks, with a fallback

The blocks will be visible to the user. In Anthropic's apps, blocked work will fall back automatically to an earlier Claude model, and API developers can opt in to the same fallback. McCandlish calls an earlier invisible June safeguard "the wrong choice."

Anthropic is not blocking AI research in general. Coding and machine-learning work on models other than LLMs, such as financial models, recommendation systems or fraud-prevention tools, is not targeted. The company also concedes the blocks will not be perfect and may flag work it did not mean to block, especially work related to LLM training. It says some legitimate research, and sometimes unrelated work, will be caught, and that it is working on accuracy.

A second measure sits inside the models themselves. Since launching Claude Fable 5.2 in November, Anthropic says it has made targeted training changes to slow how quickly each publicly released model improves at LLM research and development, including pretraining methods, AI architectures and kernels. Both measures are designed to keep released models from advancing substantially beyond Claude Opus 5.5 in this area. Anthropic's own evaluation, with no independent replication cited, found minimal impact outside the targeted work.

## Why Anthropic says it is doing this

The argument turns on what Anthropic calls compute multipliers: algorithmic improvements that let a model reach a given capability with fewer chips. A medium-size multiplier might halve the chips needed, and three such multipliers together would divide compute demand by eight. Chips are comparatively controllable because few factories make them, McCandlish argues, while multipliers are ideas that spread through papers, leaks, shared code or researchers changing jobs, and cannot be recalled once shared.

Anthropic names three risks if such discoveries became readily available through Claude: dangerous models without safeguards could spread, progress could outpace human control through a loop of models improving models, and China could close a gap the company puts at rarely more than six to 12 months. It delayed its next major pretraining run by at least six weeks and supports laws for every frontier developer, with 60-to-90-day waiting periods.

## The context behind the headline

For developers, the practical effect is narrower than a general research ban but sharper than a policy note: teams using Claude for tokenizer design, architecture search, optimizer research or scaling experiments should expect the next Opus to decline and fall back, including for academic and open-source work. The unresolved questions are operational. Anthropic gave no release date for the next Opus, no false-positive rate and no appeal process in the post, so the real cost to legitimate work will only be visible once the model ships. The internal-model exemption will also draw scrutiny, because Anthropic's answer rests on control: it says it can guard an internal discovery and slow down, which it cannot do once a released model helps someone else find one. Whether rival labs follow with similar disclosures is the next thing to watch.

## Sources

- [Anthropic, "Expanding our safeguards on AI research" (December 18, 2026)](https://www.anthropic.com/news/expanding-safeguards-ai-research)
- [AudioTale, "Anthropic to block LLM pretraining research on its next Opus model" (December 19, 2026)](https://audiotale.net/articles/anthropic-to-block-llm-pretraining-research-on-its-next-opus-model-what-is-block)

Cover photo: Alecsandra Dragoi / Department for Science, Innovation and Technology, CC BY 2.0, via Wikimedia Commons. Anthropic logo via Wikimedia Commons.
