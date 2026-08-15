export const meta = {
  name: "review-gate",
  description:
    "Mandatory cross-vendor merge gate: no exec-lane diff merges without a reviewer-thread pass, and the reviewer is never from the lane that wrote the code.",
  inputSchema: {
    type: "object",
    properties: {
      lane: {
        type: "string",
        enum: ["codex", "claude", "go"],
        description: "Which lane produced the diff. Decides who reviews it.",
      },
      base: {
        type: "string",
        description: "Base ref to diff against. Defaults to main.",
      },
      dual: {
        type: "boolean",
        description:
          "Run both frontier reviewers. Disagreement is the signal, and it escalates to a human.",
      },
    },
    required: ["lane"],
    additionalProperties: false,
  },
  phases: [
    { title: "Review", detail: "Cross-vendor reviewer reads the diff" },
    { title: "Adjudicate", detail: "Compare verdicts, escalate on disagreement" },
  ],
};

// Reviewer routing is the whole point, so it is spelled out rather than
// computed:
//
//   Codex-lane output        -> Claude reviews
//   Claude-lane and Go-lane  -> Sol reviews
//
// Same-family review is a fallback, never the default: a model reviewing its own
// family's output shares its blind spots, and the gate exists to catch exactly
// the failures the author could not see. Sol is the reviewer rather than Luna
// because Sol never implements — Plus budgets roughly 15-90 Sol messages per
// window against 50-280 Luna, so Sol's whole job is consults and diff reviews.
//
// Diffs only, never full sessions. Reviewing costs a fraction of generating,
// which is what lets one frontier pool verify far more work than it could write.
//
// Selection tuples are written inline at each agent() call because
// `bb workflows validate` only pre-checks provider/model/reasoning written as
// literals at the call site. Hoisted into a const they stop being validated and
// a bad tuple surfaces mid-run instead, after the diff has already been read.

const VERDICT = {
  type: "object",
  properties: {
    verdict: { type: "string", enum: ["pass", "block"] },
    blocking: {
      type: "array",
      items: {
        type: "object",
        properties: {
          file: { type: "string" },
          issue: { type: "string" },
          why: { type: "string", description: "What breaks, concretely." },
        },
        required: ["file", "issue", "why"],
        additionalProperties: false,
      },
    },
    notes: { type: "string" },
  },
  required: ["verdict", "blocking", "notes"],
  additionalProperties: false,
};

const lane = args?.lane;
if (!lane) throw new Error("review-gate requires args.lane (codex | claude | go)");
const base = typeof args?.base === "string" && args.base.trim() !== "" ? args.base.trim() : "main";
const dual = args?.dual === true;

const brief = `Review the working tree's diff against ${base}. Run \`git diff ${base}...HEAD\` and \`git status\` to see it; read the surrounding files only where the diff alone is ambiguous.

You are the cross-vendor reviewer: this code came from the ${lane} lane, and you are deliberately not from it. Review the diff, not the session that produced it, and not the author's description of it.

Block only on things that are actually wrong: a defect, a security hole, a broken contract, data loss, or a test that cannot fail. Style preferences and "I would have written it differently" are not blocking. If you block, every entry must say concretely what breaks and under what input or state.

Do not edit anything. Do not commit. Report only.`;

phase("Review");

// Codex-lane output goes to Claude.
const claudeReview = lane === "codex"
  ? await agent(brief, {
      provider: "claude-code",
      model: "claude-sonnet-5",
      reasoningLevel: "high",
      title: "review:claude",
      schema: VERDICT,
    })
  : null;

// Claude-lane and Go-lane output go to Sol.
const solReview = lane !== "codex" || dual
  ? await agent(brief, {
      provider: "codex",
      model: "gpt-5.6-sol",
      reasoningLevel: "high",
      title: "review:sol",
      schema: VERDICT,
    })
  : null;

// `dual` on a Codex-lane diff already has Claude; it needs Sol too, and vice
// versa. Sol reviewing Codex output is same-family, so it is only ever the
// second opinion, never the only one.
const secondClaude = dual && lane !== "codex"
  ? await agent(brief, {
      provider: "claude-code",
      model: "claude-sonnet-5",
      reasoningLevel: "high",
      title: "review:claude-second",
      schema: VERDICT,
    })
  : null;

const reviews = [
  claudeReview && { by: "claude", ...claudeReview },
  solReview && { by: "sol", ...solReview },
  secondClaude && { by: "claude", ...secondClaude },
].filter(Boolean);

if (reviews.length === 0) throw new Error("no reviewer ran — check lane routing");

// A reviewer's own summary word is the weakest part of its answer: a
// schema-valid `verdict: "pass"` carrying a populated `blocking` array would
// otherwise let a named, concrete defect through the gate. The findings are the
// evidence, so derive the verdict from them and let the reviewer's word only
// ever make the gate stricter, never looser.
const verdicts = reviews.map((r) =>
  r.verdict === "block" || (r.blocking || []).length > 0 ? "block" : "pass",
);
const blocked = verdicts.includes("block");
const disagree = reviews.length > 1 && new Set(verdicts).size > 1;

log(`${reviews.length} review(s): ${verdicts.join(", ")}${disagree ? " — DISAGREEMENT" : ""}`);

// Two frontier reviewers agreeing is a stronger gate than either alone, so
// their disagreement is not noise to average away — it is the finding. Route it
// to a human rather than letting the optimistic verdict win.
let escalation = null;
if (disagree) {
  phase("Adjudicate");
  escalation = await agent(
    `Two independent frontier reviewers disagreed on the same diff against ${base}. Do not re-review the code and do not pick a winner on authority.

Reviews:
${reviews.map((r) => `[${r.by}] ${r.verdict}\n${(r.blocking || []).map((b) => `  - ${b.file}: ${b.issue} — ${b.why}`).join("\n") || "  (no blocking items)"}\n  notes: ${r.notes}`).join("\n\n")}

State in three sentences what they actually disagree about, what a human would need to check to settle it, and which specific file or behaviour to look at first.`,
    {
      provider: "codex",
      model: "gpt-5.6-sol",
      reasoningLevel: "high",
      title: "adjudicate",
    },
  );
}

const allBlocking = reviews.flatMap((r) => (r.blocking || []).map((b) => ({ by: r.by, ...b })));

return {
  lane,
  base,
  gate: disagree ? "escalate" : blocked ? "blocked" : "passed",
  reviewers: reviews.map((r) => ({ by: r.by, verdict: r.verdict })),
  blocking: allBlocking,
  disagreement: escalation,
  notes: reviews.map((r) => ({ by: r.by, notes: r.notes })),
};
