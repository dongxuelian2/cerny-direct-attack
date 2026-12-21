---
id: T-WEIGHTED-CLASS-RETURN
status: proved
statement: "For classes C,O of sizes 2≤h≤t, a injecting C into O and cycling O, b permuting C and mapping O onto C, reset cost on C equals the weighted reset cost of (a^j b)|C at costs j+1 for 0≤j≤t."
requires: [D-ACTIONS]
---

# Exact weighted returns and larger-cycle class-reset pressure

[Route](main-quotients.md) · Uses [D-ACTIONS](def-actions.md)

<a id="direct-attack-weighted-class-reset-pressure"></a>
<a id="direct-attack-weighted-class-reset-pressure--exact-weighted-returns-and-larger-cycle-class-reset-pressure"></a>

Date: 2026-10-01. The unrestricted proposal

    reset_A(C) <= (|C|-1)(n-1)

remains **OPEN**. This continuation gives an exact scorer for the fixed
two-class schema and fresh finite evidence at much larger n. It does not
establish the proposal, a new unrestricted reset bound, publication
priority, or a **FORMALLY VERIFIED** result.

<a id="direct-attack-weighted-class-reset-pressure--exact-weighted-identity-proved-on-paper"></a>
## Exact weighted identity: PROVED on paper

Fix C={0,...,h-1}, O={h,...,h+t-1}, with h>=2 and t>=h. Letter a
injects C into O and is the full t-cycle on O. Letter b permutes C and
maps O onto C. This is a congruence; every candidate is strongly
connected. From a C-state, a enters O; from any O-state its a-orbit is
all of O, and b reaches every C-state.

Consider the h-state alphabet of actual C-return transformations

    B_0 = b|C,             weight(B_0)=1,
    B_j = (a^j b)|C,       weight(B_j)=j+1,  1<=j<=t.

On the nonempty subsets of C, let d_weight(C) be the minimum total
weight of a path from C to a singleton, or infinity if no such path
exists. Then, exactly,

    reset_A(C) = d_weight(C).

Proof. Every image of C is wholly in C or wholly in O. On either class,
a preserves cardinality, because its restriction to C is injective and
its restriction to O is a permutation. Thus every **shortest** resetting
word from C ends in b. (An arbitrary resetting word need not end in b:
one may append a after reaching a singleton.) Its unique decomposition
at successive b letters is a concatenation of blocks b or a^j b,
j>=1. After the first a of a positive block, the image lies in O;
therefore on C the block a^j b has the same transformation as

    a^(1+((j-1) mod t)) b.

Replacing a longer block by this representative preserves every
successive C-image and never increases length. Every shortest ordinary
reset therefore produces a weighted path of cost no greater than its
length. Conversely, every weighted path expands to its literal blocks
and produces an ordinary word of exactly that path's cost. The two
inequalities give equality, including equivalence of nonsynchronization.

If two return blocks have the same transformation on C, retaining the
cheapest weight preserves every subset transition and can only shorten
an expanded word. There are at most h^h distinct transformations and
at most 2^h-1 nonempty subset vertices. Unlike the previous full-state
64-bit subset scorer, the state count n=h+t can exceed 64 without
affecting subset mask width. The new native implementation uses only
h<=6 in its large-cycle stream and h<=3 in its exhaustive stream; no
unbounded-size implementation claim is made.

The already proved full-reset relation also applies:

    rt(A) = 1 + reset_A(C).

Indeed the first b in any full reset maps its pre-b image, either Q
or O, onto C. Removing any preceding a-prefix saves letters; an a-only
word cannot reset Q. Starting with b and a shortest C-reset attains the
displayed value. Hence weighted synchronization is full synchronization
for this schema, rather than merely pair or first-drop compression.
