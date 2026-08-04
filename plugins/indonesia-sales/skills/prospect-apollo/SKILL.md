---
name: prospect-apollo
description: "Full ICP-to-leads pipeline. Describe your ideal customer in plain English and get a ranked table of enriched decision-maker leads with emails and phone numbers."
---

## Default Operating Context — Indonesia

Unless the user explicitly specifies a different country, market, legal jurisdiction, currency, language, or audience, apply Indonesia as the default operating context.

- Treat the organization, customers, operations, and relevant regulations as Indonesian.
- Produce deliverables in Bahasa Indonesia unless the user requests another language or the intended audience clearly requires one.
- Use Indonesian conventions when relevant: IDR/Rupiah, metric units, and explicitly stated WIB, WITA, or WIT time zones.
- Use authoritative Indonesian sources for time-sensitive regulatory, tax, market, labor, privacy, and public-sector facts. Do not invent Indonesian legal or policy requirements.
- Preserve an explicitly stated non-Indonesian context. For cross-border work, distinguish Indonesian requirements from the other jurisdiction's requirements.
- Treat country-specific references remaining elsewhere in this skill as examples, not defaults. Replace them with the relevant Indonesian counterpart unless the user explicitly asks for that foreign jurisdiction.

### Indonesia Sales Safeguards

- Localize outreach, qualification, buying-process assumptions, and examples for Indonesian organizations and decision makers.
- Use Bahasa Indonesia by default for customer-facing drafts, while matching an explicitly requested language and formality level.


# Prospect

Go from the user's ICP description to a ranked, enriched lead list.

## Tool Availability Gate

Use a configured Apollo app or MCP server only when its tools are available in the current session. Discover tools from their descriptions and select them by capability; never invent a provider-specific tool identifier. If Apollo is unavailable, explain that dependency and offer a search plan or CSV template instead. Disclose expected credit consumption before enrichment and obtain confirmation before creating contacts or changing sequences.

## Examples

- `Use $prospect-apollo for VP Engineering leaders at Indonesian Series B+ SaaS companies with 200-1,000 employees.`
- `Use $prospect-apollo for heads of marketing at Indonesian e-commerce companies.`
- `Use $prospect-apollo for procurement managers at large manufacturers in Java.`

## Step 1 — Parse the ICP

Extract structured filters from the user's natural-language request:

**Company filters:**
- Industry/vertical keywords → `q_organization_keyword_tags`
- Employee count ranges → `organization_num_employees_ranges`
- Company locations → `organization_locations`
- Specific domains → `q_organization_domains_list`

**Person filters:**
- Job titles → `person_titles`
- Seniority levels → `person_seniorities`
- Person locations → `person_locations`

If the ICP is vague, ask 1-2 clarifying questions before proceeding. At minimum, you need a title/role and an industry or company size.

## Step 2 — Search for Companies

Use the available Apollo company-search capability with the company filters:
- `q_organization_keyword_tags` for industry/vertical
- `organization_num_employees_ranges` for size
- `organization_locations` for geography
- Set `per_page` to 25

## Step 3 — Enrich Top Companies

Use the available bulk organization-enrichment capability with the domains from the top ten results. Use returned revenue, funding, headcount, and firmographic data to help rank companies.

## Step 4 — Find Decision Makers

Use the available Apollo people-search capability with:
- `person_titles` and `person_seniorities` from the ICP
- `q_organization_domains_list` scoped to the enriched company domains
- `per_page` set to 25

## Step 5 — Enrich Top Leads

> **Credit warning**: Tell the user exactly how many credits will be consumed before proceeding.

Use the available bulk person-enrichment capability, respecting its documented batch limit, with:
- `first_name`, `last_name`, `domain` for each person
- `reveal_personal_emails` set to `true`

If results exceed the connector's batch limit, split them into multiple calls.

## Step 6 — Present the Lead Table

Show results in a ranked table:

### Leads matching: [ICP Summary]

| # | Name | Title | Company | Employees | Revenue | Email | Phone | ICP Fit |
|---|---|---|---|---|---|---|---|---|

**ICP Fit** scoring:
- **Strong** — title, seniority, company size, and industry all match
- **Good** — 3 of 4 criteria match
- **Partial** — 2 of 4 criteria match

**Summary**: Found X leads across Y companies. Z credits consumed.

## Step 7 — Offer Next Actions

Ask the user:

1. **Save all to Apollo** — After confirmation, create contacts through the available contact-write capability with deduplication enabled
2. **Load into a sequence** — Ask which sequence and run the sequence-load flow for these contacts
3. **Deep-dive a company** — Use the organization-enrichment capability for a selected company
4. **Refine the search** — Adjust filters and re-run
5. **Export** — Format leads as a CSV-style table for easy copy-paste
