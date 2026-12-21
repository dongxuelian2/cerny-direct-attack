---
id: C-ELEVEN-EXCLUSION
status: computer-assisted
statement: "In the n≥16 fifteen-step defect-five candidate reduction, τ(P₉)=4 and 5≤N(P₉)≤10 after the eleven-vertex exclusion."
requires: [L-ELEVEN-PLATEAU]
---

# Excluding every eleven-vertex early core

[Route](main-five.md) · Uses [L-ELEVEN-PLATEAU](lem-eleven-plateau.md)

**Later result.** See [the exact codimension-five theorem](thm-five-exact.md) for the final bound. The domain below is an intermediate step.

<a id="problem4-five-fifteen-eleven-excluded"></a>
For a strongly connected synchronizing automaton of n≥16, if |S|=n−5 and c(S)≥15, then

$$
 \boxed{\tau(P_9)=4,\qquad5\le N(P_9)\le10.}     \tag{F15-N10}
$$

When the vertex cover number is five, all 2294 kernels can be completely excluded. When the vertex cover number is four, the analytic proof has restricted N to at most eleven elements; in this case, the earlier layer kernel consists precisely of 90 classes and 3595 later layer closed domains.
The complete coverage is as follows, distinguishing between components that have ended normally and the overall tasks that were interrupted:

| Number of points not appearing in the later layer | complete domain number | ground for exclusion |
|---|---:|---|
| two points | 2065 | 883 of them are excluded by the current necessary filtering; the remaining 1182 are included in the previously complete 1201 domain and match the common exit conditions for execution. |
| a point | 1530 | The original execution has been completely completed. The 89 class of kernels covers the 1504 domain; the 26 domain of the last kernel was completely eliminated by the combined assistance of the maximum source. |
| total amount | 3595 | All necessary domains have been excluded; no omission has occurred. |

The 89 completed components of the original core-by-core run have canonical indices 0,…,89 except 82. Each reports completion of every internal domain with zero joint vectors. Their graph masks and raw domain counts agree entry by entry with the complete static classification, totaling 3,517 raw domains. The unfinished component is excluded from the count.
This time, the entire original task was ultimately interrupted in order to avoid duplicate calculations.**There is no unified operation that can be considered a normal termination of type 90 in one go.** For the above 1504, only the cases with a single omission are considered, and such cases are not counted repeatedly together with those with two omissions.

The final tight core mask=34942621298459136, the number of original domains 78, with the exact number of omissions being 26.
Applying the auxiliary maximum set theorem from the previous section to this 26 domain, each domain is divided into two common R₀ branches.
**52/52 The branch ends normally, and the indicator value for zero union exists.** Both complete sets of two letters generate signatures and arrows that match item by item; the program exits normally with a code of zero, taking 287.012 seconds (while running in parallel with other tasks). For the combined row — and column SAT, it is also necessary to check connectivity and reachability using the complete quotient graph.
Each SAT model requires certain relaxations; in this case, all are UNSAT, and the total number of enumeration cases does not include those where the boolean indicator values are treated as distance vectors. The 26 different domain numbers, along with the two R₀ branches for each domain, were checked individually; no incomplete branches or randomly negative results were used to fill in the gaps.

Among the current 883 filters that involve double omissions, 19 of them are already included in the old 1201 matching dynamic domains. Therefore, the combined count of these two types of rows is 883+(1201−19)=2065; there is no additional increase of 2084.
Since all eleven point domains are empty, (F15-N10) is obtained. This result holds for any finite alphabet; there is no requirement that the initial set be reachable, and there is neither a formalization of Lean nor an independent proof certificate.

**Complete computation of the remaining domain from 5 to 10 o'clock.** In the earlier layer, from 5 to 10 o'clock, there are 4568 types of tight core elements. Two of these types are excluded based on the entrance conditions. In the original closed domain of the later layer, there are 3245386 elements; currently, 38398 of them need to be filtered out, leaving**3206988 ones** The newly unified execution process generates complete single-step domains for each of these remaining domains one by one, and verifies the other complete generation sequence to perform an existence check on the joint row —.
Previous runs were interrupted as required; the final print progress indicated that there were 285952/3206988 domains, and the joint existence indicator values for all of them were zero. Each of the 256 domains was printed once; unfinished items and those still in progress were not included in this count.
The parallel completion order is not an initial segment of the canonical indices. It cannot justify skipping the same number of canonical domains or promoting these local negative results to full coverage. Performance samples contribute no additional coverage.

The subsequent optimized version was run from the beginning and has now been completely completed. The terminal output provided by the user showed `completed=3206988/3206988 cumulative_joint=1`, followed by the normal printing of the complete `COMPLETE target=15 early=5..10` and `Completed in 22923.697s`.
During the dynamic phase, 22922.9 seconds are required, and 24 working threads are involved; the terminal parameters are as follows:
`selected_dynamic=3206988 paired_letters=1 min_rows=0 sample_domains=0
single_omission=0 selected_core=-1 selected_domain=-1 joint_sat=1
plateau=0 quotient_sc=1 parallel_domains=1 dynamic=1 letter_control=1`.
Therefore, it is neither sampling nor does it impose any restrictions on the number of rows, the kernel, the domain, or the type of omission.
3245386−38398=3206988, which is consistent with the completely reconstructed static classification.
The results this time are based on the complete progress provided by users, terminal summaries, and confirmation records of the sole survivor; no six-hour global computation was re-performed before the submission of this round.

`joint=1` represents the sum of the indicator values indicating the joint existence of all domains; it signifies that exactly one domain satisfies the conditions under the old relaxation scheme, and thus it does not constitute a distance model. This domain is precisely core=447, mask=4185720, domain=0, named=8, rows=7,11,112,176, which have already been ruled out through analytic proof in the following text.
the rest**3206987 domains** have no common necessary vector. The completed run used the earlier relaxation without the later existence condition on entry of an exterior pair. It gives no full-domain replay with that new condition.
The total number of names can still be eleven; (F15-N10) only applies to non-isolated kernels in the later layer, and the two concepts are not confused.

**Related checks.** [fifteen_low_cover_domains.cpp](../scripts/problem4/fifteen_low_cover_domains.cpp)
