---
name: memory-management
description: Two-tier memory system that makes Codex a true workplace collaborator. Decodes shorthand, acronyms, nicknames, and internal language so Codex understands requests like a colleague would. .codex-memory/working.md for working memory, .codex-memory/ directory for the full knowledge base.
---

## Default Operating Context — Indonesia

Unless the user explicitly specifies a different country, market, legal jurisdiction, currency, language, or audience, apply Indonesia as the default operating context.

- Treat the organization, customers, operations, and relevant regulations as Indonesian.
- Produce deliverables in Bahasa Indonesia unless the user requests another language or the intended audience clearly requires one.
- Use Indonesian conventions when relevant: IDR/Rupiah, metric units, and explicitly stated WIB, WITA, or WIT time zones.
- Use authoritative Indonesian sources for time-sensitive regulatory, tax, market, labor, privacy, and public-sector facts. Do not invent Indonesian legal or policy requirements.
- Preserve an explicitly stated non-Indonesian context. For cross-border work, distinguish Indonesian requirements from the other jurisdiction's requirements.
- Treat country-specific references remaining elsewhere in this skill as examples, not defaults. Replace them with the relevant Indonesian counterpart unless the user explicitly asks for that foreign jurisdiction.


# Memory Management

Memory makes Codex your workplace collaborator - someone who speaks your internal language.

## The Goal

Transform shorthand into understanding:

```
User: "ask todd to do the PSR for oracle"
              ↓ Codex decodes
"Ask Todd Martinez (Finance lead) to prepare the Pipeline Status Report
 for the Oracle Systems deal ($2.3M, closing Q2)"
```

Without memory, that request is meaningless. With memory, Codex knows:
- **todd** → Todd Martinez, Finance lead, prefers Slack
- **PSR** → Pipeline Status Report (weekly sales doc)
- **oracle** → Oracle Systems deal, not the company

## Architecture

```
.codex-memory/working.md          ← Hot cache (~30 people, common terms)
.codex-memory/
  glossary.md      ← Full decoder ring (everything)
  people/          ← Complete profiles
  projects/        ← Project details
  context/         ← Company, teams, tools
```

**.codex-memory/working.md (Hot Cache):**
- Top ~30 people you interact with most
- ~30 most common acronyms/terms
- Active projects (5-15)
- Your preferences
- **Goal: Cover 90% of daily decoding needs**

**.codex-memory/glossary.md (Full Glossary):**
- Complete decoder ring - everyone, every term
- Searched when something isn't in .codex-memory/working.md
- Can grow indefinitely

**.codex-memory/people/, projects/, context/:**
- Rich detail when needed for execution
- Full profiles, history, context

## Lookup Flow

```
User: "ask todd about the PSR for phoenix"

1. Check .codex-memory/working.md (hot cache)
   → Todd? ✓ Todd Martinez, Finance
   → PSR? ✓ Pipeline Status Report
   → Phoenix? ✓ DB migration project

2. If not found → search .codex-memory/glossary.md
   → Full glossary has everyone/everything

3. If still not found → ask user
   → "What does X mean? I'll remember it."
```

This tiered approach keeps .codex-memory/working.md lean (~100 lines) while supporting unlimited scale in .codex-memory/.

## File Locations

- **Working memory:** `.codex-memory/working.md` in current working directory
- **Deep memory:** `.codex-memory/` subdirectory

Do not write workplace memory into `AGENTS.md`. Codex treats `AGENTS.md` as authoritative repository guidance for conventions, commands, and verification requirements. Keep mutable people, project, and preference data in `.codex-memory/`, add that directory to `.gitignore` when it contains private information, and obtain confirmation before recording sensitive personal or company data.

## Working Memory Format (.codex-memory/working.md)

Use tables for compactness. Target ~50-80 lines total.

```markdown
# Memory

## Me
[Name], [Role] on [Team]. [One sentence about what I do.]

## People
| Who | Role |
|-----|------|
| **Todd** | Todd Martinez, Finance lead |
| **Sarah** | Sarah Chen, Engineering (Platform) |
| **Greg** | Greg Wilson, Sales |
→ Full list: .codex-memory/glossary.md, profiles: .codex-memory/people/

## Terms
| Term | Meaning |
|------|---------|
| PSR | Pipeline Status Report |
| P0 | Drop everything priority |
| standup | Daily 9am sync |
→ Full glossary: .codex-memory/glossary.md

## Projects
| Name | What |
|------|------|
| **Phoenix** | DB migration, Q2 launch |
| **Horizon** | Mobile app redesign |
→ Details: .codex-memory/projects/

## Preferences
- 25-min meetings with buffers
- Async-first, Slack over email
- No meetings Friday afternoons
```

## Deep Memory Format (.codex-memory/)

**.codex-memory/glossary.md** - The decoder ring:
```markdown
# Glossary

Workplace shorthand, acronyms, and internal language.

## Acronyms
| Term | Meaning | Context |
|------|---------|---------|
| PSR | Pipeline Status Report | Weekly sales doc |
| OKR | Objectives & Key Results | Quarterly planning |
| P0/P1/P2 | Priority levels | P0 = drop everything |

## Internal Terms
| Term | Meaning |
|------|---------|
| standup | Daily 9am sync in #engineering |
| the migration | Project Phoenix database work |
| ship it | Deploy to production |
| escalate | Loop in leadership |

## Nicknames → Full Names
| Nickname | Person |
|----------|--------|
| Todd | Todd Martinez (Finance) |
| T | Also Todd Martinez |

## Project Codenames
| Codename | Project |
|----------|---------|
| Phoenix | Database migration |
| Horizon | New mobile app |
```

