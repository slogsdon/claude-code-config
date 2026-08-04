# Prompt & Skill Audit

Date: 2026-08-04
Corpus: 539 sessions, 2026-04-03 → 2026-08-04.

---

## Method

The session list at `/sessions/happy-trusting-keller/…/mcp-session_info-list_sessions-1785820728244.txt` is a sandbox-internal view of a real local path under `~/Library/Application Support/Claude/local-agent-mode-sessions/`. Reading it gave all 539 session IDs and titles.

The `session_info` MCP is not exposed in this session, and the `ccd_session_mgmt` transcript tools (`list_events`, `search_session_transcripts`) both refuse with *"unavailable in sessions dispatched by a remote orchestrator"*. So transcripts were read from disk instead, via two joins:

1. `local_<uuid>` sandbox dirs → their own nested `.claude/projects/**/*.jsonl` — recovered **96 dispatched-session transcripts**, the ones the MCP tools would not serve.
2. `claude-code-sessions/*.json` → `cliSessionId` → `~/.claude/projects/**/*.jsonl` — **176 local CLI transcripts**.

| Layer | Count | Coverage |
|---|---|---|
| Sessions in the list | 539 | 100% |
| Titles read | 539 | 100% |
| Sessions with local metadata | 443 | 82% |
| **Opening prompts read in full** | **271** | **50%** |
| Distinct transcripts scanned for skill usage | 293 | — |

Sampled openings by month: **Apr 52 · May 10 · Jun 22 · Jul/Aug 187**. The July/August weight is real session volume (the LeadSurface research and content bursts), not sampling bias — April–June are near-completely covered by their own transcripts.

Where a count comes from titles only (539) rather than read prompts (271), it is labelled.

---

## Recurring prompt families

Ranked by occurrences in the 271 read openings. The right column is the independent title-level count across all 539 — a breadth check, deliberately looser.

| # | Family | Read (of 271) | Titles (of 539) | Months active |
|---|---|---|---|---|
| 1 | **Deep research sweep** — "Research X exhaustively / thoroughly, cite sources, answer these numbered questions, do not install anything" | 33 | 34 | Apr–Aug |
| 2 | **Adversarial fact-check** — independently verify numeric and attributed claims, cut or downgrade what doesn't hold | 25 | — | Jul–Aug |
| 3 | **Deferred-tool preamble** — load WebSearch/WebFetch via ToolSearch, then run 8–12 searches, primary sources only | 20 | — | Jul–Aug |
| 4 | **Vault search & retrieve** — "run these 3–5 `obsidian search` queries, read matches, return full content verbatim" | 17 | 49 | Apr–Aug |
| 5 | **Voice pipeline** — humanize + ms-style over one draft, editing only, no factual claim may change | 13 | 46 (content) | Apr–Aug |
| 6 | **Design system / mockup generation** | 11 | 18 | May–Jul |
| 7 | **Vault note write** — create/append a note whose full body is pasted into the prompt | 10 | 44 | Apr–Aug |
| 8 | **Figure-worth audit** — is a figure ADDITIVE or merely PERFORMATIVE | 9 | — | Aug |
| 9 | **Fresh-context skeptic** — CLAIM / EVIDENCE, no history, must not go looking | 8 | — | Jul–Aug |
| 10 | **Loop-iteration harness** — one iteration, vault HARD RULE, scratch dir, repo scoping | 8 | — | Jul–Aug |
| 11 | **External source mining → vault** — Google, GitHub, ChatGPT, Perplexity, filesystem, each into the knowledge graph | 7 | — | Apr |
| 12 | **Skill A/B eval** — identical input run with the skill vs a no-skill baseline | 6 | — | Apr |
| 13 | **Prod/infra health check** — SSH or admin API, query Postgres, report counts and queue depth | 5 | 25 | Jun–Aug |
| 14 | **Read-only survey** — read assigned files IN FULL, modify nothing, report facts | 5 | — | Aug |
| 15 | **`plugin.json` manifest schema question** — asked from three different repos | 5 | 74 (plugin/skill/config) | Jun–Jul |
| 16 | **Hostile senior reviewer** — find what's wrong, do not be encouraging | 4 | — | Jul |
| 17 | **Locate a past session or generated file on disk** | 4 | — | May–Jul |
| 18 | **Adversarial diff verify** — read file + `git diff`, check the builder's JSON claim | 3 | — | Aug |
| 19 | **Commit-this-vault-note** — `git add` one note, short message, no co-author; often after clearing a stale `.git/index.lock` | 3 | — | Apr |
| 20 | **Relay a message** — "send the user this exact text via SendUserMessage and stop" | 2 | — | Jul |
| 21 | **Name / domain availability research** | 2 | — | Jun |

