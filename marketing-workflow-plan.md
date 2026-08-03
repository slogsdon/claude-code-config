# Marketing Workflow Plan

A reusable procedure for running the `marketing-skills` plugin (Corey Haines,
v2.10.0, 49 skills) against any project, structured as three phases:
Foundation → Base → Expansion.

**Source of the skills:** `~/.claude/plugins/marketplaces/marketingskills/skills/`
**Invocation:** every skill is model-invoked from natural language, or explicitly
as `/<skill-name>` (e.g. `/cro`). If the slash name collides with another plugin,
namespace it: `/marketing-skills:cro`.

**The one hard dependency:** `product-marketing` writes `.agents/product-marketing.md`
in the project repo. Every other skill reads it first. Run it before anything else,
and never let a downstream skill run against a stale version of it.

---

## 1. Skill inventory

49 skills. Grouped by what they actually produce, not by the plugin's own categories.

### Foundation / context

| Skill | What it does |
|---|---|
| `product-marketing` | The keystone. Interviews you (or auto-drafts from the repo) across 12 sections — overview, ICP, personas, pains, competitors, differentiation, objections, JTBD switching forces, verbatim customer language, brand voice, proof points, goals — and writes `.agents/product-marketing.md` with a version + changelog. Every other skill reads this file. |
| `marketing-plan` | fCMO-level 12-month plan. Three phases (INIT research/intake → REVIEW 13 sections interactively → FINALIZE). Scores current state against an embedded 17-section rubric, sequences a 90-day roadmap and 12-month outlook, maps which skills + MCP integrations execute each move, cross-references 139 tactics. Outputs `~/marketing-plans/{slug}/final_plan.md`, ~8–12k words. Resumable via `progress.md`. |
| `customer-research` | Two modes: analyze existing assets (transcripts, tickets, surveys, reviews) or go find research in "digital watering holes" (Reddit, G2, forums). Outputs ranked themes and personas built from verbatim language. |
| `marketing-council` | Simulated advisory board — Godin, Ogilvy, Schwartz, Dunford, Sutherland, Hormozi, Sharp et al. Each gives their take through their documented framework, surfaces disagreements, chair synthesizes. Use at decision gates, not for execution. |
| `marketing-ideas` | 139-idea library, filterable by stage, budget, timeline, use case. The unstick tool. |
| `marketing-psychology` | Mental models + behavioral science (first principles, JTBD, inversion, biases, persuasion). A lens, not a deliverable. |
| `offers` | Offer construction — value equation, bonus stacking, guarantees, risk reversal, scarcity, naming, payment structure. Strongest for services/courses/high-ticket; for self-serve SaaS `pricing` does more work. |

### Research on competitors

| Skill | What it does |
|---|---|
| `competitor-profiling` | Input: competitor URLs. Scrapes (Firecrawl) + pulls SEO/market data (DataForSEO), synthesizes structured profile docs — positioning, features, pricing, social proof, SEO strategy, strengths/weaknesses. |
| `competitors` | Turns profiles into pages. Four formats: `[Competitor] alternative` (singular), `[Competitor] alternatives` (plural), `You vs [Competitor]`, `[A] vs [B]`. Centralized competitor data architecture so facts update once. |

### Copy

| Skill | What it does |
|---|---|
| `copywriting` | New copy for any marketing page — homepage, landing, pricing, feature, about. Above-the-fold framework, section structure, CTA guidelines, page-specific guidance. |
| `copy-editing` | Improves copy you already have. Seven Sweeps (clarity, voice, so-what, prove-it, specificity, emotion, zero-risk) plus an expert-panel scoring pass. Also handles content refresh of outdated pages. |
| `cold-email` | B2B cold outreach + multi-touch follow-up sequences. Subject lines, openers, personalization, one-ask CTAs. |
| `emails` | Lifecycle/automated flows — welcome, nurture, onboarding, re-engagement, win-back, billing, usage, campaign broadcasts. Sequence length, timing, subject strategy. |
| `sms` | SMS/MMS flows with the compliance layer front-loaded (TCPA, A2P 10DLC, GDPR, CASL). |
| `social` | Social content, content pillars, hook formulas, repurposing system, calendar, short-form video scripts, social listening/engagement triage. |
| `image` | Marketing image creation — model comparison (Flux, Ideogram, Recraft, GPT Image…), design-tool routing, blog heroes, social graphics, mockups, OG images, optimization. |
| `video` | Programmatic (Hyperframes, Remotion) and generative video, AI avatars, demo/explainer workflows, repurposing. |

### Conversion

