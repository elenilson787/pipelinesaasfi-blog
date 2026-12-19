---
title: "Google's Gemini Helium Replaces Hydrogen After Five Weeks, at the Same Price"
description: "Google introduced Gemini Helium on December 18 as its fast model for high-volume workloads and parallel subagents, priced at $1.50 per million input tokens and $7.50 per million output tokens."
date: "December 18, 2026"
category: "ai"
image: "/images/news/google-gemini-helium-replaces-hydrogen-40-percent-fewer-tokens.webp"
imageAlt: "Google's corporate headquarters campus in Mountain View, California, seen across open ground with hills behind it."
sourceName: "Google"
sourceUrl: "https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/"
---

Google introduced Gemini Helium on December 18, positioning it as the fast, efficient model for high-volume workloads, parallel subagents and complex everyday tasks. It replaces Gemini Hydrogen, which Google launched only a little over a month earlier, according to 9to5Google's report on the announcement. The company is also dropping the generation number from the name as part of a simplified naming scheme across its current lineup.

The price does not change. Helium costs $1.50 per million input tokens and $7.50 per million output tokens, the same rates Hydrogen carried, with a 1 million-token context window. It is rolling out now in the Gemini API, Google AI Studio, Google Antigravity, Gemini for business and the Gemini app, and for Google AI Pro and Ultra subscribers in AI Mode in Google Search. In the Gemini app it replaces Hydrogen for AI Pro and Ultra subscribers, free users can reach it through Auto model selection, and it becomes the default model behind the new Gemini agent Google launched earlier this week.

## What Google says improved

At its default thinking setting, Google says Helium matches Hydrogen's top intelligence score while using over 40% fewer output tokens. On the updated Artificial Analysis Intelligence Index v5.1, it scores 55 at its xhigh thinking level, up from 50 for Hydrogen, which Google describes as leading its class and trailing only larger frontier models. In Google's internal live coding tests, Helium lowers estimated costs by 20% to 30% at the medium thinking level and completes coding turns up to two times faster at xhigh.

The intended work is specific: scoped edits, bug fixes, backend pull requests, UI iteration and codebase investigations, plus running as a parallel subagent — researching, looking up files and implementing — while a larger model such as Gemini Neon plans and coordinates harder, open-ended work. Google says Helium cuts unrequested actions by more than half and fabricated claims nearly in half compared with Hydrogen in its internal evaluations, reduces repeat file reads by 54%, and sees developers cancel or revert its edits 40% less often in live internal coding tests. Those are Google's own measurements, not an independent audit.

For developers, Google is also bringing back a minimal thinking level in the API, aimed at latency-sensitive routing, labeling and high-volume workloads moving from earlier Flash models. It joins low, medium, high — the default — and xhigh. On Arena's Agent Arena Index, Google reports Helium at 1,284 versus Hydrogen's 1,265 at xhigh, finishing tasks in 43% less median time at a 17% lower median cost per task, at $1.25 versus $2.42 per task for larger competing models.

## The context behind the headline

The interesting number here is not the benchmark score, it is the calendar. A workhorse model that teams had barely finished adopting as a default is being replaced after roughly five weeks, at an identical price, with the gains expressed in tokens not spent and edits not reverted. That tells builders two things. First, the fast tier is now where the competition is being fought: subagents running in parallel multiply token volume, so a 40% reduction in output tokens matters more to a production bill than a few points on an index. Second, pinning a workflow to a specific fast model carries real churn risk, so routing layers that can swap models without rewriting prompts are becoming less of a luxury. What to watch is whether independent evaluations reproduce Google's internal cost and revert-rate claims, and how long Helium itself stays the default.

## Sources

- [Google, "Gemini Helium: fast AI for high-volume workloads" (December 18, 2026)](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/)
- [9to5Google, "Google announces Gemini Helium to replace Hydrogen" (December 18, 2026)](https://9to5google.com/2026/12/18/gemini-helium/)

Cover photo: Steven Arnold, free use for commercial or non-commercial purposes, via Wikimedia Commons. Gemini logo via Wikimedia Commons.
