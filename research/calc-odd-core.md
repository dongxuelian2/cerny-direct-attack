---
id: C-ODD-CORE
status: computer-assisted
statement: "For the stated odd-core cycle plus arbitrary local corank-one map family, strongly connected synchronizing instances have ac≤11 at (15,11,1) and ac≤14 at (16,11,1)."
requires: [D-AVOID-COMPRESS]
---

# The odd-core exclusion without the involution restriction

[Route](main-protection.md) · Uses [D-AVOID-COMPRESS](def-avoid-compress.md)

<a id="problem4-arbitrary-odd-core-threshold"></a>

**Complete finite computation for restricted families; the global upper bound is not provided separately.** The old core detection method only allowed one local permutation followed by one redirection. This restriction is now removed: take m≥2, n−2m+1≥3, and let P={0, … ,n−2m}, z=n−2m, U=Q\P. The letter b forms a complete cycle on P and an arbitrary permutation on U.
a Fix P\{z}, and assign it at the 2m points in {z}∪U.**Mapping with arbitrary rank 2m−1**.
The initial set P∪T is traversed, where T⊆U and |T|=m−1 are also included; in addition, all isolated vertices are visited.
Maintain the original requirements of strongly connectedness, synchronization, and S being the actual image.

A mapping ( k=2m ) with a locally arbitrary rank k−1 has exactly one two-point kernel and one omission in its output.
If we set the second kernel to l<r and modify the output of l so that it becomes an omitted output, we obtain the unique permutation π. Conversely, by replacing π(l) with π(r) in any given π, we can restore the original mapping. Therefore, the complete local field corresponding to each b is precisely k!·C(k,2), and there is no duplication in the counting of the two directions of redirection.
The permutations on U are represented by cyclic splits; at the same time, all local mappings and all T are traversed to ensure that the re-labeled elements cover the entire family in question. The threads are split cyclically and divided into the first two outputs of π, such that they do not intersect with each other.

After the given transition, first use the reverse short-pair graph BFS to identify all mergeable pairs with lengths less than the target L.
Due to P⊆S, once a short-pair within P appears, all initial sets are immediately excluded. The remaining initial sets are checked one by one to determine whether they are independent sets of this short-pair graph. This represents an exact determination of c(S)≥L, rather than an approximation using a potential function.
Then use the complete short-pair graph to check synchronization, and the state graph to check strongly connectedness. Finally, for each retained S, construct all possible true subsets BFS and take the intersection of all images whose word length is less than L; a safe single-point protection exists only when this intersection is non-empty.
Precisely check reachability using another subset BFS of the full set of states; remove any image that is smaller than S, as the size of subsequent images will not increase. All transitions are assigned actual labels, and there are no composite anonymous representations.

| parameters and objective | external loop splitting | completed subdomain | transfer pair | Compressively secure S numbers (including asynchronous inputs) | Strongly connected, synchronizing, and safe ( transition pair ,S) |
|---|---:|---:|---:|---:|---:|
| n=15,m=4,L=12 | 15 | 840/840 | 16934400 | 46878495 | 0 |
| n=16,m=5,L=15 | 30 | 2700/2700 | 4898880000 | 31492459048 | 0 |

Two complete runs took 3.514 seconds (on four threads) and 462.596 seconds (on twelve threads), respectively.
This proves that in this family, for (15,11,1) with respect to ac≤11, for (16,11,1) with respect to ac≤14, it is even unnecessary to assume additionally that S is reachable; it**no** prove the same upper bound for arbitrary automata. The general exact values at codimensions four and five follow from [complete twelve-step elimination](thm-four-exact.md#problem4-four-exact-eleven) and [complete fifteen-step elimination](thm-five-exact.md#problem4-five-exact-fourteen) respectively. The program `check_rank_descent.py` independently reconstructs the general two-block lower bound fourteen. Membership of that two-block example in this odd-core family is not assumed.

`check_odd_core_target.py` Using another generation method (directly traversing all local functions and then filtering according to the size of the image), reconstruct all 432 transition pairs for the seven-state automaton with codimension two. For the target states 3, 5, 6, and 7, perform independent searches using subset methods to determine the safe states, synchronization properties, and reachability. Compare these results item by item with all the instances obtained by C++ under one-thread and three-thread scenarios, and obtain 152, 21, 3, and 0 instances respectively.
In this case, each record represents the set ) of all safe states for (a,b,S,. Multiple individual safe states belonging to the same S do not result in an increase in the number of records.
The implementation of these positive and negative control tests; the basis for the above completeness of large domains also includes the previous mathematical reductions and the actual `COMPLETE` outputs. `--max-tasks` only runs with specified prefixes and produces `PARTIAL`; it cannot replace any conclusion regarding complete domains.

```sh
python3 run.py script scripts/problem4/check_odd_core_target.py
python3 run.py script scripts/problem4/odd_core_target.cpp 15 4 12 --all-partitions --threads 4
python3 run.py script scripts/problem4/odd_core_target.cpp 16 5 15 --all-partitions --threads 12
```

## Verification sources

- [check_rank_descent.py](../scripts/problem4/check_rank_descent.py)
- [check_odd_core_target.py](../scripts/problem4/check_odd_core_target.py)
- [odd_core_target.cpp](../scripts/problem4/odd_core_target.cpp)
