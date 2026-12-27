---
title: "Ivanti Takes Its ITSM Cloud Offline After an AI-Driven Attack, and Tells Every Customer to Rotate Shared Credentials"
description: "Ivanti suspended all ITSM cloud environments after an automated attack using AI tooling reached a database of customer-shared credentials; there is still no restoration date."
date: "December 23, 2026"
category: saas
image: /images/news/ivanti-itsm-cloud-offline-ai-attack-credentials-compromised.webp
imageAlt: "A person working at a computer wearing headphones, with the Ivanti logo"
sourceName: "Ivanti — IT Service Management security incident advisory"
sourceUrl: "https://hub.ivanti.com/s/article/Ivanti-IT-Service-Management-Security-Incident"
noindex: true
---

Ivanti has suspended all of its IT Service Management (ITSM) cloud environments to contain a security incident, and the help-desk platform was still offline on December 23 with no date for bringing it back. The company says the intrusion was an automated attack originating from AI tooling, including at least the ARTEX framework, that abused legitimate functionality rather than a zero-day vulnerability.

The timeline in Ivanti's own advisory starts on Thursday, December 17, when suspicious activity was first recorded in a single cloud environment, identified as WAZ. Beginning on December 20, the company observed activity in additional environments, including suspicious logins initially originating from Hong Kong, China and Singapore. In response, Ivanti suspended all service to its ITSM cloud environments while the investigation continues, and it had earlier stopped VPN, BIDS and Anonymous User services as a precaution.

The most consequential detail is what the attackers reached. Ivanti says it identified a database that was accessed and that stored credentials customers had shared with Ivanti ITSM. On December 22, the company sharpened its warning: the credentials customers shared should be considered compromised and rotated, and that applies to all ITSM commercial customers. Ivanti said it had received reports from hundreds of customers who saw attempted exploitation using those compromised credentials, and that harvested credentials had been used on a limited number of customer environments.

Ivanti's rotation list runs to 30 categories of secrets, and it tells customers to start with email and collaboration tools and with identity and access management. The list covers Exchange and Microsoft Graph secrets, Gmail service-account keys, LDAP bind passwords, Entra ID application secrets, and connectors for Salesforce, SAP, GitHub and Jira. Customers are told to rotate third-party secrets now rather than wait for ITSM to return, to treat inbound traffic that appears to come from ITSM as malicious, and to block Tencent-based IP addresses, which Ivanti says are not valid calls from its solutions.

Microsoft's account of the campaign, tracked under the name Storm-3429, explains why the stolen credentials mattered so much. According to Help Net Security's summary of Microsoft's report, the attackers signed in through the applications linking Ivanti's platform to Microsoft 365, a route that needs no user sign-in and triggers no MFA prompt. They then used Microsoft Graph to look up users, administrator roles and other applications, in some tenants searched mailboxes for words including "password", "secret" and "VPN", and in a smaller group obtained Azure storage account keys. Microsoft assessed that the actor used an agentic offensive framework to automate the activity.

On customer data, Ivanti says it is aware of only one customer whose tenant data may have been impacted and that it is in contact with that customer; it says it has not seen compromise of ticket data inside ITSM for any other customer. There is no estimated restoration time, customers cannot export outstanding tickets, and disaster-recovery failover was not an option given the nature of the attack, according to the advisory. Help Net Security reported that Ivanti's status page listed 13 environments under "Major Outage" on December 23, with the asset management service built on the same platform offline too.

## Why this incident is different

Most SaaS outages ask customers to wait; this one asks them to work. Because the exposed secrets belong to integrations registered inside each customer's own environment, Ivanti cannot rotate them centrally, so containment depends on hundreds of IT teams changing credentials across email, identity and business systems during the holiday period. The absence of a zero-day also matters: Ivanti says legitimate functionality was abused at machine speed, which points the lesson at how much standing access a help-desk platform accumulates. What to watch next is whether the one-customer data impact holds as the investigation continues, and how long a core service desk can stay dark before customers rebuild their queues elsewhere.

## Sources

- [Ivanti — IT Service Management security incident advisory](https://hub.ivanti.com/s/article/Ivanti-IT-Service-Management-Security-Incident)
- [Help Net Security — AI-driven attack forces Ivanti to shut down its cloud ITSM platform](https://www.helpnetsecurity.com/2026/12/23/ivanti-cloud-itsm-ai-attack-stolen-credentials/)

*Cover photo: Mark Cruz via Wikimedia Commons (CC0).*
