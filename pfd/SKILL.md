---
name: pfd
description: Perception-First Design analysis. Run only when the user types /pfd.
disable-model-invocation: true
---

# Perception-First Design (PFD): v0.7.0

**Author:** Stefan Kovalik / Aurochs
**Framework version:** 3.6 (2026-04-20). ~100 citations, international research integration, Methodology Siblings section, Cultural Calibration meta-rule, 7 new layer rules across L0–L4
**Source of truth:** `framework/PERCEPTION-FIRST-DESIGN.md` — when framework layer descriptions change, update this skill's layer summaries to match. Framework is canonical; this skill is derived.
**License:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). PFD™ is a trademark of Stefan Kovalik (USPTO serial 99686343). Practice exemption: applying PFD in your work doesn't trigger share-alike. See `LICENSE` and `NOTICE` in the plugin root.
**Path conventions:** All paths are relative to this skill's directory (`references/`, `framework/`, `corpus/`, `commands/`, `scripts/`). Mode prompts: `commands/{evaluate,solve,analyze,all}.md`.

---

## What PFD Is

**Before choosing a mode or applying PFD, read `FOUNDATIONS.md` in full.**

## The Three Modes

**Mode 1: PFD Evaluation (Checklist)**
Walk an existing design through the 5 layers. Each layer validates or flags. Good for quick audits.

**Mode 2: PFD Derivation (Generative)**
Work bottom-up through the 5 layers. Each layer produces a hard REQUIREMENT. The solution emerges from the accumulated constraints — not from intuition or domain convention.

**Mode 3: PFD Analysis (Descriptive)**
Walk the 5 layers as predictive lenses, not as constraints. Output cascading consequences, trade-offs, and integrative compounds. Good for hypothetical change questions ("what happens if X"), mechanism questions ("why does X work"), and behavioral observations ("users say X but do Y, why"). Produces results, not recommendations. The cognitive contract is descriptive, not prescriptive.

### Mode Detection (Auto)

When the skill activates without an explicit command (e.g., "pfd this", "run PFD on this"), inspect the input and pick the mode:

**Mode 1 — Evaluation**, when the input IS an artifact:
- A URL, web link, or live page
- A screenshot, mockup, image, or PDF
- HTML, CSS, or DOM snippet
- An existing copy block, email, deck, or design to be reviewed
- Phrases: "audit this", "review this", "score this", "what's wrong with...", "evaluate"

**Mode 2 — Derivation**, when the input IS a problem:
- A goal or outcome to design for ("design an onboarding for X")
- A design question ("modal vs inline expansion?")
- A diagnosis request ("we're losing users at checkout — why?")
- Phrases: "should we", "how do we", "what would be the right...", "design a", "solve this"

**Mode 3 — Analysis**, when the input IS a hypothetical, mechanism, or observation:
- A hypothetical change ("what happens if we remove X")
- A mechanism question ("why does this work", "how does this trick work")
- A behavioral observation to explain ("users say X but do Y")
- A counterfactual or thought experiment about an existing system
- Phrases: "what happens if", "why is X working", "what would change", "imagine we replace", "what's the effect of"

**Ambiguous? Ask once:**
> "Three options: evaluate something existing (URL/screenshot), solve a design problem (goal/question), or analyze a mechanism or hypothetical (what-happens-if / why). Which?"

**Edge cases:**
- URL plus hypothetical ("here's the page, what happens if we remove the nav?") routes to Analysis. The hypothetical is the work; the URL is just context.
- Problem plus hypothetical phrasing ("we're considering removing X, what would happen?") routes to Analysis. Hypothetical phrasing dominates.
- URL with no question routes to Evaluation by default.
- The question shape overrides artifact-based routing when a question is in the prompt.

**Forced via command:**
- `/perception-first-design:solve` — always Mode 2 (derive a solution)
- `/perception-first-design:evaluate` — always Mode 1 (audit an artifact)
- `/perception-first-design:analyze` — always Mode 3 (descriptive cascade)
- `/perception-first-design:all` — composite, run all three modes on the same input

---

## The 5-Layer Dependency Stack

**Before any evaluation, derivation, or analysis, read `LAYERS.md` in full.** It defines L0–L4, their constraints, applications, and failure signals; apply them bottom-up.

## The Derivation Protocol

**Rule Zero:** Do NOT propose any solution until all 5 layers are analyzed and requirements accumulated.

### Step 1 — State the Design Problem
What is the user trying to do? What prevents them? What do they experience?
Do NOT describe the problem as missing features or comparisons to other tools.

### Step 2 — Work Each Layer Bottom-Up
For each layer (L0 → L1 → L2 → L3 → L4):
  a. State the constraint (biological/psychological hard limit)
  b. State the violation (how current design fails this constraint)
  c. Derive the REQUIREMENT (what design MUST do — not "should")
  d. Label it R[n]
  e. Include a `**Citations:**` line listing 1-2 strongest supporting works from the framework's research base. Format: `Author (Year) for [reason]` with semicolons between multiple.

