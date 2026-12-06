---
title: Cybersecurity basics every small business needs to know
date: '2026-03-02T06:00:00Z'
draft: false
category: Security
author: Ramlatech Team
excerpt: Small businesses usually get hit because they are easy targets, not because they are valuable ones. These are the basics that close the most common gaps, in the order we would tackle them.
description: 'A plain-English guide to the cybersecurity basics small businesses need: accounts, backups, updates, phishing, vendors and a simple incident plan.'
generated: true
backfill: true
---

Many small business owners believe they are too small to be worth attacking. That reasoning sounds fair, but it misreads how most attacks work. Most attackers don't choose their victims one by one. They send thousands of phishing emails, scan the internet for unpatched servers and try leaked passwords on login pages in bulk. Whoever is easiest to break into gets hit.

That also means you don't need a security department to protect yourself. Most incidents at small companies come through a few common gaps: weak or reused passwords, a convincing fake email, software nobody updated, and no backups that actually work. If you close those gaps, you are no longer one of the easy targets.

Below are the basics, roughly in the order we would tackle them.

## First, know what you are protecting

You can't protect what you haven't listed. Spend an hour writing down:

- **Accounts:** email, banking, accounting, cloud storage, your website admin, social media, domain registrar.
- **Data:** customer records, payment details, employee files, contracts, source code.
- **Devices:** laptops, phones, any office server or network hardware.
- **Money flows:** who can approve payments, change bank details or issue refunds.

This list is your security map. If you want to go further and include licences, vendors and unused tools, our guide on [how to run a technology audit of your business](/blog/how-to-run-a-technology-audit-of-your-business.html) walks through the full process.

## 1. Lock down your accounts

Stolen or guessed passwords are one of the most common ways in. Three changes fix most of the problem:

- **Use a password manager for the whole team.** Every account gets a long, unique password, and nobody has to remember any of them. Business plans also let you share credentials safely, so passwords stop travelling through chat messages and spreadsheets.
- **Turn on two-factor authentication everywhere it's offered.** Start with email, because your email inbox can reset the passwords on almost everything else. We explain why this small step matters so much in [two-factor authentication: a small step that blocks most attacks](/blog/two-factor-authentication-a-small-step-that-blocks-most-atta.html).
- **Separate admin accounts from everyday ones.** The person who manages your Google Workspace or Microsoft 365 shouldn't browse the web and read email while logged in with full admin rights.

Don't forget offboarding. When someone leaves, remove their access on the same day. Many small companies find old accounts still active months after the person left, sometimes including former contractors.

## 2. Train people to spot fake emails and fake requests

Technology only gets you so far, because attackers often target people instead. The most damaging scams aren't always malware. Often it's a polite email that appears to come from a supplier asking you to "update our bank details", or a message that looks like it's from the CEO asking for an urgent transfer.

Set a few simple rules:

- Any request to change payment details gets confirmed by phone, using a number you already had, never one from the email.
- Urgency is a warning sign. "Do this in the next hour, and keep it quiet" is how fraud usually sounds.
- Reporting a suspicious email is always welcome, even when it turns out to be harmless. People should never feel embarrassed to ask.

Short, regular refreshers work better than one long annual session. For a fuller playbook, see [how to protect your team from phishing attacks](/blog/how-to-protect-your-team-from-phishing-attacks.html).

## 3. Keep everything updated

Updates for operating systems, browsers, plugins and apps often fix security flaws that attackers already know about. Leaving them unapplied is like knowing a lock is broken and not replacing it.

- Turn on automatic updates for laptops, phones and browsers.
- If you run WordPress or a similar platform, keep the core, themes and plugins updated. Delete any plugins you don't use.
- Replace hardware and software that no longer receives security updates, such as old routers or unsupported operating systems.

If you have custom software, updates are partly your vendor's responsibility. Check that your maintenance agreement explicitly includes security patches and dependency updates.

## 4. Back up as if you'll need it tomorrow

Ransomware, accidental deletion, a stolen laptop and a failed disk all end the same way: either you can restore your data or you can't. A widely used rule of thumb is **3-2-1**: three copies of your data, on two different types of storage, with one kept offsite or offline.

