---
title: "AWS Will Run OpenAI's Codex Agent Loop on Bedrock — Your Tools Still Run on Your Compute"
description: "Amazon Bedrock Managed Agents for OpenAI is in preview: AWS operates the Codex harness, sessions and context compaction, while commands execute in an environment the customer controls, authorized by IAM instead of an API key."
date: "December 29, 2026"
category: ai
image: /images/news/aws-bedrock-managed-agents-openai-codex-preview-iam.webp
imageAlt: "Server racks in a data center, with the Amazon Web Services logo"
sourceName: "AWS Machine Learning Blog"
sourceUrl: "https://aws.amazon.com/blogs/machine-learning/introducing-amazon-bedrock-managed-agents-for-openai-preview/"
---

Amazon Web Services has published its detailed introduction of Amazon Bedrock Managed Agents for OpenAI, a preview service that runs OpenAI's Codex harness — the agent loop behind OpenAI's Codex products — as a managed capability on Amazon Bedrock. The split is the whole design: inference and session state stay on Bedrock, while commands and local tools execute on compute the customer controls. Requests are authorized with AWS Identity and Access Management and signed with Signature Version 4, so there is no OpenAI API key in the path.

Building an agent normally means hosting that loop yourself: call the model, run the tool it asks for, feed the result back, store the conversation, trim context, and wire in authentication and audit. AWS is offering to operate those parts. Bedrock Managed Agents, shortened to BMA, runs the loop, keeps each session's history, compacts long histories so they fit the model's context window, can split work among parallel subagents, loads skills from folders containing a `SKILL.md` file, and lets you steer or cancel a turn mid-flight. Every step is recorded as a durable item — messages, reasoning summaries, commands with exit codes, and tool calls.

The execution environment is optional, and that choice decides what the agent can touch. With no environment, the agent can converse, return structured output, work with images, or call remote Model Context Protocol tools through Amazon Bedrock AgentCore gateway. Self-hosted, a small `codex exec-server` process runs on a machine or fleet the customer already operates and connects outbound to Bedrock, so no inbound ports need to open. On AgentCore runtime, AWS provides managed compute inside the customer's own account. Sessions are durable in all three shapes: a follow-up sent days later resumes with context intact.

Identity is separated into three roles: the calling application, signing from an IAM role session (IAM users and the root user are refused); a session role BMA assumes to call the model, which can be limited to particular models; and the execution environment's own identity, under which commands run. Session data stays in the session's Region until deleted, encrypted by default with an AWS-owned key or optionally a customer-managed KMS key, and API calls are recorded in CloudTrail. AWS is blunt about the limit: commands can reach whatever the execution environment can reach, so scoping it remains the customer's job, and tool results should be treated as untrusted input that may carry prompt-injection instructions.

AWS's worked example is an invoice-checking agent: a supplier bills $18,400 against a $16,000 purchase order, the agent finds the 15% overcharge, places a payment hold through a finance tool, then clears it in the same session once the invoice is corrected. A person still decides whether to pay.

During the preview there is no separate charge for BMA itself; customers pay standard Bedrock inference rates plus the AWS resources their agents consume, and AWS says pricing may change at general availability, for which no date has been announced. Availability is narrow: reporting on the user guide puts the preview in four Regions — US East (N. Virginia), US East (Ohio), US West (Oregon) and Asia Pacific (Mumbai) — with models named by cross-Region inference profile, such as `global.openai.gpt-5.6-luna`. Getting started requires Python 3.12 or later, AWS CLI version 2, the `openai[bedrock]` package and two IAM identities. The API follows OpenAI's Agents API, though AWS's own comparison notes gaps including function calling, webhooks, budget controls and document input beyond text and images.

### The loop is becoming rented infrastructure

The interesting shift is not another model; it is who gets paid for the plumbing around one. Orchestration, session storage, context compaction and subagent coordination were the layer agent-framework startups and internal platform teams built for themselves. AWS is now renting that layer back, wrapped in the identity, audit and procurement controls enterprises already buy from it — with a rival lab's harness, not only its own. For teams already in AWS, that removes real work at no extra service fee during preview. The trade-offs are concrete: four Regions, no published quotas, missing Agents API features, and a general-availability price nobody has seen. Pilot now; do not bet production on the preview price.

## Sources

- [AWS Machine Learning Blog — Introducing Amazon Bedrock Managed Agents for OpenAI (preview), December 28, 2026](https://aws.amazon.com/blogs/machine-learning/introducing-amazon-bedrock-managed-agents-for-openai-preview/)
- [FounderMag — Amazon Bedrock Managed Agents for OpenAI: AWS Runs OpenAI's Codex Harness, Your Tools Stay in Your Account, December 29, 2026](https://foundermag.co/launches/amazon-bedrock-managed-agents-openai/)
- [AI Frontier Post — AWS now runs OpenAI's Codex harness for you, December 29, 2026](https://aifrontierpost.com/articles/aws-bedrock-managed-agents-openai-codex-preview-dec28/)

*Cover photo: Tony Webster via Wikimedia Commons (CC BY), cropped.*
