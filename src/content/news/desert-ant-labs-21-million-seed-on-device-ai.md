---
title: "Desert Ant Labs Raises €21 Million to Run AI on Phones Instead of Data Centers"
description: "Amsterdam startup Desert Ant Labs raised a €21 million seed round co-led by Plural and Relentless to build small specialized AI models that run on phones and laptops, with 18 models already public and 90,000 downloads in November."
date: "December 21, 2026"
category: ai
image: /images/news/desert-ant-labs-21-million-seed-on-device-ai.webp
imageAlt: "A person holding a smartphone in front of a laptop on a wooden desk"
sourceName: "Desert Ant Labs"
sourceUrl: "https://desertant.com/blog/21m-seed-round/"
noindex: true
---

Desert Ant Labs, an Amsterdam startup building small artificial intelligence models that run directly on phones and laptops, has raised a €21 million seed round, the company announced on December 21. The oversubscribed round was co-led by Plural and Relentless, with Speedinvest, NP-Hard Ventures, TQ Ventures and Point Nine also taking part alongside founders and angel investors. Fortune, which first reported the deal, put the round at about $23 million. Desert Ant did not disclose a valuation.

The company spun out of Detail Technologies, maker of the Detail video-editing app, just over three months ago. Chief executive Paul Veugen founded it with Laurier Rochon and Fredrik Wallin, a team that previously built Mapbox's first mobile software development kits. The seed money goes into growing the team beyond its current roughly 30 employees, new model research and faster kernels for new chips.

## Small models, one job each

Instead of one large general model in the cloud, Desert Ant builds specialized models that each do a single routine job: transcribing speech, cleaning up a recording, hiding personal data before it is stored, or identifying the language of a message. The company now offers 18 models across audio, vision and text, all public on Hugging Face, where it says they were downloaded 90,000 times in November alone. Developers add them through one native SDK for Swift, Kotlin and JavaScript.

The pitch is economics as much as technology. Desert Ant says pulling clips from a video with a cloud model cost Detail 20 cents and took about 50 seconds per video, forcing the feature behind a paywall; its own on-device model does the job in 5 to 10 seconds at no per-call cost. Its speech-to-text model, Voz, transcribes 10 minutes of audio in under a second on an iPhone 18 Pro, with the audio never leaving the device, according to the company.

Underneath sits Ant Kernels, the company's own runtime engine released this month, which it claims runs models up to three times faster than widely used software while using up to 75% less memory. Next on the roadmap is a routing model that sends each task to the right model, using the cloud only when work has to leave the device.

## A pricing model with no paying customers yet

Desert Ant also breaks with per-token pricing. Its models are free for developers until an app built on them passes 100,000 monthly active devices, after which a flat fee per device applies with unlimited usage. No customer has crossed that threshold yet, so the company currently has no paying customers — a fact the reporting around the round states plainly.

## Why this round is a test, not a verdict

A €21 million seed for a three-month-old company is a strong signal that investors think routine AI work is overpriced in the cloud, and Desert Ant's founders have shipped developer platforms at scale before. But the hard questions are still open: whether specialized models stay accurate enough across the long tail of real apps, whether developers will pay per device once the free tier ends, and how the approach holds up as phone chips and cloud prices both keep moving. The downloads show curiosity; the first app crossing 100,000 devices will show whether there is a business.

## Sources

- [Desert Ant Labs, "Desert Ant Labs raises a €21M seed round" (December 21, 2026)](https://desertant.com/blog/21m-seed-round/)
- [Dealroom, "Desert Ant Labs raises €21M seed to run AI on your phone" (December 21, 2026)](https://dealroom.co/news/183641-desert-ant-labs-raises-21m-seed-to-run-ai-on-your-phone/)
- [FinSMEs, "Desert Ant Labs Raises €21M in Seed Funding" (December 21, 2026)](https://www.finsmes.com/2026/12/desert-ant-labs-raises-e21m-in-seed-funding.html)
