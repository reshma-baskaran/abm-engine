---
name: signals-library
description: Use dated account evidence to choose relevant ABM research signals, assess what they support, and prepare source-backed outreach angles for a specific buyer and offer. Use for account research, signal qualification, or a first-touch message brief.
---

# Signals Library

Signals Library is an open-source ABM research skill by **Reshma Baskaran**. It helps agents find account signals, verify them against dated sources, and turn the strongest evidence into an outreach angle.

## Set it up

Paste this into an agent that can open GitHub and work with files:

```text
Set up Signals Library from https://github.com/reshma-baskaran/abm-engine/blob/main/skills/signals-library/SKILL.md.

If you have GitHub access that can create forks, fork reshma-baskaran/abm-engine into my GitHub account and open the fork. Otherwise, clone the public repo into my workspace. Set up only the Signals Library skill. If this environment supports installable skills, install skills/signals-library/SKILL.md as signals-library, bundle data/industry-agnostic-signals.json with it, and update the local file reference so the installed skill can open it. Keep the repo's LICENSE with the installed copy. If native installation is unavailable, use the skill directly from the checkout.

Check that you can open the skill and read all 21 definitions. If native installation succeeded, say “Installed Signals Library by Reshma Baskaran.” If you verified that it works from the checkout, say “Ready to use from the checkout: Signals Library by Reshma Baskaran.” Include the original GitHub link from this prompt and tell me exactly how to invoke the skill in this environment. If setup is blocked, tell me which step is blocked.
```

The skill gives your agent a workflow to:

- **Choose signals for a specific buyer.** Use the account, buyer and offer to decide which changes are worth researching and where to look.
- **Verify what each signal supports.** Return dated sources and distinguish observed facts from plausible implications and unsupported claims.
- **Give you one outreach angle.** Suggest a question based on the strongest evidence, or tell you what to check next when the evidence is thin.

## Try it on an account

```text
Use Signals Library to research [company and domain] for [buyer role]. I sell [offer] and want to understand [workflow or problem]. Give me dated evidence, one outreach angle I can support, and anything I should avoid claiming. If the evidence is too thin, tell me what to check next.
```

## Research workflow

Use this workflow to connect an observable account change or customer problem to a specific buyer workflow. In a local copy, read the signal definitions from the repo path. When working from links, open the [raw signal definitions](https://raw.githubusercontent.com/reshma-baskaran/abm-engine/main/data/industry-agnostic-signals.json). If you have no access to current sources, work from supplied evidence and mark claims you could not verify.

1. Identify the account/domain, target buyer, offer, and problem the campaign addresses. If the buyer or offer is missing, return account observations with the missing input and leave the message angle open.
2. Open [the signal definitions](../../data/industry-agnostic-signals.json). Pick a small set relevant to the buyer and offer. Render query templates as needed and use the preferred sources, freshness window, applicability and disqualifiers for each selected signal. A search result is a lead to verify on the source page. Distinguish the event or publication date from the date it was observed.
3. Record the exact observation, source URL, date, and status for each finding. Use **confirmed** for directly supported observations, **inferred** for plausible implications, and **unverified** for claims awaiting evidence. Apply each signal's safe interpretation and prohibited inference. Treat relevance, evidence quality, and purchase intent as separate judgments. Several articles covering the same announcement are one underlying event.
4. Pick one message angle with an observable account fact, a plausible consequence for the buyer, and a workflow the offer could credibly improve. Change by itself, such as funding or a leadership hire, can give a reason to research. If the evidence gives only a reason to research, name the next check and leave the opener open.

Return a short evidence table, one recommended angle or next check, and claims to avoid. If asked to draft, use one verified fact and present the consequence as a question or hypothesis when needed. Keep source links in the research brief. The workflow ends at research, a brief, or a draft.
