---
title: How much should you budget for ongoing software maintenance
date: '2026-02-26T06:00:00Z'
draft: false
category: Budgeting
author: Ramlatech Team
excerpt: Launch is the down payment, not the final bill. Here's a practical way to estimate what your software will cost to keep running safely each year, plus how to spend that money well.
description: 'A practical guide to budgeting for software maintenance: what it covers, rough annual ranges by software type, what drives costs up, and how to structure spend.'
generated: true
backfill: true
---

Most founders spend weeks negotiating the cost of building their software. Very few spend even an hour planning what it will cost to keep it running. Then, six months after launch, a payment provider changes its API, a phone OS update breaks a screen, or a security patch can't wait. The bill shows up with no budget line for it.

Software isn't a building you finish and walk away from. Think of it as a vehicle: it needs fuel, servicing and the odd repair you didn't plan for. This guide shows you how to put a realistic number on that, and how to spend it well.

## What "maintenance" actually covers

Maintenance covers more than fixing bugs. It usually breaks down into four kinds of work, plus the cost of running the thing:

- **Corrective work:** fixing bugs your users find, along with the ones they never report.
- **Adaptive work:** keeping up with changes around your software. That means new iOS and Android versions, browser updates, third-party API changes, new privacy rules, and libraries that reach end of life.
- **Preventive work:** updating dependencies, applying security patches, improving monitoring and backups, and paying down [technical debt](/blog/what-is-technical-debt-and-how-to-stop-it-from-sinking-your.html) before it starts slowing your team down.
- **Small improvements:** minor tweaks, performance fixes and usability changes based on real usage. Not new features, but it keeps the product from going stale.
- **Running costs:** hosting, databases, email and SMS services, error tracking, domains, SSL, app store fees, and paid APIs or SaaS tools your product relies on.

Teams often leave the last two out, and that's where many of the [hidden costs nobody warns you about](/blog/hidden-costs-in-software-projects-nobody-warns-you-about.html) come from.

## The rule of thumb: 15–25% of the build cost, every year

The most common starting point is to budget **roughly 15–25% of the original build cost per year** for engineering maintenance. Keep infrastructure and subscriptions as a separate line.

It's a rough heuristic, not a law. Where you land in that range, or outside it, depends on what you built. Here are some working ranges to help you place yourself. They come from general industry practice, not a formal study:

| Type of software | Rough annual maintenance (% of build cost) | Why |
|---|---|---|
| Simple marketing website | 10–15% | Few moving parts, but still needs updates and security patches |
| Internal tool with stable users | 10–20% | Small, forgiving audience, but changes when the business changes |
| Customer-facing web app or SaaS | 20–30% | Higher uptime expectations, constant feedback, more integrations |
| Mobile app (iOS and/or Android) | 20–30% | Apple and Google release major OS updates every year, and store policies change |
| Systems heavy on payments, compliance or integrations | 25%+ | Each external dependency adds risk and more changes to keep up with |

If you're still at the planning stage, add this number to your business case now. It changes the [ROI of the software investment](/blog/how-to-calculate-the-roi-of-a-software-investment.html), sometimes a lot.

### A worked example (illustrative only)

Say you spent $80,000 building a customer-facing web app.

- **Engineering maintenance:** 15–25% gives $12,000–$20,000 a year, or about $1,000–$1,700 a month.
- **Infrastructure and services:** this depends heavily on usage. A modest app might run from a couple of hundred to a few thousand dollars a month across hosting, email, monitoring and third-party APIs.
- **Contingency:** keep a small buffer for one-off surprises, like a forced migration when a vendor retires a product.

The exact figures matter less than the habit. Every year has a maintenance line, and you agree it before launch, not after the first emergency.

## What pushes your number up or down

Two products with the same build cost can need very different maintenance budgets. The biggest factors:

**What raises it**
- **Many integrations.** Every payment gateway, CRM, shipping provider or AI API is something that can change without warning.
- **Rushed builds.** Shortcuts taken to hit a deadline get paid back later, with interest.
- **Unusual or ageing tech choices.** Niche frameworks are harder to staff and slower to patch. That's one reason [choosing the right tech stack](/blog/how-to-choose-the-right-tech-stack.html) matters long after launch.
- **No automated tests.** Without them, every small change needs slow, manual checking.
- **Regulated data.** Health, finance and personal data bring compliance work that doesn't stop.
- **Many platforms.** Web, iOS and Android each need their own care.

