# Personal Brand Workflow Plan

The companion to [marketing-workflow-plan.md](marketing-workflow-plan.md), rebuilt
for a personal brand and personal site. Same skill library
(`marketing-skills` v2.10.0, 49 skills), different spine.

The product plan runs Foundation → Base → Expansion, and every gate in it is a
funnel gate. That structure fails here for reasons documented in the companion
file: no ICP, no purchase, no conversion baseline, no sample size. This plan
replaces the funnel with a different progression:

**Foundation → Body of Work → Compounding.**

Written against `shane.logsdon.io`, `Profiles/voice.md`, and `Profiles/taste.md`.
To lift it for someone else, swap those three inputs and re-run §6.

*(No em-dashes in this document, per the voice profile's hard refusal. It seemed
wrong to write a plan about the voice while breaking its first rule.)*

---

## 0. The constraint that reshapes everything

`Profiles/voice.md` carries two statements that invalidate most of what a
marketing framework wants to do:

> "I write for myself but post publicly. The audience is incidental. Public
> posting is a forcing function for landing the thesis, not a content strategy.
> Don't optimize for engagement."

> "Don't assume I want to be a thought leader. I post to force distillation, not
> to build an audience."

A marketing plan built on top of that cannot be an audience-growth plan. If it
is, it will produce recommendations you would reject on sight, and the skills
will produce them confidently, because growth is the default objective baked into
every one of them.

So the objective of this plan is narrower and defensible:

**Make the writing that already exists finished, findable, and unmistakably yours.
Do not manufacture more of it to fill a calendar.**

Every phase below serves that sentence. Where a skill's default behavior pulls
toward reach, the plan says so and clamps it.

---

## 1. The substituted source of truth

The product plan's keystone is `.agents/product-marketing.md`. Here the keystone
already exists, split across three files:

| Product plan asks for | Personal brand equivalent | Where |
|---|---|---|
| Positioning, category, differentiation | The beat: what you have standing to write about | §3.1, to be written |
| Brand voice, words to use/avoid | Voice fingerprint, writing laws, hard refusals, phrase bank | `Profiles/voice.md` |
| Design direction, visual identity | Anti-convergence fence, design floor, aesthetic roster | `Profiles/taste.md` → `skills-design/design-anti-patterns.md`, `design-principles.md`, `design-variation-sop.md` |
| ICP, personas, buying committee | Nothing. Deliberately empty. | n/a |
| Competitors, switching dynamics | Nothing. Deliberately empty. | n/a |
| Proof points, testimonials | Receipts: shipped projects, war stories, named tradeoffs | `Knowledge/Projects/`, git history |
| Objections | Trust filters (what makes you distrust a product) applied inward | `Profiles/taste.md` |

**Operational rule:** every copy-producing skill in this plan gets handed
`Profiles/voice.md` as context before it writes, the same way LeadSurface work
gets handed the do-not-publish list. A skill with no sight of the hard refusals
will produce em-dashes, "simply," and emoji-prefixed bullet headers on its first
attempt, every time.

---

## 2. Skill roster

### Applies cleanly

`content-strategy`, `copywriting`, `copy-editing`, `site-architecture`,
`seo-audit`, `ai-seo`, `schema`, `analytics`, `image`, `video`, `launch`,
`free-tools`, `public-relations`, `marketing-council`, `marketing-ideas`,
`marketing-psychology`, `marketing-loops`.

### Applies with a filter

| Skill | The filter |
|---|---|
| `social` | Use the repurposing system and content pillars. Discard the hook formulas wholesale: curiosity/contrarian hooks are engagement-bait by construction, and the voice profile bans meme formats, top-ten lists, and manufactured controversy outright. Repurposing an existing thesis is fine. Writing to a hook template is not. |
| `cro` | Only for the site's three real actions (read the next piece, subscribe if a newsletter exists, reach a human). CRO's page frameworks pull straight toward hero → three cards → CTA, which `design-anti-patterns.md` bans by name. Run it for friction and clarity findings, not for layout. |
| `emails` | Only if a newsletter exists, and see the gate in §5.3. A newsletter is an audience-building instrument, which sits in tension with §0. |
| `directory-submissions` | For projects (Loop & Gate, tools), never for the person. Dev-profile surfaces only. |
| `co-marketing`, `community-marketing`, `influencer-marketing` | Reframe entirely as peer collaboration. The voice profile bans name-drop credentialing, so anything that reads as borrowing someone else's authority is out. |
| `attribution` | Self-reported attribution only ("how did you hear about this"). Everything else here is dark social by construction, and the skill says so itself. |
| `lead-magnets` | Only as a genuine artifact someone would want (a template, a working config), never as an email toll booth. |

