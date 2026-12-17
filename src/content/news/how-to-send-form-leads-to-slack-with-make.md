---
title: "How to Send Form Leads to Slack with Make (No Code)"
description: "Build a Make scenario that catches form submissions on a custom webhook and posts a formatted lead alert to Slack — module by module, with the field-mapping and credit traps explained."
date: "December 17, 2026"
category: "saas"
image: "/images/reviews/make-review.webp"
imageAlt: "A person working at dual monitors in an office, with the Make logo in a badge. Real photo with logo badge."
sourceName: "Make Help Center"
sourceUrl: "https://help.make.com/adjustments-to-plans-and-pricing"
---

A form lead that lands in a shared inbox gets answered tomorrow. The same lead posted to a Slack channel your team already watches gets answered in minutes. If your stack runs on Make instead of n8n, the build is a two-module scenario — a Custom webhook and Slack's Create a Message — and it takes about ten minutes. Here is the exact pattern, including the places where first attempts usually break.

One honesty note before we start: this is the same pattern we ship in our workflow pack's Make blueprint ("Lead Capture to Google Sheets + Slack Alert"). That blueprint was validated as a file, but it has not been test-imported into a live Make account by us, and Make may ask you to remap fields and reconnect accounts on import. Treat the steps below as the build recipe and test with your own form before pointing real traffic at it.

## What you need

A Make account, a Slack workspace where you can connect an app, and a form tool that can send a webhook (Typeform, Tally, Webflow, or your own site's form handler). No code — you will map fields by clicking.

## Step 1: Create the Custom webhook

Create a new scenario and add **Webhooks → Custom webhook** as the trigger. Click **Add**, name it something readable like "Website leads", and save. Make generates a unique URL — copy it; that address is where your form will POST every submission. A webhook is an instant trigger: the scenario runs the moment a lead arrives, with no schedule and no polling checks burning credits while nothing happens.

Before mapping anything downstream, click **Run once** and submit a real test entry through your form (or send a sample payload). Make needs one real bundle to learn your field names. Skipping this is the most common reason the Slack module later shows empty fields: Make can only map what it has seen.

## Step 2: Add Slack Create a Message

Add a **Slack → Create a Message** module after the webhook. Connect your Slack workspace when prompted and choose the destination channel, for example `#leads`. In the **Text** field, build the alert from the webhook's mapped fields:

```text
New lead received
Name: {{1.name}}
Email: {{1.email}}
Company: {{1.company}}
Message: {{1.message}}
```

Keep it scannable: who they are, how to reach them, what they asked. If a field renders empty in the test message, your form's field names differ from the ones you mapped — open the webhook module's output from the test run and remap from the actual keys. Field names are case-sensitive, and nested payloads (some form tools wrap answers in an array) need the right path, not the top-level name.

> **Want the starting point packaged?** Our own [SaaS Automation Workflow Pack](https://elenilson32.gumroad.com/l/hqztrk) (US$24) includes this Make blueprint plus nine other n8n/Make workflows, and the n8n version of this exact flow is available as a [free sample](https://elenilson32.gumroad.com/l/zlnljq). Disclosure: both are Elenilson's own products on Gumroad; on import, Make may ask you to remap fields and reconnect your accounts.

## Step 3: Add a filter so junk never reaches Slack

Between the webhook and Slack, add a filter on the route: continue only if the email field contains `@`. This drops empty test posts and obvious bot submissions before they cost you a Slack module run or train your team to ignore the channel. It is a small step with an outsized effect on whether the alert channel stays trusted.

## Step 4: Test, then schedule it ON

Click **Run once**, submit your form, and confirm the message lands in Slack formatted correctly. Then turn the scenario scheduling **ON** — a scenario left in manual mode works perfectly in testing and then silently does nothing in production, which is the Make equivalent of pointing a form at a test URL. Paste the webhook URL into your form tool's webhook settings and send one final real submission to confirm end to end.

## What it costs in credits

Make bills in credits, and for standard modules one run is roughly one credit. This scenario runs the webhook, passes the filter, and posts to Slack, so budget about two credits per lead that gets through (more if you add the Google Sheets logging module from the pack blueprint). At a few hundred leads a month that is a rounding error on any paid plan; the cost trap in Make is polling triggers checking on a schedule, which this design avoids entirely by being webhook-driven. Current plan and credit details are on [Make's pricing page](https://www.make.com/en/pricing) — check there before scaling, since Make adjusted its billing units in 2025.

## Where this fits

This is the same first automation we recommend in our [n8n version of this tutorial](/news/how-to-send-form-leads-to-slack-with-n8n/): instant alert first, then logging to a sheet or CRM, then scoring so sales knows who to call first — the full pattern is in our [lead scoring case study](/news/lead-scoring-system-case-study/), tested live with Hot, Warm and Invalid sample leads. If you would rather not build and maintain it yourself, our [lead response automation service](/services/) implements this pattern in your own accounts, starting at US$250 fixed price.

## Sources

Checked December 17, 2026:

- [Make Help Center: adjustments to plans and pricing (credits)](https://help.make.com/adjustments-to-plans-and-pricing)
- [Make pricing](https://www.make.com/en/pricing)
- Our own [Make review](/reviews/make-review/) and [n8n vs Make comparison](/reviews/n8n-vs-make/) for platform trade-offs.
