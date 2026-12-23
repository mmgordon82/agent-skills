---
name: setup-pstack
description: Configure which models pstack uses per role and at what reasoning budget. Detects your available models and writes an always-applied rule that overrides the skill defaults. Use for /setup-pstack, "configure pstack models", "pstack budget", or changing pstack's model choices.
---

# Setup pstack

Write pstack's model settings, one model per role:

- **Cursor:** `~/.cursor/rules/pstack-models.mdc`, an always-applied rule.
- **Claude Code:** `~/.claude/rules/pstack-models.md`. Claude Code loads every file in `~/.claude/rules/` into each new session.
- **Every other harness** (Codex, Pi, OpenCode, and others): `~/.agents/pstack-models.md`. These harnesses don't load it on their own, so pstack skills read this file when they pick a model.

"The settings file" below means the file for your harness. In Claude Code, if that file is missing, read `~/.agents/pstack-models.md` instead, where older versions of this skill wrote it.

## Model values outside Cursor

pstack's defaults are tiers, not model ids. Outside Cursor, write each real value in the form your subagent tool takes, using detected models and the target efforts from step 3.

- If your tool takes the model and the effort as separate fields, write the value as `<model> <effort>`. In Claude Code, the `Agent` tool takes `model` and `effort` as separate fields; pass both on every spawn.
- If your tool has no effort setting, write the model alone. The budget in step 3 leaves it as is. Mark the role as needing a choice and tell the user its target effort cannot be set.

## Steps

### 1. Detect available models

Enumerate the model slugs you can pass to a subagent in this session (Cursor `Task`, Claude Code `Agent`, OpenCode `task`, Codex `spawn_agent`). That is the dependable source. If your harness also has a command that lists the user's models, prefer it for completeness (for example `opencode models` or `pi --list-models`). If you cannot detect any, ask the user to paste the slugs they have access to. Never write a real slug you have not confirmed is available. The aliases `inherit-parent` and `auto` are always valid even though they are not detected slugs. Outside Cursor, the detected values are the models your subagent tool accepts, each paired with each effort level it accepts at `xhigh` or below if it has an effort setting. In Claude Code, those are the `model` and `effort` values of the `Agent` tool schema.

### 2. Load current state

The default role-to-model mapping is the rule shape shown in step 5 below. If the settings file already exists, read it and treat its `# budget` line and its role values as the current choices. Otherwise start from those defaults. A line whose role is not in step 5, such as `hardest tasks`, `architect runners`, `reflect tooling`, or `why investigators`, is from a retired role. Drop it.

A settings file without the `# defaults: 3` line comes from an older setup. That setup wrote a line for every role, so some of its values are old defaults, not choices. Before step 3, replace this value:

- A `# budget: unlimited` line becomes `large`, because no role runs above `xhigh`.

Every other value is the user's choice and stays, including every `inherit-parent` or `auto` value. Tell the user which values you replaced.

Outside Cursor, a settings file can still hold model values that your tool can't run. After the replacement above, mark each unavailable value as needing a choice in step 3. If a tool rejects a model, use the closest valid model from the error or your harness's model list, say so, and confirm the replacement in step 3.

### 3. Budget, map, and confirm

**(a) Ask for a budget.** Prefer your structured-question tool (`AskQuestion` in Cursor, `AskUserQuestion` in Claude Code, `question` in OpenCode) over free text. Offer these three options with these exact labels, and name the current budget when the rule records one. With no rule, say that `large` matches the skill defaults.

- `large — xhigh reasoning`
- `medium — high reasoning`
- `small — medium reasoning`

