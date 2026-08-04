---
name: financial-plan
description: Build comprehensive personal financial plans covering goals, cash flow, investments, protection, retirement, tax assumptions, and actions.
---

## Default Operating Context — Indonesia

Unless the user explicitly specifies a different country, market, legal jurisdiction, currency, language, or audience, apply Indonesia as the default operating context.

- Treat the organization, customers, operations, and relevant regulations as Indonesian.
- Produce deliverables in Bahasa Indonesia unless the user requests another language or the intended audience clearly requires one.
- Use Indonesian conventions when relevant: IDR/Rupiah, metric units, and explicitly stated WIB, WITA, or WIT time zones.
- Use authoritative Indonesian sources for time-sensitive regulatory, tax, market, labor, privacy, and public-sector facts. Do not invent Indonesian legal or policy requirements.
- Preserve an explicitly stated non-Indonesian context. For cross-border work, distinguish Indonesian requirements from the other jurisdiction's requirements.
- Treat country-specific references remaining elsewhere in this skill as examples, not defaults. Replace them with the relevant Indonesian counterpart unless the user explicitly asks for that foreign jurisdiction.

### Indonesia Finance and Tax Safeguards

- Use IDR as the default reporting currency and state any exchange-rate date and source when another currency is needed.
- Apply Indonesian reporting, capital-market, banking, tax, and statistical context only after verifying the relevant current primary source, such as PSAK/ISAK, OJK, BEI, Bank Indonesia, BPS, or DJP.
- Separate analysis from regulated investment, tax, or accounting advice, and state material assumptions.


# Financial Plan

description: Build or update a comprehensive financial plan covering retirement projections, education funding, estate planning, and cash flow analysis. Use for new client onboarding, annual plan reviews, or scenario modeling. Triggers on "financial plan", "retirement plan", "can I retire", "education funding", "estate plan", "cash flow analysis", or "plan update".

## Workflow

### Step 1: Client Profile

Gather or confirm:
- **Demographics**: Age, spouse age, dependents, life expectancy assumptions
- **Employment**: Current income, expected raises, retirement age target
- **Accounts**: All investment accounts with balances and asset allocation
- **Income sources**: Salary, bonuses, rental income, Social Security estimates, pensions
- **Expenses**: Current annual spending, expected changes (mortgage payoff, kids' independence)
- **Liabilities**: Mortgage, student loans, other debt
- **Insurance**: Life, disability, LTC, health
- **Estate**: Wills, trusts, beneficiary designations, gifting strategy

### Step 2: Cash Flow Analysis

Build annual cash flow projections:

| Year | Age | Gross Income | Taxes | Living Expenses | Savings | Net Cash Flow |
|------|-----|-------------|-------|-----------------|---------|--------------|
| | | | | | | |

Key inputs:
- Inflation rate assumption (typically 2.5-3%)
- Tax rate (marginal and effective)
- Savings rate and where savings are directed (pre-tax, Roth, taxable)

### Step 3: Retirement Projections

**Accumulation Phase:**
- Current portfolio value
- Annual contributions (401k, IRA, taxable)
- Expected return by asset class
- Monte Carlo simulation: probability of success at various spending levels

**Distribution Phase:**
- Required annual spending in retirement (today's dollars → inflation-adjusted)
- Social Security start age and benefit
- Pension income (if any)
- Portfolio withdrawal rate and sequence
- Required Minimum Distributions (RMDs)

**Key Output:**
- Projected portfolio value at retirement
- Sustainable withdrawal rate
- Probability of not running out of money (target >85%)
- "What if" scenarios: retire early, market downturn, higher spending

### Step 4: Goal-Specific Analysis

#### Education Funding
- Children's ages and target college start
- Current 529 balances
- Target funding level (public vs. private, 4-year vs. graduate)
- Required monthly savings to reach goal
- Financial aid considerations

#### Estate Planning
- Current estate value and projected growth
- Estate tax exposure (federal and state)
- Trust structures in place
- Gifting strategy (annual exclusion, lifetime exemption usage)
- Charitable giving plans
- Beneficiary review

#### Risk Management
- Life insurance needs analysis (income replacement, debt payoff, education funding)
- Disability insurance adequacy
- Long-term care planning
- Umbrella liability coverage

### Step 5: Scenario Modeling

Run key scenarios:

| Scenario | Probability of Success | Portfolio at 90 | Notes |
|----------|----------------------|-----------------|-------|
| Base case | | | |
| Retire 2 years early | | | |
| 20% market drop in Year 1 | | | |
| Higher spending (+20%) | | | |
| One spouse lives to 95 | | | |
| Long-term care event | | | |

### Step 6: Recommendations

Prioritized action items:
1. Savings rate changes
2. Asset allocation adjustments
3. Tax optimization (Roth conversions, tax-loss harvesting, asset location)
4. Insurance gaps to fill
5. Estate document updates
6. Beneficiary designation review

### Step 7: Output

- Financial plan document (Word/PDF, 15-25 pages)
- Cash flow projection spreadsheet (Excel)
- Retirement projection charts
- Goal funding analysis
- Scenario comparison table
- Action item checklist

## Important Notes

- Financial plans are living documents — review and update annually or after major life events
- Be conservative with return assumptions — overestimating returns gives false confidence
- Tax planning is as important as investment returns — model tax implications of every recommendation
- Social Security timing is a major lever — model start ages of 62, 67, and 70
- Always stress-test the plan — a plan that only works in the base case isn't a good plan
- Compliance: ensure recommendations align with suitability/fiduciary standards