| Skill | What it does |
|---|---|
| `cro` | Page and form teardown across 7 dimensions (value prop, headline, CTA, hierarchy, trust, objections, friction). Outputs quick wins / high-impact changes / test ideas / copy alternatives. Page-specific frameworks for homepage, landing, pricing, feature, blog. |
| `signup` | Registration and trial-activation flows — field-by-field, single vs multi-step, trust and friction, mobile, post-submit. |
| `onboarding` | Post-signup activation, aha moment, time-to-value, checklists, empty states, stalled-user recovery. |
| `popups` | Modals, overlays, slide-ins, banners. Trigger strategy, types, design rules. |
| `paywalls` | In-app upgrade moments — feature gates, usage limits, trial expiration, timing/frequency rules. |
| `pricing` | Pricing, packaging, monetization. Three axes, value metrics, tier structure, Van Westendorp / MaxDiff research, price increases, pricing-page best practices, and a pricing-page audit that checks AI-readability. |

### SEO & discovery

| Skill | What it does |
|---|---|
| `seo-audit` | Technical + on-page audit: crawlability, indexation, CWV, mobile, URL structure, titles/meta/headings, internal linking, keyword targeting. Also carries the **International SEO** section (hreflang, multilingual canonicalization, locale URL structure, international sitemaps). |
| `ai-seo` | AEO/GEO/LLMO. AI-visibility audit (check answers for key queries, citation patterns, extractability, bot access), then Structure / Authority / Presence pillars, llms.txt and machine-readable files. |
| `programmatic-seo` | Pages at scale. 12 playbooks, keyword-pattern research, data requirements, template design, internal linking architecture, indexation strategy, pre-launch quality checks. |
| `content-strategy` | What to write. Searchable vs shareable, content pillars and topic clusters, keyword research by buyer stage, ideation sources. |
| `site-architecture` | Page hierarchy, navigation, URL structure, breadcrumbs, internal linking. Outputs ASCII trees and Mermaid visual sitemaps. |
| `schema` | JSON-LD structured data — types, multi-type pages, validation, framework-specific implementation. |
| `aso` | App Store / Google Play listing audit, scored by dimension with competitor comparison. |
| `directory-submissions` | Tiered directory + review-site campaign, Product Hunt deep dive, G2/Capterra "10-in-30" reviews protocol, and the destination-page strategy the backlinks should point at. |

### Paid & measurement

| Skill | What it does |
|---|---|
| `ads` | Campaign strategy — platform selection, account structure, naming, budget allocation, audience targeting, kill criteria, modern Meta/Andromeda playbook. |
| `ad-creative` | Creative at volume. Four modes: generate from scratch, iterate from performance data, scaled grounded static batches, creative strategy loop. Per-platform specs for Google/Meta/LinkedIn/TikTok/X. |
| `analytics` | Tracking plans, event naming, essential events, GA4 + GTM implementation, UTM strategy. |
| `attribution` | Which marketing actually drives revenue. Model interpretation, three measurement paradigms, reconciling conflicting tools, self-reported attribution, plus first-party identity-graph instrumentation. |
| `ab-testing` | Hypothesis framework, test types, sample size, primary/secondary/guardrail metrics, variant design, traffic allocation, client vs server implementation. |

### Sales, revenue, growth loops

| Skill | What it does |
|---|---|
| `sales-enablement` | Sales decks (10–12 slide framework), one-pagers, objection-handling docs, ROI calculators, demo scripts and talk tracks. |
| `revops` | Lead lifecycle, MQL/SQL definitions, handoff SLAs, lead scoring, routing, speed-to-lead, pipeline stages, CRM automations. |
| `prospecting` | List building and qualification across B2B SaaS / general B2B / local SMB branches. ICP → discovery → qualify → score → lead sheet, with compliance guardrails. |
| `launch` | ORB framework (owned/rented/borrowed), five-phase launch ladder (internal → alpha → beta → early access → full), Product Hunt strategy, post-launch momentum, ongoing announcement prioritization. |
| `public-relations` | Earned media — press page and media kit, journalist finding, pitch quality bar, newsjacking, HARO/Qwoted responses. |
| `co-marketing` | Partner identification (audience overlap, scoring), campaign types, outreach, agreement structure, measurement. |
| `influencer-marketing` | Creator/ambassador partnerships — sourcing, vetting, deal structure, FTC disclosure, briefs, ROI. |
| `referrals` | Referral and affiliate programs — trigger moments, share mechanics, incentive structures, optimization. |
| `community-marketing` | Community strategy, platform selection, flywheel, ambassador programs, community-led support. |
| `lead-magnets` | Gated content planning — types by buyer stage, gating strategy, landing page + delivery, promotion. |
| `free-tools` | Engineering-as-marketing. Ideation from pain points, validation, gating, SEO/link strategy, build-vs-buy, MVP scope, evaluation scorecard. |
| `churn-prevention` | Cancel flows, exit surveys, dynamic save offers, churn prediction/health scores, dunning and payment recovery. |
| `marketing-loops` | Turns any of the above into a recurring, scheduled agent workflow (weekly ad-fatigue check, content refresh loop, ranking-drop alert). Includes a cadence rule and a when-NOT-to-loop section. |

---

## 2. Phase-by-phase workflow

