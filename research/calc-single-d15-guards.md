---
id: C-SINGLE-D15-GUARDS
status: computer-assisted
statement: "The indicated guarded fourth types in the two-root singleton-C/D15 domain fail the equality-12 test."
requires: [C-C4-FOURTH]
---

# Two-root D15 guarded fourth cuts

[Route](main-entrances.md) · Uses [C-C4-FOURTH](calc-c4-fourth.md)

**Scope.** This local argument records an intermediate restriction. The full $(13,9,1)$ calculation is in [the entrance audit](thm-eleven-audit.md). For all codimension-four parameters see [the final bound](thm-four-exact.md).

<a id="problem4-singleton-c-d15-guarded-exclusion"></a>
<a id="problem4-singleton-c-d15-guarded-exclusion--two-root-d15-guarded-fourth-cuts"></a>

Conditional on equality12 at (13,9,1), both E16 and E126 are impossible
in b1_in_c1_third4 (B0/C4/D15) and b1_out_c2_third4 (B4/C0/D15),
for arbitrary finite alphabets. Four normalized fourth extensions are
removed; neither whole D15 third type nor any parent pair is removed.
Both numerical extrema remain[11,12]; no alphabet separation follows.

[Unrestricted B0/C4/D15/E16 and E126 exclusion](calc-c4-d15-e16.md#problem4-c4-d15-e16-e126-unrestricted-exclusion) proves the first root.
The E126 seed graph has two independent n-2-sets, excluding it by
[Finite independent-image trap](lem-independent-trap.md#problem4-finite-independent-image-trap). For E16, an O kernel or kernel25
likewise produces a two/three-image trap. Without these kernels,
mandatory isolation fixes the moving/preserving actions. SC forces
a T6->1 transition, which either gives the triangle trap or a free
five-letter merger; its remaining four-cycle action then merges a
mandatory pair in five. Synchronization is retained wherever required.

The swap(0 4) transports every premise to the second root. For each
root D has16 labels {g,q}, g in K12 and q in5..12. Each displayed
E has7 labels: E16={g,e}, E126=K union {e}, where e is an ordinary
state distinct from q. Guard swaps and ordinary relabelings preserve
the residual cover and all exact fields and Boolean companions. The
old larger cover need not be preserved. The independent transport
checker tests all448 labelled extensions and1792 Boolean identities,
including the complete nine-set families and mandatory intersections.
Both structural boundary merge/reset words are literally transported.

Each normalized E has nine formal binary fourth pairs. Thus36 pairs
across the two roots are excluded. With the previous E12/E25 cuts,
normalized C4/D15 retains E6,E26: two geometries,14labels and82pairs.
Both remaining E still cover all14 original parent profiles. D5 is
unchanged at4geometries/29labels/164pairs. The C4 fourth frontier is
therefore6geometries/43labels/246binary pairs. Wider binary third142/683,
geometric187, joint22/42 and unrestricted third345 remain unchanged.
These are conditional admission counts, not actual automaton counts.

Complete finite controls independently match8,576 individual rows at
n7..9,146,432 ordered binary supplier alphabets through n8 and454,656
distinct ternary supplier sets at n7. Another36,000 seeded larger
alphabets support the proof without proving a negative theorem. The
finite-image lemma is separately checked on all65,536 labelled binary
alphabets at n4 and32 graphs per alphabet, with h=1,2. The76,560
qualifying graph/depth controls are confirmed by forward pair and
full/subset BFS. The E16/E126 SC/sync boundary depths(J,R) are(6,5)
and(6,4), respectively; weaker P4/P3 covers do not suffice for these
structural controls. No boundary control is an attaining F witness.

**Related checks.** [check_singleton_c_d15_guarded_transport.py](../scripts/problem4/check_singleton_c_d15_guarded_transport.py)
