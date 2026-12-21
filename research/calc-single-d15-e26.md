---
id: C-SINGLE-D15-E26
status: computer-assisted
statement: "The two-root singleton-C/D15 calculation excludes E26 over arbitrary finite alphabets at equality 12."
requires: [C-C4-FOURTH]
---

# Two-root unrestricted D15/E26 fourth cut

[Route](main-entrances.md) · Uses [C-C4-FOURTH](calc-c4-fourth.md)

**Scope.** This local argument records an intermediate restriction. The full $(13,9,1)$ calculation is in [the entrance audit](thm-eleven-audit.md). For all codimension-four parameters see [the final bound](thm-four-exact.md).

<a id="problem4-singleton-c-d15-e26-exclusion"></a>
<a id="problem4-singleton-c-d15-e26-exclusion--two-root-unrestricted-d15e26-fourth-cut"></a>

At (13,9,1), equality12, E26 is impossible in both b1_in_c1_third4
(B0/C4/D15) and b1_out_c2_third4 (B4/C0/D15), for any finite alphabet.
This removes two normalized fourth domains, not either whole third type.
No numerical F value, alphabet separation or full answer is inferred.

[Unrestricted B0/C4/D15/E26 exclusion](calc-c4-d15-e26.md#problem4-c4-d15-e26-unrestricted-exclusion) proves the first root. The exact
suppliers produce matching15,26 in P2. The P3 two-cover classification
and finite-image obstruction rule out any further P2 edge. Every exact
field then sends inverse matching pairs only to matching pairs, so
P2=P3 and the pair recurrence stabilizes forever. This contradicts
synchronization without requiring SC or mandatory H isolation. Letters
supplying both D and E are explicitly retained.

The swap(0 4) transports all premises to the second root. D has16
labels {g,q}, g in K12, q in5..12. E has7 labels {the other guard,e},
where e is ordinary and differs from q. All224 extensions across both
roots are checked, with sixteen exact individual fields per extension
and896 Boolean identities. The full nine-set initial families have60
members and intersectionH. Every companion transports; none is omitted.
The old larger cover need not be preserved, only residual K12.

Each normalized E26 domain has41 formal binary fourth pairs. Removing
both gives82 cuts across the roots. E6 alone still covers all14 parent
profiles, so no new parent pair or whole third is removed. Normalized
C4 D15 retains only E6: one geometry,7labels and41pairs. D5 stays at
four geometries,29labels and164pairs. The C4 fourth frontier is therefore
5geometries/36labels/205binary pairs. Broad binary third142/683,
geometric187,joint22/42 and unrestricted third345 remain unchanged;
both F(13,9,1) extrema remain[11,12]. These are conditional admission
counts, not counts of actual automata.

Independent finite controls preserve all sixteen fields and dual
suppliers, and test synchronization without an SC filter. Short merging
words are computed by forward pair BFS and literally verified; distances
are independently compared with reverse pair BFS. Nonsynchronizing
cover cases have image-family or stabilized-pair-graph certificates.
Sampling supports the proof without proving a negative theorem.
Boundary controls are structural controls, not attaining F witnesses.

**Related checks.** [check_singleton_c_d15_e26_transport.py](../scripts/problem4/check_singleton_c_d15_e26_transport.py)
