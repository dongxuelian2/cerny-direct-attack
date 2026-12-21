---
id: T-THIRTEEN-STRIP
status: computer-assisted
statement: "For every r≥1, F_bin(r+13,r+9,r)=F(r+13,r+9,r)=11."
requires: [T-FIRST-SPLIT, L-DELAYED-SPLIT, L-LABELLED-TERMINAL, L-LITERAL-PREFIX, T-THIRTEEN-UPPER, T-TWO-BLOCK]
---

# Excluding all splits gives eleven on the q = 13 strip

[Route](main-entrances.md) · Uses [T-FIRST-SPLIT](thm-first-split.md), [L-DELAYED-SPLIT](lem-delayed-split.md), [L-LABELLED-TERMINAL](lem-labelled-terminal.md), [L-LITERAL-PREFIX](lem-literal-prefix.md), [T-THIRTEEN-UPPER](thm-thirteen-upper.md), [T-TWO-BLOCK](thm-two-block.md)

<a id="problem4-q13-remaining-three-cores"></a>
<a id="problem4-q13-remaining-cores"></a>
<a id="problem4-q13-exact-eleven"></a>

**Computational auxiliary theorem.** For each integer r≥1,

$$
\boxed{F_{\rm bin}(r+13,r+9,r)=F(r+13,r+9,r)=11.}\tag{Q13.11}
$$