**What lowers it**
- Clean, documented code and an up-to-date README.
- Automated testing and deployment. This is what good [DevOps practice](/blog/what-is-devops-and-why-it-matters-for-your-software-project.html) gives you.
- Well-supported, mainstream technologies.
- Fewer features. Every feature you don't build is one you never have to maintain.

If you inherited a codebase and have no idea where it sits on this spectrum, a short independent review is often the cheapest way to find out. Not sure where to start? [Book a free call](/contact.html#book) and we'll help you think it through.

## How to structure maintenance spend

The budget matters, and so does how you pay for the work. Here are the common options:

| Model | How it works | Best for | Watch out for |
|---|---|---|---|
| Monthly retainer | Fixed hours or scope each month with an agency | Products that need steady, predictable care | Unused hours that don't roll over; unclear scope |
| Pay as you go | Billed hourly when something comes up | Very stable, low-traffic software | Nothing preventive happens, so problems pile up until they're urgent |
| In-house developer | A salaried engineer owns the product | Products with constant change and enough work to fill a role | One person is a single point of failure; hard to cover holidays |
| Augmented capacity | External engineers join your team as needed | Teams with leadership in place but not enough hands | Needs someone internal to direct the work |

Many growing companies combine these: a small retainer for preventive work and security, plus flexible capacity for bigger changes. [Staff augmentation vs project outsourcing](/blog/staff-augmentation-vs-project-outsourcing-which-model-works.html) covers that trade-off in more depth.

Whichever model you choose, write it into the contract. Agree response times for critical issues, who owns hosting accounts and code, and what counts as "maintenance" versus a "new feature". Our guide on [what to look for before signing a software development contract](/blog/what-to-look-for-before-signing-a-software-development-contr.html) has a checklist.

## Security belongs in the maintenance budget, not beside it

Some teams treat security as a separate project they'll get to "later". In practice, most security work is maintenance: patching libraries, rotating credentials, reviewing access, checking backups actually restore, and keeping an eye on logs.

If your software handles customer data, set aside part of the maintenance budget for this explicitly. The [cybersecurity basics every small business needs](/blog/cybersecurity-basics-every-small-business-needs-to-know.html) are a good baseline. For more sensitive systems, a periodic review through a [cybersecurity partner](/services.html#security) is usually cheaper than cleaning up after an incident.

## When to spend less, or nothing at all

Being honest about maintenance also means knowing when not to pay for it:

- **The software is near the end of its life.** If you plan to replace it within a year, keep it safe and stable, but stop polishing it.
- **A SaaS tool now does the job.** Custom software that duplicates a cheap off-the-shelf product may be costing you more to maintain than switching would.
- **Maintenance costs keep climbing.** If every fix breaks something else, you may be looking at a bigger decision about [whether to rebuild or refactor](/blog/when-to-rebuild-software-from-scratch-vs-when-to-refactor.html).
- **Nobody uses it.** Retire internal tools that have quietly lost their users.

## Warning signs you're underspending

Your maintenance budget is probably too low if:

- Dependencies are several major versions behind.
- Nobody can say when backups were last tested.
- Small changes take weeks because everyone is afraid to touch the code.
- You learn about outages from customers rather than from monitoring.
- Only one person, inside or outside the company, understands how it all works.

Fixing any of these usually needs someone with a technical view across the whole system. If you don't have a CTO, this is exactly what [our CTO on demand service](/services.html#cto) covers. That means setting priorities, choosing what to fix first, and keeping vendors accountable.

## Your next steps

1. **List every piece of software you depend on**, including its build cost (or best guess), its users and its integrations.
2. **Place each one in the table above** and apply a percentage to get a first estimate.
3. **Add infrastructure and subscriptions** as a separate line, using real invoices where you have them.
4. **Decide on a model** (retainer, in-house, augmented or a mix) and put it in writing.
5. **Review the figure every year** as part of your [annual technology budget](/blog/what-to-include-in-your-annual-technology-budget.html). Adjust it when the product grows, adds integrations or starts handling more sensitive data.

Need help weighing these options for your own systems? [Let's talk](/contact.html#book).

The right maintenance budget won't feel exciting. But it's what keeps the product you paid to build working for your customers, and it keeps the next surprise a small expense instead of an emergency.
