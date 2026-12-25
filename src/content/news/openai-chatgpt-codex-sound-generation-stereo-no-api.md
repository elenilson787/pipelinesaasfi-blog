---
title: "ChatGPT and Codex Can Now Generate Layered Stereo Sound — but There Is No API Yet"
description: "OpenAI has added sound generation to ChatGPT and Codex on all paid plans: stereo effects, ambience, instrumental music and speech from a text prompt, with no songs, no voice cloning and no API."
date: "December 25, 2026"
category: ai
image: /images/news/openai-chatgpt-codex-sound-generation-stereo-no-api.webp
imageAlt: "A recording studio control room with monitors and a mixing console, with the OpenAI logo"
sourceName: "OpenAI Help Center — Generating sound in ChatGPT and Codex"
sourceUrl: "https://help.openai.com/en/articles/20001764-generating-sound-in-chatgpt-and-codex"
---

OpenAI has put sound generation inside ChatGPT and Codex. Paid users on web and desktop can now describe what they want to hear and get layered, high-fidelity stereo audio back: sound effects, background ambience, instrumental music and spoken dialogue or narration, according to OpenAI's help documentation, updated this week. The company announced the feature through its developer channels on December 24, alongside a Sound System Card dated December 23 that describes a model trained specifically to generate audio from text prompts.

The workflow is conversational rather than timeline-based. A creator describes the sound and when it should play — OpenAI's own example is quiet rain throughout a scene with a clap of thunder when the sky lights up — and then asks for changes in plain language, such as making the rain quieter or delaying the thunder by two seconds. In ChatGPT, the feature requires Work mode with higher reasoning enabled and is not available in Instant mode. In Codex, it sits inside the coding project itself, which is the point for game, video and animation builders: the sound can be generated where the scene already lives instead of being sourced from a stock library and imported.

Availability is broad by plan but narrow by surface. OpenAI says sound generation is rolling out globally on all paid ChatGPT plans, on web and desktop, enabled by default for eligible users, with usage limits applying. Managed workspaces may need an administrator to grant access. What is missing is just as clearly documented: the capability is not currently available through the API, so developers cannot call it from their own products, pipelines or batch jobs. There is no announced date for API access.

The limits on content are explicit. Instrumental music is supported, but standalone songs, lyrics and singing are not, and neither is music in the style of a specific artist; users are told to describe instruments, mood and timing instead. Synthetic voices can read dialogue and narration, but voice cloning is not supported. The model also does not accept audio inputs: it cannot edit an uploaded recording, remove background noise or use a clip as a reference. Everything is generated fresh from the text prompt.

On safety and provenance, the Sound System Card describes screening at both the prompt and the output stage, and reporting by The Model Atlas notes combined block rates of 98.7% on OpenAI's internal evaluation set, with generated clips carrying an imperceptible SynthID watermark. OpenAI also highlights pairing the sound model with GPT-6.3 Astra, which can see and hear a scene and help synchronize individual cues to visual events, though sound generation itself works across its reasoning models.

## What this changes for builders

The practical shift is that a small team prototyping a game, video or interactive world no longer needs a separate audio step for placeholder or even final sound: effects, ambience and a music bed can be produced in the same session that builds the scene, and revised by describing the change. The constraints decide who benefits most. Without an API, this is a tool for people working inside ChatGPT and Codex, not infrastructure other software can embed, and the ban on songs, lyrics and voice cloning keeps it out of music production and dubbing workflows. What to watch next is whether OpenAI opens API access, publishes per-plan generation limits in concrete terms, and states clearly what commercial use of the generated audio is permitted — the documentation checked for this article does not settle that question.

## Sources

- [OpenAI Help Center — Generating sound in ChatGPT and Codex](https://help.openai.com/en/articles/20001764-generating-sound-in-chatgpt-and-codex)
- [The Model Atlas — OpenAI sound generation in ChatGPT and Codex explained (December 25, 2026)](https://themodelatlas.com/blog/openai-sound-generation-explained/)
- [Sulat AI & Tech News — ChatGPT and Codex sound generation, tested (December 24, 2026)](https://news.sulat.com/2026/12/24/chatgpt-codex-sound-generation/)

*Cover photo: Dayron Villaverde via Wikimedia Commons (CC0), cropped.*