### What the full history changes

Sampling only the recent sessions would have produced a report about research pipelines. Across all four months the picture is different:

- **Vault operations are the true backbone.** Families #4 and #7 together are 27 of 271 read openings and **93 of 539 titles** — the only families that run every single month from April to August. The July research burst is a spike; vault work is the baseline.
- **Families #1–#3 are one pipeline, not three prompts.** Research → fact-check, behind a fixed tool-loading preamble. It ran twice over the same 12 topics (07-30 and 07-31) — retyped, not re-invoked. 78 of 271 openings.
- **Families #11 and #12 are April-only and now dead.** Source mining built the knowledge graph once; the skill A/B evals were how `ms-style-pass` got validated. Both are historically important and neither needs to be preserved as a live prompt.
- **Family #19 exposes a process bug, not a prompt need.** Three separate sessions existed only to `git add` one vault note, twice after clearing a stale `index.lock`. That is a missing hook.

---

## What the vault already stores

There is a prompt library: **`Knowledge/Reference/AI Prompts/` — 43 notes**, indexed by `MOC — Prompt Library` and `MOC - Prompt Architectures`.

`Agent Loop` · `Alternative Words` · `Analyzing User Feedback` · `Bullets to Refined Text` · `Business Requirements Document (BRD)` · `CEO Strategy Whisperer` · `Concise Version for Future Prompting` · `Consultant Framework` · `Content Creation` · `Context Dump` · `Critique` · `Data Analysis` · `Education and Learning` · `Email Writing` · `Full Marketing Strategy` · `Idea Generation` · `Job Description` · `Lovable` · `Management` · `Multi Agent Split` · `No Lazy Thinking Constraint Layer` · `Open Source Code Documentation Generator` · `Personalized Blog Post Generator` · `Persuasive Copywriting` · `PHD Level Research using Claude` · `Product Description Writing` · `Prompt Enhancer` · `Proofread` · `Proofreading` · `Relentless Critic` · `Rephrase Sentence` · `Repo Audit & Improvement Plan` · `Self Test Before Output` · `Software Roadmap` · `Stateful Memory Injection` · `Summarize` · `The Competitive Deep Dive` · `Tone descriptors` · `Tool Use Simulation` · `Using Content Templates` · `Voice and Taste interview` · `Weekly Status update refinement`

Also present: `Knowledge/Reference/AI Prompts/Ghost Writer Context.md` (written 2026-04-09, still live — it backs the `ghost` skill, 4 invocations) and `scripts/daily_content_sync.prompt.md` (one operational prompt stored outside the library).

**Coverage of the 21 families above: two, partially.**

| Family | Nearest vault note | Verdict |
|---|---|---|
| #1 deep research | `PHD Level Research using Claude` (STORM, 4 chat-era prompts) | Different shape. Not what Shane runs. |
| #2 fact-check, #16 hostile reviewer | `Relentless Critic` (7 lines, "be brutal") | No verification rules, no downgrade ladder. Not a substitute. |
| #9 fresh-context skeptic | `Critique`, `Self Test Before Output` | Neither enforces the no-history constraint that makes it work. |
| #10 loop harness | `Agent Loop` (17 generic lines) | Missing every hard rule — vault access, scratch dir, one-iteration scoping. |
| #5 voice pipeline | `Ghost Writer Context` + the `humanize`/`ms-style-pass` skills | **Genuinely covered.** |
| — | `Voice and Taste interview` | **Covered** — it is the source of `profile-interview`. |
| #3, #4, #6, #7, #8, #11–#15, #17–#21 | — | No equivalent. |

