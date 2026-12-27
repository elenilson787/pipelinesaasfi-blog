---
title: "Factory Acquires Composite to Let Its Droids Work Beyond the Codebase"
description: "Factory said on December 23 that it has acquired browser-automation startup Composite, bringing co-founder Charlie Deane and his team in to help its Droid coding agents operate across the whole computer. Terms were not disclosed."
date: "December 24, 2026"
category: ai
image: /images/news/factory-acquires-composite-browser-agent-droids-computer-use.webp
imageAlt: "San Francisco skyline seen from Marin Headlands, with the Factory logo"
sourceName: "Factory — company announcement"
sourceUrl: "https://factory.com/news/composite"
noindex: true
---

Factory is buying its way out of the repository. In an announcement published on December 23, the enterprise coding-agent company said it has acquired Composite, a browser-automation startup founded in 2025. Composite co-founder Charlie Deane and his team are joining Factory to help its agents, called Droids, "work across the entire computer, not just the codebase." Neither side disclosed the price, and the announcement did not say whether Composite's other co-founder and chief executive, Yang Fan Yun, is joining as well, as The Next Web noted in its account of the deal.

The logic is about the two ends of a bug fix. Factory says a Droid in its desktop app can already open an application in a browser and follow the steps a customer took, first to reproduce the bug and then, after a code change, to verify the fix. The acquisition is meant to make Droids as useful in the applications where engineers find problems as they are in the codebases where engineers fix them. That is a development goal rather than a newly shipped feature: Factory announced no release date for integrated computer-use capabilities and did not say how many Composite employees are moving over.

Composite's technology came out of cyber defence. Deane and his team had seen how much longer it can take to patch a vulnerability than for an attacker to exploit it, and found that a language model could investigate and resolve a complex security alert when it had the right tools and information. The obstacle was access. By Deane's estimate, about 70% of the tools he encountered while working alongside security teams had no API, so a model could not look up information that an analyst could see in the next browser tab.

The company's answer was a computer-use harness that lets models click and type inside applications the same way an analyst would. That work grew into a browser agent that recognizes repetitive tasks and, with the user's approval, carries them out in the browser the user already uses, rather than asking customers to migrate to a separate hosted workspace. Composite raised $5.6 million in seed funding in September 2025, in a round led by NFDG with Menlo Ventures and Anthropic's Anthology Fund participating, according to TechCrunch reporting cited by The Next Web.

Factory itself is well funded for this kind of tuck-in deal. The company, founded in 2023 by Matan Grinberg and Eno Reyes and headquartered in San Francisco, builds model-agnostic AI coding agents for the enterprise and lists NVIDIA, Blackstone, T-Mobile, Adyen and Royal Bank of Canada among its customers. It raised $200 million at a $5 billion valuation in September, more than triple its April price, The Next Web reported. Deane previously built machine-learning pipelines for threat detection at CrowdStrike and studied computer science at Northeastern University, according to Factory's announcement.

## What to watch next

The deal is a small acquisition with a revealing target. Coding agents are increasingly judged not by whether they can write a patch, but by whether they can prove it works in the messy software around the repository: staging environments, internal dashboards and tools with no API. Composite's approval-based browser agent speaks directly to that gap, and to the control problem that comes with it, since an agent clicking through real applications needs permission boundaries customers can audit. What remains unproven is reliability: Factory has published no measure of how consistently the agent completes tasks in unfamiliar applications. Watch for the first Droid release that ships the integrated workflow, and for approval and audit controls detailed enough for regulated customers.

## Sources

- [Factory — Factory Acquires Composite: Scaling Computer Use for Droid](https://factory.com/news/composite)
- [The Next Web — AI coding startup Factory acquires browser-agent maker Composite](https://aitechnews.digital/story/ai-coding-startup-factory-acquires-browser-agent-maker-composite-c37780c8d754/)

*Cover photo: Ryan Schwark via Wikimedia Commons (CC0).*
