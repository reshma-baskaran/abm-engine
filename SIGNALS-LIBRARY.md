# Signals Library

A field guide for researching accounts before you write an ABM message.

By Reshma Baskaran

## Start with one account

Use the library when you have a company in mind and need an evidence-backed reason to contact a specific buyer. You can work through the guide directly in your browser.

1. Write down the company and domain, the buyer's role, your offer, and the workflow your offer could improve.
2. Pick two or three signal types that could matter to that buyer. For a retail support leader, start with customer friction, service incidents, or a change in how the retailer serves a region.
3. Check the preferred sources. Save the exact observation, the source URL, and the date. For a change claim, look for dated evidence of what changed.
4. Write down the operational consequence you think could follow. Label it as a hypothesis if the source only establishes the observation.
5. Pick the strongest verified observation and turn the consequence into one question or message angle. If the evidence is thin, record the next thing to check.

## Choose how to use the library

| What you want to do | Where to go | What you get |
| --- | --- | --- |
| Research an account by hand | [The signal entries below](#customer-and-operations) | What to check, where to look and what the evidence supports |
| See how a signal becomes an opener | [Worked example](#worked-example) | An observation, a hypothesis and a message question |
| Give the workflow to an AI research agent | [Agent instructions](skills/signals-library/SKILL.md) and [signal data](data/industry-agnostic-signals.json) | A dated evidence table, one outreach angle or next check, and claims to avoid |
| Run the command-line workflow | [ABM Engine quickstart](QUICKSTART.md) | Query rendering, evidence review and message-brief generation |
| Inspect sourced account research | [Public-source case records](cases/README.md) | Worked research records for Lowe's, Klarna and Bank of America |

For an agent with local file access, open a clone or downloaded copy of the repo and start with this prompt:

> Read `skills/signals-library/SKILL.md`. Research [company and domain] for [buyer role] and [offer]. Focus on [workflow]. Give me a dated evidence table with source URLs, one supported outreach angle or one next check, and anything the sources do not support saying.

If your agent can open links, give it the [agent instructions](https://github.com/reshma-baskaran/abm-engine/blob/main/skills/signals-library/SKILL.md) and the [raw signal data](https://raw.githubusercontent.com/reshma-baskaran/abm-engine/main/data/industry-agnostic-signals.json) directly along with the same account, buyer, offer and workflow.

## Customer and operations

### Repeated, recent customer-friction pattern

**Start with** Company support status or documentation. A repeated public pattern can justify a bounded hypothesis and a request to validate it. Do not present reviews as internal metrics, a company-wide failure, or proof of purchase intent.

### Documented service, reliability, or operational incident

**Start with** Company status page. A documented incident identifies a real operating condition and the company's stated response. Do not exploit an incident, claim continuing failure, or imply the company lacks a solution.

### Leadership states an efficiency or productivity priority

**Start with** Investor materials. Efficiency is an explicit priority; a campaign may test a specific workflow against it. Do not claim distress, layoffs, budget cuts, or quantified savings unless stated.

## Leadership and investment

### New executive in a function relevant to the campaign

**Start with** Company newsroom. A relevant leadership change can justify researching whether priorities or operating plans changed. Do not say a new leader will replace vendors, has budget, or is dissatisfied.

### Cluster of open roles connected to the campaign problem

**Start with** Company careers site. Active hiring shows the company is investing attention or capacity in the named function. Do not claim the team is understaffed, funded for a vendor, or unable to build internally.

### Leadership names a strategic operating priority

**Start with** Shareholder or founder letter. The named priority is safe context for a research question tied to the campaign. Do not equate a stated priority with budget, timeline, vendor evaluation, or operational pain.

### Recent funding or growth-capital event

**Start with** Company newsroom. The company has publicly announced new capital and stated uses of funds may guide research priorities. Do not claim budget availability, purchase intent, or urgency unless the source states it.

### Executive presents a specific operating priority

**Start with** Official session page. The executive has publicly discussed the named priority and language can inform research. Do not treat attendance or speaking as purchase intent, budget, or permission to contact.

## Growth and commercial change

### New geographic market or operating region

**Start with** Company newsroom. Expansion can introduce localization, demand, operational, or partner questions that merit research. Do not claim the expansion is struggling or that a specific capability is required.

### Expansion into a new customer segment

**Start with** Company product page. A new segment changes the audience, proof, channel, or operating requirements worth validating. Do not claim the existing motion is failing or that the new segment has converted.

### Acquisition, merger, or divestiture

**Start with** Company newsroom. A transaction can create integration, positioning, customer, or operating questions worth researching. Do not assert integration problems, layoffs, tool consolidation, or budget without evidence.

### Pricing or packaging change

**Start with** Company pricing page. A commercial-model change may alter acquisition, conversion, expansion, or enablement requirements. Do not claim churn, customer confusion, or revenue pressure without evidence.

### Public technology, channel, or services partnership

**Start with** Joint announcement. The announcement shows an externally stated area of collaboration. Do not infer contract value, implementation status, satisfaction, exclusivity, or replacement intent.

### Partner or channel program expansion

**Start with** Company partner announcement. The company is investing publicly in a partner or channel motion that may create enablement or coordination questions. Do not claim channel conflict, partner underperformance, or a need for outside help.

## Worked example

Illustrative scenario

**Observed** A retailer announces entry into a new region. Its help pages show different delivery options and return windows by region.

**Hypothesis** Support may need to identify the order region before giving a delivery or returns answer. Internal contact volume is still unknown.

**Possible opener** Your help pages show different return windows by region. How does your support team confirm which window applies when a customer asks about an order?

## Product and technology

### Material product or capability launch

**Start with** Company product blog. The launch creates a concrete change in product surface, audience, or operating requirements worth researching. Do not claim adoption, success, internal difficulty, or unmet demand without evidence.

### New integration, API, or platform ecosystem

**Start with** Developer documentation. The company is expanding how external systems or partners connect to its product. Do not claim integration gaps, partner dissatisfaction, or implementation complexity.

### Public evidence of platform or architecture modernization

**Start with** Engineering blog. The company has publicly described a material technology change relevant to integration or operating questions. Do not claim legacy pain, migration failure, available budget, or a need to replace tools.

### Security, privacy, or compliance milestone

**Start with** Company trust center. The company has made a visible trust or governance investment that may affect evaluation requirements. Do not claim a security gap, incident, regulatory exposure, or procurement need.

## Positioning and customer proof

### New first-party customer proof or case study

**Start with** Company customer story. The company is emphasizing a particular customer, use case, or outcome in its market narrative. Do not independently verify company-published outcomes or generalize one case to all customers.

### Observable category or positioning change

**Start with** Company homepage archive or announcement. The company is changing how it describes the market, product, audience, or value it owns. Do not claim the prior narrative failed or that the market accepts the new category.

### Sustained first-party content focus on a specific problem

**Start with** Company blog. Repeated content shows the topic is part of the company's current market narrative. Do not claim internal priority, budget, or product adoption from content volume alone.

## Source files and setup

- [Signals Library data (JSON)](https://github.com/reshma-baskaran/abm-engine/blob/main/data/industry-agnostic-signals.json)
- [ABM Engine quickstart](https://github.com/reshma-baskaran/abm-engine/blob/main/QUICKSTART.md)
- [ABM Engine repository and MIT license](https://github.com/reshma-baskaran/abm-engine)
