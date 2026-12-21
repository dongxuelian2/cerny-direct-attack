---
id: L-PREFIX-ORBITS
status: proved
statement: "Fixing the initial ordered flag pointwise as a list of directions, core automorphisms acting trivially outside the core preserve feasibility of later ordered prefixes. One lexicographic representative suffices."
requires: [L-DELAYED-SPLIT]
---

# Core automorphisms of complete ordered prefixes

[Route](main-entrances.md) · Uses [L-DELAYED-SPLIT](lem-delayed-split.md)

<a id="problem4-prefix-automorphisms"></a>

**Paper-based reduction.** Fix an already normalized ordered prefix I consisting of the first three layers; it contains four directions in early splits and three directions in late splits. Let G_I be the subgroup in the kernel automorphism of P3 that fixes I element by element, ensuring that these permutations are identity at all points outside the kernel and at the protected states. For any subsequent ordered prefix P, retain only the representative with the smallest lexicographical order in its G_I orbit, without swapping the order of the two directions within the same layer.

This reduction preserves integrity. The core edges, initial flags, and the layer numbers in each direction are all retained; subsequent rows correspond one-to-one according to the same permutation, and the rank, coverage, short boundary conditions, actual preimage supply, and strong connectivity remain unchanged.
State relabeling conjugates actual letters, preserving powers, mixed words, avoidance from Q and reachability in the expansion. Labels outside the core stay fixed, so first-appearance normalization of new exterior labels is unchanged.
Every genuine candidate has a complete prefix with the smallest word length; moreover, every shorter prefix of it must also have the smallest possible word length. Otherwise, the same permutation that makes a shorter prefix smaller would also make the complete prefix smaller.
Therefore, deleting non-minimal prefixes layer by layer will not result in the removal of all actual candidate representatives.

The weight representing P takes the value of the track size |G_I|/|Stab_(G_I)(P)|. Each original counting term remains unchanged along the track, including the number of survival distance vectors and the number of letter projections for that prefix. Therefore, by accumulating these weights layer by layer, it is possible to accurately restore the counts of admitted, one, two, vectors, and actions when this reduction is not enabled.
An additional output of representatives indicates the actual number of representatives examined. The size of the orbit is calculated separately for different layers; it is not appropriate to simply multiply the weight of a child node by that of its parent node, as this would lead to double counting.

`--canonical-prefix` This reduction is achieved for the early and late splitting cases. The size of the automorphism group of a core with three non-intersecting edges is 2³·3!=48; when the first three layers consist entirely of single points outside the core, G_I represents the complete automorphism group in this case.
When the three core edges have already been named individually, G_I is reduced to an octonion group that only performs edge-by-edge inversion operations.
Implementation controls check orbit sizes for singletons, edges, nonedges and ordered pairs. Weighted counts from full four-layer runs before and after reduction test equivariance of actual candidate generation. The unreduced run took 1,176.788 seconds and gave 1,451 preliminary choices, 11 surviving flags, 30 distance vectors and 1,281 projections. Four flags had yet to split and seven split at layer four. The reduced run took 1,241.729 seconds, checking just 73 representatives. All weighted counts, including split-layer counts, agreed entry by entry. The comparison confirms coverage and counts only.
Another completed in-depth comparison uses the prefix (12,18,33): the actual representative numbers from the fourth to the ninth layer are 118, 350, 245, 187, 2347, 4791 respectively, and the weighted preliminary screening numbers are precisely 672, 2131, 1542, 1035, 9536, 16664; the number of surviving elements, the number of distance vectors, and the number of projections at each layer also match those obtained from the unreduced full execution. The process still resets at the ninth layer, taking 18.133 seconds in total.
What is confirmed here is the coverage and counting within the same complete domain; such repetitions are not considered as new mathematical exclusions.
For the early splitting interface, a fifth-layer comparison is also conducted at kernels 10 and σ=2: The fourth and fifth layers respectively check the 157 and 153 representatives. After weighting, the initially selected 252 and 317 candidates, the 15 and 19 survival flags, the 21 and 25 distance vectors, and the 659 and 754 projections are restored, and all these results are consistent with those obtained from the independent and complete previous runs.
The time taken for this comparison was 497.454 seconds.
This is an exact enumerative reduction; incomplete deep runs still do not provide any new upper bounds for the extreme values.

```sh
python3 run.py script scripts/problem4/upper_bound/slack_one_initial_flags.cpp --pairs --delay-cut --ranks --arrival --all-late-splits --depth 4 --literal-prefix --canonical-prefix --flags --initial-flag 64,128,256 --core 106 --threads 1
python3 run.py script scripts/problem4/upper_bound/slack_one_initial_flags.cpp --pairs --delay-cut --ranks --arrival --all-late-splits --depth 11 --terminal-reachable --literal-prefix --canonical-prefix --initial-flag 12,18,33 --core 106 --threads 1
```

The first command removes `--canonical-prefix`, resulting in a four-layer comparison showing the non-reduced cases; the second command provides the completed deep-layer comparison results. Both the two early splitting domains and all the prefixes before late splitting for the core 106 have been completely ruled out.
The late splitting domains of the cores 10 and 12 have also been completely ruled out; the counts are shown in the previous section.

## Verification sources

- [slack_one_initial_flags.cpp](../scripts/problem4/upper_bound/slack_one_initial_flags.cpp)
