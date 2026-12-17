---
title: "n8n vs Make (2026): Executions vs Credits, Self-Hosting and AI Agents"
description: "n8n vs Make compared for December 2026: per-execution vs per-credit pricing, free tiers, self-hosting, AI agents, and which automation tool fits each team profile."
category: "automation"
badge: "Automation Tools"
toolName: "n8n"
price: "0"
updatedDate: "December 15, 2026"
readTime: "6 min read"
image: "/images/reviews/n8n-vs-make.jpg"
faqs:
  - question: "Which is cheaper, n8n or Make?"
    answer: "It depends on workflow shape. n8n Cloud charges per complete workflow execution (Starter €20/month billed annually for 2,500 executions), so long multi-step workflows stay cheap. Make charges per module action in credits (Core around $11–12/month billed annually at 10,000 credits in US pricing), which suits shorter scenarios. Self-hosted n8n Community is free apart from your server."
  - question: "Can I self-host n8n for free?"
    answer: "Yes. The Community edition is free to self-host under n8n's Sustainable Use License, with no execution meter. You cover the server, updates, backups and maintenance. Make is cloud-only and cannot be self-hosted."
  - question: "Does Make still charge by operations?"
    answer: "No. In August 2025 Make replaced operations with credits as its billing unit. Most module actions cost 1 credit; routers, filters and error handlers cost nothing, and some AI features cost more."
---

n8n and Make (formerly Integromat) are the two workflow automation tools most teams end up comparing, and in December 2026 the choice is sharper than it used to be — not because one is simply better, but because they bill for different things. This comparison is an analysis based on both vendors' public pricing and documentation, checked on December 15, 2026. It is not a hands-on test, and prices are a dated snapshot: confirm them before buying.

## The central difference

**n8n charges for runs; Make charges for steps.** On n8n Cloud, one workflow execution — a complete run, however many steps it contains — is the billing unit. On Make, each module action inside a scenario consumes credits, so a run that loops over 200 rows can spend hundreds of credits in a single execution. Everything else follows from that: n8n rewards complex, branching, data-heavy workflows; Make rewards short, frequent automations and makes the cost of each action visible.

The second difference is deployment. n8n can run on your own server; Make runs only in Make's cloud. The third is audience: n8n is built for technical users comfortable with JSON and occasional code, while Make's visual canvas is friendlier for operations and marketing teams.

## Comparison table

| | n8n | Make |
| :--- | :--- | :--- |
| **Starting price** | Free self-hosted Community; Cloud Starter €20/mo billed annually (€24 monthly) | Free plan; Core around $11–12/mo billed annually at 10,000 credits (US pricing) |
| **Billing model** | Per complete workflow execution, unlimited steps | Per module action, in credits (most actions = 1 credit) |
| **Free tier** | Community edition, self-hosted, executions not metered | 1,000 credits/month, 2 active scenarios, 15-minute minimum interval |
| **Self-hosting** | Yes — Community free; Business license from €667/mo billed annually | No — cloud only (Enterprise adds an on-prem agent for local networks) |
| **AI agents** | Native AI Agent, chat-model, memory, vector-store and MCP nodes | Make AI Agents (labelled Beta) on all plans, plus Maia assistant |
| **Code** | JavaScript/Python Code nodes included | Make Code app on paid plans, billed 2 credits per second of execution |
| **Best for** | Technical teams, AI pipelines, privacy, high step counts | Non-technical teams, visual branching logic, quick SaaS connections |

## Pricing in detail

**n8n.** Cloud Starter is €20 a month billed annually for 2,500 executions, with 5 concurrent executions and 1 shared project; Pro is €50 a month billed annually for 10,000 executions, with more concurrency, 3 shared projects and admin roles. Prices are published in euros, so your card statement depends on region and exchange rate. The self-hosted Community edition is free under the Sustainable Use License (fair-code: internal use is fine, reselling n8n as a service is not) and has no execution meter — but governance features such as SSO, environments and Git version control sit in the paid Business tier, and you own updates, backups and uptime. Our [full n8n review](/reviews/n8n-review/) breaks down every tier.

