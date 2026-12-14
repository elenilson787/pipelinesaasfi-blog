---
title: "Claude's Async Tools Let Agents Keep Working While Slow Jobs Run"
description: "Anthropic's async tools, generally available in the Messages API since December 9, let Claude keep working while a test suite or database query runs — instead of freezing until the result arrives."
date: "December 12, 2026"
category: "ai"
image: "/images/news/claude-async-tools-agents-keep-working.webp"
imageAlt: "A developer writing code on a laptop"
sourceName: "Anthropic"
sourceUrl: "https://claude.com/resources/articles/async-tools"
---

Anthropic has removed a major bottleneck in building AI agents: the wait. On December 9, the company launched async tools for Claude, generally available in the Messages API and in public beta in Claude Managed Agents. Until now, every Claude agent froze the moment it called a slow tool. Start a twenty-minute test suite and the agent sat idle until the results came back. With async tools, it keeps working on something else in the meantime.

The mechanism is simple. When Claude calls a tool that will take a while, the application can answer right away with a result marked as still running, instead of holding the response until the job finishes. Claude moves on to other work — Anthropic's example is running a test suite while writing unrelated release notes — and the application sends the results when the job completes, so Claude can then look into any failures. Developers keep their existing tool definitions and decide call by call which results to send later.

## Where it works

Async tools are available on Claude Opus 4.8 and newer models. They work in both the Messages API and Claude Managed Agents on the Claude Platform, Claude Platform on AWS, and Anthropic-managed Claude Models on Google Cloud. On Amazon Bedrock, Google-managed Claude Models on Google Cloud, and Microsoft Foundry, they are available only in the Messages API.

In Managed Agents, async tools are switched on per session, and the agent — including its subagents — can keep working while tools run. Claude can also respond to the user's messages in the meantime. The natural uses are the slow jobs that used to stall agents: running tests, analyzing large datasets, and searching across many documents, as long as Claude has other work to do while those calls run.

## More control shipped in the same release

Async tools did not arrive alone. The same December 9 release added permission policies for custom tools in Managed Agents, letting teams set how an agent handles tool use — automatic, always ask, or always allow — and a pause switch so an operator can stop an agent mid-run instead of watching it burn tokens on a job that has gone wrong.

Anthropic also introduced Workload Authorization Grants in beta, an open standard built on OAuth that gives each agent its own credential for calling protected services, so teams no longer need to store a shared secret for the agent to use. And on the consumer side, Explore arrived in beta on Claude web and desktop: a directory where users can browse, share, and remix Artifacts — the interactive apps, documents, and visualizations Claude builds.

Taken together, the release makes agents behave less like a blocking script and more like a worker you can manage: it keeps going while jobs run, asks before risky actions, can be paused, and carries its own credentials. For teams running Claude agents in production, the wait was the tax — and this week, Anthropic cut it.

## Why it matters for agent builders

Blocking tool calls were a hidden tax on agent design: a twenty-minute test suite meant twenty idle minutes, or awkward workarounds splitting one agent into several. Async tools remove that constraint without new tool definitions, which makes adoption mostly an application-side decision about which results can arrive late. The accompanying permission policies and pause switch matter just as much in production, because an agent that works in parallel also spends in parallel. Teams should pair the speed gain with explicit approval rules for risky actions.

## Sources

- Anthropic, "Keep agents working while they wait for tools," December 9, 2026
- Anthropic, Claude Developer Platform release notes, December 9–10, 2026
- Cover photo: Tirza van Dijk, via Unsplash / Wikimedia Commons
