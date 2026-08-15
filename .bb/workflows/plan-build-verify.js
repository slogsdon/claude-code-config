export const meta = {
  name: "plan-build-verify",
  description:
    "Plan on one lane, implement on another, verify on a third. Each phase names its own provider, model, and reasoning level.",
  inputSchema: {
    type: "object",
    properties: {
      task: {
        type: "string",
        description: "What to build, in one or two sentences.",
      },
      scope: {
        type: "string",
        description:
          "Optional paths or subsystem the work is confined to. Passed through to every phase.",
      },
    },
    required: ["task"],
    additionalProperties: false,
  },
  phases: [
    { title: "Plan", detail: "Produce numbered steps with success criteria" },
    { title: "Build", detail: "Implement the plan in the working tree" },
    { title: "Verify", detail: "Independent check against the plan's criteria" },
  ],
};

// Lane assignment lives inline at each agent() call below, not in a shared
// const. That is deliberate: `bb workflows validate` only pre-checks selections
// written as object literals at the call site. Hoist them into a variable and
// the provider/model/reasoning tuple stops being checked before the run, and a
// bad one surfaces mid-run instead, after earlier phases have already spent
// tokens. Verbosity buys the pre-flight.
//
// All three fields are required together. Validation also rejects a reasoning
// level the model does not advertise, so check `bb provider models <id>` before
// changing one. Most litellm role aliases advertise "low" only.
//
// Current assignment follows the migration plan's routing matrix:
//   Plan   claude-code/claude-sonnet-5/high   PLAN tier, frontier vertical 1
//   Build  pi/litellm/exec-primary/medium     Go lane (GLM-5.2), cheap-first
//   Verify codex/gpt-5.6-sol/high             cross-vendor reviewer
//
// Three rules from the plan are load-bearing here, and changing a lane without
// them reintroduces a routing bug:
//
//   1. Review is cross-vendor. Go-lane and Claude-lane output goes to Sol;
//      Codex-lane output goes to Claude. If Build ever moves to a Codex model,
//      Verify must move to claude-code in the same edit.
//   2. Sol never implements. Plus budgets roughly 15-90 Sol messages per window
//      against 50-280 Luna, so Sol gets consults and diff reviews only.
//      Implementation on Sol is a routing bug, not a preference.
//   3. Draft cheap, verify expensive. Build starts on the Go lane. Escalate to
//      codex/gpt-5.6-luna/max on verification failure, one tier, not
//      preemptively.

const task = typeof args?.task === "string" ? args.task.trim() : "";
if (task === "") {
  throw new Error("plan-build-verify requires args.task");
}
const scope =
  typeof args?.scope === "string" && args.scope.trim() !== ""
    ? args.scope.trim()
    : null;
const scopeLine = scope === null ? "" : `\n\nConfine all work to: ${scope}`;

phase("Plan");
const plan = await agent(
  `Produce an implementation plan for the following task. Read whatever you need from the working tree first; do not edit anything.

Task: ${task}${scopeLine}

Return numbered steps. Every step needs a success criterion that another agent could check by reading the tree or running a command, without asking you what you meant. Prefer the smallest change that does the job. If the task is already satisfied by existing code, say so and return a single step saying nothing is needed.`,
  {
    provider: "claude-code",
    model: "claude-sonnet-5",
    reasoningLevel: "high",
    title: "plan",
    schema: {
      type: "object",
      properties: {
        summary: { type: "string" },
        steps: {
          type: "array",
          items: {
            type: "object",
            properties: {
              step: { type: "string" },
              criterion: { type: "string" },
            },
            required: ["step", "criterion"],
            additionalProperties: false,
          },
        },
        risks: { type: "array", items: { type: "string" } },
      },
      required: ["summary", "steps"],
      additionalProperties: false,
    },
  },
);

log(`plan: ${plan.steps.length} step(s)`);

phase("Build");
const build = await agent(
  `Implement this plan in the working tree. Follow it; if a step turns out to be wrong, do the correct thing and say so in deviations rather than silently substituting.

Task: ${task}${scopeLine}

Plan:
${plan.steps.map((s, i) => `${i + 1}. ${s.step}\n   done when: ${s.criterion}`).join("\n")}

Do not commit. Leave the changes in the working tree for review.`,
  {
    provider: "pi",
    model: "litellm/exec-primary",
    reasoningLevel: "medium",
    title: "build",
    schema: {
      type: "object",
      properties: {
        changed: {
          type: "array",
          items: { type: "string" },
          description: "Repo-relative paths touched.",
        },
        notes: { type: "string" },
        deviations: { type: "array", items: { type: "string" } },
      },
      required: ["changed", "notes"],
      additionalProperties: false,
    },
  },
);

log(`build: ${build.changed.length} file(s) changed`);

phase("Verify");
const verdict = await agent(
  `Review the diff against the criteria below. You are the cross-vendor reviewer for this lane: the plan and the build report are claims, not evidence. Read the actual diff. Diffs only, not the full session.

Task: ${task}${scopeLine}

Criteria:
${plan.steps.map((s, i) => `${i + 1}. ${s.criterion}`).join("\n")}

The build agent reports it changed: ${build.changed.join(", ") || "(nothing)"}

Mark a criterion met only if you confirmed it yourself. If you could not check one, mark it unmet and say why in the finding. Do not edit anything.`,
  {
    provider: "codex",
    model: "gpt-5.6-sol",
    reasoningLevel: "high",
    title: "verify",
    schema: {
      type: "object",
      properties: {
        passed: { type: "boolean" },
        results: {
          type: "array",
          items: {
            type: "object",
            properties: {
              criterion: { type: "string" },
              met: { type: "boolean" },
              finding: { type: "string" },
            },
            required: ["criterion", "met", "finding"],
            additionalProperties: false,
          },
        },
      },
      required: ["passed", "results"],
      additionalProperties: false,
    },
  },
);

// A schema-valid `{passed: true, results: []}` would otherwise read as "all
// criteria met", so an empty or short result set is the strongest failure
// signal here, not a pass: the verifier answered without doing the work.
// Count coverage against the plan rather than trusting `passed`.
const covered = new Set(verdict.results.map((r) => r.criterion));
const unchecked = plan.steps.filter((s) => !covered.has(s.criterion));
const unmet = verdict.results.filter((r) => !r.met);
const failed = unmet.length > 0 || unchecked.length > 0;

if (unchecked.length > 0) {
  log(`verify: ${unchecked.length} criterion/criteria never reported on — treating as unmet`);
}
log(failed ? `verify: ${unmet.length} unmet, ${unchecked.length} unchecked` : "verify: all criteria met");

// One pass, no repair loop. If Verify failing should send work back to Build,
// wrap Build and Verify in a `while` with a bounded attempt counter; the plan
// and the unmet findings are already the prompt for it.
return { task, plan, build, verdict, passed: !failed, unmet, unchecked };
