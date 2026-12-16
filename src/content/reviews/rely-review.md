---
title: "Rely.io Review (2026): Internal Developer Portal Reported Shut Down — Read Before Buying"
description: "Updated December 2026: Rely.io was a no-code internal developer portal, but third-party sources report it shut down in 2025 while its website and old pricing remain online. What it offered, what is unconfirmed, and safer alternatives."
updatedDate: "December 15, 2026"
readTime: "6 min read"
badge: "Developer Tools"
category: "developers"
toolName: "Rely.io"
faqs:
  - question: "Is Rely.io still operating in December 2026?"
    answer: "That is unconfirmed, and the evidence points the other way. Third-party sources report Rely.io ceased operations in 2025 and its founder moved to a new venture, although the website, pricing page and docs remain publicly accessible. Treat new purchases as high risk until the vendor proves otherwise."
  - question: "What was Rely.io?"
    answer: "A managed, no-code internal developer portal (IDP) from a Lisbon-based startup founded in 2020. It offered a software catalog with auto-discovery, engineering scorecards, an AI assistant over catalog data, and developer self-service features."
  - question: "How much did Rely.io cost?"
    answer: "Its still-public pricing page lists a 15-day free trial, Pro at $35/user/month or $30 billed annually, custom Enterprise pricing, and a Rely AI add-on at $15/user/month. Because the company is reported shut down, whether those plans can actually be bought today is unconfirmed."
  - question: "What should teams use instead of Rely.io?"
    answer: "Actively maintained internal developer portals such as Backstage (open source), Port, Cortex, OpsLevel or Roadie are the usual shortlist. Verify current pricing and vendor viability with each provider directly."
image: /images/reviews/rely-review.webp
imageAlt: "Two software developers working at monitors with code in a modern office"
---

# Rely.io Review (2026): Internal Developer Portal Reported Shut Down — Read Before Buying

This update changes the conclusion of our earlier review, so it starts with the important part. Rely.io was a promising no-code internal developer portal, but as of December 2026 we cannot confirm that it is still an operating vendor — and multiple third-party sources report that the company shut down in 2025. Its website, pricing page and documentation remain online, which makes it easy to mistake a leftover marketing site for a living product.

This review is based on public sources checked on December 15, 2026: Rely.io's own still-accessible pages, plus independent reporting on the company's status. It is not based on hands-on testing. Where the vendor's pages describe features or prices, we present them as what was marketed, not as a currently purchasable offer.

## What Rely.io was

Rely.io was a managed SaaS internal developer portal (IDP) built by a Lisbon-based startup founded in 2020. Instead of self-hosting Spotify's Backstage, teams would connect existing tools and get a catalog, ownership records and scorecards out of the box.

The product, as described on its official site, had four main pieces:

- **Software catalog with auto-discovery.** Integrations gathered services, dependencies, environments, deployments, on-call schedules and SLOs from tools such as GitHub, GitLab, Kubernetes, AWS, Azure, GCP, Datadog, PagerDuty, Jira, ArgoCD, Flux, SonarQube and Snyk, with an extensible out-of-the-box data model instead of hand-written YAML for everything.
- **Scorecards and standards.** Teams could define production-readiness, observability and DORA-style checks and track adoption across services, with leaderboards to encourage fixes.
- **AI assistant.** Rely AI answered natural-language questions across the catalog and connected tools, sold as an add-on to paid plans.
- **Developer self-service.** A self-service hub for scaffolding services and provisioning resources was part of the Enterprise story, though the public pricing page long marked self-service actions as "coming soon," so how complete it became is unclear.

A webhook and REST API allowed custom data to be pushed into the catalog, which is how automation tools could feed it. The portal itself was cloud-only; there was no fully self-hosted deployment.

## The shutdown question

Here is what the public record shows. A December 2026 independent dossier on Rely.io, citing Devs.com.pt and PitchBook, reports that the company ceased operations in 2025 and its founder moved on to a new venture, while the product website, pricing page and docs stayed accessible. Founder José Velez's own public posts in November 2026 describe shutting Rely.io down in 2025 after raising several million dollars, then starting a new company. His new venture's job pages likewise refer to Rely.io in the past tense.