**Complete dependency chain.** [Exclusion of equality holds for fourteen states](thm-thirteen-upper.md#problem4-q13-second-layer) gives the upper bound twelve for arbitrary r. If an original instance attains twelve, (S1.2) forces all letters to share a unique exterior first entrance. Protected contraction and the converse proof of [terminal existence equivalence](thm-terminal-equivalence.md#problem4-terminal-original-class-equivalence) place it in the fourteen-state necessary flag domain enumerated here. The reduction retains the required avoidance from Q and target reachability in the four-protected-point expansion. It does not assume that the contracted model synchronizes.
The possible additional growth in the dual space could be σ=1, … ,11, or there might be no further growth within these eleven layers.
The two-entry domains of the first layer have been excluded; all twenty-five tight core domains of σ=2 and 3 have been set to zero; all domains of σ=4, … ,11 that no longer increase in size have also been set to zero, including all four initial prefixes of the core 106. The specific coverage and final completion counts are as follows. Therefore, it is impossible to exist an instance with twelve steps for any finite alphabet, resulting in F≤11.

Take [Unified standard prefix form for constructing two parts together](thm-two-block.md#problem4-two-block-proof--equivalent-canonical-prefix-form-used-by-the-paper-and-release) as the lower bound, and let t=3, p'=r+6. Then n=p'+7=r+13, s=p'+3=r+9; the size of the protected set is r, and p'≥r+3. Analytic proofs have already been provided for the reachability of binary structures, strongly connected properties, synchronization, and S, as well as for ac(S,A)=min(n−r,3t+2)=min(13,11)=11.
Therefore, 11≤F_bin≤F≤11. Here, the parametric monotonicity of any alphabet is not utilized to assert the binary monotonicity, nor is the construction proof based on a finite number of r examples used in place of an arbitrary construction using r.

This theorem relies on the completed finite field exclusion and analytic proof techniques; it provides a computational aid to the proof but has not been formalized in the Lean framework. It addresses the entire m=4,q=13 boundary, whereas other unresolved areas such as m=4,q≥14, m=5,q=15, and the entire Problem 4 have not been resolved by this theorem.

**Cover check.** Both types of early splitting have complete sets of twenty-five classification domains for the tight core.
The twenty-three cores 0–9, 11–12, 100–105, 107–111 have all completed their eleven-layer binary mixed necessary domain processes, and the corresponding values have been reset to zero. For core 10, there are still 72 flags remaining in the weaker mixing check process; however, the independent complete alphabet and all possible state combinations have been checked and the values have also been reset to zero. These details have been recorded after (TC4).
The two independent and fully functional instances of the final core 106 have also returned to zero, thereby ensuring full coverage by all 25=23+1+1 cores.
The complete core results returned by actual tools were used to compare the two tables containing 25 cores each. No process that was still running and had a weaker core completion degree, nor any zero value in the prefix during the calculation process, were considered as a complete core result.

The two newly completed runs for core 106 both enabled the use of the complete terminal alphabet, full-state avoidance, expanded target reachability, complete labeling based on prefix power filtering, as well as reduction via kernel prefix automorphisms. They did not employ additional filtering methods such as cyclic core filtering or sequence reduction outside the kernel. Among the initial 136 candidates, 27 core specifications passed the preliminary screening, while 15 were rejected; σ=2 retained 6 three-layer flags, 12 distance vectors, and 696 projections; σ=3 corresponded to 7, 14, and 736 respectively. The subsequent complete weighted count was as follows:

| layer | σ=2 Preliminary screening / Survival / Projection | σ=3 Preliminary screening / Survival / Projection |
|---|---|---|
| 4 | 221 / 22 / 1050 | 270 / 24 / 1157 |
| 5 | 509 / 52 / 2196 | 597 / 54 / 2298 |
| 6 | 923 / 66 / 3214 | 977 / 72 / 3650 |
| 7 | 2166 / 92 / 5390 | 2570 / 126 / 6842 |
| 8 | 7612 / 150 / 16202 | 9540 / 150 / 18474 |
| 9 | 14400 / 372 / 28476 | 14400 / 372 / 28476 |
| 10 | 64320 / 2064 / 94608 | 64320 / 2064 / 94608 |
| 11 | 552960 / 0 / 718896 | 552960 / 0 / 718896 |

In both instances, the 11520 orbit representatives were actually checked at the eleventh layer, and the number of distance vectors in the last layer was zero.
The times taken are 3165.854 and 3441.777 seconds respectively. The fact that the counts in the latter layers are the same does not imply that the two early splitting domains are identical; this conclusion is based on their independent and complete executions.

In terms of late splitting, all twenty-two cores except 10, 12, and 106 have also obtained complete zero results.
Among them, the weaker later layers of 5, 7, 102, and 104 once contained 136, 204, 16, and 32 flags respectively. It was only after a complete check of the entire common alphabet that these flags were finally removed; it cannot be assumed that the number of surviving flags in these cases was originally zero.
The remaining eighteen cores have all been set to zero in the weaker complete necessary domains. The complete partitioning of the four prefixes of core 106 was discussed in the previous section; therefore, no omission of its initial type at late splitting has occurred.

The independent late splitting domain for core 10 has also been completed and set to zero, thereby excluding twenty-three complete cores from the consideration of late splitting. This run utilized the full terminal alphabet, full-state avoidance, expanded target reachability, true prefixes, and kernel automorphism reduction; it did not employ the periodically added periodic points or stable core filtering methods. The initial 34 choices resulted in 19 canonical representatives, while 7 flags, 13 distance vectors, and 546 projections were retained.
The complete weighted counts for layers four to eleven are as follows:

| layer | preliminary screening | survival flag | projection | distance vector | actual trajectory representation |
|---|---:|---:|---:|---:|---:|
| 4 | 3508 | 46 | 2605 | 59 | 1685 |
| 5 | 6304 | 78 | 4949 | 97 | 2475 |
| 6 | 7808 | 121 | 6921 | 146 | 2749 |
| 7 | 9929 | 268 | 11434 | 276 | 3217 |
| 8 | 156240 | 307 | 94779 | 308 | 47038 |
| 9 | 191016 | 320 | 111346 | 320 | 55830 |
| 10 | 245744 | 1482 | 157844 | 1482 | 73416 |
| 11 | 1168760 | 0 | 258804 | 0 | 292408 |

The execution was completed in 4835.673 seconds; the terminal counts at all split levels were zero. As a result, all late splits in core 10 and the relaxed domains within eleven levels were disabled, and the early split results were also excluded, thereby eliminating the entire core.
The necessity of screening for new stable kernels is not presented as a prerequisite for achieving this result.

The same complete domain that independently satisfies the external output conditions for the necessary core is also set to zero, taking 4621.398 seconds.
The initial screenings at each layer, flag indicators, distance vectors, and corresponding values are all the same as those in the previous table. The projection of the third layer is 467, while the projections of the fourth to ninth layers are 2445, 4695, 6625, 11230, 94549, and 111314 respectively. The projections of the tenth and eleventh layers are also the same as those in the previous table. This represents a complete cross-check after strengthening the conditions, and no new core domains have been added.

**The complete late splitting of core 12 is excluded.** Completes the execution of full terminal reachability analysis without enabling periodic points, stable kernels, or reduction of columns outside the kernel. Among the initial 73 choices, 13 were norm-representative; 8 flags, 48 distance vectors, and 1002 projections were retained. The subsequent full weighted count is as follows:

| layer | preliminary screening | survival flag | projection | distance vector | actual trajectory representation |
|---|---:|---:|---:|---:|---:|
| 4 | 4218 | 69 | 7310 | 263 | 2718 |
| 5 | 11168 | 217 | 16581 | 627 | 5030 |
| 6 | 22388 | 494 | 32652 | 1062 | 7141 |
| 7 | 41611 | 710 | 74413 | 1056 | 9935 |
| 8 | 713069 | 775 | 324348 | 946 | 155162 |
| 9 | 1110762 | 286 | 357547 | 310 | 216921 |
| 10 | 1654020 | 194 | 513272 | 194 | 291852 |
| 11 | 2970012 | 0 | 753564 | 0 | 486438 |

It took 6081.259 seconds, and the count at the terminals of all split layers was zero. Together with the previous twenty-three tight cores, this completes the elimination of late splits for all twenty-four tight cores. This conclusion does not depend on the additional stable core screening process.

The stable kernel of core 12 and the sequences outside the core were strengthened and compared, and then completely reset, taking 4417.948 seconds. The initial projection was 745, and the projections for the fourth to eleventh layers were 6251, 14485, 29196, 68879, 315352, 349203, 502432, 733868 in sequence; the counts of flags and distance vectors remained the same as at each layer of the baseline. This was a strengthened comparison for domains that had already been excluded, and no new covering domains were added.

**The last prefix of the core 106.** (64,128,256) corresponds to three sequentially named outer single points of the kernel. The complete baseline execution utilizes the terminal alphabet, avoids all states, expands target accessibility, and employs homomorphic reduction of real prefixes and kernel prefixes; periodic points, stable kernels, or outer column filtering, which were added later, were not enabled. Of the initial 34 choices, 8 canonical representatives were identified, with specified prefixes retaining 1 flags, 6 distance vectors, and 114 projections. The total count for all subsequent layers is:

| layer | preliminary screening | survival flag | projection | distance vector | actual trajectory representation |
|---|---:|---:|---:|---:|---:|
| 4 | 1451 | 11 | 1281 | 30 | 73 |
| 5 | 6467 | 45 | 3642 | 72 | 268 |
| 6 | 15714 | 97 | 7068 | 132 | 581 |
| 7 | 23684 | 610 | 49986 | 618 | 889 |
| 8 | 468812 | 2127 | 684330 | 2130 | 17380 |
| 9 | 1325160 | 6558 | 1917768 | 6558 | 50313 |
| 10 | 5366400 | 23172 | 4394364 | 23172 | 178448 |
| 11 | 37561536 | 0 | 15967536 | 0 | 783532 |

The operation was successfully completed within 12494.510 seconds, and the terminal count for all split layers was zero.
The 37,561,536 choices count orbits with their weights. The program actually checks 783,532 representatives. Neither number counts distinct automata. Together with the layer-nine exclusion of the first three prefixes this closes the late splits and the domain with no further growth through layer eleven for core 106. All twenty-five cores are now covered.

Another attempt to enable the concurrent execution of the cycle core condition within the same domain was successfully completed within 9906.110 seconds, and the relevant values were reset to zero.
The preliminary screening results, flag indicators, distance vectors, and representative values for all layers are identical to those of the baseline. For the seventh, ninth, tenth, and eleventh layers, their projections are reduced to 49938, 1917552, 4389444, and 15957360 respectively, while the values for the other layers remain unchanged.
It is implemented by running the same code twice; therefore, it involves cross-checking of strengthened conditions, rather than being proven by two independent programs.
The baseline result of zero is sufficient for the above theorem, and it does not depend on these subsequently added pruning conditions.

```sh
python3 run.py script scripts/problem4/upper_bound/slack_one_initial_flags.cpp --pairs --delay-cut --ranks --arrival --split-layer 2 --depth 11 --terminal-reachable --literal-prefix --canonical-prefix --terminal-example --core 106 --threads 1
python3 run.py script scripts/problem4/upper_bound/slack_one_initial_flags.cpp --pairs --delay-cut --ranks --arrival --split-layer 3 --depth 11 --terminal-reachable --literal-prefix --canonical-prefix --terminal-example --core 106 --threads 1
python3 run.py script scripts/problem4/upper_bound/slack_one_initial_flags.cpp --pairs --delay-cut --ranks --arrival --all-late-splits --depth 11 --terminal-reachable --literal-prefix --canonical-prefix --terminal-example --core 10 --threads 1
python3 run.py script scripts/problem4/upper_bound/slack_one_initial_flags.cpp --pairs --delay-cut --ranks --arrival --all-late-splits --depth 11 --terminal-reachable --literal-prefix --canonical-prefix --terminal-example --core 12 --threads 1
python3 run.py script scripts/problem4/upper_bound/slack_one_initial_flags.cpp --pairs --delay-cut --ranks --arrival --all-late-splits --depth 11 --terminal-reachable --literal-prefix --canonical-prefix --initial-flag 64,128,256 --core 106 --threads 1
```

## Verification sources

- [slack_one_initial_flags.cpp](../scripts/problem4/upper_bound/slack_one_initial_flags.cpp)
