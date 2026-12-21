---
id: L-CYCLE-RELABEL
status: proved
statement: "For a finite transformation f with all states outside K periodic and any permutation π fixing K pointwise, fπ and f have exactly the same periodic states."
requires: []
---

# Preserving cyclic states under external output relabelling

[Route](main-entrances.md)

<a id="problem4-cyclic-core-relabeling"></a>

**Analytic proof for general finite transformations.** Let f:Q→Q, K⊆Q, C(f) be all periodic states of f. If Q\K⊆C(f), then for any permutation π that fixes K point by point, the resulting composition with fπ (i.e., f first and then π ) satisfies

$$
\boxed{C(f\pi)=C(f).}\tag{PI3}
$$

Proof: Let T=Q\C(f)⊆K be denoted as such. Since π fixes T point by point, and C(f) contains all points except those belonging to K, it follows that π preserves the structure of C(f). As f acts as a permutation on C(f), it is also a permutation on fπ.
Starting from any t∈T, as long as the trajectory of f remains within T, the trajectory of fπ will be exactly the same as it.
When entering C(f) for the first time, π only changes the landing point to another point within that set.
Therefore, t also enters C(f) at the same step under fπ, and it is impossible for it to become a new periodic point. The proof is complete.
As can be seen by applying π⁻¹ in reverse, the conjunctive condition “all K have external state cycles and the cycle rank is at least n−m+1 ” remains unchanged under any rearrangement of such outputs. Therefore, a judgment can still be made even if the individual representations do not satisfy this condition.

Given the support of K=P_(m−1), the assumption of a long safe interval in the previous section ensures that the aforementioned conjunctive condition is satisfied.
This is stronger than simply requiring that each output outside of K have a preimage. For example, both outputs 3 and 4, which are outside of the two cores of f=[0,0,3,1,4] and K={0,1,2}, appear, but 3→1→0 does not; therefore, 3 is not periodic. This example demonstrates that the condition of having a single-step output cannot replace the check required for (PI3).

The single-letter projection generator fixes all core outputs point by point; its unnamed outputs can only be rearranged within their respective member cells, and all such rearrangements maintain the value of K. Therefore, `--cyclic-isolates` can be used to construct an anonymous state mask for the computation cycle, ensuring that all non-core points have a periodic structure with a periodic rank of at least n−3 (currently m=4 ). This approach also guarantees the retention of all output rearrangements and their arrows that meet the acceptance criteria. This option incorporates the necessary output filtering from the original `--periodic-isolates`; the latter can still be utilized to reproduce older counts that employ less stringent filtering criteria.
This does not allow for the verification of general letter-power security or mixed-word security on anonymous representatives.

This condition can also be precisely enforced before assigning the output. For any finite transformation,

$$
 Q\setminus K\subseteq C(f),\quad |Q\setminus C(f)|\le d
 \quad\Longleftrightarrow\quad
 \exists T\subseteq K,\ |T|\le d:\ f|_{Q\setminus T}
 \text{ is }Q\setminus T\text{ restricted to this set is a permutation }.\tag{PI4}
$$

When taking T in the forward direction, all points are non-periodic; when taking Q\T in the reverse direction, all points become periodic, so the number of non-periodic points is at most |T|.
For a fixed kernel partitioning, each kernel block must retain at most one input within Q\T. The number of kernel blocks retained in each member cell must be equal to the number of outputs of Q\T in that cell. When assigning block B to output y, it must satisfy |B\T|=1−1_T(y); any unused explicit output must belong to T.
These conditions ensure that the remaining anonymous outputs match the retained inputs one by one, which is exactly equivalent to (PI4).
The implementation represents all candidate core subsets T with |T|≤3 in a bit mask of at most 64 bits. After each assignment delete every incompatible T and backtrack as soon as the mask is empty. This places no restriction on admissible cycle lengths and retains every possible nonperiodic set.

Independently control all 3125 five-state transformations, and successively apply the six permutations that fix the first two points to each of them. In total, 18750 checks need to be performed; the periodic mask is calculated independently through five iterations for each point.
2412 times satisfies the condition of outer cycle outside the core while maintaining a complete cycle mask, and 16338 times fails to satisfy this condition.
Two further five-state domains with three core vertices compare the distance signatures and arrow unions of full map enumeration and anonymous projection. They use two anonymous labels and one extra explicit label respectively. The tests also combine native required-output pruning with forbidden distance signatures. They check implementation only. The proof of (PI3) covers all parameters and makes no new complete parameter bound by itself.
The (PI4) filtering in the kernel block allocation process was also compared with the method of exhaustive mapping enumeration in both the mode of periodic checks after mapping retention and removal were completed. It was confirmed that this preliminary filtering neither retains nor omits any projections.

After applying (PI3) to the first three layers of the complete structure of core 10, 7 out of 19 initial screening flags are retained, resulting in a total of 13 distance vectors and 465 projections. The entire process takes 42.081 seconds. This represents the necessary condition domain for these three layers; since there are still candidates remaining, this step is not considered a complete twelve-step exclusion process for this core.
Replaying the entire domain with (PI4) as an early generation filter gave identical counts in 42.113 seconds. This checks agreement between the mathematical domain and its implementation, without a performance claim.
The enhancement of layer 10 of (PI4) across all eleven layers has been completed and reset to zero, taking 3566.611 seconds in total.
The initial screenings at each layer, the flag bits, the distance vectors, and the corresponding values are all identical to those described previously. The projections of the third to eleventh layers are 465, 2441, 4693, 6625, 11230, 94525, 111150, 157172, and 254992 respectively.
This represents an enhanced verification process after the core has been excluded. The last prefix (64,128,256) of the core 106 has also undergone eleven layers of checks under the same conditions, and all results have been set to zero; the count is shown in [complete coverage](thm-thirteen-strip.md#problem4-q13-exact-eleven).

```sh
python3 run.py script scripts/problem4/upper_bound/slack_one_initial_flags.cpp --pairs --delay-cut --ranks --arrival --all-late-splits --depth 11 --terminal-reachable --literal-prefix --canonical-prefix --cyclic-isolates --controls-only
python3 run.py script scripts/problem4/upper_bound/slack_one_initial_flags.cpp --pairs --delay-cut --ranks --arrival --all-late-splits --depth 3 --cyclic-isolates --core 10 --threads 1
python3 run.py script scripts/problem4/upper_bound/slack_one_initial_flags.cpp --pairs --delay-cut --ranks --arrival --all-late-splits --depth 11 --terminal-reachable --literal-prefix --canonical-prefix --cyclic-isolates --terminal-example --initial-flag 64,128,256 --core 106 --threads 1
```

## Verification sources

- [slack_one_initial_flags.cpp](../scripts/problem4/upper_bound/slack_one_initial_flags.cpp)