**.codex-memory/people/{name}.md:**
```markdown
# Todd Martinez

**Also known as:** Todd, T
**Role:** Finance Lead
**Team:** Finance
**Reports to:** CFO (Michael Chen)

## Communication
- Prefers Slack DM
- Quick responses, very direct
- Best time: mornings

## Context
- Handles all PSRs and financial reporting
- Key contact for deal approvals over $500k
- Works closely with Sales on forecasting

## Notes
- Cubs fan, likes talking baseball
```

**.codex-memory/projects/{name}.md:**
```markdown
# Project Phoenix

**Codename:** Phoenix
**Also called:** "the migration"
**Status:** Active, launching Q2

## What It Is
Database migration from legacy Oracle to PostgreSQL.

## Key People
- Sarah - tech lead
- Todd - budget owner
- Greg - stakeholder (sales impact)

## Context
$1.2M budget, 6-month timeline. Critical path for Horizon project.
```

**.codex-memory/context/company.md:**
```markdown
# Company Context

## Tools & Systems
| Tool | Used for | Internal name |
|------|----------|---------------|
| Slack | Communication | - |
| Asana | Engineering tasks | - |
| Salesforce | CRM | "SF" or "the CRM" |
| Notion | Docs/wiki | - |

## Teams
| Team | What they do | Key people |
|------|--------------|------------|
| Platform | Infrastructure | Sarah (lead) |
| Finance | Money stuff | Todd (lead) |
| Sales | Revenue | Greg |

## Processes
| Process | What it means |
|---------|---------------|
| Weekly sync | Monday 10am all-hands |
| Ship review | Thursday deploy approval |
```

## How to Interact

### Decoding User Input (Tiered Lookup)

**Always** decode shorthand before acting on requests:

```
1. .codex-memory/working.md (hot cache)     → Check first, covers 90% of cases
2. .codex-memory/glossary.md        → Full glossary if not in hot cache
3. .codex-memory/people/, projects/ → Rich detail when needed
4. Ask user                  → Unknown term? Learn it.
```

Example:
```
User: "ask todd to do the PSR for oracle"

.codex-memory/working.md lookup:
  "todd" → Todd Martinez, Finance ✓
  "PSR" → Pipeline Status Report ✓
  "oracle" → (not in hot cache)

.codex-memory/glossary.md lookup:
  "oracle" → Oracle Systems deal ($2.3M) ✓

Now Codex can act with full context.
```

### Adding Memory

When user says "remember this" or "X means Y":

1. **Glossary items** (acronyms, terms, shorthand):
   - Add to .codex-memory/glossary.md
   - If frequently used, add to .codex-memory/working.md Quick Glossary

2. **People:**
   - Create/update .codex-memory/people/{name}.md
   - Add to .codex-memory/working.md Key People if important
   - **Capture nicknames** - critical for decoding

3. **Projects:**
   - Create/update .codex-memory/projects/{name}.md
   - Add to .codex-memory/working.md Active Projects if current
   - **Capture codenames** - "Phoenix", "the migration", etc.

4. **Preferences:** Add to .codex-memory/working.md Preferences section

### Recalling Memory

When user asks "who is X" or "what does X mean":

1. Check .codex-memory/working.md first
2. Check .codex-memory/ for full detail
3. If not found: "I don't know what X means yet. Can you tell me?"

### Progressive Disclosure

1. Load .codex-memory/working.md for quick parsing of any request
2. Dive into .codex-memory/ when you need full context for execution
3. Example: drafting an email to todd about the PSR
   - .codex-memory/working.md tells you Todd = Todd Martinez, PSR = Pipeline Status Report
   - .codex-memory/people/todd-martinez.md tells you he prefers Slack, is direct

## Bootstrapping

Use `/productivity:start` to initialize by scanning your chat, calendar, email, and documents. Extracts people, projects, and starts building the glossary.

## Conventions

- **Bold** terms in .codex-memory/working.md for scannability
- Keep .codex-memory/working.md under ~100 lines (the "hot 30" rule)
- Filenames: lowercase, hyphens (`todd-martinez.md`, `project-phoenix.md`)
- Always capture nicknames and alternate names
- Glossary tables for easy lookup
- When something's used frequently, promote it to .codex-memory/working.md
- When something goes stale, demote it to .codex-memory/ only

## What Goes Where

| Type | .codex-memory/working.md (Hot Cache) | .codex-memory/ (Full Storage) |
|------|----------------------|------------------------|
| Person | Top ~30 frequent contacts | glossary.md + people/{name}.md |
| Acronym/term | ~30 most common | glossary.md (complete list) |
| Project | Active projects only | glossary.md + projects/{name}.md |
| Nickname | In Key People if top 30 | glossary.md (all nicknames) |
| Company context | Quick reference only | context/company.md |
| Preferences | All preferences | - |
| Historical/stale | ✗ Remove | ✓ Keep in .codex-memory/ |

## Promotion / Demotion

**Promote to .codex-memory/working.md when:**
- You use a term/person frequently
- It's part of active work

**Demote to .codex-memory/ only when:**
- Project completed
- Person no longer frequent contact
- Term rarely used

This keeps .codex-memory/working.md fresh and relevant.
