---
id: C-SINGLE-D15-E25
status: computer-assisted
statement: "The two-root singleton-C/D15 calculation excludes E25 at (13,9,1) equality 12."
requires: [C-C4-FOURTH]
---

# Two-root singleton-C/D15/E25 fourth cut

[Route](main-entrances.md) · Uses [C-C4-FOURTH](calc-c4-fourth.md)

**Scope.** This local argument records an intermediate restriction. The full $(13,9,1)$ calculation is in [the entrance audit](thm-eleven-audit.md). For all codimension-four parameters see [the final bound](thm-four-exact.md).

<a id="problem4-singleton-c-d15-e25-exclusion"></a>
<a id="problem4-singleton-c-d15-e25-exclusion--two-root-singleton-cd15e25-fourth-cut"></a>

At (13,9,1), equality12, the E25 fourth extension is impossible in
both b1_in_c1_third4 (B0/C4/D15) and b1_out_c2_third4 (B4/C0/D15),
for arbitrary finite alphabets. No whole third type, numerical value
or alphabet separation is determined by this conditional cut.

[Unrestricted B0/C4/D15/E25 exclusion](calc-c4-d15-e25.md#problem4-c4-d15-e25-unrestricted-exclusion) proves the first normalized case
using all twelve individual fields, exact suppliers, residual K12,
mandatory H isolation, synchronization and SC. A mixed O kernel either
produces a forbidden short pair or saturates a two-by-two image trap
and forbids synchronization. Without an O kernel, mandatory isolation
blocks the only transition that could make state5 accessible from
outside. The saturated subcase genuinely requires synchronization;
SC/nonsynchronizing controls are explicitly retained.

The swap(0 4) transports the proof to B4/C0, preserving H, K and O.
The original larger cover need not be preserved. For each root the
sixteen D labels are {g,q}, g in K, q in5..12. Its E label is uniquely
{the other guard,q}. Guard swaps and ordinary-state permutations
transport every exact field, initial family and Boolean companion.
The checker verifies all32 labelled extensions and128 Boolean
identities, and transports the literal boundary merge/reset.

Each normalized E25 domain has nine formal binary fourth pairs.
Both domains are excluded, but all14 parent binary profiles still
extend through other E. No parent pair or whole third is removed.
Together with the previously proved E12 exclusion, normalized C4/D15
retains E6,E16,E26,E126: four geometries,28labels and100pairs.
D5 retains four geometries,29labels and164pairs. Thus the C4 fourth
frontier is8geometries/57labels/264binary pairs. Broad binary third
142/683, joint22/42, geometric187 and unrestricted third345 remain
unchanged; both F(13,9,1) intervals remain[11,12]. These branch counts
are auxiliary admission counts, not counts of actual automata.

Independent controls match4,760 individual rows at n6..9 and cover
87,296 complete ordered binary supplier alphabets through n8 and
230,784 distinct ternary supplier sets through n7. Another24,000
seeded larger alphabets support the proof without proving a negative
theorem. The SC/sync boundary has (J-pair,R-pair) depths(5,6), so the
five-letter mandatory contradiction is necessary in this control.
It is not an attaining example for the manuscript invariant.

**Related checks.** [check_singleton_c_d15_e25_transport.py](../scripts/problem4/check_singleton_c_d15_e25_transport.py)
