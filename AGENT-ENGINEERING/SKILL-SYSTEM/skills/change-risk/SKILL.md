---
name: change-risk
description: "Rate the risk of keeping, pushing, or merging a commit, commit range, branch, working-tree change, or pull request as low, medium, or high, judged against what the user intended, and list the gaps that drive the rating. Use when the user invokes $change-risk or asks how risky a commit or PR is to land. Do not use for a defect-finding review (diff-review), acceptance against an agreed contract (verify-change), or fixing the gaps it finds."
disable-model-invocation: true
---

# Change risk

Rate how risky it is to land one change, and name the gaps behind the
rating. Commits are the usual target; pull requests are rated the same way.
This is a quick rating with its reasons, not a defect hunt (`diff-review`) or
proof of an agreed outcome (`verify-change`).

## Authority

Read-only. Inspect the diff, the code around it, tests, history, and session
evidence, and run cheap read-only checks, such as one targeted test, a syntax
check, or a `--help` run. Do not edit, stage, commit, amend, revert, push,
approve, or merge, and do not fix the gaps you report unless the user asks
separately.

## Target

Rate what the user names: a commit, a range, a branch, staged or uncommitted
changes, or a pull request. When they name nothing, rate the current branch's
commits that its upstream does not have yet (`@{upstream}..HEAD`); with no
upstream or nothing unpushed, rate `HEAD`. Resolve the target to full commit
IDs once and rate it as one change. When it spans several commits, cite the
short ID of the commit behind each gap.

Read the whole diff, including deletions, and enough of the surrounding code,
callers, and tests to judge what the change can affect.

## Intent

Judge Alignment against what the user meant the change to do. Look for the
intent in this order:

1. What the user says when invoking the skill, and the request in this
   conversation that produced the change.
2. For a change from an earlier session, the request behind it: session
   history (such as `hist`, where available) or the user's own plans and notes.
3. Commit messages, PR descriptions, and linked issues. These are the
   author's account of the intent, often written by an agent: use them to
   infer what the user wanted, not as the standard. A missing description or
   issue is not a gap.

When the intent stays uncertain, rate against the best-supported reading and
state it on the `Intent:` line. Count the uncertainty against Alignment only
when the plausible readings would call for a different change.

## Categories

These are the **categories** and **verdicts** that affect risk, with
descriptions of what "low risk" means:

- **Alignment (poor ⚠️ / decent 👀 / good ✅):** The change does what the user
  intended, all of it, and nothing they did not ask for. Unrequested behavior
  changes, drive-by edits, and assumptions the user never confirmed raise
  risk; name each one so the user can accept or reject it. Work the request
  necessarily implies is not a drive-by.
- **Impact (large ⚠️ / medium 👀 / small ✅):** Scope is contained and away from
  sensitive code paths.
  - Consider blast radius: what this change could break, and for whom.
    Consider all possibilities, for example breakages for callers, consumers,
    scripts, or scheduled jobs; other sessions or tools sharing the files;
    layout shift; mobile responsiveness.
  - Sensitive areas carry outsized risk regardless of diff size: auth,
    permissions, payments, PII, secrets, data migrations and persistent
    formats, dependency bumps, and infra or config changes. Flag any that are
    touched, and call out anything that widens access, weakens validation, or
    logs sensitive data.
- **Verification (poor ⚠️ / decent 👀 / good ✅):** Behavior is verified, where
  applicable.
  - Count only observed evidence: a test or run seen passing in this
    session's tool output, CI on this exact commit, or a cheap check you run
    now. A claim in a commit message, PR text, or agent summary is a lead, not
    evidence.
  - Changes to the user experience **need** end-to-end proof: screenshots,
    recordings, or a driven run. Changes that could meaningfully affect
    performance **need** a measurement. Prefer before-and-after evidence to
    standalone proof. When this coverage is lacking, it's a failure.
  - Edge cases must be tested, or documented when they aren't; review the
    code closely and point the user to the relevant code when only
    documentation is present.
- **Rollback cost (high ⚠️ / medium 👀 / low ✅):** The change is reversible once
  it lands. Consider one-way vs. two-way doors. You can walk back through
  two-way doors, but not one-way doors. An unpushed commit is the cheapest to
  undo, a pushed one takes a revert, and one that others have pulled,
  published, deployed, or built on costs more. Destructive actions, data or
  format migrations, and hard-to-reverse decisions are one-way doors whether
  or not the commit is pushed.
- **Error detection (poor ⚠️ / decent 👀 / good ✅ / N/A ✅):** If applicable,
  critical flows should be monitored: if this breaks in use, a failing test,
  a loud error, or monitoring should surface it before whoever relies on it
  trips over it. Look for swallowed errors or fallbacks that hide breakage.

## Score

Generate a risk score on a scale of low - medium - high.

Verdicts:

- ⚠️ = 3
- 👀 = 2
- ✅ = 1

Weights:

- Impact = 2x
- Verification = 2x
- Rollback cost = 1.5x
- Error detection = 1x
- Alignment = 1x

Score = Σ(score × weight) / Σ(weights).

- low: < 1.5
- medium: 1.5 – < 2.25
- high: ≥ 2.25

Keep the numerical score and its calculations internal; do not include them in
the output.

## Output

```
**Change risk: <low | medium | high>** · <target, e.g. commit a1b2c3d, range a1b2c3d..e4f5a6b, PR #12>
Intent: <the intent rated against, and where it came from>

**<category>:** <verdict>
<list gaps that increase risk. Use bullets, keep succinct. Include `path:line` links to relevant files as needed>

<...list all categories>
```
