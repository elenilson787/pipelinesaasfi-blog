---
title: "Midjourney V9 Arrives With Live Previews, a Thinking Mode and 4K Upscaling"
description: "Midjourney released V9 on December 9, replacing V8.2 as the default image model. It previews images as you type, thinks through complex prompts before rendering, and upscales to 4,096 pixels."
date: "December 12, 2026"
category: "ai"
image: "/images/news/midjourney-v9-live-previews-4k-upscaler.webp"
imageAlt: "A person drawing on a Wacom graphics tablet at a game jam. Photo: Iwan Gabovitch, Wikimedia Commons, CC BY 2.0"
sourceName: "DEV Community"
sourceUrl: "https://dev.to/bgtpltdcyber/midjourney-v9-whats-new-how-to-try-it-and-what-to-check-first-2ap5"
---

Midjourney has shipped V9, the newest version of its image models. Released on December 9, 2026, V9 replaced V8.2 as the default on the Midjourney website and Discord, arriving alongside a redesigned web app. It is a new base model rather than a tune-up of its predecessor, and its headline changes are aimed at control: seeing the image before you commit to it, getting long prompts followed more literally, and producing text inside images that actually reads correctly.

## See the image before you make it

The most visible change is the live preview. V9 is Midjourney's first model that can show a rough image forming in the prompt bar while you are still typing, so you can fix a weak prompt before spending a generation on it. The preview is free, and you can try it across styles and moodboards from the prompt bar.

There is a catch worth knowing: the submitted image will not exactly match its preview, even with a fixed seed. The preview is a guide, not a promise. It is also a website feature only — Discord does not get it — and it is not available on the legacy website.

## Thinking mode checks the work first

V9 also adds a Thinking mode, switched on by adding `--thinking` to a prompt or toggling it in the Image menu. The model spends extra compute interpreting the prompt before it renders, checking objects, layout, human anatomy and text against what was asked, then regenerating when something is off.

The idea is coherence over variety: longer, more complex prompts should come out closer to what was actually requested, even if the result is less surprising. Thinking mode takes a little longer and may cost more, and V8.2 offered it only as a rerun option on a finished image. In V9 it can be selected before generation.

## 4K upscaling and text that finally works

A new 4K upscaler replaces the old Subtle and Creative upscalers. It enlarges standard-definition images four times and HD images two times, bringing both to 4,096 pixels, and V9 also supports HD generation at 2,048 pixels. That makes the model far more useful for posters, prints and key visuals, where resolution used to be the bottleneck.

Typography is the other big step. Midjourney says V9 supports "beautiful typography and paragraph length text and even simple diagrams," with headlines, slogans and longer passages rendering more reliably than before. Its own samples include posters and a magazine cover. Prompts can now be up to four times longer than in V8.2, and the model follows them more literally, while fine detail such as hair, fabric and feathers comes out sharper.

## A new edit model and a refreshed website

Editing gets its own rebuilt model, which Midjourney says does better at keeping details such as faces and characters consistent between scenes — a long-standing weakness when iterating on a character. A new tiling option, `--tile x` and `--tile y`, repeats a pattern in one direction only, while the regular `--tile` still repeats in both.

The website around the model changed too: a reworked top bar, create and organize combined in one view, and a folder system that can be shared in workspaces with friends, turning shared folders into lightweight team workspaces.

## Price and access

V9 is available to existing subscribers, with plans at $10 for Basic, $30 for Standard, $60 for Pro and $120 for Mega per month, and 20% off for annual plans. People who log on without a plan were offered 25 free images to try the new model. There are no open weights and no API.

For creators, the practical takeaway is simple: reach for V9 when the image carries text or needs to survive at print size, and test Thinking mode on the prompts that used to come back garbled. The model that made Midjourney famous for beautiful accidents now wants to be judged on doing exactly what it was asked.

## Who V9 is really for

V9's changes target control rather than novelty: live previews before spending a generation, a Thinking mode that checks layout and anatomy first, longer prompts followed more literally, and typography that survives in posters and covers. The caveats are practical — previews will not match submitted images exactly, Thinking mode may cost more, and there is still no API. Creators whose work carries text or needs print resolution gain most; those who valued Midjourney's unpredictability may find literal prompt-following a mixed blessing.

## Sources

- DEV Community, "Midjourney V9: what's new, how to try it, and what to check first" (December 2026): https://dev.to/bgtpltdcyber/midjourney-v9-whats-new-how-to-try-it-and-what-to-check-first-2ap5
- Geeky Gadgets, "Midjourney V9 New Features: Live Previews and 4K Tested" (December 2026): https://www.geeky-gadgets.com/midjourney-v9-live-prompt-previews/
- Magai, "Midjourney V9: What Changed, What It Costs" (December 2026): https://magai.co/midjourney-v9/
