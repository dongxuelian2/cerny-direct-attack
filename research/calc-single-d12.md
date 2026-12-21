---
id: C-SINGLE-D12
status: computer-assisted
statement: "At (13,9,1) equality 12 both B0/C4/D12 and B4/C0/D12 are excluded over arbitrary finite alphabets."
requires: [C-C4-FOURTH, L-COMMON-BLOCK]
---

# Two complete singleton-C/D12 conditional exclusions

[Route](main-entrances.md) · Uses [C-C4-FOURTH](calc-c4-fourth.md), [L-COMMON-BLOCK](lem-common-block.md)

**Scope.** This local argument records an intermediate restriction. The full $(13,9,1)$ calculation is in [the entrance audit](thm-eleven-audit.md). For all codimension-four parameters see [the final bound](thm-four-exact.md).

<a id="problem4-singleton-c-d12-unrestricted-exclusion"></a>
<a id="problem4-singleton-c-d12-unrestricted-exclusion--two-complete-singleton-cd12-conditional-exclusions"></a>

At (13,9,1), assumed equality12, both third types b1_in_c1_third3
(B0,C4,D12) and b1_out_c2_third3 (B4,C0,D12) are impossible for
binary and arbitrary finite alphabets under SC/sync. No exact F value
or numerical alphabet separation follows from these conditional cuts.

For B0/C4 the accepted complete fourth-space classification has just
E5 and E15, with8 and16 labels. All individual fields,16 and12,
and all Boolean companions are retained. There are no additional
covered companions. Each case has actual preC=D and preD=E suppliers.
[Unrestricted B0/C4/D12 fourth exclusions](calc-c4-d12.md#problem4-c4-d12-unrestricted-exclusion) excludes both E geometries on paper,
using only outside-K injectivity, the accepted P5 cover, mandatory P7
isolation, and SC/sync. The E5 proof first forces every letter's full
image to cover O and then uses a last entrance into the two-state D;
it does not assert entering letters preserve O. The E15 proof either
constructs a forbidden short pair or makes state1 backward closed.

The other root is transported by (0 4), fixing A3,D12,K12 and all
ordinary states. Both actual third inventories have identical eight
fields and fourteen parent pairs under this permutation. Removing the
mandatory singleton in the original cover leaves K12 in both cases.
The original three-state cover itself need not be preserved.
Every D label is covered (one label in each root). Fresh E labels
are all ordinary singletons or one guard plus one ordinary state:
8+16=24 labels per root. The swap of guards1/2 and the ordinary
permutations transport canonical E5/E15 to every label. The complete
annihilator basis, all individual preimage columns, initial families,
mandatory intersections and Boolean coefficient identities transport
along with them. No extra-letter or extra-fiber case is omitted.

The independent composition checker enumerates every labelled fresh E
candidate by cover/incomparability/rational rank/initial-set conditions,
then individually checks the transported fields and Boolean identities
for all24 labels in each root. It also checks literal conjugated short
words and reset controls. The E5 70-set and E15 56-set families are
literal Python sets; no uint64 truncation is permitted.

Each binary root previously retained nine parent pairs after five
historical common-block exclusions. This proof removes18 previously
remaining pairs, not28 as new removals. It excludes two unrestricted
third types, with twoD labels and48E labels in total. Neither whole
B/C joint nor either F(13,9,1) extremum is determined here.

**Related checks.** [check_singleton_c_d12_unrestricted_composition.py](../scripts/problem4/check_singleton_c_d12_unrestricted_composition.py)
