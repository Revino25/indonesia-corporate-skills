---
name: enrich-lead
description: "Instant lead enrichment. Drop a name, company, LinkedIn URL, or email and get the full contact card with email, phone, title, company intel, and next actions."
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


# Enrich Lead

Turn any identifier in the user's request into a full contact dossier.

## Tool Availability Gate

Use a configured Apollo app or MCP server only when its tools are available in the current session. Discover tools from their descriptions and select them by capability; never invent a provider-specific tool identifier. If Apollo is unavailable, explain that dependency and offer a manual research template instead. Treat enrichment and contact writes as external actions, disclose credit use when known, and obtain confirmation before any write.

## Examples

- `Use $enrich-lead for Tim Zheng at Apollo.`
- `Use $enrich-lead for https://www.linkedin.com/in/timzheng.`
- `Use $enrich-lead for sarah@stripe.com.`
- `Use $enrich-lead for Jane Smith, VP Engineering, Notion.`
- `Use $enrich-lead to identify the CEO of Figma.`

## Step 1 — Parse Input

From the user's request, extract every identifier available:
- First name, last name
- Company name or domain
- LinkedIn URL
- Email address
- Job title (use as a matching hint)

If the input is ambiguous (for example, only "CEO of Figma"), use the available Apollo people-search capability with relevant title and domain filters, then proceed to enrichment.

## Step 2 — Enrich the Person

> **Credit warning**: Tell the user enrichment consumes 1 Apollo credit before calling.

Use the available Apollo person-match or enrichment capability with all available identifiers:
- `first_name`, `last_name` if name is known
- `domain` or `organization_name` if company is known
- `linkedin_url` if LinkedIn is provided
- `email` if email is provided
- Set `reveal_personal_emails` to `true`

If the match fails, use the people-search capability with looser filters and present the top three candidates. Ask the user to select one before re-enriching.

## Step 3 — Enrich Their Company

Use the available Apollo organization-enrichment capability with the person's company domain to retrieve firmographic context.

## Step 4 — Present the Contact Card

Format the output exactly like this:

---

**[Full Name]** | [Title]
[Company Name] · [Industry] · [Employee Count] employees

| Field | Detail |
|---|---|
| Email (work) | ... |
| Email (personal) | ... (if revealed) |
| Phone (direct) | ... |
| Phone (mobile) | ... |
| Phone (corporate) | ... |
| Location | City, State, Country |
| LinkedIn | URL |
| Company Domain | ... |
| Company Revenue | Range |
| Company Funding | Total raised |
| Company HQ | Location |

---

## Step 5 — Offer Next Actions

Ask the user which action to take:

1. **Save to Apollo** — After confirmation, use the contact-creation capability with deduplication enabled
2. **Add to a sequence** — Ask which sequence, then run the sequence-load flow
3. **Find colleagues** — Use the people-search capability scoped to the same company domain
4. **Find similar people** — Search for people with the same title/seniority at other companies