Sequence within each item is top-to-bottom. Every skill assumes
`.agents/product-marketing.md` exists — Phase 1 item 2 creates it, so the audit
(item 1) is deliberately the only thing that runs before it.

### PHASE 1 — FOUNDATION

#### 1.1 Audit — full product marketing review, diagnostic score, roadmap

| Order | Skill | Invocation | Output |
|---|---|---|---|
| 1 | `marketing-plan` (INIT only) | `/marketing-plan {slug}` — stop after Phase 1 INIT | `~/marketing-plans/{slug}/research.md` + 17-section rubric scored 0–5 |
| 2 | `seo-audit` | "Run an SEO audit on {domain}" | Technical + on-page findings, prioritized |
| 3 | `ai-seo` (audit portion) | "Audit our AI visibility for {queries}" | Citation patterns, extractability, bot access |
| 4 | `cro` | "Tear down {url} for conversions" | Quick wins / high-impact / test ideas per page |
| 5 | `pricing` (audit portion) | "Audit our pricing page" | Pricing-page teardown incl. AI-readability |
| 6 | `competitor-profiling` | "Profile these competitors: {urls}" | One structured profile doc per competitor |
| 7 | `aso` — only if there's a mobile app | "Audit our App Store listing {url}" | Scored listing audit |

The diagnostic score and roadmap both come from `marketing-plan`: §3 (current
state, rubric-scored), §9 (90-day roadmap, AARRR-tagged, owner-assigned), §10
(12-month outlook). Feed the audits from steps 2–7 into INIT as materials so §3
scores from evidence rather than impressions.

> **Ordering note:** `marketing-plan`'s own instructions say run `product-marketing`
> first. That is correct for the *plan*, not for the *audit* — the audit's job is
> to observe the current state before you rewrite the positioning. Run INIT to
> collect and score, pause, do 1.2, then resume REVIEW.

#### 1.2 Positioning — worksheets, strategy call, source-of-truth document

| Order | Skill | Invocation | Output |
|---|---|---|---|
| 1 | `customer-research` | "Analyze these transcripts / go find research on {ICP}" | Ranked themes + personas in verbatim language |
| 2 | `competitor-profiling` | (reuse Phase 1.1 output) | Competitive landscape input |
| 3 | `product-marketing` | `/product-marketing` — choose auto-draft from codebase | **`.agents/product-marketing.md` v1** |
| 4 | `marketing-council` | "Seat the council on our positioning: {one-liner}" | Dunford/Godin/Schwartz critique + synthesis |
| 5 | `product-marketing` | `/product-marketing` again, apply council notes | `.agents/product-marketing.md` v2 + changelog entry |

- **Worksheets:** the 12 sections in `product-marketing` *are* the worksheet. Run
  it in "start from scratch" mode when you want the interview; "auto-draft" mode
  when a repo/site already exists and you want a strawman to correct.
- **Strategy call:** `marketing-council` is the closest analogue — it is a
  structured multi-perspective critique, not a live facilitated session.
  **Partial / human-in-the-loop.**
- **Source of truth:** `.agents/product-marketing.md`. Bump the version and
  changelog on every substantive change; downstream skills silently generate
  against whatever is in there.

#### 1.3 Branding — workshop, creative direction, core brand assets

**Mostly manual / no skill yet.** The marketing plugin has no brand-identity skill.

| Need | Coverage |
|---|---|
| Brand voice + personality | ✅ `product-marketing` §10 (Brand Voice) — tone, style, 3–5 personality adjectives |
| Creative direction / mood / hard-NOs | ❌ *no marketing skill.* **Bridge:** `skills-design:design-plan` produces a `DESIGN-PLAN.md` (visual direction, voice, audience, hard NOs, mood refs) |
| Design tokens + component system | ❌ *no marketing skill.* **Bridge:** `skills-design:design-system` |
| Logo, palette, type selection | ❌ **manual / no skill yet** — needs a human designer or a brand-identity skill that runs a workshop questionnaire → 3 directions → token set |
| Applied brand assets (social, banners, OG) | ⚠️ `image` covers generation + optimization once direction exists; `skills-design:design-*` covers pixel-exact artifacts |

#### 1.4 Home Page Revamp — new copy, design, web development

| Order | Skill | Invocation | Output |
|---|---|---|---|
| 1 | `site-architecture` | "Map the site hierarchy and nav for {domain}" | ASCII tree + Mermaid sitemap, URL scheme |
| 2 | `cro` | (reuse 1.1 teardown of the current homepage) | Ranked problems to solve |
| 3 | `copywriting` | "Write new homepage copy" | Above-fold + section-by-section copy |
| 4 | `copy-editing` | "Run the seven sweeps on this homepage draft" | Tightened copy + expert-panel score |
| 5 | `schema` | "Add Organization + FAQ schema to the homepage" | JSON-LD block |
| 6 | *design + build* | ❌ **manual / no skill yet** | **Bridge:** `skills-design:design-landing-page`, then `agent-skills:frontend-ui-engineering` for the build |