### Step 3 — Accumulate Requirements
List R1-R5. All non-negotiable. Solution must satisfy ALL simultaneously.
Lower-layer requirements win conflicts.

### Step 4 — Derive the Solution
What satisfies R1 AND R2 AND R3 AND R4 AND R5?
If no single intervention covers all five, what minimal set does?

### Step 5 — Test Against Proposals (if any)
Check existing proposals against full requirement set. Note failures.

### Step 6 — Identify the Gap
Requirements that no proposal satisfies = where the non-obvious solution lives.

### Output Closing
End the output with a single italic line:

> *Initial findings. Ralph Loop a requirement, cite further, switch to analyze / evaluate, or ask any follow-up to dig deeper.*

Non-negotiable. Single italic line, no bullet menu.

---

## The Analysis Protocol

**Rule Zero:** Walk the 5 layers as descriptive lenses, not as constraints. Produce results, not recommendations. Do not slip into solve mode.

### Step 1 — Restate the question
State the change, mechanism, or counterfactual being analyzed. Ground it in concrete terms. Avoid restating it as a problem to solve.

### Step 2 — Walk each layer bottom-up as a descriptive lens
For each layer (Cognitive Load → First Impression → Processing Fluency → Perception Bias → Decision Architecture):
  a. State the layer's psychological reality (the constraint)
  b. Trace what the change does to perception or cognition at this layer
  c. Stress-test the consequence against four dimensions (each consequence must surface findings from at least two of these, ideally all four):
    - **User-population variation** (novice, power, accessibility, device, demographics)
    - **Adjacent infrastructure** (extensions, APIs, automation, dependent products, integrations, regulated surfaces)
    - **Precedents** (has a similar change been attempted elsewhere? what was the outcome?)
    - **Time structure** (immediate / short / long: seconds-minutes, days-weeks, months-years)
  d. Output: mechanism prose plus a "What happens:" prediction line that incorporates the stress-test findings.

Produce one consequence per layer. Five layer-cascade consequences are non-negotiable.

### Step 3 — Check for trade-offs
Does the change push the layer in only one direction, or in both? When a layer pushes both directions, fold the trade-off into the consequence as a sub-finding (not as a separate consequence).

Example: phishing risk in a "remove URL bar" analysis is bidirectional. Volume drops; per-incident severity rises. Net depends on which dominates. Do not assert one-way effects when trade-offs exist.

### Step 4 — Check for integrative compounds
What happens when consequences compound across layers? Three patterns to check by default:
  - **Social aggregation** (individual experiences aggregating into collective signals: backlash, viral discussion, regulatory action). Always check when consumer-facing. Surface in temporal waves if the cascade is multi-stage.
  - **Lock-in asymmetry** (substitute behaviors locking in faster than re-introduction reverses them). Always check when behavior change is involved. Recovery is rarely symmetric with disruption.
  - **Ecosystem cascade** (downstream products, derivatives, integrations inheriting the change). Always check when the artifact is platform-level.

Other compounds may emerge through the cascade. Look for them. Tag with `[Cross-layer + Social Aggregation]`, `[Cross-layer]`, or other appropriate cross-cutting label. Letter-label them (A, B, C) to distinguish from the numbered layer cascade.

### Step 5 — Format output
- **Title:** the question
- **Subtitle:** "X layer-cascade consequences, Y integrative compounds." Concrete counts.

Each consequence (numbered or lettered) has four structural elements:
1. **Heading** with abstract analytical title and bracketed layer tag (`## N. [Title] [Layer]` or `## N. [Title] [Layer A × Layer B]`)
2. **Italic concrete subtitle** directly under the heading. Plain-language summary of what the consequence is, no framework jargon. Readers without PFD context understand the consequence from this line alone.
3. **Body** with mechanism prose plus "What happens:" prediction.
4. **Citations** line at end of body. `**Citations:** Author (Year) for [reason]; Author (Year) for [reason].` 1-3 strongest supporting works from the framework's research base. When applied prediction without direct citation: "Applied prediction; no direct framework citation. Closest adjacent: [related citation]."

Subtitle and Citations are both non-negotiable.

- **Layer cascade:** 5 numbered consequences in cascade order, four-element structure above.
- **Integrative compounds:** separate section, letter-labeled (A, B, C, ...), `[Cross-layer ...]` heading tag, same four-element structure.
- **Closing cue:** End the output with a single italic line:
  > *Initial findings. Ralph Loop a consequence, cite further, switch to solve / evaluate, or ask any follow-up to dig deeper.*

  Single line, italic, on its own. Non-negotiable. No menu expansion.

---

## Anti-Patterns

