---
title: "Gemini Flash API Prices Double Today — the Discount Was the Product"
description: "Google's Gemini API pricing page now lists Gemini 3.8 Flash and 3.6 Flash at $1.50 per million input tokens and $7.50 per million output tokens, double the rates that ran through December 31, 2026. Every paid tier doubled; the free tier did not change."
date: "January 1, 2027"
category: ai
image: /images/news/gemini-3-8-flash-3-6-flash-api-prices-double-january-2027.webp
imageAlt: "The Googleplex headquarters building in Mountain View, with the Google logo"
sourceName: "Google — Gemini Developer API pricing"
sourceUrl: "https://aistudio.google.com/docs/pricing"
---

Anyone paying for Gemini 3.8 Flash or Gemini 3.6 Flash through Google's API woke up on January 1, 2027 to a bill that is twice as large for exactly the same work. Google's Gemini Developer API pricing page lists the standard paid rate for both models at $1.50 per million input tokens and $7.50 per million output tokens, including thinking tokens, starting January 1. Through December 31, 2026 the same lines read $0.75 and $3.75. The free tier is still listed as free of charge.

This was not a surprise increase announced overnight. The two price lines, with their two dates, were printed on the pricing page in advance, and reporting on the change describes the 2026 rates as introductory pricing that was always scheduled to end with the year. That distinction matters for blame, but not for budgeting: a workload costed in December at the old rates now costs double, and any price table, calculator or customer quote built on $0.75 and $3.75 is stale as of this morning.

The doubling is not limited to the standard tier. On the same page, Batch and Flex for Gemini 3.8 Flash move from $0.375 input and $1.875 output to $0.75 and $3.75 — which is to say, the discounted tiers now cost what standard cost in December. Priority moves from $1.35 and $6.75 to $2.70 and $13.50. Context caching on the standard tier goes from $0.075 to $0.15 per million tokens, and cache storage from $0.50 to $1.00 per million tokens per hour. Gemini 3.6 Flash, which Google describes as its previous-generation Flash model, carries the identical standard, batch and caching changes on the same dates.

Grounding is the exception: Google Search grounding still lists 5,000 free queries per month, shared across Gemini 3 and newer models, then $14 per 1,000, with no January 1 date attached. A grounding-heavy application therefore sees a smaller percentage increase than a token-heavy agent, which sees the full doubling.

### A $45 day becomes a $90 day, unless the work can wait

The arithmetic is unforgiving because every token line doubled at once, leaving no cheaper line inside the same model to hide in. Take a support assistant handling 2,000 requests a day at 20,000 input tokens and 2,000 output tokens each: 40 million input and 4 million output tokens. At December's standard rates that day cost $30 plus $15, or $45; from today it costs $60 plus $30, or $90 — $1,350 a month becoming $2,700 over 30 days. The one lever that exactly cancels the increase is moving work that does not need an instant answer to Batch or Flex, now priced at December's standard rates. Reports, tagging, evaluation runs and nightly summaries can usually wait; a chat reply cannot. Teams should also check for old model names still sitting in code, since reporting notes that requests to some earlier Flash names are routed automatically to these two models — meaning some teams may be paying the new rate for a model they never deliberately chose. And because the new Flash price removes the discount that justified staying on an older model, it is worth re-running the comparison against Google's newer models at current list prices before renewing any internal budget built on the 2026 rates.

One more date on the same pricing page deserves a calendar entry. A warning at the top says that starting January 12, 2027, cache writes on all Gemini 4 models will cost 1.25 times the service tier's base input rate, in exchange for a default minimum five-minute lifetime for the cached-input discount, with an opt-out available ahead of time. That change does not affect the Flash models in this story, but it lands eleven days after today's doubling, and teams that respond to the Flash increase by migrating workloads should model both changes together rather than discovering the second one on the January invoice.

## Sources

- [Google — Gemini Developer API pricing, read January 1, 2027](https://aistudio.google.com/docs/pricing)
- [LLMs Ranked — Gemini 3.8 Flash and 3.6 Flash prices double to $1.50 / $7.50, January 1, 2027](https://llmsranked.com/news/gemini-3-8-flash-price-doubles/)

*Cover photo: Asoundd via Wikimedia Commons (CC BY-SA 4.0), cropped.*