**(b) Apply it.** Build the working table from the skill defaults: map each role's tier (step 5) to detected models. **strong**: a strong detected model, at `xhigh` for `<strong>` and at `high` for `<strong at high>`. **panel**: the strongest detected model at `high`, a strong model at `high`, and one from a different vendor at `xhigh` when detected. On a re-run keep any role you changed by model, list, or alias (`inherit-parent`, `auto`). Each role has a target effort, which is its starting effort (strong at `xhigh`, workers at `high`, each panel seat at the effort named above) moved by the budget. `large` keeps it, `medium` lowers it one step, and `small` lowers it two steps, on the ladder `xhigh` > `high` > `medium` > `low`. No role runs above `xhigh`, and a target at the bottom of the ladder stays there. Most roles start at `xhigh`, and each budget label names where those land. Set every real model in the role, panel entries included, to the role's target effort the way your harness expresses it: a level in the model id where the id carries one (Cursor's `-xhigh`, `-high`), otherwise the subagent tool's effort option. If a model has no setting at that level, use its nearest one at or below the target, else mark the role as needing a choice. `inherit-parent` and `auto` do not change.

The panel's different-vendor seat, including in the arena cross-judge pool, starts at `xhigh`. `large` keeps `xhigh`, `medium` lowers it to `high`, and `small` lowers it to `medium`. Apply the same nearest-at-or-below fallback above.

**(c) Show the roles and confirm.** Show every role with its model, marking any real model not in the detected set as needing a choice. Also list each line step 2 dropped. Ask whether to accept as-is or change specific roles, offering the detected models at `xhigh` or below plus `inherit-parent` and `auto` (both mean: this role runs on the parent chat model, which is how Auto users stay on Auto) as the options. Prefer your structured-question tool over free text. For panel roles (arena runners, interrogate reviewers) the value is a list, and one subagent runs per entry, alias entries included, so the list length sets the count. `arena cross-judge pool` is also a list, but Arena runs one judge. It tries only values from a vendor other than the parent's, in list order, so order it by preference. All models from one company are one vendor. An `inherit-parent` or `auto` value never judges. `swarm workers` is the default model for every worker unless a race or comparison assigns another model per arm.

### 4. Validate

Every real model written must be in the detected set and at `xhigh` or below. `inherit-parent` and `auto` always pass. If a chosen real model is not available, stop and ask again.

Outside Cursor, a real value passes when your subagent tool accepts its model and, where configurable, its effort, and that effort is at `xhigh` or below. A Cursor slug passes only if your tool accepts it.

### 5. Write the rule

Write the settings file with the `# defaults: 3` line, a `# budget` line with the chosen label and the effort that label names, and one line per role, using the same labels poteto-mode uses. In Cursor, include the frontmatter below with `alwaysApply: true`. In other harnesses, write the settings file without the frontmatter (start at the first `#` line). Overwrite the whole file so re-runs stay idempotent. Each `<tier>` below is replaced by the detected model(s) from step 3. Shape:

```
---
description: pstack per-role model choices (overrides skill defaults)
alwaysApply: true
---
# pstack model configuration. One line per role. Delete a line to fall back to the skill default.
# `inherit-parent` or `auto` as a value: the role runs on the parent chat model (omit the subagent `model` and spawn a general-purpose subagent). Alias entries in a panel list still count toward its fan-out.
# defaults: 3
# budget: large (xhigh)
feature, refactoring: <strong>
bug-fix: <strong>
perf-issue: <strong>
hillclimb: <strong>
judgment and prose: <strong>
arena runners: <panel>
arena cross-judge pool: <panel without its strongest seat>
swarm workers: <strong at high>
interrogate reviewers: <panel>
```

Outside Cursor, write the values in the form described in Model values outside Cursor. If the tool takes model and effort separately, add one comment line after the second comment line, so the chat that spawns a subagent knows how to pass a value. For example, in Claude Code with the `large` budget, if these three models are detected, substitute their names for the placeholders:

```
# pstack model configuration. One line per role. Delete a line to fall back to the skill default.
# `inherit-parent` or `auto` as a value: the role runs on the parent chat model (omit the subagent `model` and spawn a general-purpose subagent). Alias entries in a panel list still count toward its fan-out.
# A value `<model> <effort>` is the subagent tool's model and effort. Pass both on every spawn.
# defaults: 3
# budget: large (xhigh)
feature, refactoring: <strong-model> xhigh
bug-fix: <strong-model> xhigh
perf-issue: <strong-model> xhigh
hillclimb: <strong-model> xhigh
judgment and prose: <strong-model> xhigh
arena runners: <strongest-model> high, <strong-model> high, <different-vendor-model> xhigh
arena cross-judge pool: <strong-model> high, <different-vendor-model> xhigh
swarm workers: <strong-model> high
interrogate reviewers: <strongest-model> high, <strong-model> high, <different-vendor-model> xhigh
```

### 6. Confirm

Tell the user which file was written. In Cursor and Claude Code, it applies to new sessions. In other harnesses, pstack skills read `~/.agents/pstack-models.md` when they pick a model. Re-running this skill updates it.

### 7. Offer a verification skill (optional)

Check whether the project has a way to drive the real app for proof (a `verify-*` skill, or an existing harness). If not, offer once: "want a project-local verification skill, so agents can drive the app the way a user does and prove changes work? I can generate one with /create-verification-skill." On yes, invoke `/create-verification-skill` (resolves wherever pstack is installed: workspace, user, or plugin). On no, move on without pushing.

### 8. Offer a formal verification skill (optional)

Check whether the project already has a formal verification skill (a project skill that runs a model checker, a proof, or another verifier against the code). If not, offer once: "want a formal verification skill, so agents can prove a key property of your code holds in every case in scope, not only the cases tests reach? I can generate one with /create-formal-verification-skill." On yes, invoke `/create-formal-verification-skill` (resolves wherever pstack is installed: workspace, user, or plugin). On no, move on without pushing.
