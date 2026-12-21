---
id: C-C14-D12-D24
status: computer-assisted
statement: "At binary (13,9,1) equality 12 neither B0/C14/D12 nor B0/C14/D24 survives the fourth-row test."
requires: [C-C14-FOURTH, C-D12-COVER]
---

# Whole binary D12 and D24 third-type exclusions

[Route](main-binary-flags.md) · Uses [C-C14-FOURTH](calc-c14-fourth.md), [C-D12-COVER](calc-d12-cover.md)

**Scope.** This local argument records an intermediate restriction. The full $(13,9,1)$ calculation is in [the entrance audit](thm-eleven-audit.md). For all codimension-four parameters see [the final bound](thm-four-exact.md).

<a id="problem4-b1-d12-d24-exclusion"></a>
<a id="problem4-b1-d12-d24-exclusion--whole-binary-d12-and-d24-third-type-exclusions"></a>

Conditional at n=13, |S|=9, ac(S,{3})=12, B0,C14 and K12
covering P5. This result concerns two conditional binary third types,
not the whole B0/C14 joint, an unrestricted exclusion or an F value.

D12 has exactly three fourth geometries: E5,E15,E25, with eight
labels each. D24 has those three and E125, also with eight labels
each. The frozen complete fourth audit already excludes D24/E125:
its one-count equations force4 and5 mandatory, while4 belongs to
the immediate clique C14, contradicting mandatory P7 isolation.

Every other binary field pair is covered by [Complete fourth row cover for D12 and D24](calc-d12-cover.md#problem4-d12-d24-row-cover).
For each D, the three remaining E types have9,3,12 field pairs.
All three original third pairs (1,5),(2,4),(4,5) occur in each
fourth record and all48 admitted fourth pairs are checked.

Boolean companions are retained. At D24/E15, the column identity
1_{25}=1_E+1_D-1_C forces a one-count companion25. At D24/E25,
1_{15}=1_E+1_C-1_D forces companion15. Both are in the earlier
complete preD and field-pair inventory; the raw row generator and
independent atom reconstruction include the entire admitted set.
The initial families therefore automatically meet these companions
once, which is checked for every literal initial nine-set.

| D | E | raw individual rows | representative pairs per algorithm |
|---|---|---:|---:|
|12|5|1370880|27205920|
|12|15|725760|8779680|
|12|25|887040|16168320|
|24|5|2499840|70801920|
|24|15|725760|8159760|
|24|25|2096640|31459680|

Both independent scans exclude every candidate in these six domains.
Totals are8305920 raw individual rows,4122720 retained row transports
and162575280 representative pairs per algorithm. Ordinary-state orbit
reduction uses every5040 permutation fixing0..5, retaining every
labelled second letter. Pointwise witnesses, full retained-row hashes
and64-bit initial-image masks are independently checked. The reverse
and forward scans differ in cut order and therefore in rejection
histograms; their complete row domains and representative counts agree.
All final rejections precede candidate BFS. No uninvoked candidate
routine is used to certify this negative result.

For any actual binary automaton of either third type, a fresh E is
supplied by the complete fourth-entrance theorem. Every possible E
then falls into one of the excluded domains above, or D24/E125.
Thus both whole binary third types are impossible. Relabelling the
fresh E point to5 covers all eight labels in each geometric type.
The removed third IDs are b1_in_c3_third3 and b1_in_c3_third5, each
with one D label and three original pairs. Larger alphabets retain
E5,E15,E25 for both D types. The new scans cover exactly two letters
and do not justify transferring binary negatives to larger alphabets.

The broad binary third frontier becomes148 typed orbits/761 pairs.
The B0/C14 binary D types still remaining are D15 and D25, with
ten fourth geometries/52 E labels/98 field pairs and17 original
third pairs. Unrestricted fourth20/128 and both F(13,9,1) intervals
[11,12] remain. No numerical alphabet separation is established.

**Related checks.** [check_b1_d12_d24_composition.py](../scripts/problem4/check_b1_d12_d24_composition.py)
