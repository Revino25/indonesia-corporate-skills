<h1 align="center">Indonesia Corporate Skills</h1>

<p align="center">
  <strong>Indonesia-first corporate AI skills, organized by role</strong>
</p>

<p align="center">
  <a href="https://awesome.re">
    <img src="https://awesome.re/badge-flat2.svg" alt="Awesome" />
  </a>
  <img src="https://img.shields.io/badge/Skills-167-blue?style=flat-square" alt="167 Skills"/>
  <img src="https://img.shields.io/badge/Roles-14-green?style=flat-square" alt="14 Categories"/>
  <img src="https://img.shields.io/badge/Default%20Context-Indonesia-red?style=flat-square" alt="Indonesia default context"/>
  <img src="https://img.shields.io/badge/Codex-Skills-purple?style=flat-square" alt="Codex Skills"/>
  <a href="https://makeapullrequest.com">
    <img src="https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square" alt="PRs Welcome" />
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square" alt="License: MIT" />
  </a>
</p>

<p align="center">
  167 production-ready skills across 14 categories &mdash; from executive strategy and investment banking to procurement and document processing.
  <br />
  Localized for Indonesia by default and compatible with tools supporting the open <code>SKILL.md</code> format.
</p>

---

## Contents

- [What Are Codex Skills?](#what-are-codex-skills)
- [Quick Start](#quick-start)
- [Skills by Role](#skills-by-role)
  - [Meta Tools](#00--meta-tools)
  - [Executive Leadership](#01--executive-leadership)
  - [Finance & Accounting](#02--finance--accounting)
  - [Human Resources](#03--human-resources)
  - [Marketing](#04--marketing)
  - [Sales](#05--sales)
  - [Legal & Compliance](#06--legal--compliance)
  - [Operations](#07--operations)
  - [IT & Engineering](#08--it--engineering)
  - [Product Management](#09--product-management)
  - [Data & Analytics](#10--data--analytics)
  - [Customer Success](#11--customer-success)
  - [Procurement & Supply Chain](#12--procurement--supply-chain)
  - [Document Processing](#13--document-processing)
- [Folder Structure](#folder-structure)
- [Sources](#sources)
- [Contributing](#contributing)
- [Resources](#resources)
- [License](#license)

## What Are Codex Skills?

Codex Skills are reusable instruction sets (`.md` files) that teach Codex how to perform specific tasks in a repeatable, standardized manner. Think of them as **expert playbooks** — each skill encodes domain knowledge, best-practice workflows, templates, and edge-case handling so that Codex can deliver consistent, high-quality output across any platform.

Use these skills with Codex on the CLI or desktop app, and with other tools that support the open `SKILL.md` format.

## Indonesia-First Defaults

Unless a user explicitly names another country, jurisdiction, currency, language, or audience, every skill in this collection assumes Indonesia. The collection defaults to Bahasa Indonesia, IDR/Rupiah, metric units, and the appropriate Indonesian time zone.

Country-specific references inherited from upstream are examples rather than defaults. Finance, HR, legal/compliance, marketing, sales, data, and procurement skills include additional Indonesia-specific safeguards. Verify time-sensitive regulatory, tax, labor, privacy, and sector requirements against authoritative Indonesian sources before relying on them.

This repository is a localized derivative of [w95's upstream corporate-skills collection](https://github.com/w95). It retains the upstream MIT license and attribution.

## Quick Start

### Codex (CLI)

```bash
# Add the public marketplace
codex plugin marketplace add Revino25/indonesia-corporate-skills --ref main

# Install only the role bundles you need
codex plugin add indonesia-finance-accounting@indonesia-corporate-skills
codex plugin add indonesia-executive-leadership@indonesia-corporate-skills

# Inspect available and installed plugins
codex plugin list
```

Start a new Codex task after installation so the selected plugin skills are discovered. Installing only the relevant role bundles keeps skill discovery focused.

For a single skill without the plugin marketplace:

```bash
git clone https://github.com/Revino25/indonesia-corporate-skills.git
mkdir -p ~/.agents/skills
cp -r indonesia-corporate-skills/plugins/indonesia-finance-accounting/skills/dcf-model ~/.agents/skills/
```

Project-local skills can be placed under `.agents/skills/` in the target repository.

### Codex Desktop

Install the role plugin from the plugin browser, or run the CLI marketplace commands in the integrated terminal. Open a new task after installation.

### OpenAI Infrastructure

Skills contain reusable workflow guidance; plugins package related roles; MCP servers or app connectors provide authenticated live data and external actions. See [Codex and OpenAI infrastructure](docs/codex-openai-infrastructure.md) for `codex exec`, MCP, Responses API, and Agents SDK adaptation patterns. This repository contains no API keys and requires none for plugin installation.

## Skills by Role

### 00 — Meta Tools

> *Skills about skills — tooling for creating and managing your skill collection.*

| Skill | Description |
|-------|-------------|
| [skill-creator](plugins/indonesia-meta/skills/skill-creator/) | Guidance for creating effective Codex Skills with specialized knowledge, workflows, and tool integrations |

### 01 — Executive Leadership

> *Strategic planning, board prep, M&A, KPIs, and crisis communications.*

| Skill | Source | Description |
|-------|--------|-------------|
| [strategic-planning](plugins/indonesia-executive-leadership/skills/strategic-planning/) | Custom | OKRs, SWOT, vision docs, strategic frameworks |
| [board-meeting-prep](plugins/indonesia-executive-leadership/skills/board-meeting-prep/) | Custom | Board decks, agendas, governance materials |
| [executive-communication](plugins/indonesia-executive-leadership/skills/executive-communication/) | Custom | All-hands, investor updates, crisis comms |
| [kpi-dashboard](plugins/indonesia-executive-leadership/skills/kpi-dashboard/) | Custom | Executive scorecards, metric tracking |
| [ma-due-diligence](plugins/indonesia-executive-leadership/skills/ma-due-diligence/) | Custom | M&A evaluation, integration planning |
| [competitive-analysis](plugins/indonesia-executive-leadership/skills/competitive-analysis/) | Anthropic FSP | Competitive landscape analysis |
| [change-management](plugins/indonesia-executive-leadership/skills/change-management/) | Anthropic KWP | Organizational change planning |
| [risk-assessment](plugins/indonesia-executive-leadership/skills/risk-assessment/) | Anthropic KWP | Enterprise risk evaluation |
| [knowledge-synthesis](plugins/indonesia-executive-leadership/skills/knowledge-synthesis/) | Anthropic KWP | Cross-source knowledge consolidation |
| [task-management](plugins/indonesia-executive-leadership/skills/task-management/) | Anthropic KWP | Productivity and task tracking |
| [internal-comms](plugins/indonesia-executive-leadership/skills/internal-comms/) | Anthropic Skills | Internal communications |
| [deep-research](plugins/indonesia-executive-leadership/skills/deep-research/) | Community | Autonomous multi-step research using Gemini Deep Research Agent |

### 02 — Finance & Accounting

> *The deepest section — 43 skills covering DCF, LBO, 3-statement models, bank reconciliation, equity research, PE, wealth management, and IB pitch decks.*

<details>
<summary><strong>View all 43 skills</strong></summary>

| Skill | Source | Description |
|-------|--------|-------------|
| [3-statements](plugins/indonesia-finance-accounting/skills/3-statements/) | Anthropic FSP | Three-statement financial models |
| [dcf-model](plugins/indonesia-finance-accounting/skills/dcf-model/) | Anthropic FSP | Discounted cash flow valuation |
| [lbo-model](plugins/indonesia-finance-accounting/skills/lbo-model/) | Anthropic FSP | Leveraged buyout modeling |
| [comps-analysis](plugins/indonesia-finance-accounting/skills/comps-analysis/) | Anthropic FSP | Comparable company analysis |
| [check-model](plugins/indonesia-finance-accounting/skills/check-model/) | Anthropic FSP | Financial model auditing |
| [bank-reconciliation](plugins/indonesia-finance-accounting/skills/bank-reconciliation/) | Custom | Audit-ready bank-versus-internal settlement reconciliation |
| [merger-model](plugins/indonesia-finance-accounting/skills/merger-model/) | Anthropic FSP | Merger & acquisition modeling |
| [pitch-deck](plugins/indonesia-finance-accounting/skills/pitch-deck/) | Anthropic FSP | Investment banking pitch decks |
| [deal-tracker](plugins/indonesia-finance-accounting/skills/deal-tracker/) | Anthropic FSP | Deal pipeline management |
| [datapack-builder](plugins/indonesia-finance-accounting/skills/datapack-builder/) | Anthropic FSP | Data package assembly |
| [cim-builder](plugins/indonesia-finance-accounting/skills/cim-builder/) | Anthropic FSP | Confidential Information Memorandums |
| [buyer-list](plugins/indonesia-finance-accounting/skills/buyer-list/) | Anthropic FSP | Potential buyer identification |
| [teaser](plugins/indonesia-finance-accounting/skills/teaser/) | Anthropic FSP | Deal teaser documents |
| [process-letter](plugins/indonesia-finance-accounting/skills/process-letter/) | Anthropic FSP | M&A process letters |
| [strip-profile](plugins/indonesia-finance-accounting/skills/strip-profile/) | Anthropic FSP | Financial strip profiles |
| [earnings-analysis](plugins/indonesia-finance-accounting/skills/earnings-analysis/) | Anthropic FSP | Post-earnings analysis |
| [earnings-preview](plugins/indonesia-finance-accounting/skills/earnings-preview/) | Anthropic FSP | Pre-earnings estimates |
| [sector-overview](plugins/indonesia-finance-accounting/skills/sector-overview/) | Anthropic FSP | Industry sector reports |
| [morning-note](plugins/indonesia-finance-accounting/skills/morning-note/) | Anthropic FSP | Daily market briefings |
| [initiating-coverage](plugins/indonesia-finance-accounting/skills/initiating-coverage/) | Anthropic FSP | Research initiation reports |
| [model-update](plugins/indonesia-finance-accounting/skills/model-update/) | Anthropic FSP | Financial model updates |
| [catalyst-calendar](plugins/indonesia-finance-accounting/skills/catalyst-calendar/) | Anthropic FSP | Event catalyst tracking |
| [thesis-tracker](plugins/indonesia-finance-accounting/skills/thesis-tracker/) | Anthropic FSP | Investment thesis monitoring |
| [idea-generation](plugins/indonesia-finance-accounting/skills/idea-generation/) | Anthropic FSP | Investment idea generation |
| [dd-checklist](plugins/indonesia-finance-accounting/skills/dd-checklist/) | Anthropic FSP | Due diligence checklists |
| [dd-meeting-prep](plugins/indonesia-finance-accounting/skills/dd-meeting-prep/) | Anthropic FSP | DD meeting preparation |
| [deal-sourcing](plugins/indonesia-finance-accounting/skills/deal-sourcing/) | Anthropic FSP | Deal origination |
| [deal-screening](plugins/indonesia-finance-accounting/skills/deal-screening/) | Anthropic FSP | Deal evaluation criteria |
| [unit-economics](plugins/indonesia-finance-accounting/skills/unit-economics/) | Anthropic FSP | Unit economics analysis |
| [portfolio-monitoring](plugins/indonesia-finance-accounting/skills/portfolio-monitoring/) | Anthropic FSP | Portfolio company tracking |
| [value-creation-plan](plugins/indonesia-finance-accounting/skills/value-creation-plan/) | Anthropic FSP | PE value creation plans |
| [ic-memo](plugins/indonesia-finance-accounting/skills/ic-memo/) | Anthropic FSP | Investment committee memos |
| [returns-analysis](plugins/indonesia-finance-accounting/skills/returns-analysis/) | Anthropic FSP | Investment returns analysis |
| [tax-loss-harvesting](plugins/indonesia-finance-accounting/skills/tax-loss-harvesting/) | Anthropic FSP | Tax-loss harvesting strategies |
| [financial-plan](plugins/indonesia-finance-accounting/skills/financial-plan/) | Anthropic FSP | Comprehensive financial planning |
| [investment-proposal](plugins/indonesia-finance-accounting/skills/investment-proposal/) | Anthropic FSP | Investment proposals |
| [client-review](plugins/indonesia-finance-accounting/skills/client-review/) | Anthropic FSP | Client portfolio reviews |
| [portfolio-rebalance](plugins/indonesia-finance-accounting/skills/portfolio-rebalance/) | Anthropic FSP | Portfolio rebalancing |
| [client-report](plugins/indonesia-finance-accounting/skills/client-report/) | Anthropic FSP | Wealth management reports |
| [spglobal-earnings-preview](plugins/indonesia-finance-accounting/skills/spglobal-earnings-preview/) | S&P Global | S&P earnings previews |
| [spglobal-tear-sheet](plugins/indonesia-finance-accounting/skills/spglobal-tear-sheet/) | S&P Global | Company tear sheets |
| [spglobal-funding-digest](plugins/indonesia-finance-accounting/skills/spglobal-funding-digest/) | S&P Global | Funding round digests |
| [invoice-organizer](plugins/indonesia-finance-accounting/skills/invoice-organizer/) | Community | Invoice management |

</details>

### 03 — Human Resources

> *Job descriptions, interview kits, onboarding, performance reviews, DEI strategy, and compensation benchmarking.*

| Skill | Source | Description |
|-------|--------|-------------|
| [job-description-writer](plugins/indonesia-human-resources/skills/job-description-writer/) | Custom | Inclusive, compelling JDs |
| [interview-kit-builder](plugins/indonesia-human-resources/skills/interview-kit-builder/) | Custom | Structured interview processes |
| [onboarding-planner](plugins/indonesia-human-resources/skills/onboarding-planner/) | Custom | 30-60-90 day onboarding plans |
| [performance-review-assistant](plugins/indonesia-human-resources/skills/performance-review-assistant/) | Custom | Reviews, PIPs, feedback |
| [compensation-benchmarking](plugins/indonesia-human-resources/skills/compensation-benchmarking/) | Custom | Salary bands, pay equity |
| [employee-handbook-builder](plugins/indonesia-human-resources/skills/employee-handbook-builder/) | Custom | Policy handbooks |
| [dei-strategy](plugins/indonesia-human-resources/skills/dei-strategy/) | Custom | Diversity & inclusion programs |
| [employee-engagement-survey](plugins/indonesia-human-resources/skills/employee-engagement-survey/) | Custom | Survey design & analysis |
| [resume-generator](plugins/indonesia-human-resources/skills/resume-generator/) | Community | Tailored resume creation |

### 04 — Marketing

> *Campaign planning, SEO, email marketing, social media, brand voice, visual design, and competitive ads.*

| Skill | Source | Description |
|-------|--------|-------------|
| [campaign-planner](plugins/indonesia-marketing/skills/campaign-planner/) | Custom | End-to-end campaign planning |
| [seo-content-optimizer](plugins/indonesia-marketing/skills/seo-content-optimizer/) | Custom | SEO optimization workflows |
| [email-marketing](plugins/indonesia-marketing/skills/email-marketing/) | Custom | Email campaigns & sequences |
| [social-media-strategy](plugins/indonesia-marketing/skills/social-media-strategy/) | Custom | Multi-platform social strategy |
| [market-research](plugins/indonesia-marketing/skills/market-research/) | Custom | Market sizing, personas, trends |
| [brand-guidelines](plugins/indonesia-marketing/skills/brand-guidelines/) | Anthropic Skills | Brand identity standards |
| [brand-voice-enforcement](plugins/indonesia-marketing/skills/brand-voice-enforcement/) | Anthropic KWP | Voice consistency |
| [guideline-generation](plugins/indonesia-marketing/skills/guideline-generation/) | Anthropic KWP | Brand guideline creation |
| [discover-brand](plugins/indonesia-marketing/skills/discover-brand/) | Anthropic KWP | Brand discovery |
| [competitive-ads-extractor](plugins/indonesia-marketing/skills/competitive-ads-extractor/) | Community | Competitor ad analysis |
| [content-research-writer](plugins/indonesia-marketing/skills/content-research-writer/) | Community | Research-driven content |
| [domain-name-brainstormer](plugins/indonesia-marketing/skills/domain-name-brainstormer/) | Community | Domain name ideation |
| [twitter-algorithm-optimizer](plugins/indonesia-marketing/skills/twitter-algorithm-optimizer/) | Community | X/Twitter optimization |
| [canvas-design](plugins/indonesia-marketing/skills/canvas-design/) | Community | Beautiful visual art in PNG/PDF with design philosophy |
| [theme-factory](plugins/indonesia-marketing/skills/theme-factory/) | Community | Professional font & color themes for artifacts and reports |

### 05 — Sales

> *Call prep, outreach drafting, lead enrichment, competitive intel, account research, and prospecting.*

| Skill | Source | Description |
|-------|--------|-------------|
| [call-prep](plugins/indonesia-sales/skills/call-prep/) | Anthropic KWP | Sales call preparation |
| [account-research](plugins/indonesia-sales/skills/account-research/) | Anthropic KWP | Account intelligence |
| [daily-briefing](plugins/indonesia-sales/skills/daily-briefing/) | Anthropic KWP | Daily sales briefings |
| [draft-outreach](plugins/indonesia-sales/skills/draft-outreach/) | Anthropic KWP | Outreach email drafting |
| [competitive-intelligence](plugins/indonesia-sales/skills/competitive-intelligence/) | Anthropic KWP | Competitive battlecards |
| [create-an-asset](plugins/indonesia-sales/skills/create-an-asset/) | Anthropic KWP | Sales collateral creation |
| [enrich-lead](plugins/indonesia-sales/skills/enrich-lead/) | Apollo | Lead enrichment |
| [prospect-apollo](plugins/indonesia-sales/skills/prospect-apollo/) | Apollo | Prospecting via Apollo |
| [sequence-load](plugins/indonesia-sales/skills/sequence-load/) | Apollo | Outreach sequences |
| [weekly-prep-brief](plugins/indonesia-sales/skills/weekly-prep-brief/) | Common Room | Weekly prep briefs |
| [contact-research](plugins/indonesia-sales/skills/contact-research/) | Common Room | Contact intelligence |
| [compose-outreach](plugins/indonesia-sales/skills/compose-outreach/) | Common Room | Outreach composition |
| [prospect-common-room](plugins/indonesia-sales/skills/prospect-common-room/) | Common Room | Signal-based prospecting |
| [call-prep-common-room](plugins/indonesia-sales/skills/call-prep-common-room/) | Common Room | Signal-based call prep |
| [account-research-common-room](plugins/indonesia-sales/skills/account-research-common-room/) | Common Room | Account signals |
| [lead-research-assistant](plugins/indonesia-sales/skills/lead-research-assistant/) | Community | Lead qualification |

### 06 — Legal & Compliance

> *Contract review, NDA triage, legal risk assessment, and compliance tracking.*

| Skill | Source | Description |
|-------|--------|-------------|
| [contract-review](plugins/indonesia-legal-compliance/skills/contract-review/) | Anthropic KWP | Clause-by-clause review |
| [nda-triage](plugins/indonesia-legal-compliance/skills/nda-triage/) | Anthropic KWP | NDA automated triage |
| [legal-risk-assessment](plugins/indonesia-legal-compliance/skills/legal-risk-assessment/) | Anthropic KWP | Legal risk evaluation |
| [compliance](plugins/indonesia-legal-compliance/skills/compliance/) | Anthropic KWP | Regulatory compliance |
| [compliance-tracking](plugins/indonesia-legal-compliance/skills/compliance-tracking/) | Anthropic KWP | Compliance monitoring |
| [canned-responses](plugins/indonesia-legal-compliance/skills/canned-responses/) | Anthropic KWP | Standard legal responses |
| [meeting-briefing](plugins/indonesia-legal-compliance/skills/meeting-briefing/) | Anthropic KWP | Legal meeting prep |

### 07 — Operations

> *SOPs, project status reports, business cases, postmortems, process optimization, and continuous improvement.*

| Skill | Source | Description |
|-------|--------|-------------|
| [sop-builder](plugins/indonesia-operations/skills/sop-builder/) | Custom | Standard Operating Procedures |
| [project-status-report](plugins/indonesia-operations/skills/project-status-report/) | Custom | RAG status reports |
| [business-case-builder](plugins/indonesia-operations/skills/business-case-builder/) | Custom | ROI and business cases |
| [incident-postmortem](plugins/indonesia-operations/skills/incident-postmortem/) | Custom | Blameless postmortems |
| [process-optimization](plugins/indonesia-operations/skills/process-optimization/) | Anthropic KWP | Process improvement |
| [resource-planning](plugins/indonesia-operations/skills/resource-planning/) | Anthropic KWP | Resource allocation |
| [operations-vendor-management](plugins/indonesia-operations/skills/operations-vendor-management/) | Anthropic KWP | Operational vendor relationships |
| [memory-management](plugins/indonesia-operations/skills/memory-management/) | Anthropic KWP | Context management |
| [file-organizer](plugins/indonesia-operations/skills/file-organizer/) | Community | File organization |
| [meeting-insights-analyzer](plugins/indonesia-operations/skills/meeting-insights-analyzer/) | Community | Meeting analysis |
| [kaizen](plugins/indonesia-operations/skills/kaizen/) | Community | Continuous improvement using Japanese Kaizen & Lean methodology |

### 08 — IT & Engineering

> *Code review, system design, incident response, testing, architecture, TDD, and tech debt management.*

| Skill | Source | Description |
|-------|--------|-------------|
| [code-review](plugins/indonesia-it-engineering/skills/code-review/) | Anthropic KWP | Code review workflows |
| [system-design](plugins/indonesia-it-engineering/skills/system-design/) | Anthropic KWP | Architecture design |
| [incident-response](plugins/indonesia-it-engineering/skills/incident-response/) | Anthropic KWP | Incident management |
| [testing-strategy](plugins/indonesia-it-engineering/skills/testing-strategy/) | Anthropic KWP | Test planning |
| [tech-debt](plugins/indonesia-it-engineering/skills/tech-debt/) | Anthropic KWP | Technical debt management |
| [documentation](plugins/indonesia-it-engineering/skills/documentation/) | Anthropic KWP | Technical documentation |
| [mcp-builder](plugins/indonesia-it-engineering/skills/mcp-builder/) | Anthropic Skills | MCP server creation |
| [webapp-testing](plugins/indonesia-it-engineering/skills/webapp-testing/) | Anthropic Skills | Web app testing |
| [frontend-design](plugins/indonesia-it-engineering/skills/frontend-design/) | Anthropic Skills | Frontend UI design |
| [changelog-generator](plugins/indonesia-it-engineering/skills/changelog-generator/) | Community | Release changelogs |
| [developer-growth-analysis](plugins/indonesia-it-engineering/skills/developer-growth-analysis/) | Community | Dev metrics |
| [langsmith-fetch](plugins/indonesia-it-engineering/skills/langsmith-fetch/) | Community | LangSmith integration |
| [software-architecture](plugins/indonesia-it-engineering/skills/software-architecture/) | Community | Clean Architecture, SOLID, and design patterns |
| [test-driven-development](plugins/indonesia-it-engineering/skills/test-driven-development/) | Community | TDD methodology for features and bugfixes |

### 09 — Product Management

> *PRDs, roadmaps, sprint planning, user research synthesis, and product launch playbooks.*

| Skill | Source | Description |
|-------|--------|-------------|
| [prd-writer](plugins/indonesia-product-management/skills/prd-writer/) | Custom | Product requirements docs |
| [roadmap-builder](plugins/indonesia-product-management/skills/roadmap-builder/) | Custom | Product roadmaps |
| [user-research-synthesizer](plugins/indonesia-product-management/skills/user-research-synthesizer/) | Custom | Research synthesis |
| [sprint-planning](plugins/indonesia-product-management/skills/sprint-planning/) | Custom | Agile sprint planning |
| [product-launch-playbook](plugins/indonesia-product-management/skills/product-launch-playbook/) | Custom | Launch planning |
| [feature-spec](plugins/indonesia-product-management/skills/feature-spec/) | Custom | Feature specifications |
| [doc-coauthoring](plugins/indonesia-product-management/skills/doc-coauthoring/) | Anthropic Skills | Collaborative writing |
| [search-strategy](plugins/indonesia-product-management/skills/search-strategy/) | Anthropic KWP | Information search |
| [source-management](plugins/indonesia-product-management/skills/source-management/) | Anthropic KWP | Source tracking |
| [brainstorming](plugins/indonesia-product-management/skills/brainstorming/) | Community | Transform rough ideas into fully-formed designs |

### 10 — Data & Analytics

> *Dashboards, SQL queries, statistical analysis, data visualization, CSV analysis, and PostgreSQL.*

| Skill | Source | Description |
|-------|--------|-------------|
| [data-validation](plugins/indonesia-data-analytics/skills/data-validation/) | Anthropic KWP | Data quality checks |
| [interactive-dashboard-builder](plugins/indonesia-data-analytics/skills/interactive-dashboard-builder/) | Anthropic KWP | Dashboard creation |
| [statistical-analysis](plugins/indonesia-data-analytics/skills/statistical-analysis/) | Anthropic KWP | Statistical methods |
| [data-visualization](plugins/indonesia-data-analytics/skills/data-visualization/) | Anthropic KWP | Charts & visualizations |
| [data-context-extractor](plugins/indonesia-data-analytics/skills/data-context-extractor/) | Anthropic KWP | Data context extraction |
| [sql-queries](plugins/indonesia-data-analytics/skills/sql-queries/) | Anthropic KWP | SQL query generation |
| [data-exploration](plugins/indonesia-data-analytics/skills/data-exploration/) | Anthropic KWP | Exploratory data analysis |
| [csv-data-summarizer](plugins/indonesia-data-analytics/skills/csv-data-summarizer/) | Community | Auto-analyze CSV files with insights & visualizations |
| [postgres](plugins/indonesia-data-analytics/skills/postgres/) | Community | Safe read-only PostgreSQL queries with multi-connection support |

### 11 — Customer Success

> *QBRs, churn analysis, ticket triage, customer onboarding, and escalation management.*

| Skill | Source | Description |
|-------|--------|-------------|
| [qbr-builder](plugins/indonesia-customer-success/skills/qbr-builder/) | Custom | Quarterly Business Reviews |
| [churn-analysis](plugins/indonesia-customer-success/skills/churn-analysis/) | Custom | Churn prediction & retention |
| [onboarding-playbook](plugins/indonesia-customer-success/skills/onboarding-playbook/) | Custom | Customer onboarding |
| [ticket-triage](plugins/indonesia-customer-success/skills/ticket-triage/) | Anthropic KWP | Support ticket routing |
| [escalation](plugins/indonesia-customer-success/skills/escalation/) | Anthropic KWP | Escalation management |
| [customer-research](plugins/indonesia-customer-success/skills/customer-research/) | Anthropic KWP | Customer intelligence |
| [response-drafting](plugins/indonesia-customer-success/skills/response-drafting/) | Anthropic KWP | Response templates |
| [knowledge-management](plugins/indonesia-customer-success/skills/knowledge-management/) | Anthropic KWP | Knowledge base management |
| [slack-messaging](plugins/indonesia-customer-success/skills/slack-messaging/) | Anthropic KWP | Slack communication |
| [slack-search](plugins/indonesia-customer-success/skills/slack-search/) | Anthropic KWP | Slack search |

### 12 — Procurement & Supply Chain

> *RFP builder, vendor evaluation, contract negotiation, and inventory forecasting.*

| Skill | Source | Description |
|-------|--------|-------------|
| [rfp-builder](plugins/indonesia-procurement-supply-chain/skills/rfp-builder/) | Custom | Request for Proposals |
| [vendor-evaluation](plugins/indonesia-procurement-supply-chain/skills/vendor-evaluation/) | Custom | Vendor comparison |
| [contract-negotiation](plugins/indonesia-procurement-supply-chain/skills/contract-negotiation/) | Custom | Negotiation prep |
| [inventory-forecasting](plugins/indonesia-procurement-supply-chain/skills/inventory-forecasting/) | Custom | Demand forecasting |
| [supplier-scorecard](plugins/indonesia-procurement-supply-chain/skills/supplier-scorecard/) | Custom | Supplier performance |
| [vendor-management](plugins/indonesia-procurement-supply-chain/skills/vendor-management/) | Anthropic KWP | Vendor relationships |

### 13 — Document Processing

> *Create, edit, and analyze Word docs, PDFs, slides, and spreadsheets directly in Codex.*

| Skill | Source | Description |
|-------|--------|-------------|
| [docx](plugins/indonesia-document-processing/skills/docx/) | Anthropic Skills | Create, edit, analyze Word docs with tracked changes, comments, formatting |
| [pdf](plugins/indonesia-document-processing/skills/pdf/) | Anthropic Skills | Extract text, tables, metadata, merge & annotate PDFs |
| [pptx](plugins/indonesia-document-processing/skills/pptx/) | Anthropic Skills | Read, generate, and adjust slides, layouts, templates |
| [xlsx](plugins/indonesia-document-processing/skills/xlsx/) | Anthropic Skills | Spreadsheet manipulation: formulas, charts, data transformations |

## Folder Structure

```
indonesia-corporate-skills/
├── .agents/plugins/marketplace.json       # Public Codex marketplace
├── plugins/
│   ├── indonesia-meta/skills/                              # Meta tools
│   ├── indonesia-executive-leadership/skills/              # 12 skills
│   ├── strategic-planning/SKILL.md
│   ├── board-meeting-prep/SKILL.md
│   └── ...
│   ├── indonesia-finance-accounting/skills/                # 43 skills
│   ├── dcf-model/SKILL.md
│   ├── 3-statements/SKILL.md
│   └── ...
│   ├── indonesia-human-resources/skills/                   # 9 skills
│   ├── indonesia-marketing/skills/                         # 15 skills
│   ├── indonesia-sales/skills/                             # 16 skills
│   ├── indonesia-legal-compliance/skills/                  # 7 skills
│   ├── indonesia-operations/skills/                        # 11 skills
│   ├── indonesia-it-engineering/skills/                    # 14 skills
│   ├── indonesia-product-management/skills/                # 10 skills
│   ├── indonesia-data-analytics/skills/                    # 9 skills
│   ├── indonesia-customer-success/skills/                  # 10 skills
│   ├── indonesia-procurement-supply-chain/skills/          # 6 skills
│   └── indonesia-document-processing/skills/               # 4 skills
├── docs/codex-openai-infrastructure.md                     # Integration guidance
├── scripts/validate_collection.py                          # Repository validator
├── INDEX.md                                                # Full inventory with sources
├── LICENSE
└── README.md
```

Each skill folder contains a `SKILL.md` with:
- **YAML frontmatter** — name and trigger description
- **Detailed instructions** — step-by-step workflows
- **Templates & examples** — ready-to-use formats
- **Best practices** — domain-specific guidance

## Contributing

Contributions welcome! To add a skill:

1. **Fork** this repo
2. **Create** a new folder under `plugins/<role-plugin>/skills/`
3. **Add** a `SKILL.md` following the format below
4. **Submit** a PR with a description of what the skill does

### Skill Template

```markdown
---
name: my-skill-name
description: "When and why to use this skill. Be specific about triggers."
---

# Skill Title

## Overview
What this skill does and when to use it.

## Workflow
Step-by-step instructions for Codex to follow.

## Templates
Ready-to-use output templates.

## Best Practices
Domain-specific guidance and edge cases.
```

### Quality Checklist

- [ ] Skill is based on a real corporate use case
- [ ] No duplicate of an existing skill
- [ ] Follows the `SKILL.md` format with YAML frontmatter
- [ ] Frontmatter `name` exactly matches the skill folder name
- [ ] Includes clear instructions, not just a description
- [ ] Placed in the correct role directory
- [ ] `python3 scripts/validate_collection.py` passes

## Resources

### Official Documentation

- [Build Codex Skills](https://developers.openai.com/plugins/build/skills) — Skill structure and authoring
- [Build Codex Plugins](https://developers.openai.com/plugins/build/plugins) — Packaging and marketplace distribution
- [MCP Server Concepts](https://developers.openai.com/plugins/concepts/mcp-server) — Live tools, data, authentication, and actions
- [Codex Non-interactive Mode](https://learn.chatgpt.com/docs/non-interactive-mode) — Automation with `codex exec`
- [Upstream Anthropic Skills](https://github.com/anthropics/skills) — Attribution source for adapted skills

## License

This repository is licensed under the [MIT License](LICENSE).

Individual skills sourced from external repositories may carry their own licenses — check each skill's source for details.

---

<p align="center">
  <sub>Built with Codex &mdash; Curated for the corporate world</sub>
  <br />
  <sub>If this collection helps your team, consider giving it a <strong>star</strong> — it helps others find it too.</sub>
</p>
