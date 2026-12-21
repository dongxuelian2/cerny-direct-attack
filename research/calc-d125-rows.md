---
id: C-D125-ROWS
status: computer-assisted
statement: "At (13,9,1) equality 12 in B0/C4/D125 with K12 covering P₅, the fourth-type inventory is E6,E16,E126."
requires: [C-C4-FOURTH]
---

# Complete binary B0/C4/D125 fourth row domains

[Route](main-binary-flags.md) · Uses [C-C4-FOURTH](calc-c4-fourth.md)

**Scope.** This local argument records an intermediate restriction. The full $(13,9,1)$ calculation is in [the entrance audit](thm-eleven-audit.md). For all codimension-four parameters see [the final bound](thm-four-exact.md).

<a id="problem4-c4-d125-row-cover"></a>
<a id="problem4-c4-d125-row-cover--complete-binary-b0c4d125-fourth-row-domains"></a>

Conditional at(13,9,1), ac=12, B={0}, C={4}, D={1,2,5}, K={1,2}
covering P5. The complete B0/C4 fourth classification has exactly
E={6},{1,6},{1,2,6}, all retained for unrestricted alphabets. There are
nine binary field pairs in each domain; the five old third profiles
with both preC=D are excluded by the uniform common-block trap and
already have no fourth incoming-capacity extensions at this D.

Every letter uses exact preA,preB,preC,preD membership atoms. The output
atoms are{0},{1,2,5},{3},{4},{6,7,8,9,10,11,12}. In particular the
three-point output atom125 must remain unsplit. Generate every outside-K
injection within each target atom and every guard1/2 assignment avoiding
outputs of mandatory inputs. The independent native recursion assigns
all inputs directly. Empty input groups are valid.

The45/36/27 initial nine-set families contain3 and meet B,C,D,E once.
They contain every actual image through seven. Their intersections are
{0,3,4,6} for E6 and{0,3,4} for E16,E126; these are P7-isolated by the
mandatory-core theorem. No D endpoint is individually protected unless
it is in that intersection. Individual powers require rank nine and
protected3 through eleven, with family membership through seven. The
45-set masks use uint64_t with an explicit bit44 control; no wide-family
D12/E5 input is accepted by these specialized scanners.

The full720-element stabilizer fixes0..6 and permutes7..12. It preserves
all atoms, preimage fields, fiber labels and initial families. First-row
normalization computes every conjugate and its least row. Every retained
row has an explicit pointwise witness. Exact cache transport for f^g
uses k(g(q))=g0(q); the cache clears per geometry. The second row remains
fully labelled, so simultaneous conjugation also transports S and
covers every actual binary row pair. No orbit representative is used as
an unlabelled second letter.

Reverse pair BFS and scalar forward relaxation independently check
synchronization, mandatory P7 isolation and outside-K P5 isolation;
connectivity and pure powers use different algorithms. The forward
implementation verifies every pointwise transport and transformed
initial mask rather than independently trusting canonical row choice.
A positive needs ordinary safe-prefix BFS through eleven, an actual
Q-to-S reaching word, exact ac=12 and reset verification before affecting
any F value. A negative needs all three fourth alternatives and all nine
remaining original third pairs. These binary pair scans do not exclude
unrestricted alphabets or imply a new global extremum by themselves.

**Related checks.** [check_c4_d125_fourth_rows.py](../scripts/problem4/check_c4_d125_fourth_rows.py)