### Excluded, and why it matters to say so

`pricing`, `signup`, `onboarding`, `paywalls`, `churn-prevention`, `referrals`,
`revops`, `prospecting`, `cold-email`, `sales-enablement`, `ads`, `ad-creative`,
`aso`, `sms`, `popups`, `competitors`, `competitor-profiling`, `programmatic-seo`,
`ab-testing`, `offers`, `marketing-plan`.

Three of those deserve a sentence, because a model will reach for them anyway:

- **`competitors` / `competitor-profiling`.** There is no honest version of
  "Shane vs [another person]." Any page in that shape is a page you would delete.
- **`programmatic-seo`.** Templated pages at scale under a personal name is the
  purest form of the convergence `taste.md` exists to fight.
- **`ab-testing`.** The sample-size math never clears at personal-site traffic.
  Ship changes directly and stop pretending otherwise.

---

## 3. PHASE 1 — FOUNDATION

*Who is writing, and where does it live.*

### 3.1 The beat (replaces positioning)

Not a category claim. A category claim flattens a person into a LinkedIn bio, and
`taste.md` names try-hard and fake-for-reach as the things that make you wince.

What you need instead is one paragraph answering: **what do you have standing to
write about, and what is the shape of the argument you keep returning to.**

The raw material is already in `Profiles/voice.md`: payments infrastructure, SDK
and developer experience, AI tooling and agents, approached from the practitioner
side, with a composability thesis running underneath ("it's not one big thing,
it's many little things, composed together").

| Order | Skill | Invocation |
|---|---|---|
| 1 | *manual* | Write the beat paragraph. Test it against the voice profile's worth-saying gate: does it relate, is it impactful, am I the right person to say it, is the idea novel or a re-skin. |
| 2 | `marketing-council` | "Seat the council on this beat statement. Constraint: audience is incidental, no thought-leadership positioning, no category claim." Dunford will push for a category. Push back. Sutherland and Godin are the useful seats here. |
| 3 | `content-strategy` | Extract pillars **from what you have already written**, not from keyword volume. The voice profile's series-as-journey format maps directly onto topic clusters, so the pillars should look like journeys, not categories. |

Output: a short `BEAT.md` (or a vault note) that copy skills read alongside
`voice.md`. This is the only genuinely new artifact Phase 1 requires.

### 3.2 The site

| Order | Skill | Invocation | Note |
|---|---|---|---|
| 1 | `site-architecture` | "Map hierarchy, nav, and URL structure for shane.logsdon.io" | Writing archive IA is the real work: how do series hold together, how does a reader find piece 3 of 5 |
| 2 | `seo-audit` | "Technical and on-page audit of shane.logsdon.io" | Crawlability, indexation, CWV, titles, internal linking |
| 3 | `schema` | "Person schema with sameAs, plus BlogPosting and BreadcrumbList" | `Person` + `sameAs` is the entity-identity layer. For a personal brand this matters more than for a product, because it is how machines resolve "Shane Logsdon" to one entity across surfaces |
| 4 | `copywriting` | Home, about, now, work, writing index | Then `copy-editing`, then `skills-writing:humanize` |
| 5 | `cro` | Friction and clarity findings only | Ignore every layout suggestion that resembles hero → three cards → CTA |
| 6 | `analytics` | Minimal tracking plan | Enough to know what gets read and what gets finished. Not a funnel |

**Design floor, non-negotiable:** anything generated for the site is checked
against `skills-design/design-anti-patterns.md` before it ships. Indigo/violet
accents, aurora gradients, glassmorphism, three-up icon-card grids, Inter/Roboto
defaults, and "Get Started" CTAs all fail on sight.

### 3.3 The publishing pipeline

Foundation is not done when the site looks right. It is done when a draft can
move to published without a decision being re-litigated each time.

```
draft → copy-editing (seven sweeps) → skills-writing:humanize
      → skills-writing:ms-style-pass → publishStage bump → publish → schema check
```

**Ordering matters and the order is counterintuitive.** `copy-editing` runs
first, `humanize` runs last. `taste.md` names "over-edited prose where the editing
voice replaced the writing voice" as a disgust, so the humanize pass has to be the
final authority, not a step something else can overwrite.

Gate 1 requires this pipeline to have run end to end on one real piece.

---

## 4. PHASE 2 — BODY OF WORK

*Finish what exists. Make it findable. Do not commission more.*

This is where the product plan's "Base" would sit, and it is the phase that
changes most. There is no funnel to build. There is a backlog to clear.

### 4.1 The backlog-first rule

**No new content is commissioned while sound-but-unpublished work exists.**

This is a structural rule, not a preference, and it is here because
`Knowledge/Context/accountability.md` names three patterns this phase would
otherwise walk straight into: starting new projects before finishing current ones,
infrastructure over output, and research loops without shipping. The 2026-W31
review recorded 8 finished LeadSurface drafts sitting unpublished while new work
started elsewhere.

A marketing plan that opens with "build a content calendar" would make that worse.
This one opens with an inventory.

| Order | Step | Skill |
|---|---|---|
| 1 | Inventory every draft, half-finished series, and unpublished piece across the vault and repos | *manual* |
| 2 | Apply the worth-saying test to each: does it relate, is it impactful, am I the right person, is it novel | *manual, from `voice.md`* |
| 3 | Kill the failures outright. Do not park them | *manual* |
| 4 | Run survivors through the §3.3 pipeline | `copy-editing` → `humanize` → `ms-style-pass` |
| 5 | For anything sound but unfinished, ship with explicit caveats naming what is not done | *`voice.md` writing law* |

Step 5 is the release valve that makes step 3 survivable. The voice profile
already permits shipping half-baked work with named caveats, which means "not
finished" is not a valid reason to hold a piece indefinitely.

### 4.2 Findability

Once things are published, this is the highest-leverage work in the entire plan.

| Order | Skill | Why here |
|---|---|---|
| 1 | `ai-seo` | The single most valuable skill in this document. Your domain (payments infra, DevEx, agent tooling) is queried inside AI assistants constantly, and the AI-visibility audit plus the Structure/Authority/Presence pillars are how you become the cited source rather than an uncited one. |
| 2 | `schema` | Article and BlogPosting markup on every published piece, wired to the `Person` entity from 3.2 |
| 3 | `seo-audit` | On-page pass over the published archive, not the site chrome |
| 4 | `site-architecture` | Internal linking across the archive. Series-as-journey only works if piece 2 reliably reaches piece 3 |
| 5 | `content-strategy` | Gap analysis **against the existing corpus**: which journeys have a missing checkpoint |

**The alignment worth naming:** `ai-seo`'s citability requirements are extractable
structure, verifiable claims, and linked sources. `taste.md` already demands
exactly that ("I want to click a link right there and see the data that backs
it"). Writing to your own trust standard produces AI-citable content as a side
effect. This is the one place where the marketing objective and the personal
standard point the same direction, so it is where the leverage is.

### 4.3 Surfaces

Repurposing, not net-new production.

**The surfaces are one program, not four.** Per
`Knowledge/Context/accountability.md`, work on any of these counts toward the same
track, and none of them gets its own strategy, cadence, or scorecard:

| Surface | Handle |
|---|---|
| Site | shane.logsdon.io |
| X | @shanelogsdon |
| Bluesky | @shane.logsdon.io |
| LinkedIn | in/shanelogsdon |

The practical consequence: one repurposing pass produces all three social
variants from the same published piece, adapted for length and convention, never
re-argued per platform. A per-channel content strategy would recreate exactly the
audience-growth framing §0 rules out, and it would fragment one voice into three.

- `social` for repurposing published pieces across the three social surfaces.
  Pillars and the repurposing workflow only. No hook templates.
- `public-relations` for podcasts, conference talks, and guest placements. This
  is a real channel given the Developer Advocacy work, and it produces receipts
  rather than posts.
- `directory-submissions` for projects only. Loop & Gate on plugin hubs, tools in
  the relevant registries.
- `image` and `video` for assets, routed through `skills-design` so output clears
  the anti-pattern floor.

---

## 5. PHASE 3 — COMPOUNDING

*The few things that keep working without attention.*

### 5.1 Loops, not campaigns

`marketing-loops` is the engine of this phase. Campaigns require a launch cadence
and an audience objective. Loops require neither, and they survive the weeks when
nothing gets written.

Candidate loops, in rough order of value:

| Loop | Cadence | What it does |
|---|---|---|
| Archive freshness | Monthly | Flags published pieces whose claims have gone stale or whose links have rotted. Directly serves the verifiable-claims standard |
| AI citation watch | Monthly | Re-runs the `ai-seo` visibility check on the beat's core queries and reports drift |
| Backlog audit | Weekly | Surfaces anything sound-but-unpublished older than N weeks. This is the accountability rule from 4.1, automated |
| Ranking/indexation drop | Weekly | Standard `seo-audit` watch |

The backlog audit loop is the one that matters most and the one a normal
marketing plan would never include.

### 5.2 Projects under the name

`launch` applies properly here, using the ORB framework and the five-phase ladder,
whenever something ships: Loop & Gate, a free tool, a completed series.

`free-tools` is a genuine fit rather than a stretch. `taste.md` values "practice
over theory, side projects with real traction," and a working tool is a receipt in
a way a post is not. Run the evaluation scorecard before building, since the same
profile warns against building because it is cheap now.

### 5.3 Newsletter (conditional)

`emails` applies only if you can answer yes to: **is there a thing I want to write
that only works in an inbox.**

If the answer is "it would grow the audience," the answer is no, per §0. A
newsletter that exists to accumulate subscribers is the exact optimization the
voice profile refuses. A newsletter that exists because a certain kind of thinking
lands better sent than posted is fine.

### 5.4 What stays excluded permanently

Ads, A/B testing, comparison pages, gated lead magnets, programmatic pages,
posting-cadence targets, follower goals. Not "later." Excluded.

---

## 6. Intake checklist

Run once, then re-run annually or after any significant repositioning.

**Identity**
- [ ] `Profiles/voice.md` current? Last built 2026-07-21
- [ ] `Profiles/taste.md` current? Same date
- [ ] The beat paragraph written and tested against the worth-saying gate
- [ ] Topics explicitly refused (politics, religion, personal relationships, per `voice.md`)
- [ ] Claims and figures off-limits, per project (LeadSurface has its own list)

**Properties and surfaces**
- [x] Primary site: shane.logsdon.io
- [x] Social surfaces: X `@shanelogsdon`, Bluesky `@shane.logsdon.io`, LinkedIn `in/shanelogsdon`
- [x] Tracked as **one program** in `Knowledge/Context/accountability.md`, not per-channel
- [ ] Remaining surfaces carrying the name: GitHub, plugin hubs, dev profiles
- [ ] Which properties are personal-brand and which are separate products (Loop & Gate, LeadSurface, CatalystForms, golf media)
- [ ] Where each property's tone comes from. `taste.md` says they all converge on the consultative voice, which means one voice file serves all of them

**Corpus**
- [ ] Every published piece, with URL and date
- [ ] Every draft and half-finished series, with location and state
- [ ] Which series are incomplete, and which checkpoint is missing
- [ ] Which pieces have claims that have aged badly

**Infrastructure**
- [ ] Publishing pipeline: does draft → published run without re-deciding each step
- [ ] Analytics: what is measured today, if anything
- [ ] Schema: is there a `Person` entity, and does `sameAs` resolve the surfaces
- [ ] Design floor: are the anti-pattern and principles docs reachable by design skills

**Honest state**
- [ ] Time actually available per week for this, as a number
- [ ] Which named avoidance pattern this work is most likely to trigger
- [ ] What is already in flight that this would compete with

---

## 7. Gates

Fewer gates than the product plan, and none of them are conversion gates.

### Gate 1 → Phase 2 (Foundation complete)

- [ ] `voice.md` and `taste.md` are readable as context by every copy skill, and one skill has actually been run with them attached
- [ ] Beat paragraph written and approved. It is a paragraph about standing and argument shape, not a category claim
- [ ] Site live with the current design, clearing the anti-pattern floor
- [ ] `Person` schema deployed with `sameAs` resolving every surface
- [ ] Publishing pipeline has run end to end on one real piece
- [ ] Minimal analytics in place, enough to know what gets read

**The blocker to watch:** a design branch that never merges. Foundation is not
done while the site's current design lives on an unmerged branch, because every
Phase 2 piece then publishes into a shell that is about to change.

### Gate 2 → Phase 3 (Body of work complete)

- [ ] Backlog cleared. Nothing sound sits unpublished. Everything killed is killed, not parked
- [ ] Every published piece has passed the worth-saying test retroactively. Unpublish or caveat what fails
- [ ] Archive is indexed, schema-marked, and internally linked so series hold together
- [ ] `ai-seo` audit run once, with a baseline recorded for the beat's core queries
- [ ] At least one complete series exists end to end. The series-as-journey format is the signature move, and a plan that produces only standalone pieces has not served it

### Continuous

- [ ] Any change to `voice.md` or `taste.md` triggers a review of anything generated against the old version
- [ ] Any published claim that goes stale gets corrected or dated, not quietly left
- [ ] Every recurring motion becomes a `marketing-loops` loop or gets dropped

---

## 8. Anti-goals

Stated explicitly, because the skills will drift toward all of them.

- **No audience target.** No follower count, no subscriber goal, no reach metric as a success criterion.
- **No posting cadence for its own sake.** Volume targets manufacture the highlight-reel writing `taste.md` rejects.
- **No category claim.** The beat is a paragraph, not a shelf.
- **No competitor framing.** Not against people, not against products, not implicitly.
- **No engagement optimization.** Hooks, curiosity gaps, and contrarian openers are all banned by `voice.md`, and the `social` skill will suggest them regardless.
- **No funnel.** There is no conversion event, so instrumenting for one produces a site that behaves like a landing page for a product that does not exist.
- **No new infrastructure before the backlog clears.** The named pattern is "infrastructure over output," and this plan is itself a piece of infrastructure. Treat that as a warning, not an exception.

---

## 9. Current state: shane.logsdon.io

What Phase 1 actually looks like from where things stand today.

**Gate 1 is in progress, not blocked.** Design system v3 is in final testing as of
2026-08-03. The branch (`feature/design-system-v3`, 20 commits ahead of `source`)
still needs a merge decision once testing clears, including the open check on
whether the deploy's title blocks read rev 22/15/11/18 rather than rev 1.

Sequence from here:

1. **Finish v3 testing, then merge or explicitly kill the branch.** An unmerged
   20-commit design branch is the exact "sound but unfinished" case `taste.md`
   describes, and the profile's own answer is to ship with caveats rather than
   hold.
2. **Write the beat paragraph.** Cheapest artifact in the plan, and everything
   downstream reads it. Seat `marketing-council` on it once. This is the one Gate 1
   item that does not depend on v3, so it can run in parallel with testing.
3. **`schema` pass.** `Person` plus `sameAs` across the site, X, Bluesky,
   LinkedIn, GitHub, and the plugin hub listings. With four surfaces under one
   program, `sameAs` is what makes machines resolve them to one entity. Single
   afternoon, highest ratio of durable value to effort in Phase 1.
4. **`site-architecture` on the writing archive.** Specifically: how a reader
   moving through a series reaches the next checkpoint.
5. **Run the §3.3 pipeline on one piece, end to end.** That satisfies the last
   Gate 1 criterion and proves the pipeline before the backlog hits it.

**Phase 2's inventory is already partly known and already starting:** the 8
LeadSurface answer-capsule drafts (wk2 through wk11, written 2026-07-31, front
matter valid) in `Knowledge/Projects/LeadSurface/Drafts/` are entering review and
editing next, each needing the humanize and ms-style passes plus a `publishStage`
bump.

Those are LeadSurface's, not the personal brand's, which is worth being precise
about. They belong to the product plan's Phase 3.4. But they are the clearest live
instance of the pattern this plan's §4.1 rule exists to prevent, so the same rule
governs both: nothing new commissioned on either track until they clear.

**Track conflict resolved (2026-08-03).** `Knowledge/Context/accountability.md`
now lists the personal brand as a third personal track, defined as one program
spanning the site and all three social surfaces. The 2026-W31 review had flagged
the inverse problem: real work shipping on tracks the vault did not track, at
roughly 15% OKR alignment. Site work and social work now both land on a track that
exists, and neither can be scored separately from the other.

---

## Coverage summary

| Framework item (product plan) | Personal brand status |
|---|---|
| Audit | ⚠️ Reduced. `seo-audit` + `ai-seo` + a corpus inventory. No `marketing-plan`, since its spine needs CAC, ARPC, LTV, and funding stage |
| Positioning | ✅ Substituted. Beat paragraph + `voice.md` + `taste.md`, no category claim |
| Branding | ✅ Already solved, better than the product plan manages. `taste.md` plus the `skills-design` docs are a real design floor |
| Home page | ✅ Full, with the CRO layout suggestions clamped |
| Sales pages | ❌ Excluded |
| Conversion pages | ❌ Excluded |
| Competitor comparison | ❌ Excluded, and would be actively harmful |
| Sales collateral | ❌ Excluded |
| Email marketing | ⚠️ Conditional on §5.3 |
| CRO & A/B | ⚠️ CRO for friction only. A/B excluded permanently on sample size |
| GTM / launches | ✅ Full, for projects shipped under the name |
| Ads | ❌ Excluded |
| SEO content | ✅ Full, and `ai-seo` is the highest-value skill in this plan |
| Internationalization | ❌ Not applicable |
| Lead magnets + free tools | ⚠️ `free-tools` yes as receipts. Gated lead magnets no |

**New in this plan, absent from the product one:** the backlog-first rule (§4.1),
the backlog-audit loop (§5.1), and the anti-goals list (§8). Those three exist
because the failure mode here is not a badly built funnel. It is producing more
unfinished work while finished work sits unpublished.

**Would need building:** nothing in the skill library. The gap here is not a
missing skill, it is that the existing skills default to an objective this plan
refuses. The clamps in §2 are the fix, and they have to be applied by hand every
time until something enforces them.
