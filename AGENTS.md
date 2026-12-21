# Research workflow

This repository studies synchronizing automata. Work on one precise mathematical question at a time. Write all repository-authored prose, mathematics, headings, summaries, code comments, docstrings, program messages, manuscript exposition and PR descriptions in English. Preserve proper names, source titles, notation and necessary logical negation. Prefer direct statements of hypotheses, conclusions, verified ranges and open questions.

## Read the smallest sufficient context

1. Read [main.md](main.md) and the one relevant `research/main-*.md`. Follow a cross-topic link only when the argument needs it.
2. Read the YAML headers of the immediately useful nodes. Use an ID or filename to locate a statement. Topic indexes are directories for lookup.
3. Match the hypotheses to the instance. Check the alphabet, connectivity, synchronization, whether the starting image must be reachable, the order of quantifiers and the cost of every letter or word. Keep local notation scoped to its route.
4. Use established results as premises. Open the full proof when revising it, investigating a specific contradiction, following a substantial change in a premise or performing a dedicated mathematical review. Consult definitions, constructions and evidence on demand.
5. For a new proof first find the missing implication in the route. Cite existing results by ID and link. Keep proof text in its owning node.

[PROOF.md](PROOF.md) and [global/PROOF.md](global/PROOF.md) resolve legacy bookmarks. Add research to nodes and drafts. The Git history retains prior texts.

## Files and links

- Keep formal mathematical nodes together in `research/`. Use short semantic names such as `def-short-pairs.md`, `lem-prefix-growth.md`, `thm-four-exact.md` and `fail-static-rank.md`. Keep filenames and IDs stable as a route changes. A result has one owner and may serve several topics.
- Split by independent problem, then proof route, then independently reusable definition, lemma, theorem, construction, computation or obstruction. Keep hypotheses with the claim, proof and scope. Split a long derivation at mathematical boundaries with explicit intermediate conclusions. Avoid line-count fragments.
- Use ordinary relative Markdown links. Put direct prerequisite links near the top. Link forward to applications, competing routes and corrections in the body. Keep such navigation out of `requires`. When merging duplicates, retain important anchors and update incoming references. Retire obsolete text through Git history.
- Root `main.md` distinguishes independent targets and points to their maps. Each topic map has **Target**, **Current Result**, **Proof Routes**, **Obstructions**, **Next Steps**. Give the strongest valid result with its assumptions, distinguish ordered steps from parallel proofs, and link each failed route to its counterexample and reusable lemmas. End at the first missing mathematical step. Keep extensive directories in `index-*.md`.

## Four-field interface

Every formal node starts at byte zero with exactly these fields, in order. This example uses the existing [prefix lemma](research/lem-prefix-growth.md).

```yaml
---
id: L-PREFIX-GROWTH
status: proved
statement: "In a synchronizing DFA let |S|=s≥2 and R_d={Sw:|w|≤d}. If c(S)>d then R_d⊊R_{d+1} and |R_d|≥d+1."
requires: [D-AVOID-COMPRESS]
---
```

Use a unique permanent ID. Quote the statement and escape YAML backslashes and quotes. Give the exact reusable assertion, including the domain, assumptions and strength of the conclusion. List the IDs of direct mathematical prerequisites, or `[]`. A reader should be able to use the statement from these interfaces. Keep the dependency relation acyclic. Navigation pages, execution guides and PR drafts are outside this schema.

Read the header without the title or proof. Define local symbols inline or include the definition node directly in `requires` and link it near the top. Put shared notation in that node’s own statement. Replace “as above” or “the stated family” with the actual hypotheses, a construction or a precise existence claim. Keep the verified range and any minimality claim explicit.

Assign `status` to the literal `statement`. A `fail-*` filename identifies a failed approach. For a counterexample, state what the witness achieves, use `proved` or `computer-assisted` according to the evidence, and name the failed inference in the body. For example, a verified instance with P > rt establishes an existence claim and refutes the universal claim P = rt. Update status labels in the topic indexes when the header changes.

| Status | How to use it |
|---|---|
| `proved` | Use the statement directly under its hypotheses. Definitions and proved conditional implications also use this status. Applying a conditional implication requires its antecedent. |
| `computer-assisted` | Use the result within its precise proved reduction and computational coverage. Keep finite statements finite. |
| `conjectured` | An explicit unproved target. Identify every use as conditional. |
| `blocked` | A route with a specific unresolved inference. State the missing step and the strongest available partial result. |
| `refuted` | The statement itself is the false conjecture or inference. Give a counterexample in the body and specify which scope it rules out. |
| `draft` | Provisional reasoning, incomplete checks or exploratory observations. |

Inherit established statuses. A proof whose essential premise is computer-assisted retains that status until an analytic replacement covers the entire needed domain. An independent finite control alongside a complete analytic proof leaves the analytic status intact. Promote a new result after completing its proof or the reduction and verification. If a gap is found, isolate the affected statement, update its dependents and maps, and retain all valid subclaims. Keep a corrected proof and its precise remaining limitations together.

## Research PRs

Use [drafts/](drafts/README.md) for one independent draft `pr-<number>.md` per active research PR. Use a unique topic slug until the number is available. Record tentative derivations, incomplete proofs, computational domains and results, failed steps, counterexamples and proposed node changes. Keep drafts out of trusted dependencies.

During integration compare the current main branch and overlapping PRs. Check quantifiers and possible counterexamples before preferring a stronger formulation. Improve an existing node where possible. Preserve valid variants with different assumptions, and identify superseded steps at their old entry points. Update affected maps, indexes and references. Commit the integrated version, then retire the draft in the branch so Git retains the work. Preserve shared history and use ordinary topic branches and PRs.

## Evidence and review

- Keep programs in `scripts/` and the launcher at [run.py](run.py). Nodes link to source programs. A program can support many nodes. Keep old provenance strings stable when needed for replay. Include the command from the repository root, verification type, exact coverage, expected output and its implication in the node or a linked [execution guide](docs/RUNNING.md).
- State why each finite reduction is necessary or equivalent. Name the search domain, partitions, exclusions, symmetry assumptions, boundary cases and controls. Distinguish exhaustive checks, samples, historical transcripts, failed runs and formal proofs. Timeouts and negative samples leave the untested domain open.
- Prefer mathematical reductions to new enumeration. Reuse programs. Use Python for small independent checks, prototypes and orchestration, and C++17 with assertions for large searches. Partition large runs into disjoint regions. Keep binaries, generated data, logs and intermediate files in ignored `build/`. Maintain source compatibility.
- In Problem 4, try [shared structural reductions](research/lem-prefix-reductions.md), actual prefixes, Johnson geometry, support closure and rank bounds before introducing a new core-specific argument. Identify the missing hypothesis. Preserve validated coverage where an analytic replacement covers just one shape.
- Keep manuscripts in `papers/` and Lean sources in `formal/`. Use the lemmas that serve the manuscript's theorem. State the precise scope of any formal check. Research work here uses Markdown and existing programs.
- Before submitting, review the mathematical delta, hypotheses, dependency direction, statuses, English text, relative links, legacy bookmarks, commands and relevant existing checks. Verify that the two maps lead a fresh reader to the current boundary. Run `git diff --check` and inspect the staged changes. Preserve other contributors' work.