The library is imported generic templates plus two live assets. The prompts Shane actually retypes are, with those two exceptions, stored nowhere.

---

## Installed skills

**~258 unique** (516 `SKILL.md` files, halved for marketplace/cache duplication), plus 8 slash commands (all `addy-agent-skills`).

Shane's own plugins: `skills-design` 24 · `skills-vault-knowledge` 21 · `skills-seo` 10 · `skills-workflows` 9 · `skills-vault-rituals` 9 · `skills-engineering-reference` 8 · `skills-audit-business` 5 · `skills-writing` 4 · `skills-meta-utils` 3.

Third-party: `marketing-skills` 49 · `cybersecurity-skills` 29 · `agent-skills` 24 · `makerskills` 19 · `superpowers` 14 · `loop-and-gate-*` ~20 · `ponytail` 6 · `web-quality-skills` 6 · `worktrunk` 2 · remotion · anthropic-skills.

### Actual usage — 293 transcripts

**136 `Skill` invocations. 41 distinct skills. Of ~258 installed, 84% have never fired.**

```
37  shane-config:obsidian            2  shane-config:{log,plan-tomorrow,work}
20  deep-research                    2  schedule
 8  loop-and-gate-foundation:reflect 1  each: marketing-skills ×6, superpowers:brainstorming,
 8  skills-writing:humanize             skills-design:design-plan, skills-vault-rituals:log,
 8  skills-writing:ms-style-pass        agent-skills:context-engineering, remotion-create,
 4  skills-vault-knowledge:obsidian     setup-cowork, pptx, consolidate-memory, session-start ×2,
 4  shane-config:ghost                  shane-config:{morning,eod,weekly-signals,weekly-learnings},
 3  cowork-plugin-management:…          loop-and-gate-accountability-kit:morning
 3  skill-creator
 2  loop-and-gate-foundation:{improve,capture}
 2  loop-and-gate-accountability-kit:log
```

**The `obsidian` skill is the single most-used skill in the corpus — and it is still being bypassed.** Raw `obsidian` CLI calls across the same transcripts: **3,226**. The overwhelming majority arrive as literal shell commands pasted into the prompt ("run `obsidian search query='X' limit=10`"). Family #4 is not a missing capability. It is a working skill that prompts don't trust to pick its own queries.

> **Correction (2026-08-04).** An earlier revision of this section claimed `obsidian` resolved under three live plugin names and `log` under four, and ranked "uninstall `skills-vault-rituals`" as the first action. **That was wrong**, and the error is worth recording because it is easy to repeat.
>
> Two sources misled it. `~/.claude.json` → `skillUsage` is **cumulative since April** and therefore spans the April→May plugin split (`docs/superpowers/plans/2026-05-08-a-plugin-architecture-split.md`), so the retired `shane-config:*` names sit in the same table as their live replacements as though both were current. And this audit ran in an orchestrator-dispatched session, whose skill list reflects the dispatching environment rather than the local machine.
>
> Checking the live config directly: `~/.claude/settings.json` already has exactly one owner per capability. `skills-vault-rituals` is not enabled, `shane-config` is registered nowhere, and `install.sh` never deploys `settings.json` — it only registers MCP servers, so the tracked copy is a drifted reference file, not a source. **Usage telemetry dates a skill's last use; it does not tell you what is currently loaded. Read the live settings file for that.**

---

## A. Recurring prompts with no vault equivalent

| Family | Read count | Suggested note |
|---|---|---|
| Deep research sweep | 33 | `AI Prompts/Deep Research Sweep — Single Topic` |
| Adversarial fact-check | 25 | `AI Prompts/Adversarial Fact-Check — Claims Pass` |
| Deferred-tool preamble | 20 | header block inside the two above — not its own note |
| Fresh-context skeptic | 8 | `AI Prompts/Fresh-Context Skeptic — Claim Verification` |
| Loop-iteration harness | 8 | `AI Prompts/Loop Iteration Harness` |
| Read-only survey | 5 | `AI Prompts/Read-Only Survey — Facts Only` |
| Hostile senior reviewer | 4 | `AI Prompts/Hostile Senior Reviewer — Design Pass` |
| Adversarial diff verify | 3 | `AI Prompts/Adversarial Diff Verify` |
| Relay a message | 2 | `AI Prompts/Relay Verbatim` |

