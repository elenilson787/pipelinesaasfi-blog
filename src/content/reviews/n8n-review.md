---
title: "n8n Review (2026): Self-Hosted Automation, AI Agents and Execution Pricing"
description: "n8n review updated December 2026: free Community edition vs Cloud Starter and Pro execution pricing, Business self-hosted tier, AI nodes, limits, and who should self-host."
updatedDate: "December 15, 2026"
readTime: "6 min read"
badge: "Automation"
category: "automation"
toolName: "n8n"
price: "0"
faqs:
  - question: "Is n8n completely free?"
    answer: "The self-hosted Community edition is free with unlimited workflow executions under the Sustainable Use License. Managed Cloud plans start at €20 per month billed annually for 2,500 executions."
  - question: "Is n8n better than Zapier or Make?"
    answer: "n8n suits technical teams that want self-hosting, code inside workflows and per-execution pricing. Make and Zapier are easier hosted options for non-technical users."
  - question: "Do I need coding skills to use n8n?"
    answer: "No. n8n has a visual node-based builder, and optionally supports custom JavaScript and Python in Code nodes for advanced logic."
image: /images/reviews/n8n-review.webp
imageAlt: "Blue ethernet cables plugged into a network switch, with the n8n logo"
---

# n8n Review (2026): Self-Hosted Automation, AI Agents and Execution Pricing

n8n is a node-based workflow automation platform with a twist its hosted rivals cannot match: you can run it on your own server. That single fact shapes everything else — pricing, privacy, and who the tool is really for. This review is based on n8n's public pricing and documentation, checked on December 15, 2026. Prices below are the euro figures n8n publishes; the amount shown at checkout can vary by region and currency.

## Two ways to run it

**Self-hosted Community edition** is free under n8n's Sustainable Use License (fair-code, not classic open source: internal business use is fine, reselling n8n as a service is not). There is no execution meter — run as many workflows as your server handles — and you get the visual editor, integrations, webhooks, code nodes and AI nodes. What Community leaves out is the governance layer: no SSO, no shared projects, no environments, no Git version control, no external secrets management. Registering an email unlocks a few extras such as folders and debug-in-editor.

**n8n Cloud** is the managed version for teams that do not want to run a server. Paid plans bill by **workflow execution** — one full run of a workflow, however many steps it contains — rather than per step or per task. Every plan includes unlimited users, unlimited active workflows and all integrations, which makes cost depend on run volume instead of team size or workflow complexity.

## Pricing, December 2026

| Plan | Where it runs | Annual billing | Monthly billing | Executions/month |
| :--- | :--- | :--- | :--- | :--- |
| **Community** | Self-hosted | Free | Free | Not metered |
| **Starter** | n8n Cloud | €20/month | €24/month | 2,500 |
| **Pro** | n8n Cloud | €50/month | €60/month | 10,000 (50,000 tier: €145/month) |
| **Business** | Self-hosted only | €667/month | €800/month | 40,000, higher tiers available |
| **Enterprise** | Cloud or self-hosted | Custom | Custom | Custom |

Limits beyond executions matter in production. Starter allows 5 concurrent executions, 1 shared project and runs of up to 5 minutes. Pro raises concurrency to 20 (50 on the 50,000 tier), adds 3 shared projects, admin roles, workflow history and execution search, and allows 40-minute runs. Business is a license you apply to your own instance — you still pay for infrastructure — adding SSO with SAML and LDAP, separate environments, Git version control and 6 shared projects. Cloud plans are capped at their execution quota rather than silently billing overage, so a traffic spike means upgrading, not a surprise invoice.

Self-hosting math deserves honesty: the software is free, but a server, backups, updates, monitoring and someone's time are not. For low volume, Cloud Starter is often cheaper than the hours self-hosting consumes; for high volume or strict data control, Community on a modest VPS is dramatically cheaper than any per-task platform.

## Building workflows and AI agents

The editor is a canvas of connected nodes with a data view at each step, so you can inspect exactly what JSON flows between nodes. When a connector falls short, Code nodes run JavaScript or Python inline, and the HTTP Request node covers arbitrary APIs. That combination — visual first, code when needed — is why developers tend to prefer n8n over purely no-code builders.

On the AI side, n8n includes an AI Agent node, chat-model nodes for providers such as OpenAI and Anthropic, vector-store integrations, memory and tool calling, plus MCP client and server triggers. Human approval steps for tool calls are included in Cloud plans. In practice this lets a team build an agent that reads a ticket, queries internal data and updates a CRM inside the same workflow engine as its deterministic automations, instead of adopting a separate agent framework.

## Who it fits, who it does not

n8n fits technical growth teams, agencies, AI engineers and privacy-conscious companies that want automation data on their own infrastructure or pricing that does not punish multi-step workflows. It is a weaker fit for non-technical users who want the gentlest onboarding — [Make](/reviews/make-review/) is friendlier there, and our [n8n vs Make comparison](/reviews/n8n-vs-make/) and [Zapier vs Make guide](/reviews/zapier-vs-make/) map the hosted alternatives. Teams needing SSO, environments and audit-grade governance should budget for Business or Enterprise rather than assuming Community covers it.

## Pros and cons

**Pros**

- Free self-hosting with no execution meter; data stays on your infrastructure.
- Per-execution Cloud pricing ignores step count, favoring complex workflows.
- Code nodes and HTTP access remove most connector ceilings.
- Native AI agent, vector store and MCP nodes in the same canvas as regular automation.

**Cons**

- Self-hosting means owning updates, backups and uptime.
- Governance features (SSO, projects, environments, Git) require paid tiers.
- Connector catalogue, while large, trails Zapier's long tail.
- Fair-code license restricts offering n8n itself as a hosted service.

## Verdict

For technical teams, n8n is the automation platform to beat in 2026: start free self-hosted or on Cloud Starter, and costs stay predictable as workflows grow more complex. Non-technical teams should still start with a hosted visual builder and only move when pricing, privacy or AI-agent needs justify the operational overhead.

> **Try a ready-made n8n workflow, free.** We built a [Lead Capture → Slack Alert workflow](https://elenilson32.gumroad.com/l/zlnljq) you can import in minutes — it's a free sample from our own [SaaS Automation Workflow Pack](https://elenilson32.gumroad.com/l/hqztrk) (10 n8n & Make workflows, US$24). Disclosure: both are Elenilson's own products on Gumroad.

> **Don't want to build it yourself?** I build this done-for-you: lead scoring, Sheets/CRM logging and Slack alerts, tested end to end. See the [case study with real Hot/Warm/Invalid results](/news/lead-scoring-system-case-study/) and the [fixed-price packages from US$250](/services/). Disclosure: this is Elenilson's own service.

## FAQ

**Is n8n completely free?**
The self-hosted Community edition is free with unlimited executions under the Sustainable Use License. Cloud starts at €20 a month billed annually.

**How does n8n count usage on Cloud?**
By workflow execution — one complete run, regardless of how many steps it contains.

**What does the Business plan add?**
Self-hosted governance: SSO/LDAP, environments, Git version control, shared projects and higher execution tiers, from €667 a month billed annually plus your infrastructure.

**Can n8n build AI agents?**
Yes, with native agent, chat-model, memory, vector-store and MCP nodes, including human approval for tool calls on Cloud plans.

## Sources

Checked December 15, 2026:

- [n8n pricing](https://n8n.io/pricing)
- [n8n vs Boomi: pricing and licensing](https://n8n.io/vs/boomi/)
