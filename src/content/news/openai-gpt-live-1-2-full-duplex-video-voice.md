---
title: "OpenAI's GPT-Live-1.2 Lets ChatGPT Listen, Speak and See at Once"
description: "OpenAI introduced GPT-Live-1.2 on December 18 with native full-duplex video in ChatGPT and the API, making it the default voice model for paid plans while Free and Go get the Quip variant."
date: "December 19, 2026"
category: "ai"
image: "/images/news/openai-gpt-live-1-2-full-duplex-video-voice.webp"
imageAlt: "A person holding a smartphone up to photograph what is in front of them, seen over the shoulder."
sourceName: "OpenAI"
sourceUrl: "https://openai.com/index/introducing-gpt-live-1-2/"
---

OpenAI introduced GPT-Live-1.2 on December 18, extending its full-duplex voice architecture so ChatGPT can listen, speak and see at the same time. The company calls it its smartest and most natural-sounding voice model yet, a claim from its own launch post rather than an independent finding. What is concrete is the change in capability: during a voice conversation, the model now continuously processes speech together with video frames from a phone camera or a shared screen, deciding as it goes when to answer and when to hand a harder question to one of OpenAI's frontier models.

GPT-Live-1.2 is now the default voice model for Plus, Pro, Business and Enterprise users in ChatGPT, and it also powers voice in Codex. Live video and screen sharing are available on iOS and Android for those paid tiers. Free and Go users get a lighter variant, GPT-Live-1.2 Quip, which OpenAI says improves intelligence, audio perception and instruction following over GPT-Live-1.1, without the live-video headline feature. The launch also adds 15 new ChatGPT voices, for 41 across 11 languages, including English variants for the UK, India, Australia and Ireland, plus Egyptian Arabic, Mandarin Chinese, Spanish from Spain and Turkish.

## Pricing and developer access

Developers can use GPT-Live-1.2 in the OpenAI API, including full-duplex video, with 10 new API voices bringing the total to 40. Secondary reporting checked against OpenAI's API model page puts session pricing at $0.05 per minute for active audio, $0.07 per minute with video and $0.02 per minute on standby, billed per second, with the extra two cents applying only while video is being shared. Backend model and tool use during delegation are billed separately, so the per-minute rate covers the real-time layer, not the full cost of an agent that also reasons, searches or acts in other systems.

A new `speech_eagerness` parameter lets developers control how quickly the model responds during pauses. OpenAI positions the use cases around step-by-step guidance, proactive feedback and translating written text: pointing the camera at furniture being assembled, a broken dishwasher, a recipe, a parking sign or a restaurant menu, or sharing a phone screen to be talked through an unfamiliar app or form. It also highlights testing by Be My Eyes, the app connecting people who are blind or have low vision with sighted help, for real-time guidance about surroundings and everyday tasks.

On quality, OpenAI says GPT-Live-1.2 scored higher than or tied every other model it evaluated on four of five video benchmarks, and higher than every other model on four of five voice benchmarks. Those are OpenAI's own evaluations, with no independent replication available at launch. The company is also explicit about limits: with live video, the model may miss quick movements, misread small text, or claim a step was completed when it was skipped. Live video and screen sharing are no longer powered by Advanced Voice, which OpenAI says it retired earlier this month.

## Why the retirement matters as much as the launch

The quiet half of this release is consolidation. Video in ChatGPT Voice used to live in the older Advanced Voice engine while the newer GPT-Live line handled audio only, so OpenAI was maintaining two voice stacks with different strengths. Moving sight into the full-duplex line lets it retire one of them and makes the paid tiers' default a single system that hears, watches and delegates. For builders, that simplifies the product decision but concentrates risk in one behaviour: a model that decides when to speak, when to stay quiet and when to escalate. The pricing design pushes the same way, charging for video only while the camera is on, which rewards support flows that ask users to show a problem briefly rather than stream throughout. What to watch is whether independent testing confirms OpenAI's benchmark lead, and how often the stated failure modes — small text, fast movement, skipped steps — show up in exactly the guidance tasks being promoted.

## Sources

- [OpenAI, "Introducing GPT-Live-1.2 with full-duplex video" (December 18, 2026)](https://openai.com/index/introducing-gpt-live-1-2/)
- [FreshSynapse, "OpenAI GPT-Live-1.2: Full-Duplex Video Voice at $0.07 a Minute" (December 19, 2026)](https://freshsynapse.com/articles/openai-gpt-live-1-2-video-voice-2026-12-19/)
- [Sulat AI & Tech News, "OpenAI GPT-Live-1.2 with live video, tested against 1.1" (December 19, 2026)](https://news.sulat.com/2026/12/19/gpt-live-video/)

Cover photo: James Sutton, CC0, via Wikimedia Commons. OpenAI logo via Wikimedia Commons.
