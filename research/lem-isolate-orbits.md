---
id: L-ISOLATE-ORBITS
status: proved
statement: "Under permutations fixing core and mark, sorting external incidence columns in nonincreasing lexicographic order gives one representative per ordered prefix orbit."
requires: [L-PREFIX-ORBITS]
---

# Ordering columns of new noncore states in the same batch

[Route](main-entrances.md) · Uses [L-PREFIX-ORBITS](lem-prefix-orbits.md)

<a id="problem4-isolated-prefix-orbits"></a>

**Paper-based reduction.** In addition to the core automorphism, it is also possible to utilize the symmetry of fixed cores and protected states, as well as the symmetry of automaton states other than the core state. Existing generators always use the smallest unused label whenever a new label appears for the first time.
Therefore, the labels grouped according to the order of their first occurrence are now arranged in order, but tags within the same group can still be interchanged.
Let the ordered prefixes be F₁, … ,Fₜ, and let the columns corresponding to each state outside the kernel x be c(x)=(1_{F₁}(x), … ,1_{Fₜ}(x)). Retain only those prefixes that are in lexicographical order without any increase in label sequence.
This allows states that were initially distinguished by a certain subsequent direction to be assigned smaller labels.

For any given prefix, sorting these columns yields a unique representation. The earliest non-zero coordinate of each column also determines the batch in which it first appears, so the sorting still satisfies the original normalization rule for first occurrences. Tags outside the core in the initial three or four directions all appear for the first time individually and are therefore maintained point by point; unused tags form the zero columns at the end.
Once the full ordered columns are sorted, truncating the final coordinates leaves them sorted. Every shorter prefix of a representative therefore survives as well. Layerwise filtering cannot lose an entire orbit of actual candidates.

Suppose the batch size of the first occurrence in the i -th direction is bᵢ (even those that never appear are considered one batch), and the number of rows with exactly the same column c is d_c. Such an element represents... within the domain where it was originally "specified to appear only for the first time".

$$
 w_{\rm iso}=\frac{\prod_i b_i!}{\prod_c d_c!}.
$$

In the numerator, any arrangement within each identified batch is allowed; in the denominator, duplicates of columns that are exactly identical are removed.
Using the factorial of the total number of exterior states would count batch orders already removed by first-appearance normalization. These permutations and core automorphisms act on disjoint state sets and their stabilizers factor separately. When both reductions are enabled, the current layer weight is the product of the two orbit weights of the current prefix.
It is still not possible to multiply it by the weight of the parent node.

All row families, ranks, short pairs, supply conditions, and checks of the actual alphabet correspond one-to-one with state conjugates; therefore, these weights can be used to restore the original layer counts of admitted, one, two, vectors, actions, and so on.
The implementation option is `--canonical-isolates`, which can be independently combined with `--canonical-prefix`.
It preserves the order in both directions within the same layer, and does not regard the base change in a general linear space as providing an actual preimage.

Independently, list all 65536 zero-one matrices corresponding to the four core external states and the four directions. Among them, 13377 of these matrices satisfy the original rule of first occurrence. Then, explicitly check all 24 state permutations for each matrix to obtain 3876 orbits. The weight associated with each orbit in the above formula is exactly equal to the size of the corresponding orbit in the original domain. Those that do not meet this condition are rejected. It is also verified that the truncated prefix still corresponds to a valid orbit.

Compare the prefix (12,18,33) of core 106 within the complete actual domain. The weighted preliminary screening values for layers four to nine remain 672, 2131, 1542, 1035, 9536, 16664. The numbers of surviving elements, distance vectors, and projections are also identical to those in the original complete run. The value at layer nine is set to zero. The actual inspection representative values are 118, 350, 245, 187, 2330, 4713; note that the numbers in the last two layers are lower than the original 2347 and 4791.
It took 29.740 seconds. The current proof shows that the coverage and counting results are consistent; no acceleration of the wall clock was observed, nor were any new branches of mathematics claimed to be excluded. The original operation on the more difficult remaining domain continued without any restarts due to this comparison.

```sh
python3 run.py script scripts/problem4/upper_bound/slack_one_initial_flags.cpp --pairs --delay-cut --ranks --arrival --all-late-splits --depth 11 --terminal-reachable --literal-prefix --canonical-prefix --canonical-isolates --initial-flag 12,18,33 --core 106 --threads 1
```

## Verification sources

- [slack_one_initial_flags.cpp](../scripts/problem4/upper_bound/slack_one_initial_flags.cpp)