Shane-specific: run `skills-writing:humanize` after `copy-editing` on anything
published under his own voice.

---

### PHASE 2 — BASE

#### 2.1 Sales Pages — feature, industry, solutions pages

| Order | Skill | Invocation |
|---|---|---|
| 1 | `content-strategy` | "Which feature/industry/solution pages should exist?" |
| 2 | `site-architecture` | "Where do these pages live and how do they interlink?" |
| 3 | `copywriting` | "Write the {feature\|industry\|solution} page for {X}" |
| 4 | `programmatic-seo` | *only if* ≥15 near-identical pages — template + data model instead of hand-writing |
| 5 | `copy-editing` → `schema` | Polish, then structured data |

Rule: hand-write until the pages start rhyming. The moment page 8 is page 3 with
a different noun, stop and switch to `programmatic-seo` — it enforces
unique-value-per-page checks that prevent a thin-content penalty.

#### 2.2 Conversion Pages — pricing, signup, demo

| Page | Skill order |
|---|---|
| Pricing | `pricing` (tiers, value metric, packaging) → `copywriting` → `cro` (pricing-page framework) → `schema` |
| Signup | `signup` (field-by-field, step structure, friction) → `cro` (form optimization) → `analytics` (instrument the funnel) |
| Demo | `copywriting` + `cro` — ⚠️ **no dedicated demo-page skill.** Pair with `sales-enablement` (demo script) and `revops` (routing + speed-to-lead on the submitted form) so the page and the follow-through match |

#### 2.3 Competitor Comparison Pages

| Order | Skill | Invocation |
|---|---|---|
| 1 | `competitor-profiling` | "Profile {urls}" → structured profile docs (refresh if Phase 1 ones are stale) |
| 2 | `competitors` | "Create a `{Us} vs {Them}` page" / "`{Them} alternatives`" — pick from the 4 formats |
| 3 | `site-architecture` | Slot `/vs/` and `/alternatives/` into the URL scheme |
| 4 | `schema` | FAQPage + comparison markup |
| 5 | `directory-submissions` | These pages are the destination the directory backlinks point at — sequence them **before** submitting |

`competitors` insists on a centralized competitor data file so a pricing change
updates every page at once. Honor that — it is the difference between 6 pages and
6 pages that rot.

#### 2.4 Sales Collateral

| Asset | Skill | Note |
|---|---|---|
| Sales deck / pitch deck | `sales-enablement` | 10–12 slide framework, customized by buyer type |
| One-pager / leave-behind | `sales-enablement` | |
| Objection handling | `sales-enablement` + `product-marketing` §7 | Objections already captured in the context doc |
| ROI calculator | `sales-enablement` | Design + implementation options |
| Battle cards | `competitors` + `competitor-profiling` | Sales-facing variant of the comparison research |
| SDR templates | `cold-email` | Subject lines, openers, multi-touch sequences |
| Prospect lists the SDRs work | `prospecting` | ICP → discovery → qualify → score → lead sheet |
| Lead routing + SLA behind it all | `revops` | MQL/SQL definitions, scoring, speed-to-lead |
| **Case studies** | ⚠️ **partial** | No dedicated skill. `customer-research` gets the interview material, `copywriting` writes it, `sales-enablement` formats it. A proper case-study skill (interview guide → metric extraction → narrative → design) **would need to be built.** |

#### 2.5 Email Marketing

| Need | Skill |
|---|---|
| Automations (welcome, nurture, onboarding) | `emails` |
| Broadcasts / campaign sends | `emails` (Campaign Emails section) |
| Behavioral triggers | `emails` + `analytics` (the events that fire them) + `onboarding` (in-app/email coordination) |
| Re-engagement / win-back | `emails` + `churn-prevention` (post-cancel win-back, dunning) |
| List growth | `popups`, `lead-magnets` |
| Cold outbound (separate program) | `cold-email` |
| SMS as a parallel channel | `sms` — only if the compliance work is real |

---

### PHASE 3 — EXPANSION

#### 3.1 CRO & A/B Testing

`analytics` (tracking must exist first) → `cro` (generate the hypotheses) →
`ab-testing` (design the test: hypothesis, sample size, primary/guardrail metrics)
→ `attribution` (when tools disagree about what won) → `copy-editing` /
`marketing-psychology` (variant generation).

Gate: `ab-testing` will tell you when you lack traffic for significance. Below
that threshold, run `cro` changes as straight ships, not as tests.

#### 3.2 GTM / Launches / Campaigns

`launch` (ORB framework + 5-phase ladder + PH strategy) → `directory-submissions`
(PH deep dive, tiered directories, G2 10-in-30) → `public-relations` (press page,
media kit, pitches, newsjacking) → `social` (launch-day content) → `co-marketing`
(partner amplification) → `offers` (if the launch carries a time-boxed offer) →
`image` / `video` (assets).

