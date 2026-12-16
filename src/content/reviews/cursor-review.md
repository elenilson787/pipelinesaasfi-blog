---
title: "Cursor Review (2026): Now Grok Build — Plans, Models and Pricing"
description: "Cursor became the Grok Build desktop app in November 2026. Updated December 2026 review of the new X Subscription plans, included usage, third-party models, Teams seats and legacy Pro pricing."
updatedDate: "December 15, 2026"
readTime: "6 min read"
badge: "Developer Tools"
category: "developers"
toolName: "Cursor (now Grok Build)"
price: "0"
faqs:
  - question: "Is Cursor still called Cursor?"
    answer: "No. On November 30, 2026, Cursor became the Grok Build desktop app. The company says the editor, agent sessions and third-party models keep working as before; the name, packaging and plans are what changed most."
  - question: "How much does Cursor / Grok Build cost for new users?"
    answer: "New customers buy The X Subscription: Free at $0, Plus at $8/month, Premium at $30/month, Super at $100/month and Ultra at $200/month, before tax. Annual billing is $80, $300, $1,000 and $2,000 per year respectively. Legacy Pro at $20/month continues only for existing subscribers."
  - question: "Are Claude, GPT and Gemini models included in the plan price?"
    answer: "Not on the new plans. Free and Plus have no third-party models. From Premium up, third-party models are available at API list price, paid from prepaid credit, on top of the subscription."
  - question: "Does Grok Build keep code private?"
    answer: "Privacy Mode is designed so code is not used for training by Grok Build or model providers, and it is on by default for Enterprise teams. Cloud Agents are optional and require storing repository copies, so teams with strict policies should review that setting separately."
image: /images/reviews/cursor-review.webp
imageAlt: "Laptop screen showing colorful programming code in a dark room, with the Cursor logo"
---

If you searched for Cursor pricing in December 2026 and landed on a Grok page, nothing is broken. On **November 30, 2026, Cursor became the Grok Build desktop app**, and new subscriptions are sold as part of **The X Subscription**, one plan covering Grok, Grok Build and X. That single change makes most older Cursor reviews — including the previous version of this one, with its Hobby/Pro/Business table and Claude 3.5 Sonnet references — out of date.

This update is based on the vendor's official pricing and documentation pages, checked in December 2026, plus one secondary source. It is a source-based analysis, not a hands-on benchmark, and it carries no score.

## What the product is now

Grok Build is the renamed Cursor editor plus companion surfaces: a terminal UI, cloud agents and automations. The core workflow will be familiar to Cursor users. **Agent** searches your codebase, edits multiple files, runs terminal commands and fixes errors, with modes for asking questions without edits (Ask), reviewing an approach before changes (Plan) and investigating bugs with runtime evidence (Debug). You can point the agent at specific files or folders with `@` mentions, and `.cursorignore` files still control which paths the agent and Tab completion can access — a detail worth knowing, because terminal and MCP tools are not fully blocked by that file, so secrets should not rely on it alone.

From the Premium tier up, the documented feature set adds **Cloud Agents and Automations**, code hosting on **Origin**, and code review with **Bugbot**. Plus is deliberately narrower: first-party models at fixed settings, with no Auto mode, cloud agents, automations, Bugbot, third-party models or bring-your-own API keys.

## Models: included pool vs. paid third-party access

This is the biggest practical shift. Paid plans include a **weekly usage pool for first-party models** — currently Grok 4.7, 4.6, 4.5 and Composer 2.5 — shared across Grok chat and Grok Build. Different models draw from the pool at different rates, and top-ups buy additional usage beyond it.

Third-party models from Anthropic, Google, OpenAI and others are **not part of the included pool** on the new plans. On Premium and above they bill at API list price from prepaid credit, from the first request. On Teams and Enterprise, eligible third-party requests also carry a Grok Build Token Rate of $0.25 per million tokens. So a developer who mainly wants Claude or GPT models inside the editor should budget subscription **plus** metered model spend, not the headline plan price alone. Exact per-model token rates change often; check the official models page before committing.

## Pricing for new customers (December 2026)

