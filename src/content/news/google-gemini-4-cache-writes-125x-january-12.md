---
title: "Google Will Charge 1.25x for Gemini 4 Cache Writes From January 12 — and Caching Stays On by Default"
description: "From January 12, 2027, Gemini 4 implicit cache writes bill at 1.25x the base input rate while reads stay at 0.05x. Agent loops win; single-turn pipelines pay 25% more unless they opt out on every request."
date: "December 14, 2026"
category: "saas"
image: "/images/news/google-gemini-4-cache-writes-125x-january-12.webp"
imageAlt: "The Google campus in Mountain View under a clear blue sky, with the Google sign on the building."
sourceName: "DEV Community"
sourceUrl: "https://dev.to/paullovelace/gemini-4-cache-writes-will-cost-125x-from-january-12-opt-out-or-pay-25-more-2ac2"
---

Google is putting a price on a part of the Gemini API bill that used to be free. The company announced on December 11 that, starting January 12, 2027, writing to the implicit prompt cache on every Gemini 4 model — Carbon, Neon, Hydrogen and Argon — will cost 1.25 times the base input rate. Cached reads stay cheap, at 0.05 times the base rate, a 95% discount. The catch is the default: implicit caching stays switched on, so teams that change nothing will start paying the write rate automatically.

Prompt caching lets a model reuse the processed form of a repeated prefix — a long system prompt, a set of tool definitions, a shared document — instead of re-reading it on every call. Until now, Gemini 4 charged nothing to write that cache and 0.05x to read it back, but Google's cache eviction was best-effort, with no guaranteed retention window. The new pricing trades free writes for a guaranteed minimum five-minute lifetime, refreshed each time the cached prefix is reused. The minimum cacheable prefix stays at 4,096 tokens, there are no storage fees, and the change applies only to the real-time Gemini API: Batch API jobs keep free implicit caching, and Gemini 3 and earlier models are untouched.

## The numbers, model by model

On the standard tier, per million input tokens, Gemini 4 Carbon's $4.00 base rate means a $5.00 cache write and a $0.20 cached read. Neon, at $3.00 base, writes at $3.75 and reads at $0.15. Hydrogen, at $1.50 base, writes at $1.875 and reads at $0.075. Whether that is a bargain or a tax depends entirely on reuse. The break-even point is about 0.263 cache reads per write inside the five-minute window — in practice, a single reuse already cuts the prefix bill by roughly 35% compared with no caching, and a 20-turn agent loop reusing one prefix lands near an 89% saving on that input.

The losing shape is just as clear: classifiers, evaluations, one-off document extraction and any single-turn pipeline where every prompt is unique. With zero reuses, every eligible token is written at 1.25x and never read back — a straight 25% surcharge on cacheable input, applied silently on a default many teams never consciously enabled.

## What to do before January 12

Google already accepts the opt-out flag, so there is no reason to wait for the first invoice. On the generateContent API it is `cacheControl.mode` set to OFF; on the Interactions API it is `cache_control.mode` set to off. Two details matter in production. First, the flag is per request and not inherited across turns, so it must be sent every time — best placed in a shared client wrapper rather than scattered across call sites. Second, opting out only stops new writes; a request can still read an already-warm cache at the 0.05x rate.

The sensible audit is by workload shape, not by model: mark each Gemini 4 call site as reused-prefix or unique-prompt, opt the unique ones out now, and keep caching on agent loops and shared prefixes, where one reuse inside five minutes already wins. After January 12, watch the reads-per-write ratio per route — anything under 0.263 should probably opt out.

## Who should act before January 12

The dividing line is workload shape, not model choice. Agent loops and shared prefixes reuse the cache and come out ahead — one reuse inside five minutes already saves roughly 35% on that input. Single-turn pipelines with unique prompts pay 25% more on cacheable input unless they opt out on every request, because the flag is per request and not inherited. The audit is straightforward: mark each call site as reused-prefix or unique-prompt, put the opt-out in a shared client wrapper, and monitor reads per write after the change.

## Sources

- DEV Community, "Gemini 4 Cache Writes Will Cost 1.25x From January 12: Opt Out or Pay 25% More" (December 2026): https://dev.to/paullovelace/gemini-4-cache-writes-will-cost-125x-from-january-12-opt-out-or-pay-25-more-2ac2
- DEV Community, "Google's Gemini 4 Cache Writes Jump 25% on Jan 12, 2027" (December 12, 2026), citing Google's Gemini Developer API pricing page: https://dev.to/tomtoptomtop/googles-gemini-4-cache-writes-jump-25-on-jan-12-2027-exact-break-even-math-and-the-opt-out-trap-eli
