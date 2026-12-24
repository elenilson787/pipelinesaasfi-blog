---
title: "Palo Alto Networks to Acquire Terra Security, Betting on AI Agents That Attack Your Own Systems First"
description: "Palo Alto Networks announced its intent to acquire Terra Security, whose AI agent swarms continuously simulate attacks to find exploitable flaws. Terms were not disclosed; Calcalist reported about $550 million."
date: "December 24, 2026"
category: ai
image: /images/news/palo-alto-networks-acquire-terra-security-agentic-offensive.webp
imageAlt: "Palo Alto Networks headquarters buildings in Santa Clara, with the Palo Alto Networks logo"
sourceName: "Palo Alto Networks — press release via PR Newswire"
sourceUrl: "https://www.prnewswire.com/news-releases/palo-alto-networks-to-acquire-terra-security-bringing-agentic-offensive-security-to-defenders-302974155.html"
---

Palo Alto Networks said on December 23 that it intends to acquire Terra Security, an Israeli startup that uses AI agents to attack a company's own systems before criminals can. The company did not disclose the price. TechCrunch reported that Israeli outlet Calcalist put the deal at about $550 million, a figure neither company has confirmed.

Terra's product unifies three kinds of offensive testing — exposure validation, continuous penetration testing and red teaming — into a single service. According to Palo Alto Networks' announcement, Terra's agent swarms chain exploits across web, API, AI, cloud, identity and network surfaces, working out which vulnerabilities can actually be exploited in practice rather than simply listing every flaw a scanner can find. It can deploy virtual patches to block an attack path until the underlying issue is fixed, then retest to confirm the exposure is closed.

Running attack simulations against production systems carries obvious risk, so the announcement emphasises the guardrails: multi-layer controls, a tenant-wide kill switch that stops testing across a customer's environment, and full audit records. Human pentesters can also stay in the loop through a desktop workstation that lets them direct and supervise agents before any risky step runs. TechCrunch describes the same basic model from the outside: companies stress-test their networks and web apps using both AI agents and humans simulating cyberattacks, so flaws get patched before a malicious attacker finds them.

The strategic logic is about speed. Palo Alto Networks argues that attackers have gone agentic, adopting frameworks such as ARTEX that can find and chain vulnerabilities in minutes, while most defenders still rely on static scanners or an annual penetration test done at human pace. Chairman and CEO Nikesh Arora put it bluntly in the release: "Static, point-in-time testing can no longer protect the modern enterprise." Terra co-founder and CEO Shahar Peled framed the company's founding bet the same way, saying the only way to know what an attacker can achieve is to attack like one, nonstop and at machine speed.

After the deal closes, Terra will integrate natively into Palo Alto Networks' Cortex security operations platform. It is already available through Unit 42 Continuous Frontier AI Defense, and customers will be able to run it stand-alone, pair it with Cortex for closed-loop detection and prevention, or have Unit 42 experts manage it fully. The transaction is subject to customary closing conditions and is expected to close in Palo Alto Networks' fiscal third quarter of 2027. The release's forward-looking statements warn that the deal may not be completed on that timetable, or at all, and no new pricing or customer migration terms were published.

## Why it matters

This deal is a signal about where enterprise security budgets are moving: from finding vulnerabilities to proving which ones are exploitable. A scanner that reports thousands of theoretical flaws leaves security teams guessing about priorities; an agent that successfully chains an attack path gives them a ranked, evidence-based list. That is valuable, but it also concentrates risk — customers are being asked to let a vendor's agents attack production systems continuously, which makes the kill switch, audit trail and human supervision more than marketing details. The unconfirmed price matters too: if Calcalist's roughly $550 million figure is right, Palo Alto Networks is paying a large premium for a young company, which raises the bar for how fast Terra must convert into Cortex platform revenue after closing.

## Sources

- [Palo Alto Networks — Palo Alto Networks to Acquire Terra Security, Bringing Agentic Offensive Security to Defenders (PR Newswire)](https://www.prnewswire.com/news-releases/palo-alto-networks-to-acquire-terra-security-bringing-agentic-offensive-security-to-defenders-302974155.html)
- [TechCrunch — Palo Alto Networks to acquire Terra Security to tackle AI security threats](https://techcrunch.com/2026/12/23/palo-alto-networks-to-acquire-terra-security-to-tackle-ai-security-threats/)

*Cover photo: Namaste jinx via Wikimedia Commons (CC BY-SA 4.0).*
