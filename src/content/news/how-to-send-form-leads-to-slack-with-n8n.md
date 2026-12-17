---
title: "How to Send Form Leads to Slack with n8n (Free Workflow Included)"
description: "A step-by-step n8n tutorial: receive form submissions on a webhook and post a formatted lead alert to Slack, including the test-vs-production URL trap and a free importable workflow."
date: "December 17, 2026"
category: "saas"
image: "/images/news/how-to-send-form-leads-to-slack-with-n8n.webp"
imageAlt: "A person using a laptop showing a Slack workspace while holding a phone. Photo by Austin Distel on Unsplash."
sourceName: "n8n Docs"
sourceUrl: "https://docs.n8n.io/integrations/builtin/credentials/slack/#scopes"
---

A lead that lands in an inbox nobody is watching is a lead you answer tomorrow. The fix most small SaaS teams actually need is embarrassingly small: every form submission becomes a Slack message in a channel the team already lives in, within seconds. With n8n, that is a two-node workflow — a Webhook trigger and a Slack node — and about ten minutes of setup. Here is exactly how to build it, including the two mistakes that break almost every first attempt.

## What you need

You need an n8n instance (Cloud on any plan, or self-hosted — if self-hosted, it must be reachable from the internet so your form can call it), a Slack workspace where you can create an app, and a form tool that can send a webhook, such as Typeform, Tally, or your own website form. No code is involved; you will edit fields and connect accounts.

## Step 1: Create the Slack bot and connect it to n8n

In Slack's app directory (api.slack.com/apps), create a new app from scratch. Under **OAuth & Permissions**, add the bot token scope `chat:write` — that is the permission to post messages — then install the app to your workspace and copy the **Bot User OAuth Token**, which starts with `xoxb-`. One warning from hard experience: if Slack offers token rotation, leave it off, or your token expires every 12 hours and the workflow silently dies overnight.

In n8n, create a new **Slack API** credential and paste that token as the Access Token. Then invite the bot into the destination channel in Slack with `/invite @YourBotName`. Skipping the invite is mistake number one: an app installed in the workspace still cannot post to a channel it has not joined.

## Step 2: Add the Webhook trigger

Create a workflow and add a **Webhook** node as the trigger. Set the HTTP method to POST and give the path a readable name like `new-lead` instead of the random default. This node is the address your form will call every time someone submits.

## Step 3: Format the Slack message

Add a **Slack** node after the webhook, set Resource to **Message** and Operation to **Send**, choose your credential, and set the channel (for example `#leads`). In the Text field, build the alert from the incoming fields — name, email, and message — using expressions that reference the webhook's output. Keep it scannable: who they are, how to reach them, what they asked. If a field shows up empty later, it is almost always because your form's field names differ from the ones the workflow reads; inspect the webhook node's input data after a test run and adjust the references.

> **Want to skip the building?** We packaged this exact workflow as a [free importable sample](https://elenilson32.gumroad.com/l/zlnljq) — import the JSON, connect your Slack, replace the example channel, and test. It is one of ten workflows in our own [SaaS Automation Workflow Pack](https://elenilson32.gumroad.com/l/hqztrk) (US$24). Disclosure: both are Elenilson's own products on Gumroad.

## Step 4: Test with the test URL — then switch

Every n8n webhook has two URLs, and confusing them is mistake number two. The **test URL** (it contains `/webhook-test/`) only listens briefly after you click **Listen for test event** or execute the workflow in the editor — long enough to capture one real submission so you can map fields. The **production URL** (`/webhook/`) only works once the workflow is activated or published, and its runs show up in the Executions list, not on the canvas.

So: test with the test URL, confirm the Slack message looks right, then activate the workflow and paste the **production** URL into your form tool's webhook settings. Send one real submission to confirm end to end. If it worked in testing and then went silent, the form is almost certainly still pointing at the test URL.

## Why this tiny workflow matters

Lead response time is one of the few growth levers a small team fully controls, and it is usually lost to plumbing, not effort: the form works, the notification goes to a shared inbox, and nobody sees it until the next morning. Moving the alert into Slack does not make your offer better, but it removes the delay between interest and first reply, which is where a surprising share of demos are won or lost. It is also the right first automation to build, because it forces you to learn the two skills every later workflow reuses — receiving webhooks and connecting credentials — on something with immediate, visible payoff. Once leads are flowing into a channel, the natural next steps are logging them to a sheet or CRM and adding an uptime alert, which is exactly the sequence most teams automate second and third.

> **Don't want to build it yourself?** I build this done-for-you: lead scoring, Sheets/CRM logging and Slack alerts, tested end to end. See the [case study with real Hot/Warm/Invalid results](/news/lead-scoring-system-case-study/) and the [fixed-price packages from US$250](/services/). Disclosure: this is Elenilson's own service.

## Sources

Checked December 17, 2026:

- [n8n Docs: Slack credentials and scopes](https://docs.n8n.io/integrations/builtin/credentials/slack/#scopes)
- [Slack API: creating apps](https://api.slack.com/apps)
- Our own [n8n review](/reviews/n8n-review/) and [n8n vs Make comparison](/reviews/n8n-vs-make/) for platform pricing and trade-offs.