The part most businesses skip is **testing the restore**. A backup you have never restored from is a hope, not a plan. Once a quarter, pick a file, a mailbox or a database and actually restore it. Time how long it takes.

Also remember that cloud tools don't always back up your data the way you'd expect. Deleted files may only be recoverable for a limited time. Check what your providers actually promise.

Not sure whether your backups would survive a real incident? [Book a free call](/contact.html#book) and we will help you think it through.

## 5. Collect less customer data, and guard what you keep

Data you never collected can't leak. Before you add another form field or store another document, ask whether you really need it and for how long.

For the data you do keep:

- Limit access to the people who need it for their job.
- Never store card details yourself. Let your payment provider handle them.
- Know where personal data lives, including spreadsheets, email attachments and exports sitting in someone's downloads folder.

If you serve customers in Europe, data protection rules add obligations. Our [practical guide to GDPR compliance](/blog/gdpr-compliance-for-software-companies-a-practical-guide.html) covers the essentials. For day-to-day habits, read [how to protect customer data without a dedicated security team](/blog/how-to-protect-customer-data-without-a-dedicated-security-te.html).

## 6. Check your cloud and SaaS settings

Most small businesses now run on cloud services, and many problems come from settings rather than clever hacking. Common examples include a storage folder shared with "anyone with the link", a test database open to the internet, or an API key pasted into a public code repository.

Review sharing settings in your file storage, turn on logging where it's available, and make sure no single personal account owns critical infrastructure. If your team runs servers or cloud accounts, work through our [practical checklist for securing your cloud infrastructure](/blog/securing-your-cloud-infrastructure-a-practical-checklist.html).

## 7. Hold your vendors to the same standard

Every tool and supplier with access to your systems is part of your security. When you choose software or hire a development partner, ask:

- Who will have access to our data and systems, and how is that access removed when the work ends?
- How do you handle security updates and reported vulnerabilities?
- Who owns the code, the accounts and the domain? (The answer should be you.)
- What happens if you suffer a breach that affects us?

If you're building an app, security should be part of the requirements from day one, not something added before launch. This is exactly what [our cybersecurity service](/services.html#security) covers, from reviewing existing systems to building secure practices into new projects.

## Write a one-page incident plan

When something goes wrong, panic wastes hours. A single page agreed in advance makes a big difference:

1. **Who to call first:** an internal lead plus your IT provider or developer.
2. **How to contain it:** disconnect affected devices, reset passwords, revoke sessions.
3. **Who must be told:** your bank, customers, and possibly regulators depending on where you operate. Get proper legal advice on your specific obligations.
4. **Where the backups are** and who knows how to restore them.

Print it. If ransomware locks your laptops, a document stored only on those laptops won't help.

## Where to start: a priority table

| Priority | Action | Effort | Typical cost |
|---|---|---|---|
| 1 | 2FA on email, banking and admin accounts | An afternoon | Usually free |
| 2 | Team password manager | A week to roll out | Small per-user subscription |
| 3 | Payment-change verification rule | One meeting | Free |
| 4 | Automatic updates on all devices | A day | Free |
| 5 | Tested 3-2-1 backups | A few days | Low to moderate |
| 6 | Offboarding checklist | An hour to write | Free |
| 7 | Cloud sharing and access review | A day or two | Free to moderate |
| 8 | One-page incident plan | Half a day | Free |

Most of the top items cost very little money. The real cost is attention, which is why these jobs are so easy to put off.

Need help deciding what matters most for your setup? [Let's talk](/contact.html#book).

## When to bring in outside help

You can handle the basics above yourself. Bring in specialists when:

- You store sensitive data such as health, financial or identity documents.
- A large customer or partner sends you a security questionnaire, or asks for an audit. Our guide on [how to prepare for a cybersecurity audit](/blog/how-to-prepare-your-business-for-a-cybersecurity-audit.html) helps here.
- You're building custom software and nobody on the team owns security decisions.

In that last case, a fractional technical leader often makes more sense than a full-time hire. [Our CTO on demand service](/services.html#cto) can take ownership of security alongside your wider technology choices.

## The bottom line

Good security for a small business isn't about expensive tools. It comes down to a few habits that you keep up: unique passwords with 2FA, people who question odd requests, updated software, backups you have tested, and a plan for bad days. Pick the first item from the table this week, then the next one the week after.
