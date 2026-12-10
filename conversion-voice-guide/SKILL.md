---
name: conversion-voice-guide
description: Write a conversion-focused content voice guide and CTA copy for any brand, built on audience data and 13 cognitive biases with honesty guardrails. Use for voice guides, landing pages and sign-up copy.
---

# Conversion voice guide

This skill produces two documents for any brand in any industry:

1. **A content voice guide** that sets how the brand sounds and how it persuades, built on real audience data and 13 well-studied cognitive biases, each with a guardrail.
2. **A conversion copy doc** with the exact words for the homepage or main landing page and every call to action, each section tagged with the biases it uses, plus emails and A/B tests.

The method in one line: **answer the reader's question first, show the next useful thing, then ask once, with a reason above the button, a worry answered under it, and proof beside it.**

Read `references/biases.md` before writing anything. Use `references/voice-guide-template.md` and `references/conversion-copy-template.md` as the skeletons. Check `references/industry-notes.md` for the user's industry. Run `scripts/lint_copy.py` on both outputs before delivering.

## Step 1. Gather inputs

Collect these before drafting. Ask for what's missing in one short batch of questions, and offer sensible defaults so the user can just confirm.

| Input | Why it matters | Default if the user doesn't know |
|---|---|---|
| Brand name and exact spelling | Used everywhere | Ask; never guess |
| What the product does, in one sentence | Sets every headline | Ask |
| The conversion goal (sign-up, trial, demo, purchase, donation, booking) | Decides every CTA | The single action closest to revenue or retention |
| What is live now versus coming later | Honesty rule: never sell what isn't built | Treat anything unconfirmed as "coming" |
| Who buys or signs up, and who else reads | Defines reader segments | Research it (Step 2) |
| Real numbers the brand can show (customers, ratings, results) | Social proof | None; use third-party data instead |
| Real customer quotes with permission | Strongest proof | None; leave slots empty |
| Pricing and plans | Anchoring and decoy | Skip those biases if nothing is for sale |
| Industry rules (finance, health, kids, legal, alcohol, etc.) | Guardrails | Check `references/industry-notes.md` |
| House style (dashes, case, spelling, banned words) | Mechanics | Sentence case, plain English, no jargon |
| Existing pages, voice guide or brand book | Before and after examples | Write fresh |

If the user gives a URL to their site, read it first and pull the inputs from it.

## Step 2. Build the evidence table

Persuasion copy only works when it's true and specific. Find 6 to 12 facts about the audience, each with a source:

- The user's own data first: analytics, surveys, support tickets, reviews, interviews, sales call notes.
- Then public research: industry surveys, government or trade association data, academic studies, credible press.
- If web search is available, search for audience surveys, satisfaction studies, top complaints and buying motivations for this audience. Prefer primary sources.

For each fact, write **what it means for the copy**. Example: "60% fish opening weekend" becomes "Opening day is the deadline in every reader's head; anchor timing copy to it."

**Never invent a statistic.** If you can't find data for a claim, mark it as a hypothesis to test, not a fact.

## Step 3. Define two to four readers

From the evidence, describe the readers who make up most visitors. For each: what they use or buy, what frustrates them, what would get them to convert, and the exact words they use. Write those words down; they become the copy.

## Step 4. Write the voice

Pick four to six traits as behaviors, not adjectives ("Names the date and the place" beats "specific"). Write three or more before and after pairs from the brand's real copy. Set a reading level (default: grade 6 to 8 for consumer, grade 8 to 10 for B2B).

## Step 5. Apply the 13 biases

For each bias in `references/biases.md`, write four things for this brand:

1. **Rule.** One sentence on how this brand uses it.
2. **Where.** The exact pages, sections or emails.
3. **Example.** A real line of copy for this brand.
4. **Guardrail.** What would make it manipulative or false for this brand, and the limit.

Drop a bias when it doesn't fit (decoy needs three real plans; anchoring needs a real number) and say why. Never use a bias in a way its guardrail forbids, even if the user asks; explain the risk instead.

## Step 6. Set the call to action anatomy

Every CTA has four parts: a reason line above (open loop, loss, anchor or proof), a button that says what the reader gets in first person or as a command ("Email me the schedule", "Start my free trial"), an anxiety line under it that answers the one worry that stops the click, and proof beside it when the brand has some. Banned button labels: Submit, Sign up (alone), Learn more, Click here, Get started (alone).

## Step 7. Write the honesty rules

Always include: real numbers only with sources; real testimonials only, with permission and disclosure of any payment; real deadlines only, no fake countdowns or scarcity; anything not live labeled as coming; no attacking competitors or regulators; the industry rules from `references/industry-notes.md`. In the US, the FTC's 2024 rule bans fake reviews and testimonials and the Endorsement Guides require disclosing paid relationships. Mention the equivalent rules where the brand operates (UK CMA and ASA, EU Unfair Commercial Practices Directive) if the user sells there.

## Step 8. Write the conversion copy doc

Using `references/conversion-copy-template.md`:

- Map the homepage or landing page section by section. For each section give every string (eyebrow, heading, body, button, anxiety line, proof, alt text) and its bias tags.
- If the page uses screenshots or product images, specify them: shape, what each shows, its one highlight, alt text.
- List every CTA across the site in one table: page, condition, reason line, button, anxiety line, tags.
- Write the key emails: confirmation, welcome, the first value email, and any recurring one.
- Propose four to six A/B tests, one variable each, judged on the conversion goal.

## Step 9. Check and deliver

1. Run `python3 scripts/lint_copy.py <file> [--no-dashes] [--banned extra,words]` on both docs and fix what it flags.
2. Walk the checklist at the end of the voice guide template.
3. Deliver both docs in the format the user's setup expects (their docs folder, a doc artifact, or markdown files). Say in two or three lines what's in them and what needs the user's facts before launch (dates, prices, quotes, figures to verify).

## Principles to hold throughout

- **Answer first, ask second.** A page that asks before it helps converts worse and trains readers to ignore it.
- **One page, one ask.** Choice costs attention.
- **The reader's words beat ours.** Lift phrases from reviews, interviews and forums.
- **Specific beats clever.** A date, a place, a number.
- **Every effect has limits.** Several of these biases replicate weakly or only under conditions (see the evidence notes in `references/biases.md`). Treat every application as a hypothesis and test it.

## Credit

The list of 13 biases follows Joanna Wiebe's Copyhackers post "The 13 Cognitive Biases You NEED To Study" (Dec 2026). The descriptions, guardrails and method here are original and cite the underlying research.
