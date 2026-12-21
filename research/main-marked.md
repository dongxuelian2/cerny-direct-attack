# Marked-state mergers in Figure 3

[All topics](../main.md)

## Target

Determine the shortest original word that merges the distinguished state with another state in the completed Figure 3 family, and separate that objective from resetting the whole machine.

## Current Result

For $p\ge3$ on $3p$ states, the optimum marked cost at state 0 is $4p$ by [T-MARKED-FIGURE](thm-marked-figure.md). The family admits a reset of length $3p^2+4p-1$ by [T-FIGURE-RETURN](thm-figure-return.md). The latter is an upper bound.

## Proof Routes

- Start with the [completed transitions](def-figure-three.md). The word $(ba)^p(ab)^p$ merges 0 and 2. [T-MARKED-FIGURE](thm-marked-figure.md) rules out every shorter word merging 0 with any other state.
- Independently, [the return construction](thm-figure-return.md) controls a full reset. See the [Figure 3 notes](../papers/figure3/README.md) for the source convention.

## Obstructions

In the literal Proposition 7 extension the new letter squares to a reset and the marked cost is two for $n\ge3$ by [F-MARKED-SQUARE](fail-marked-square.md). This version cannot give the proposed quadratic marked delay.

## Next Steps

Any repaired extension needs a fresh lower bound against all short original words. Check the image under the square of the added letter first. Keep the completed transitions fixed when applying the $4p$ theorem.