**Before delivering PFD output, read `ANTI-PATTERNS.md` in full and apply every guard.**

## After Applying PFD

### Insight Log (MANDATORY — every analysis)

Append an entry to `references/insights-log.md` after every PFD derivation or evaluation:

```markdown
### YYYY-MM-DD — [Brief description of what was analyzed]
**Type:** url | text | image | html | css | copy | directory
**Domain:** [e.g., SaaS landing, ecommerce PDP, email, portfolio, dashboard]
**Key finding:** [The non-obvious thing PFD surfaced — one sentence]
**Layer(s):** [L0/L1/L2/L3/L4]
**Promote?:** yes | maybe | no
**Notes:** [Cross-references, patterns, connections to prior findings]
```

Do this even for routine analyses. The insight is sometimes in what PFD struggled with,
what layer was ambiguous, or what the protocol couldn't handle cleanly.

### Accumulated Learnings — sharded corpus (v0.5+)

Learnings are stored as atom files under `references/learnings/`, organized by primary layer. Lightweight index + on-demand atom reads, never eager monolith load.

**Query sequence:**
1. Read `references/learnings/_index.md` — lightweight, one line per learning (scales to 1000+)
2. Scan the index for atoms relevant to the current task; note their paths
3. Drill into specific atoms via `Read` — only the ones you need
4. For programmatic filtering (e.g., "all L2 learnings tagged fluency"), read `references/learnings/_search.json` instead of the markdown index

**Cheapest first:** index scan → targeted atom read → legacy monolith fallback.

**Do NOT eager-load `accumulated-learnings.md`** — that monolith is the pre-migration fallback for L1–L19 only. Read it when the index points at pre-migration content, or as a last-resort fallback for broad context. After Phase 2 bulk migration, it retires entirely.

**Adding a new learning (when `Promote?: yes` in insights-log):**
1. Create atom file: `references/learnings/{layer}/l<NNN>-<slug>.md` with YAML frontmatter (required: `id`, `title`, `layer`, `date`, `contributor`, `source`; optional: `secondary_layers`, `updated`, `related`, `tags`)
2. Regenerate: `python scripts/gen-pfd-index.py` (run from repo root)
3. Commit atom + regenerated `_index.md` + `_search.json` together
4. If the learning changes scoring behavior, bump patch version in `.claude-plugin/plugin.json`

---

## Reference Files

Load these when relevant:

- **`references/learnings/`** — Sharded accumulated learnings (29 atoms across L0/L1/L2/L3/L4/cross/meta). Query via `_index.md` (human) or `_search.json` (machine). Lazy-loaded.
- **`references/accumulated-learnings.md`** — Pre-shard monolith retained for backward compatibility. Do not eager-load; use the sharded loader above.
- **`references/citation-standards.md`** — Required when presenting PFD publicly or to clients. Distinguishes hard science from practitioner synthesis.
- **`references/mvs-psychology-reference.md`** — Per-layer psychology corpus with primary research citations. Every PFD violation traces to a citation here.
- **`references/pfd-spatial-extension.md`** — Load when applying PFD to canvas tools, spatial interfaces, or layout systems (Figma, Miro, Notion, Cognograph).
- **`references/practitioner-corrections.md`** — Practitioner correction layer. Empty by default; populate with audit corrections to lift evaluation accuracy from LLM-baseline to practitioner-grade.

Full framework: `framework/PERCEPTION-FIRST-DESIGN.md` (~870 lines, ~100 citations).

---

## Corpus-Backed Evaluation (v1)

When performing a Mode 1 evaluation, load the corpus for deeper analysis. Mode 2 (solve) optionally loads design-system profiles and practitioner corrections for constraint-setting. Mode 3 (analyze) operates on natural-language input and does not require corpus loading.

For Mode 1 evaluation:

1. Read `corpus/core/tier2-prompt-template.md` for the evaluation protocol
2. Follow the loading sequence in the template (rubric -> constraints -> corrections -> design system profile -> heuristic rules -> worked examples)
3. Apply the evaluation instructions from the template
4. After evaluation, log findings per the Insight Log protocol below

The corpus provides:
- **Heuristic rules** (`corpus/heuristics/`) — specific detection criteria with psychology citations
- **Design system profiles** (`corpus/design-systems/`) — framework-specific detection and fix prescriptions
- **Worked examples** (`corpus/worked-examples/`) — calibration anchors showing what each score range looks like

(Practitioner corrections are tracked in `references/practitioner-corrections.md` — single source of truth.)

**When to use corpus vs. quick evaluation:**
- Quick PFD scan (no URL, just looking at a design): Use the skill's 5-layer stack directly (no corpus needed)
- Full PFD audit (URL provided, detailed analysis requested): Load the corpus per the template
- PFD derivation (generating a design): Load `references/practitioner-corrections.md` + design system profile for constraint-setting

---