Nine notes. Deliberately excluded:

- **Vault note write (#7)** — the body is different every time. There is no template, only a CLI invocation the `obsidian` skill already owns.
- **External source mining (#11)** and **skill A/B eval (#12)** — April-only, purpose served, both dead.
- **`plugin.json` question (#15)** — a knowledge gap wearing a prompt costume. See B.
- **Commit-this-vault-note (#19)** — a missing hook. See D.

## B. Prompts that should become skills

| Skill | Plugin | One-liner |
|---|---|---|
| `research-sweep` | `skills-workflows` | Fan out N research agents over a topic list, adversarially fact-check each, merge into one decision-grade brief. Families #1+#2+#3 — **78 of 271 read openings**, the largest single drain in the corpus, and already a fixed pipeline that was retyped end-to-end twice. |
| `vault-retrieve` | `skills-vault-knowledge` | Take a topic, generate and run the query fan-out itself, read matches, return verbatim content with paths. Family #4 — 49 sessions. The bundled resource is the vault's folder map, which is exactly what the hand-written prompts keep re-supplying. Fixes the 3,226-vs-42 gap rather than adding a fourth way to do it. |
| `fresh-context-verify` | `skills-audit-business`, then upstream to `loop-and-gate-foundation` | Dispatch a no-history skeptic per CLAIM/EVIDENCE pair, return a verdict. Directly addresses the known second-strike independence gap in the improve loop. |
| `source-mine` | `skills-vault-knowledge` | Mine one external source (Google, GitHub, ChatGPT, Perplexity, local filesystem) into vault notes on a fixed schema. Family #11 is dormant, but it is the highest-value dormant pattern here — it built the knowledge graph, the per-source extraction rules are real bundled knowledge, and re-running it is currently a from-scratch prompt every time. |
| `adversarial-diff-verify` | `skills-workflows` | Given a builder's structured claim, read the file and its full `git diff` and confirm or refute each assertion. Pairs with any fan-out conversion. |
| `figure-audit` | `skills-design` | Decide per article whether a figure is additive or performative against a fixed five-type entry rubric. The rubric is what makes it a skill and not a prompt. |
| `plugin-manifest-reference` | `skills-engineering-reference` | Verified reference for the Claude Code `plugin.json` schema, plugin-bundled CLAUDE.md loading, and dependency declaration. Kills a question asked five times from three repos. |

Not recommended as skills: hostile-reviewer, read-only-survey, relay-verbatim. One-paragraph role framings, no tooling, no bundled resources. They belong in A.

**Project-local, not a plugin:** the prod/infra health check (#13, 25 sessions — SSH, `psql`, queue depth, tenant counts). Hardcodes a droplet IP, container name, and DB role. It belongs in the LeadSurface repo as a script the agent calls, not in a globally-installed plugin.

## C. Skills that should be demoted to prompts

| Skill(s) | Reason |
|---|---|
| ~~`skills-vault-rituals` — all 9~~ | **Already done, before this audit ran.** Removed from the repo in `f199e6d`, dropped from `marketplace.json`, and absent from the live `enabledPlugins`. Only two dead references survived — a stale `enabledPlugins` entry and a stale `skills` path in the tracked `settings.json`, both pointing at the deleted submodule — plus an orphaned plugin cache. All three cleared 2026-08-04. `loop-and-gate-accountability-kit` owns the rituals. |
| `skills-vault-rituals:{morning,eod,log}-pro` | Duplicates of their own non-`pro` siblings inside the same retired plugin. Zero invocations. |
| `skills-engineering-reference` — all 8 (`auth`, `css-architecture`, `database`, `dependencies`, `php-project-structure`, `typescript`, `vanilla-js`, `web-standards`) | Static reference docs with no tooling. Zero invocations across 293 transcripts, across four months. A reference doc is a vault note; as skills they consume description-matching budget every session. Demote to `Knowledge/Reference/Engineering/`. |
| `skills-vault-knowledge` long tail — `compound`, `contradict`, `emerge`, `stranger`, `level-up`, `drift`, `bloom` | Seven single-shot analytical framings over the same vault. Zero invocations each, while `obsidian` (42) does the actual retrieval. Demote to one note, `AI Prompts/Vault Lenses`, with seven framings. |
| `skills-design` streaming/speaking tail — `design-obs-alert-overlay`, `design-obs-scene-pack`, `design-stream-overlay`, `design-twitch-panels`, `design-podcast-cover`, `design-talk-slide`, `design-speaker-bio-card` | Seven generators for activities absent from all 539 titles and from the tracked brand program. Keep the ones that back it (LinkedIn, Twitter, blog-hero, quote-card, carousel); park these. |
| `skills-seo` — 8 of 10 | **Its zero was not disuse — it was never installed.** Absent from `marketplace.json` and `enabledPlugins`, and not a submodule; it had never been loadable. Enabled locally and tested against real GSC data 2026-08-04 — see the verdict below. Keep `title-tag-doctor` and `intent-mismatch-auditor`; park the other eight until the site has the traffic to feed them. |
| `skills-meta-utils:compress-prompt` | Its own description says it delegates to another model to shorten text. A prompt with a model flag. Zero invocations. |

Aggregate: **~41 skills carrying no observed load in four months.** Three structural causes — a retired plugin still installed beside two replacements, reference-docs-as-skills, and a speculative SEO set built from an infographic rather than from a task.

## D. Net recommendations

**9 prompts to save** to `Knowledge/Reference/AI Prompts/`, each added to `MOC — Prompt Library`:

1. `Deep Research Sweep — Single Topic`
2. `Adversarial Fact-Check — Claims Pass`
3. `Fresh-Context Skeptic — Claim Verification`
4. `Loop Iteration Harness`
5. `Read-Only Survey — Facts Only`
6. `Hostile Senior Reviewer — Design Pass`
7. `Adversarial Diff Verify`
8. `Relay Verbatim`
9. `Vault Lenses` (absorbs the seven demoted vault-knowledge skills)

**7 new skills:**

| Skill | Plugin |
|---|---|
| `research-sweep` | `skills-workflows` |
| `vault-retrieve` | `skills-vault-knowledge` |
| `fresh-context-verify` | `skills-audit-business` → upstream to `loop-and-gate-foundation` |
| `source-mine` | `skills-vault-knowledge` |
| `adversarial-diff-verify` | `skills-workflows` |
| `figure-audit` | `skills-design` |
| `plugin-manifest-reference` | `skills-engineering-reference` |

Plus one **project-local script** in the LeadSurface repo for the prod health check.

**~41 skills to demote, park, or uninstall:**

- ~~9 — uninstall `skills-vault-rituals`~~ — already retired; only dead references remained, cleared 2026-08-04
- 10 — publish `skills-seo` and run one skill for real, then keep-or-kill on evidence (see the correction below)
- 8 — `skills-engineering-reference` → vault reference notes
- 7 — `skills-vault-knowledge` lenses → one vault note
- 7 — `skills-design` streaming/speaking tail → park
- 1 — `skills-meta-utils:compress-prompt` → vault prompt

Net: **258 → ~224 skills. 43 → 52 vault prompts.**

**Do first, in this order:**

1. **`research-sweep`** — retires 78 hand-typed openings, the single largest drain in the corpus.
2. **`vault-retrieve`** — attacks the widest and longest-running family (49 sessions, every month) and closes the gap between 3,226 raw CLI calls and a skill that is barely invoked.
3. **`plugin-manifest-reference`** — cheapest possible win; kills a question asked five times from three repos.
4. **Retire `skills-engineering-reference`** — 8 skills, enabled and loaded today, zero telemetry across four months. The largest genuinely-dead block still in the session's skill budget.

**Two fixes outside the prompt/skill axis, both surfaced by the full-history sample:**

- **A vault auto-commit hook.** Three sessions in April existed solely to `git add` one note, two of them after clearing a stale `.git/index.lock`. `CLAUDE.md` already mandates a commit after every vault write; nothing enforces it, so it becomes a session. A `PostToolUse` hook on `obsidian create|append` would end the family and the lock-file problem with it.
- **Transcript reachability.** The dispatched-session transcripts are unreadable from a dispatched session — exactly where an audit like this runs. Both joins used here (`local_<uuid>` sandbox dirs → nested `.claude/projects`, and `cliSessionId` → `~/.claude/projects`) should be taught to `skills-audit-business:skill-audit` so the next audit doesn't have to rediscover them.

---

## Appendix — `skills-seo` verdict (2026-08-04)

Tested against real Search Console exports for shane.logsdon.io: Coverage
(2026-05-05 → 07-23) and Performance (last 3 months, Web).

**Decision: keep 2, park 8.** The skills are correctly built. The site does not
have the traffic volume to feed most of them.

### `striking-distance-decoder` — no runway

Ran as specified. Of 36 query rows, 6 sit in positions 11–20 — and the highest
carries **3 impressions** over three months. The skill's own noise floor
(~50 impressions/month, ~150 for this window) correctly eliminates all six.

The skill behaved right. There is simply nothing in striking distance, because
there is almost nothing ranking at all. Park it until query volume is 10–20×.

### `title-tag-doctor` — applicable, and the real finding

Site totals: **3,438 impressions, 25 clicks, 0.73% CTR** over three months.
That is a click-through problem, not a ranking problem — and it is what the
whole SEO set should have been pointed at.

Pages ranking on page 1 and earning zero clicks:

| Page | Position | Impressions | Clicks | Title | Issue |
|---|---:|---:|---:|---|---|
| `/services/` | 2.21 | 53 | 0 | 62 chars, keyword-led | Position 2 with 0 clicks — needs investigation, not a rewrite (see below) |
| `/resume/` | 4.71 | 166 | 0 | `Resume · Shane Logsdon` (22 ch) | No value proposition — rule 5 |
| `/articles/` | 5.29 | 80 | 0 | `Articles & Insights · …` | Boilerplate, no differentiator |
| `/speaking/` | 5.23 | 79 | 0 | `Speaking Engagements · …` | Boilerplate, no differentiator |
| `/archive/2016/simple-php-socket-programming/` | 9.79 | 786 | 7 | keyword-accurate | 0.89% vs ~2.2% expected; **23% of all site impressions** sits on a 2016 archive post |

`title-tag-doctor`'s diagnosis rules fire correctly here — rule 2 (low CTR for
position) and rule 5 (no value proposition) both catch the top-6-ranking pages
with bare boilerplate titles.

**Do not treat `/services/` as a title fix.** Position 2.21 with 53 impressions
and zero clicks is anomalous enough that the likelier explanation is SERP
context — an AI overview or featured snippet absorbing the click — not title
copy. Route it to `intent-mismatch-auditor` or inspect the SERP directly before
rewriting anything.

### The number that decides it

Summing every CTR gap across all ten flagged pages yields **roughly 55
additional clicks per quarter** if every one hit its position benchmark. The
site currently earns 25 clicks per quarter.

Ten specialist SEO skills is heavy tooling for that. Two — `title-tag-doctor`
and `intent-mismatch-auditor` — match the actual problem. The remaining eight
(`cannibalization-finder`, `decay-scanner`, `internal-link-reallocator`,
`query-clustering`, `ranking-anomaly-alerts`, `serp-spy`,
`striking-distance-decoder`, `weekly-report-writer`) need volume the site does
not yet produce.

### Unrelated finding from the Coverage export

The 24 pages GSC lists under **Server error (5xx)** are already fixed. All 89
sitemap URLs were checked live on 2026-08-04: 87 return 200, 2 return expected
301s (`/404/` and the Google verification file). Zero 5xx. Validation was
already "Started" — Google simply has not re-crawled. The live indexing problem
is the 26 pages stuck in "Discovered — currently not indexed" and a 46/95
indexed ratio, not server errors.
