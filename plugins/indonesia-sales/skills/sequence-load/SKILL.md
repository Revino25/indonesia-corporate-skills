---
name: sequence-load
description: "Find leads matching criteria and bulk-add them to an Apollo outreach sequence. Handles enrichment, contact creation, deduplication, and enrollment in one flow."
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


# Sequence Load

Find, enrich, and load contacts into an outreach sequence from the user's targeting criteria and sequence name.

## Tool Availability Gate

Use a configured Apollo app or MCP server only when its tools are available in the current session. Discover tools from their descriptions and select them by capability; never invent a provider-specific tool identifier. If Apollo is unavailable, explain that dependency and produce a dry-run enrollment plan instead. Sequence enrollment changes an external system: preview the candidates, disclose known credit use, and obtain explicit confirmation immediately before creating contacts or enrolling them.

## Examples

- `Use $sequence-load to add 20 VP Sales prospects at Indonesian SaaS companies to "Q1 Outbound".`
- `Use $sequence-load to list available sequences.`
- `Use $sequence-load to add 15 qualified leads to "Enterprise Pipeline".`

## Step 1 — Parse Input

From the user's request, extract:

**Targeting criteria:**
- Job titles → `person_titles`
- Seniority levels → `person_seniorities`
- Industry keywords → `q_organization_keyword_tags`
- Company size → `organization_num_employees_ranges`
- Locations → `person_locations` or `organization_locations`

**Sequence info:**
- Sequence name (text after "to", "into", or "→")
- Volume — how many contacts to add (default: 10 if not specified)

If the user just says "list sequences", skip to Step 2 and show all available sequences.

## Step 2 — Find the Sequence

Use the available Apollo sequence-search capability to find the target sequence:
- Set `q_name` to the sequence name from input

If no match or multiple matches:
- Show all available sequences in a table: | Name | ID | Status |
- Ask the user to pick one

## Step 3 — Get Email Account

Use the available Apollo email-account listing capability.

- If one account → use automatically
- If multiple → show them and ask which to send from

## Step 4 — Find Matching People

Use the available Apollo people-search capability with the targeting criteria.
- Set `per_page` to the requested volume (or 10 by default)

Present the candidates in a preview table:

| # | Name | Title | Company | Location |
|---|---|---|---|---|

Ask: **"Add these [N] contacts to [Sequence Name]? This will consume [N] Apollo credits for enrichment."**

Wait for confirmation before proceeding.

## Step 5 — Enrich and Create Contacts

For each approved lead:

1. **Enrich** — Use the available bulk person-enrichment capability, respecting its documented batch limit, with:
   - `first_name`, `last_name`, `domain` for each person
   - `reveal_personal_emails` set to `true`

2. **Create contacts** — After the user's confirmation, use the contact-creation capability for each enriched person with:
   - `first_name`, `last_name`, `email`, `title`, `organization_name`
   - `direct_phone` or `mobile_phone` if available
   - `run_dedupe` set to `true`

Collect all created contact IDs.

## Step 6 — Add to Sequence

Use the available Apollo sequence-enrollment capability with:
- `id`: the sequence ID
- `emailer_campaign_id`: same sequence ID
- `contact_ids`: array of created contact IDs
- `send_email_from_email_account_id`: the chosen email account ID
- `sequence_active_in_other_campaigns`: `false` (safe default)

## Step 7 — Confirm Enrollment

Show a summary:

---

**Sequence loaded successfully**

| Field | Value |
|---|---|
| Sequence | [Name] |
| Contacts added | [count] |
| Sending from | [email address] |
| Credits used | [count] |

**Contacts enrolled:**

| Name | Title | Company | Email |
|---|---|---|---|

---

## Step 8 — Offer Next Actions

Ask the user:

1. **Load more** — Find and add another batch of leads
2. **Review sequence** — Show sequence details and all enrolled contacts
3. **Remove a contact** — After confirmation, use the available removal or stop-enrollment capability
4. **Pause a contact** — Re-add with `status: "paused"` and an `auto_unpause_at` date
