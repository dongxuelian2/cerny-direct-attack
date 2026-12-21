---
id: C-EVEN-CHANNEL
status: computer-assisted
statement: "For the eight-point channel and six-cycle family with the specified 1,800 chain maps, all channel permutations and all fifteen two-cycle-point initial choices satisfy ac≤11 for every nonempty protected subset."
requires: [D-AVOID-COMPRESS]
---

# Short words and exact values for six-cycles and eight-point channels

[Route](main-entrances.md) · Uses [D-AVOID-COMPRESS](def-avoid-compress.md)

<a id="problem4-even-ring-channel-family"></a>

**A complete finite proof for a restricted family is not necessarily a global upper bound.** Take P={0, … ,7}, U={8, … ,13}.
The letter a forms a six-point cycle over U, and any permutation is allowed over P.
The letter b satisfies b(0)=8, b(i)=i−1 (and 1≤i≤7 ); in U, two different inputs are selected such that they both map to 7, while the remaining four inputs are bijectionally mapped to U\{8,z}, where z∈{9, … ,13}.
The rank of each b is thirteen, and there are a total of C(6,2)·5·4!=1800 such types.
For the initial set traversal, consider all fifteen possible combinations of any two points from S=P and U; for the protected set, start by selecting any single point.
Specifying the channel exit to 8 does not result in any loss within this family: cyclic translation along U preserves the six-point cycle of a, and these fifteen initial sets can be permuted accordingly. All such transfers maintain strongly connectedness: each point in P can be reached from b to U; the a cycle in U leads to the dual-input kernel of b, from where one can enter 7 and access all points in P via the channel.

Under the original requirements of strongly connectedness, synchronization, and S reachability, the extreme value of this family is precisely eleven.
The following proof using finite short words actually leads to a stronger negative conclusion: Without the requirement of synchronization or reachability, all listed S and any non-empty A⊆S satisfy ac(S,A)≤11.

**Reduction that is independent of channel permutation.** Since S contains the entire P, the permutations of sets Sa^i and a on P are irrelevant and depend only on i modulo six. For each (b,S), consider all possible

$$
 a^i b^j,\qquad 0\le i<6,\quad i+j\le11.
$$

If a certain word is compressed to S, then all protected selection options are excluded; otherwise, these images are intersected with S, and the single-point protected selection options that have not been omitted are retained. Any prefix of a that is larger in length can first be shortened by taking the modulus 6, thus ensuring that no word of length at most eleven within this category is omitted. Among the complete 1800·15=27000 basic cases, only 104 out of (b,S) cases result in the retention of a protected state, and exactly one protected state is retained in each case, for a total of 104 triples.
Here, it is only necessary to enumerate the combinations of b and S; there is no need to list the 8! permutations of a on P.

For each remaining case, let X_i=(Sa^i b)∩U. This set remains independent of channel permutation.
If i,j satisfies i+j+2≤11, and b is not injective on X_i a^j, then

$$
 |Sa^i b a^j b|<10.
$$

The reason is that X_i a^j is always included in the actual image preceding the second b; collisions within this pair of subsets have already compressed the entire initial set of ten points, so there is no need to know the occupancy status within the channel at this point.
All 104 remaining cases admit such i,j. The maximum over cases of the shortest such word length is eleven. This exhausts the channel permutations and establishes an upper bound for the entire restricted family without random word search or premature termination.

`--screen-powers` Reconstruct the aforementioned 27000 basic cases and 104 pairs of evidence that have been merged twice through b.
It independently verifies all basic screenings through point-by-point transfer and eight-point cycle on channels, and for each merged word, it checks the true image using three types of channel permutations: identity, eight-point cycle, and reverse order. A total of 312 words are subjected to this verification process.
These control checks are implemented; the applicability of the permutation for all channels stems from the inclusion relationship between the aforementioned sets.

**Compare the matching instances with the independent global domain.** Let a fix P and iterate over U, and also

$$
b=[8,0,1,2,3,4,5,6,9,7,11,10,13,7],\quad
S=P\cup\{12,13\},\quad A=\{0\}.
$$

The independent ordinary subset BFS when checked against ac=11 results in a shortest distance of twelve to reach S, and a shortest reset length of seventy-three; one of the shortest words that can be avoided or compressed is a⁴ba⁵b. The shortest successful word length for a^i b^j is also twelve, indicating that the first-stage screening is indeed insufficient.

The direct and complete execution has also been completed: 8!·1800=72576000 transfer pairs result in strongly connected structures, among which 71587584 pairs exhibit synchronization; a total of 1073813760 initial set tests were conducted, and the highest number of surviving instances remained eleven, taking 1660.111 seconds. For another `--screened-permutations` mode that still requires exhaustive permutation verification after reduction, a complete subset search with lengths less than twelve was performed on the 104·40320=4193280 remaining cases, resulting in zero surviving instances, which took 1.964 seconds.
These runs are compared with the proof using short words; the vertex cover number is not extended to automata with any arbitrary number of fourteen states.
By default, only permutations that are either identity transformations or involve a single permutation of 29 elements were allowed. However, a comprehensive verification was still conducted: 52200 pairs of transpositions, 51504 pairs of synchronizing transpositions, and 772560 initial set tests were performed, with the highest number of tests reaching eleven.

It is also allowed that a|P be any mapping from P→P: when it is not a permutation, a single-letter a will reduce S to at most nine elements; in the case of a permutation, this can be handled according to the above proof. Therefore, the extreme value of this relaxed family is also exactly eleven.
For any non-empty A, one of these points can be chosen to apply the single-point upper bound; it is not claimed that there exists an instance where the value eleven is taken for every possible size of the protected state. The exclusion of certain cases within this family does not determine whether the value eleven or twelve holds for the entire set q=13.

```sh
python3 run.py script scripts/problem4/probe_even_ring_channel.cpp 1 --screen-powers
python3 run.py script scripts/problem4/probe_even_ring_channel.cpp 2 --screened-permutations
python3 run.py script scripts/problem4/probe_even_ring_channel.cpp 2 --all-permutations
```

## Verification sources

- [probe_even_ring_channel.cpp](../scripts/problem4/probe_even_ring_channel.cpp)