Seasonal/campaign pages: `copywriting` + `cro`, slotted via `site-architecture`.

#### 3.3 Ads

`ads` (platform selection, structure, budget, targeting) → `ad-creative` (angles →
variations → spec validation → upload-ready batches) → `cro` (dedicated landing
pages) → `ab-testing` (click-testing as message validation — cheapest way to test
positioning claims before rewriting the site) → `analytics` + `attribution`
(measurement) → `image` / `video` (creative production).

Message validation is the highest-leverage use here: run `ad-creative` angles as
cheap click tests, then feed the winner back into `product-marketing`.

#### 3.4 SEO Content

`content-strategy` (pillars, clusters, buyer-stage keyword research — MoFu/BoFu
sits at Consideration + Decision) → `copywriting` → `copy-editing` →
`programmatic-seo` (scaled pages) → `schema` → `ai-seo` (AEO layer) →
`seo-audit` (recurring health check) → `site-architecture` (internal linking).

**Link building:** ⚠️ **partial.** `directory-submissions` covers directory and
review-site links, `public-relations` covers earned/digital-PR links,
`co-marketing` and `free-tools` cover link-earning assets. There is **no
dedicated outreach link-building skill** (prospect → pitch → placement → track).
That would need building.

#### 3.5 Internationalization

| Need | Coverage |
|---|---|
| hreflang, multilingual canonicalization, locale URL structure, international sitemaps, content quality across locales | ✅ `seo-audit` → International SEO & Localization section |
| Multi-language site architecture | ⚠️ `site-architecture` handles hierarchy/URLs generically, not locale-aware IA |
| Translation / transcreation workflow | ❌ **manual / no skill yet** — needs a skill covering translation-vendor vs MT+human-edit routing, glossary/termbase from `product-marketing` §9, and per-locale voice adaptation |
| Localized payments (currency, methods, tax) | ❌ **manual / no skill yet** — engineering + finance, no marketing-skill coverage. `pricing` covers tier logic but not per-market price localization |

#### 3.6 Lead Magnets + Free Tools

`free-tools` (ideation from pain points → validation → build-vs-buy → MVP scope →
evaluation scorecard) for calculators, graders, quizzes, microsites.
`lead-magnets` (type by buyer stage → gating strategy → landing page → delivery →
thank-you page) for downloadables.
Then `popups` (capture), `copywriting` (the landing page), `emails` (the sequence
after capture), `programmatic-seo` (if the tool spawns result pages).

#### Cross-cutting, all phases

- `marketing-loops` — once a phase-3 motion is working, convert it to a scheduled
  recurring loop (ad-fatigue check, content refresh, ranking-drop alert, churn watch).
