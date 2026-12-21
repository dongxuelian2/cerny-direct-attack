# Research drafts

Start from the [research map](../main.md). Each independent research PR uses one file here, named `pr-<number>.md`. Before a PR has a number use `pr-<short-topic>.md`. Keep separate experiments for the same PR in that file.

Copy the following outline into the draft.

```markdown
# Question and scope

Name the target, topic map, relevant IDs and precise hypotheses.

## Derivations and tentative claims

Separate deductions from conjectures. Record changes of notation.

## Proof in progress

Include intermediate claims, proof steps and unresolved inferences.

## Computations

Name the program, command, assumptions, tested range and expected result.
Separate exhaustive coverage from samples and interrupted runs.

## Failed routes and counterexamples

State the defeated inference and give a reproducible witness.
Identify any intermediate lemmas that survive.

## Proposed integration

List edits to existing nodes, genuinely new results and affected maps.
Identify status changes and superseded statements.
```

A draft supplies working context. Reference established results through their formal nodes. At integration, compare overlapping arguments, promote valid mathematics, retain useful negative results, update the maps and check links. Remove the integrated draft from the live tree in a subsequent commit. Its history stays on the branch. See the [node and evidence rules](../AGENTS.md).