| Plan | Monthly | Annual | Included usage | Notes |
| :--- | :--- | :--- | :--- | :--- |
| Free | $0 | $0 | Limited | Agent and Chat; no third-party models |
| Plus | $8/mo | $80/yr | Base weekly pool | First-party models, fixed settings |
| Premium | $30/mo | $300/yr | 4x Plus | Adds cloud agents, Bugbot, third-party models at API price |
| Super | $100/mo | $1,000/yr | 15x Plus | Priority model access at peak times |
| Ultra | $200/mo | $2,000/yr | 50x Plus | Earliest access to new products and models |

Prices exclude tax. **Teams seats** mirror the individual tiers — Premium $30, Super $100 and Ultra $200 per seat per month, with matching weekly usage, centralised billing and the option to mix tiers; Plus is not sold to teams. Enterprise is custom.

Existing subscribers are not forced to move. Legacy plans keep working as they are: **Pro at $20/month, Pro+ at $60/month, Ultra at $200/month**, and legacy Teams Standard/Premium at $40/$120 per user. Switching to The X Subscription is optional but permanent, so legacy Pro users who rely on the old two-pool monthly allowance should compare carefully before switching — the comparable new tier, Premium, costs $10/month more and treats third-party models as metered extras.

## Who it fits, and who should pause

It fits developers who want an agent that works across a whole repository — multi-file features, refactors, test writing and error fixing — and who are comfortable reviewing diffs rather than accepting edits blindly. Teams that mix heavy and light agent users can also use the seat tiers sensibly instead of putting everyone on the top plan.

Pause if your workflow depends on a specific third-party model all day: on the new plans that usage is metered from the first token, and the total can exceed the subscription by a lot. Pause, too, if bundling coding with Grok chat and X Premium benefits has no value for you — you are paying for a bundle whether you use all of it or not. And if your organisation prohibits code storage, keep Cloud Agents off and confirm Privacy Mode and data-residency settings before rollout; US-only residency carries a 10% uplift on eligible model pricing.

## Pros and cons

**Pros**

- Agent workflow covers codebase search, multi-file edits, terminal commands and checkpoints for rolling changes back.
- Clear ladder from a free tier to very high included usage, with annual billing roughly two months cheaper.
- Legacy subscribers can stay on Pro/Pro+ pricing instead of being migrated automatically.
- Privacy Mode prevents code being used for training, with team-level enforcement available.

**Cons**

- Third-party models are an extra metered cost on new plans, which makes total spend harder to predict.
- Plus is heavily restricted: no cloud agents, Bugbot, Auto mode or third-party models.
- The bundle ties a coding tool to Grok and X benefits many developers will not use.
- Plan names, models and usage rules have changed repeatedly, so any pricing comparison ages fast.

## Alternatives to compare

Developers comparing editors usually also look at VS Code with an AI extension, terminal-first coding agents, and IDEs built around a single model provider. The honest comparison points are: how much included usage you really get, whether your preferred model is included or metered, how agent edits are reviewed and rolled back, and what privacy controls your team can enforce. On those criteria Grok Build is strongest on agent breadth and weakest on pricing simplicity. For adjacent automation tooling, see our [n8n review](/reviews/n8n-review/) and [Make.com review](/reviews/make-review/); for a different kind of AI productivity tool, our [Notion review](/reviews/notion-review/) covers the workspace side.

## Verdict

Cursor did not disappear — it was renamed, rebundled and repriced. For new users, **Premium at $30/month is the realistic starting point** if you want cloud agents, Bugbot and access to third-party models, with the caveat that those models cost extra per token. Plus at $8 is a cheap way to try first-party models, but its restrictions are real. Existing Pro subscribers at $20/month should not switch on impulse: the legacy plan may still be the better deal for their usage pattern. Re-check the official pricing page on the day you buy, because this product's plans have changed more than once in 2026.

## Sources

Accessed December 15, 2026:

- [Grok Build / X Subscription pricing (official docs)](https://docs.grok.com/x-subscription/pricing)
- [Models & pricing (official docs)](https://docs.grok.com/build/agents-window/models-and-pricing)
- [Cursor is now Grok Build (official announcement, November 30, 2026)](https://forum.cursor.com/t/cursor-is-now-grok-build/179623)
- [Privacy and data (official docs)](https://docs.grok.com/build/agents-window/help/security-and-privacy/privacy)
