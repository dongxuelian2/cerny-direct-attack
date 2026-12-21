# The eleven-step boundary and protected entrances

<a id="branches"></a>

[All topics](../main.md) · [Node index](index-entrances.md)

## Target

Exclude a twelve-letter avoid-or-compress delay at $m=4$ by following preimages of protected states. Isolate which parts use $q=12$ and which survive one extra unit of slack.

## Current Result

For every $r\ge1$ and both alphabet conventions the value is eleven at $q=12$ by [T-TWELVE-STRIP](thm-twelve-strip.md) and at $q=13$ by [T-THIRTEEN-STRIP](thm-thirteen-strip.md). These computer-assisted strip proofs are independent routes to cases of [the full codimension-four formula](thm-four-exact.md).

## Proof Routes

- **Equality at $(13,9,1)$.** [Arrival constraints](lem-arrival-isolation.md) → [13 two-cover and 12 three-cover shapes](lem-third-cores.md) → [full Boolean audit](thm-eleven-audit.md). The enlarged test allows all ordered first and second entrance sizes from one to three and their overlaps, including $K_4$. [Contraction](thm-twelve-strip.md) gives the whole strip.
- **Alternative exclusions.** [First](thm-first-entrance.md) and [second](thm-second-entrance.md) three-point entrances can be removed separately. [Overlap](thm-overlap-cut.md) leads to [nine triangle-free cores](thm-overlap-nine.md). [Disjoint flags](thm-full-flag.md) and the [local profiles](main-binary-flags.md) cover different subcases.
- **One unit of slack.** [The initial 12 bound](thm-thirteen-upper.md) → [first split](lem-initial-flags.md) → [extinction at nine](thm-first-split.md). [Later splits](lem-delayed-split.md), [letter powers](lem-labelled-terminal.md) and [actual images](lem-literal-prefix.md) give [the final 11 bound](thm-thirteen-strip.md). [Terminal equivalence](thm-terminal-equivalence.md) explains how to test a surviving alphabet.

## Obstructions

[Withdrawn searches](note-peeling-audit.md) have no coverage guarantee. [Sampled synthesis](note-joint-synthesis.md) cannot exclude an orbit. A formally feasible terminal layer still requires full-state avoidance and realizability. Use [L-FULL-AVOIDANCE](lem-full-avoidance.md) and [L-EXPANDED-QUOTIENT](lem-expanded-quotient.md).

## Next Steps

For transfer to larger $q$, combine [protected contraction](main-protection.md) with [ordered-prefix symmetries](lem-prefix-orbits.md) and [periodic isolates](lem-periodic-isolates.md). The eleven-step strips themselves are settled.