Against that, Rely.io's website still presents the product in the present tense, with testimonials and a pricing page. But the pages themselves appear stale: the copies indexed by search engines date from 2025, and claims on them — for example, that SOC 2 Type I and ISO 27001 certifications were "in process" — were never visibly updated. We found no official shutdown announcement on rely.io itself, and no evidence of a relaunch, acquisition or new owner keeping the service alive. The honest summary is: reported shut down by credible third parties, not officially confirmed by the vendor, and not demonstrably operating.

For a buyer, that distinction barely matters: adopting a portal whose vendor may no longer exist risks losing support, patches and eventually the service itself, with your catalog data inside it.

## Pricing: listed, but not confirmed as buyable

The still-public pricing page lists a 15-day free trial with unlimited users, a Pro plan at $35 per user per month ($30 billed annually, aimed at teams of 20–50 engineers, including SSO), a custom-priced Enterprise plan for 50+ engineers with RBAC, audit logs and a dedicated customer engineer, and the Rely AI add-on at $15 per user per month. Our previous edition's figures — a free tier and a $15 Growth plan — do not match the vendor's own page and have been removed.

Because of the reported shutdown, we have also removed the price from this review's structured data. Do not budget around these numbers or enter payment details until a human at the company confirms, in writing, that the service is operating, supported and covered by a current contract and data-processing terms.

## Who it would have fit — and who should avoid it now

At its peak, Rely.io fit platform and DevOps teams at growth-stage companies that wanted Backstage-style visibility without Backstage-style maintenance, and engineering leaders who wanted scorecards to drive standards. Small single-application startups never needed it; the value only appeared with many services and teams.

In December 2026, the recommendation is simpler: do not start a new adoption. If your organization already uses Rely.io, treat this as a migration prompt — export your catalog, ownership and scorecard data while access lasts, confirm contract and data-deletion terms, and evaluate replacements before renewal. If you are evaluating IDPs fresh, put vendor viability on the checklist next to features.

## Pros and cons, with hindsight

**What was attractive**

- Managed alternative to self-hosting and maintaining Backstage
- Auto-discovered catalog with an extensible data model
- Scorecards for production readiness, SLOs and DORA metrics
- Broad integration list and an API/webhook path for custom data
- Public per-user pricing, uncommon in this category

**What counts against it now**

- Reported shutdown in 2025; current availability unconfirmed
- Website and pricing appear frozen in 2025, with no status update
- Cloud-only deployment, with no self-hosted fallback if the service ends
- Self-service features were marketed while still marked "coming soon"
- Security certifications were described as in progress, never confirmed complete
- Thin independent review footprint beyond launch-era coverage

## Alternatives to evaluate instead

The actively maintained shortlist in this category generally includes Backstage if you want open source and can staff it, and commercial portals such as Port, Cortex, OpsLevel and Roadie if you want a managed product — verify each one's current pricing and roadmap directly, since this market consolidates quickly. Whatever you choose, plan the data flows around it: our [n8n review](/reviews/n8n-review/) and [Make review](/reviews/make-review/) cover automation tools commonly used to sync catalog data, and [Zapier vs Make](/reviews/zapier-vs-make/) helps pick between them.

## FAQ

**Can I still sign up for the free trial?** The page offering it is still online, but we could not confirm that signups are processed or supported. Do not connect production systems or sensitive data to it.

**Did Rely.io change its name?** We found no evidence of a rename or successor product. The founder's new company operates in a different market, AI search visibility, not developer portals.

**What if we are an existing customer?** Contact the vendor for written confirmation of service status, export your data, and start a replacement evaluation. Assume support may be unavailable until proven otherwise.

## Verdict

With a reported 2025 shutdown, a frozen website and no confirmed operator, Rely.io should be treated as discontinued for purchasing purposes in December 2026. Choose an actively maintained alternative, and apply the same viability check — recent releases, current security documentation, a reachable team — to whichever portal you pick.

## Sources

Accessed December 15, 2026:

- Rely.io official homepage (still online; content appears dated) — https://www.rely.io
- Rely.io official pricing page (still online; availability unconfirmed) — https://rely.io/pricing
- Independent dossier reporting the 2025 shutdown, citing Devs.com.pt and PitchBook — https://devtune.ai/verticals/internal-developer-platforms/relyio
- Founder background noting Rely closed at the start of 2025 — https://topgeoagencies.net/people/jose-velez