**Make.** Since August 2025 the billing unit is the credit, replacing the old "operations" — older comparisons that price Make per operation are out of date. Free includes 1,000 credits a month. At the entry volume of 10,000 credits, Core was around $11–12 a month billed annually in US pricing read in December 2026 (Make prices vary by region and billing period, so treat the exact figure as approximate); Core removes the scenario cap and allows one-minute scheduling. Pro adds priority execution and full-text log search, Teams adds team roles, and Enterprise is custom. Routers, filters and error handlers consume no credits; AI features on Make's own AI provider can cost more than one credit, and extra credit bundles carry a surcharge. See our [full Make review](/reviews/make-review/) for the plan ladder.

A quick mental model: a 30-step workflow that runs 1,000 times a month costs 1,000 n8n executions but roughly 30,000 Make credits. A two-step sync that runs 20,000 times costs 20,000 n8n executions but about 40,000 Make credits — closer than the headline prices suggest. Count your steps and runs before choosing.

## Where n8n wins

- **Complex and AI-heavy workflows.** Native agent, memory, vector-store and MCP nodes sit in the same canvas as deterministic automation, and per-execution pricing means adding steps does not raise the bill.
- **Data control.** Self-hosting keeps workflow data on your infrastructure, which matters for GDPR-sensitive or client data.
- **Code escape hatches.** JavaScript and Python Code nodes plus a general HTTP node remove most connector ceilings.
- **Scale economics.** At high volume, Community on a modest server is dramatically cheaper than any per-action platform — if you have someone to run it.

## Where Make wins

- **Onboarding and clarity.** The infinite canvas, routers, iterators and aggregators make branching logic visible; debugging shows the exact data each module received.
- **No server to run.** Fully managed cloud with scheduling down to the minute on paid plans.
- **Error handling.** Directives such as Resume, Ignore, Break and Rollback decide what happens when an API call fails, instead of killing the run.
- **Connector breadth.** Make cites 3,500+ apps; n8n's catalogue is large but trails on long-tail niche tools. (Zapier still leads there — see [Zapier vs Make](/reviews/zapier-vs-make/).)

On AI specifically, the gap has narrowed: Make AI Agents, still labelled Beta on its pricing page, run on all plans with Make's AI provider or your own LLM key, with a reasoning panel showing decisions. n8n's agent tooling is deeper and more composable, but "Make has no AI agents" is no longer true.

## Verdict by profile

- **Technical founder or AI engineer:** n8n. Start free self-hosted or on Cloud Starter; costs stay predictable as workflows grow.
- **Operations or marketing team without developers:** Make. Start on Free, move to Core when the credit cap or 15-minute interval bites.
- **Privacy- or compliance-driven company:** n8n self-hosted, budgeting for Business if you need SSO and environments.
- **Agency running many client automations:** n8n if you can operate a server and want flat costs; Make if clients need to see and edit scenarios themselves.
- **Simple two-step automations only:** either works; compare against Zapier for ease before committing.

> **Whichever you pick, don't start from zero.** Our own [SaaS Automation Workflow Pack](https://elenilson32.gumroad.com/l/hqztrk) covers both platforms — six n8n workflows and four Make scenarios for lead capture, monitoring, and AI summaries (US$24). [Try one workflow free first](https://elenilson32.gumroad.com/l/zlnljq). Disclosure: both are Elenilson's own products on Gumroad.

## FAQ

**Which is cheaper?**
For multi-step workflows, n8n's per-execution model usually wins; for short, frequent scenarios, Make's credits are competitive. Self-hosted n8n is cheapest in cash terms and most expensive in your time.

**Can Make be self-hosted?**
No. Make is cloud-only; Enterprise adds an on-prem agent to reach local networks, which is not the same as hosting the platform yourself.

**Is n8n really free?**
The Community edition has no license fee and no execution meter. Your server, maintenance time and any paid governance tier are the real costs.

**Which is better for AI agents?**
n8n offers deeper native agent, memory and vector-store tooling. Make AI Agents (Beta) are included on every plan and easier to adopt inside existing scenarios.

## Sources

Checked December 15, 2026:

- [n8n pricing](https://n8n.io/pricing)
- [Make pricing](https://www.make.com/en/pricing)
- [Make help center: adjustments to plans and pricing](https://help.make.com/adjustments-to-plans-and-pricing)