- `marketing-council` — seat it at every phase gate (see §4).
- `marketing-ideas` — when a phase item stalls, pull from the 139.
- `revops`, `onboarding`, `paywalls`, `churn-prevention`, `referrals`,
  `community-marketing`, `influencer-marketing`, `aso` — these sit **outside** the
  three-phase framework (they're Activation/Retention/Referral in AARRR terms).
  `marketing-plan` §5–§7 is where they get sequenced. Don't lose them just because
  the framework is acquisition-shaped.

---

## 3. Project intake checklist

Gather before Phase 1. Anything unknown goes on an explicit open-questions list —
`marketing-plan` §13 has a slot for exactly this. Do not guess and proceed.

**Product**
- [ ] Product name, one-liner, URL, repo path
- [ ] What it does, in 2–3 sentences a non-user would understand
- [ ] Product category — the "shelf" buyers search on
- [ ] Product type (self-serve SaaS / sales-led B2B / marketplace / dev tool / app / hardware) — this changes the whole plan shape
- [ ] Business model + current pricing tiers, including any hidden/grandfathered tiers
- [ ] Stage: pre-launch / beta / GA. If beta, the GA date and what gates it

**Audience**
- [ ] Target company profile (industry, size, stage) and target roles
- [ ] Buying committee: user, champion, decision maker, financial buyer, technical influencer
- [ ] Primary use case + 2–3 jobs-to-be-done
- [ ] Anti-persona — who is explicitly not a fit
- [ ] Verbatim customer language (support tickets, calls, reviews, community posts)

**Competition**
- [ ] Direct competitors (same solution, same problem) — URLs
- [ ] Secondary (different solution, same problem) and indirect (conflicting approach)
- [ ] What they charge, and where each falls short
- [ ] Any competitor claims that are **not** defensible for you to make

**Current assets**
- [ ] Existing site pages, by URL and purpose
- [ ] Existing copy, brand guide, design tokens, logo files
- [ ] Existing content: blog, docs, case studies, decks, lead magnets
- [ ] Existing email flows and the ESP they run on
- [ ] `.agents/product-marketing.md` — exists? what version? how stale?

**Funnel state**
- [ ] Traffic volume + sources
- [ ] Signup / trial / demo conversion rates
- [ ] Activation rate and the aha-moment definition
- [ ] Churn rate (voluntary and involuntary)
- [ ] **Blended CAC** — including salaries, tools, retainers, not just ad spend
- [ ] ARPC, retention rate, LTV, current ARR/MRR and growth phase

**Operations**
- [ ] Monthly marketing budget, by line
- [ ] Who touches marketing and what each owns
- [ ] Funding state, runway, next round timing and what it unlocks
- [ ] Tooling wired: analytics, ESP, CRM, billing, ad accounts, MCP integrations
- [ ] What's already been shipped that a plan must acknowledge
- [ ] What's drafted-but-not-shipped, and what blocks each
- [ ] Compliance constraints (TCPA/GDPR/CASL if email or SMS; platform ToS if scraping)

**Constraints and taste**
- [ ] Brand voice rules and banned vocabulary
- [ ] Claims/statistics that are off-limits (see LeadSurface's do-not-publish list for the pattern)
- [ ] Design hard-NOs
- [ ] Founder's read: most important thing to fix this quarter, most important thing to ignore

---

## 4. Phase gate criteria

A gate is a stop, not a checkpoint you note in passing. Run `marketing-council`
on the gate question before declaring it passed.

### Gate 0 → Phase 1
- [ ] Intake checklist complete, or every gap explicitly listed as an open question
- [ ] Repo/site access confirmed; you can read what actually ships today

### Gate 1 → Phase 2 (Foundation complete)
- [ ] **`.agents/product-marketing.md` exists, is at v2 or later, and is human-approved.** No sales page, comparison page, or email gets written before this. Everything downstream generates against it; approving it late means rewriting everything downstream.
- [ ] Category claim is settled — one sentence, one shelf. If the category is still contested, Phase 2 pages will contradict each other.
- [ ] Audit scored: `marketing-plan` §3 rubric complete with evidence attached, not vibes
- [ ] 90-day roadmap has **owners**, not just actions
- [ ] Brand voice is written down and testable ("words to use / words to avoid" populated)
- [ ] Homepage is live with the new positioning. The homepage is the control; every Phase 2 page inherits its claims, so shipping Phase 2 against an old homepage guarantees inconsistency.
- [ ] Analytics baseline captured — you cannot prove Phase 2 worked without the before

**Do not pass this gate on a partial positioning doc.** The specific failure mode:
sales pages written against a draft positioning, then a repositioning in month 3,
then 14 pages of contradictory copy nobody has budget to rewrite.

### Gate 2 → Phase 3 (Base complete)
- [ ] Conversion pages live and instrumented — pricing, signup, demo each firing tracked events
- [ ] At least one full lifecycle email sequence live and sending
- [ ] Comparison pages live for the top 3 competitors, with a centralized data file
- [ ] Sales collateral exists and sales has actually used it (or: there is no sales team, stated explicitly)
- [ ] Conversion baseline measured for ≥4 weeks. Phase 3 is optimization; optimizing against a baseline you don't have is guessing.
- [ ] Traffic sufficient for `ab-testing`'s sample-size math — if not, Phase 3.1 becomes "ship CRO changes directly" and A/B testing waits
- [ ] Attribution can answer "where did this signup come from" for ≥70% of signups. Below that, ad spend in 3.3 is unmeasurable.

### Within Phase 3 — sub-gates
- [ ] **Ads:** don't spend until landing pages exist, conversion tracking fires, and CAC target is set from unit economics
- [ ] **SEO content:** don't scale with `programmatic-seo` until a hand-written pilot cluster ranks
- [ ] **Internationalization:** don't localize until one locale is profitable and the translation + payment paths are actually solved (both are outside the plugin)
- [ ] **Free tools:** don't build until `free-tools`' evaluation scorecard clears the build cost

### Continuous
- [ ] Any repositioning bumps `.agents/product-marketing.md` and triggers a review of every page written against the old version — `copy-editing` in refresh mode
- [ ] Every recurring motion gets converted to a `marketing-loops` loop or explicitly dropped

---

## 5. Sample run — LeadSurface

> **Assumption flag, resolve before Gate 1.** The brief describes LeadSurface as
> "B2B signal-detection SaaS for payment companies." The vault record
> (`Knowledge/Projects/LeadSurface/LeadSurface — Codebase Overview.md`, 2026-07-08)
> describes a multi-tenant market-signal intelligence SaaS ingesting HN, Reddit,
> GitHub, Stack Exchange, Dev.to, Product Hunt, Lobsters, GitHub Discussions and
> Discourse — a developer/founder-community shape, and the ICP-expansion research
> clipping explores non-tech SMB owners. Payments-vertical ICP and
> dev-community ingest sources are two different positioning claims. **This is
> exactly the kind of contradiction Gate 1 exists to catch.** The run below is
> written against the vault-verified product with the payments ICP treated as a
> hypothesis to confirm in 1.2.

### Intake, filled

| Field | Value |
|---|---|
| Product | LeadSurface (infra IDs remain `lede`; formerly signalbloom) |
| One-liner | Watches public developer and founder communities for buying-intent conversations, classifies them, and delivers them as leads |
| Category | Signal-based selling / intent data — the contested shelf; see 1.2 |
| Type | Multi-tenant self-serve B2B SaaS |
| Pricing tiers | `starter` / `growth` / `enterprise`, plus hidden invite-only `founder` (grandfather tier, **not** on the public pricing page) |
| Mechanism | Hourly ingest → `events` → LLM classification (LiteLLM over Tailscale) → `/feed` + daily email digest per tenant |
| Sources | HN, Reddit, GitHub, Stack Exchange, Dev.to, Product Hunt, Lobsters, GitHub Discussions, Discourse |
| Differentiators (verified) | Multi-source ingest beyond Reddit-only tools; `engagementFactor` bounded as a multiplier on intent so viral praise never outranks a quiet switching post; retention as a soft read-window so plan upgrades restore history instantly; routing as a pure function |
| Direct competitors | Syften ($29.95/mo, already covers GitHub/StackExchange/Discourse/Lobsters/Dev.to), F5Bot (free tiers 10–500 keywords), Leadmore AI. GummySearch shut down — its former users are a switching audience |
| Secondary | Intent-data platforms (6sense et al.), manual founder hunting |
| Existing content | 8 answer-capsule drafts (wk2–wk11), written 2026-07-31, in `Knowledge/Projects/LeadSurface/Drafts/`, front matter valid, all still needing humanize + ms-style pass and a `publishStage` bump |
| Hard constraint | `Knowledge/leadsurface-content-do-not-publish.md` — a standing list of banned figures and framings. **Every copy-producing skill in this run must be handed that file as context.** |
| Open (blocking) | ICP (payments vs dev-community), CAC, current ARR/traffic/conversion baselines, funnel instrumentation state, budget |

### Phase 1

**1.1 Audit**
```
/marketing-plan leadsurface        # run INIT only, then pause
```
Materials to drop in `~/marketing-plans/leadsurface/materials/` before INIT: the
codebase overview note, the do-not-publish list, the 8 drafts, the 15 research
clippings, `docs/marketing/content-calendar.md`.

Then, in order:
- `seo-audit` on the public site
- `ai-seo` — the highest-value audit here, because LeadSurface's own buyers search
  in AI answers for "how do I find buying signals on Reddit"; the research corpus
  already documents how answer engines source community content
- `cro` on the homepage and pricing page
- `pricing` audit — must confirm the `founder` tier stays invisible on the public page
- `competitor-profiling` on Syften, F5Bot, Leadmore AI, and one intent-data platform

Expected §3 rubric weak spots, from what the vault already shows: no measured
funnel baseline, content written but unpublished, positioning unsettled.

**1.2 Positioning — the critical path for this project**
```
/product-marketing                 # auto-draft from /Users/shane/Code/leadsurface
```
Feed it: the codebase overview, the do-not-publish list, and the clipping
*"Signal-Based Selling — The Movement, the Benchmarks, and the Skepticism."*

Then resolve the ICP contradiction explicitly. Two candidate positions:
- **A — payments vertical:** "signal detection for payment companies." Narrow ICP,
  clearer messaging, but the ingest sources are developer communities, so the
  proof has to show payments-relevant signal actually surfacing there.
- **B — community-signal generalist:** "the multi-source alternative to
  Reddit-only lead tools." Matches the shipped product exactly, competes head-on
  with Syften on source coverage.

```
Seat the marketing council on: should LeadSurface position as a payments-vertical
signal tool or a multi-source community-signal generalist? Constraints: ingest is
HN/Reddit/GitHub/StackExchange/Discourse/Dev.to/PH/Lobsters; Syften covers the same
sources at $29.95/mo; GummySearch's shutdown left Reddit-only users stranded.
```
Dunford on category, Sharp on category-entry-point breadth, Hormozi on the offer
under each — that panel is the right seating for this question.

Then `/product-marketing` again → v2 with the decision and a changelog line naming
the repositioning.

**Positioning guardrails already established** (from the do-not-publish list — these
go straight into `.agents/product-marketing.md` §9 "words to avoid"):
- ❌ "Catch buyers before they've shortlisted" — 6sense measured day-one shortlist
  at 95%
- ❌ "Sources Reddit-only competitors ignore" — true only of *Reddit-only* tools;
  Syften covers them. Narrow the claim.
- ❌ "We score intent with an LLM" as the wedge — table stakes since 2025
- ✅ The durable architectural argument vs "just ask ChatGPT": no state, no dedup,
  no evidence guarantee, no schedule

**1.3 Branding** — manual. `product-marketing` §10 captures voice; `skills-design:design-plan`
→ `design-system` if LeadSurface needs a token set. Not blocking Gate 1 beyond the
voice section.

**1.4 Home page** — `site-architecture` → `cro` findings → `copywriting` →
`copy-editing` → `skills-writing:humanize` → `schema`. Design/build via
`skills-design:design-landing-page` + `agent-skills:frontend-ui-engineering`.

**Gate 1 check:** positioning v2 approved, category sentence settled, ICP
contradiction resolved, homepage live, analytics baseline captured. The last one
is currently the likeliest blocker — the vault has no funnel numbers anywhere.

### Phase 2

- **2.1 Sales pages** — `content-strategy` on which source-specific pages earn
  their keep ("GitHub Discussions monitoring", "Stack Exchange lead alerts",
  "Discourse forum monitoring"). Nine ingest sources × one page each is exactly
  the point where `programmatic-seo` beats hand-writing — but only if each page
  carries genuinely different data (source-specific signal examples), which the
  `events` table can supply.
- **2.2 Conversion pages** — `pricing` (three public tiers; `founder` stays
  hidden), `signup` (the product already has bcrypt+JWT plus a coarse `ACCESS_KEY`
  preview gate — decide whether the gate is a conversion asset or a leak), `cro`,
  `analytics` (there is currently no marketing-funnel instrumentation in the repo;
  the app has pino logging, not product analytics).
- **2.3 Comparison pages** — the highest-ROI Phase 2 item here. `competitors`
  four formats against a live switching audience:
  - `GummySearch alternative` — the shutdown left users actively searching
  - `LeadSurface vs Syften` — must be honest about Syften's source coverage
  - `F5Bot alternative` — free-tool upgrade path
  - `Best Reddit monitoring tools` (plural)
- **2.4 Sales collateral** — thin need at self-serve. `sales-enablement` one-pager
  + objection doc for the enterprise tier; skip the deck until there's a sales motion.
- **2.5 Email** — LeadSurface already ships a daily digest cron, which is a
  retention email, not a marketing one. `emails` for: welcome sequence (tenant
  configures sources → first classified lead = the aha moment), a
  digest-engagement trigger (tenant hasn't opened 5 digests → re-engage), and
  win-back. `churn-prevention` for cancel flow + dunning.

### Phase 3

- **3.4 SEO content first, not ads.** LeadSurface's asset advantage is 15
  fact-checked research clippings and 8 finished drafts. Publish those — via
  `humanize` → `ms-style-pass` → `publishStage` bump — before generating anything
  new. `ai-seo` is the multiplier: this ICP asks AI assistants the exact questions
  the corpus already answers.
- **3.6 Free tools** — the natural fit given the product is already an ingest
  pipeline: a public "what are people saying about {your product} right now"
  one-shot scan, gated at the result. `free-tools`' scorecard decides whether the
  ingest cost is worth the leads.
- **3.3 Ads** — last. `ad-creative` click tests are the cheap way to settle any
  residual positioning question from 1.2, but only after Gate 2's attribution bar
  is met.
- **3.1 CRO/A-B** — likely blocked at Gate 2 on sample size. Expect to ship `cro`
  changes directly for the first two quarters.
- **3.5 Internationalization** — not applicable at this stage.
- **`marketing-loops`** — one loop worth scheduling immediately: a weekly
  competitor-watch on Syften/F5Bot pricing and source coverage, since the
  comparison pages go stale the moment a competitor adds a source.

### Standing rule for every copy-producing skill in this project

Hand `Knowledge/leadsurface-content-do-not-publish.md` to the skill as context
before it writes a word, and re-check the draft against it after. The list is
long, specific, and the failure mode is silent — a skill with no knowledge of it
will confidently produce a banned Gartner figure or the "catch buyers before they
shortlist" framing that the research corpus already refuted.

---

## Coverage summary

| Framework item | Status |
|---|---|
| Audit | ✅ full — `marketing-plan` + 5 audit skills |
| Positioning | ✅ doc + research; ⚠️ "strategy call" is async council critique |
| Branding | ❌ **manual / no skill yet** — no brand-identity workshop, direction, or asset skill; bridge to `skills-design` |
| Home page revamp | ⚠️ copy ✅ / design + dev ❌ — bridge to `skills-design` + `frontend-ui-engineering` |
| Sales pages | ✅ full |
| Conversion pages | ✅ pricing + signup; ⚠️ no dedicated demo-page skill |
| Competitor comparison | ✅ full — research + 4 page formats |
| Sales collateral | ✅ decks/one-pagers/objections/battle cards/SDR; ⚠️ **case studies have no skill** |
| Email marketing | ✅ full |
| CRO & A/B | ✅ full |
| GTM / launches | ✅ full |
| Ads | ✅ full |
| SEO content | ✅ MoFu/BoFu + pSEO; ⚠️ **link building is partial** — no outreach skill |
| Internationalization | ⚠️ hreflang/IA only; ❌ **translation and localized payments have no skill** |
| Lead magnets + free tools | ✅ full |

**Would need building:** brand-identity workshop, case-study production,
outreach link-building, translation/localization workflow.
