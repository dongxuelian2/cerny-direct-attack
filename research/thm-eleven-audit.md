---
id: T-ELEVEN-AUDIT
status: computer-assisted
statement: "The expanded Boolean flag calculation for (13,9,1) excludes delay 12 over all finite alphabets, allowing first and second entrances of sizes 1–3 including overlaps. Both extrema equal 11."
requires: [L-THIRD-CORES, L-INTEGRAL-FLAG, T-TWO-BLOCK]
---

# Exact value eleven by an enlarged-domain audit

[Route](main-entrances.md) · Uses [L-THIRD-CORES](lem-third-cores.md), [L-INTEGRAL-FLAG](lem-integral-flag.md), [T-TWO-BLOCK](thm-two-block.md)

**Related results.** This calculation is specific to $(13,9,1)$. For all admissible marks at codimension four use [the exact bound](thm-four-exact.md).

<a id="problem4-eleven-audit"></a>

**Paper-based reduction combined with finite exhaustive search; 2026-10-13.** Latest complete direct proof in the domain

$$
\boxed{F_{\rm bin}(13,9,1)=F(13,9,1)=11.}
$$

A stronger upper bound formulation is as follows: For any deterministic automaton with thirteen states that is strongly connected and synchronizing, for any nine points $S$ and any one of these protected states $a$, there always exists a point $\operatorname{ac}(S,\{a\})\le11$ such that
This upper bound does not require $S$ to be an accessible image. However, $S$ in the example for the lower bound is indeed an accessible image, thus satisfying all the conditions for both extreme value definitions. The proof method employed is a computational auxiliary proof; in general, the conjecture regarding Černý and other open parameters remain unresolved.

The four one- and two-point entrance routes that have been completed previously can effectively rule out such possibilities. This time, the domain of calculation will be deliberately expanded to
**For all cases from 1 to 3, the first and second entrances should retain the intersection situation as well as the K4 kernel.** The new complete exclusion therefore does not depend on the separate exclusions of [Exclusion of the first entrance at point 3](thm-first-entrance.md#problem4-three-entrance-p3-reduction), [Exclusion of the second entrance at point 3](thm-second-entrance.md#problem4-second-entrance-three-reduction), K4, nor on the separate exclusions that cover overlapping entrance pairs. These earlier arguments are retained as independent research results.
This section provides the current reference entrance for this parameter point; earlier local open states and counts do not pretend to be the current global state.

## Lower bound: Explicit automata and all short words

In state $0,\ldots,12$, the transition behaviors of the two original letters

```
a = [0,1,2,3,5,4,7,8,9,10,11,12,6]
b = [9,0,1,2,3,4,7,8,5,10,11,5,12]
S = {0,1,2,3,4,5,6,7,8},   A = {0}.
```

This is $p=6,t=3,r=1$ within [two-piece construction](thm-two-block.md#problem4-two-block-proof).
The analytic proof shows that the compression length is at least $3t+2=11$; the counting matrix argument demonstrates that at least $n-r=12$ protected states need to be avoided. The same arguments hold for constructing strongly connected and synchronizing automata. Actual words over the original alphabet

$$
v=b^3(a^6b^9)^3a^4,
\qquad Qv=S,
\qquad |S a^6ba^3b|=8
$$

It is proved that the reachability and an upper bound of length eleven hold; therefore, the value of this instance is indeed eleven.

The new independent reference `scripts/problem4/check_eleven_lower.py` directly generates the aforementioned transition table without reading the constructor, cache, or previous shortest distances. It examines all $4095$ words with word lengths ranging from zero to eleven, including different words that lead to the same subset; the number of safe words at each level is

$$
1,2,4,8,16,32,64,128,256,512,1024,1984.
$$

Therefore, all words before position 11 are safe; at position 11, there are $64$ unsafe words. It is also necessary to check strongly connectedness state by state, directly apply the above-listed reachable words, and generate and apply actual reset words in pairs to verify synchronization.
The independent subset of original atoms BFS returns both the shortest length of eleven and the access to the subset $64$ as well as the word `aaaaaabaaab`.
Here, $4095$ represents the size of the word tree, while $64$ denotes the number of subsets of BFS that can be accessed; these two should not be confused and counted together.

## Dependency and Completeness of Upper Bounds

Assume for the sake of contradiction that the value of some instance is at least twelve; generally, the upper bound is avoided or reduced so that it is exactly twelve. Thus, all words with a word length of at most eleven are not compressed $S$ and contain $a$. In the final proof, only the following reduction chain is used:

| reduction | Assumptions and Implications | Proof location or finite field |
|---|---|---|
| Strict orbital growth and arrival | Strongly connected and synchronization ensure that $\dim V_j=j+1$ ( $j\le11$ ) are obtained simultaneously; it takes at most four steps to reach $S$ from any state. | [equality flag](lem-real-flag.md#problem4-local-equality-flag), [reach distance](lem-arrival-isolation.md#problem4-arrival-layer-obstruction) |
| Number of short opposite edges and letter rank | $\|P_h\|\le h+3$ ( $h\le7$ ), with the rank of each letter being at least eleven | [Peeling and Rank Transfer](lem-peeling.md#problem4-problem4-short-pair-peeling) |
| sixth-layer vertex cover number | By excluding all nine four-vertex cover kernels, $\tau(P_6)=3$ is obtained. | [Theorem 6](thm-sixth-layer.md#problem4-sixth-layer-three-cover); VI. Graphs with Six or Seven Vertices and the Complete Single-Step Distance Domain |
| third-layer tight core | For $\tau(P_3)=2$ or $3$, a non-isolated support can have at most six points. | [six-point reduction](lem-third-cores.md#problem4-p3-two-cover-six-core); thirteen plus twelve cores, including K4 |
| initial preimage | The first entrance $B$ and the second entrance $C$ are shared; they do not contain each other, and both have a size of at most three. | [first entrance](lem-entry-fibre.md#problem4-entry-fiber-flag), [second entrance](lem-second-fibre.md#problem4-second-entrance-fiber); the stronger two-point boundary does not participate in this final proof |
| complete domain of each layer | The actual pre-image letters form a dual flag; the rank of the complete nine-point family and the full Boolean closure precisely describe this aspect. | [complete Boolean flag](thm-full-flag.md#problem4-full-fiber-flag), (FF1)–(FF7) |
| same alphabet | Precise entrance supply, precise short-pair distance, strongly connected property, and the combination of all short words within the budget must all be satisfied simultaneously. | For backtracking through the entire alphabet and behavior folding, see the previous section; the results of exhaustive enumeration are as follows: |

For the weak bound with an initial size of three, it is not necessary to exclude cases involving three entrances: If a single-letter entrance of $B$ merges the entire $B$, the corank will be at least eleven, forcing the involvement of $|B|\le3$; $C$ consists of two-step mergements of clusters, and a four-point cluster would require six edges from $P_2$, which is contradictory to $|P_2|\le5$, hence $|C|\le3$ is excluded. The third entrance, $D$, traverses all the clusters in the kernel, including K4, as well as a new isolated vertex; the anti-chain and short-pair graph separation ensure that this isolated vertex cannot become part of the kernel or an old entrance.
The actual pre-images beyond the third layer are automatically generated by the compatible mapping, and there is no upper limit on the size of the entrance.

The details of a single-step reduction remain valid in the expanded domain. The support and tight core of $A_0,B,C,D$ consist of at most ten points, so at least three isolated vertices of $P_3$ lie outside this set. For each boolean vector of $H_3$, all these external coordinates take the same value; moreover, $f^{-1}(C)$ is a clique of $P_3$ and therefore cannot contain three isolated vertices. Thus, the preimage of this automaton is zero at all these coordinates. Combining the first two layers of classification, it follows that anonymous inputs cannot be mapped to $a$ or $B\cup C$. Consequently, the single-step representation domain of (FF6) is thus completely determined. The anonymous renaming of input and output operations is independent of each other; iteration to obtain the representative letter or mixed word is only performed when there are at least twelve explicit vertices and both permutation groups are trivial.

The supply labels now use the actual equation $f^{-1}(A_i)=A_{i+1}$ for each item in turn, including $f^{-1}(C)=D$. In the earlier third layer, only requiring the supply of a new direction was considered a sufficient condition for relaxation;
All cases are still excluded after tightening. The next layer may retain every compatible map for a given new direction without requiring joint realization by an automaton. This relaxation retains every actual counterexample, so it cannot cause a false exclusion.

## the actual complete result of the expanded domain

Perform `full_fiber_flags.cpp --all-entrances --quotient`, followed by the three-point cover and then `--tau3`. For the two-point cover, initially $1513$ elements are selected in order; $537$ elements represent automata with self-isomorphism, and after filtering through the set family, $287$ elements remain; for the three-point cover, these are $3036,1060,435$. The core numbers of the program are $0\ldots12$ for the two-point cover and $100\ldots111$ for the three-point cover; $100$ is the element K4 that is ultimately retained in this process.
Each layer processes the entire domain of the request; ultimately, the count obtained layer by layer is as follows:

| layer $k$ | vertex cover number of two points | retain distance vector | vertex cover number of three points | retain distance vector |
|---:|---:|---:|---:|---:|
| 3 | 287 | 453 | 435 | 1108 |
| 4 | 133 | 465 | 144 | 1122 |
| 5 | 166 | 473 | 171 | 1142 |
| 6 | 180 | 475 | 201 | 1151 |
| 7 | 191 | 52 | 210 | 74 |
| 8 | 154 | 21 | 98 | 12 |
| 9 | 87 | 0 | 107 | 19 |
| 10 | — | — | 283 | 0 |

A retained distance vector is always a solution of a necessary relaxation, with no realization implied. A dash means that the preceding layer already excluded the entire branch. The two-cover branch empties at layer nine. All $283$ final domains in the three-cover branch have the three-disjoint-edge core $106$, and all disappear at layer ten. The complete four-cover exclusion, the two third-layer cover branches and the lower bound together give the exact value eleven.
Specifically, the last layer $207$ does not have any common distances that can supply solutions at the entrance; for the remaining $76$ layers, each retains one distance vector. Among them, the $30$ letter pools are not strongly connected, and finally, the $46$ layers are all rejected by the complete common short-word alphabet check. It cannot be said that all $283$ layers failed due to the same issue.

## Independent control and computational accuracy

Each flag letter domain uses both the generator based on sequential input assignment and the generator based on kernel bijection.**integrity** The set of canonical representatives, distance signatures, actual entrance markers, and state arrows should all be consistent. The distance information can also be verified by using the inverse pair BFS; for strongly connected cases, the closure of starting points BFS and Floyd should be checked. The six-step vertex cover recursion should match the direct exhaustive enumeration of three-point covers for all $32768$ short-pair graphs.

The row rank and column rank of the flag vector are calculated respectively by integer division for elimination and reduction modulo $65521$. For the zero-one submatrices of order $d\le13$, the boundary of Hadamard is extended as follows

$$
|\det|\le\frac{(d+1)^{(d+1)/2}}{2^d}
\le\frac{14^7}{2^{13}}<65521.
$$

Therefore, the modular rank here is the rational rank, not a probability test. The modular rank of the sixth-layer kernel graph $101$ is also precisely determined by the submatrices whose row weights are at most three; it is not permissible to confuse the bounds obtained for domains with different ranks.

Backtracking and behavioral folding were compared on all $512$ pools from two sets of eight letters. The reference enumerates every subalphabet in each pool, checks depth-three safety on the word tree and tests strong connectivity from each starting state. The second set includes noncommuting letters and different known pair distances. Both original and folded searches agree with the reference on every pool, including positive and negative examples. A further control uses three permutations. The first exchanges $0,9$. The second exchanges $0,1$ and cycles $2,4,5,6,7,8,9,10,11,12$. The third exchanges $1,3$. Starting from $S=\{0,\ldots,8\}$ with $3$ protected, every word through depth three using at most two of the letters is safe. The state graph on all three letters is strongly connected, yet reading each once in the listed order omits $3$. Three independent supplier flags force selection of all three, and backtracking correctly rejects.
This form of counter-control is specifically designed to prevent the misconception that “mutual compatibility between pairs” implies safety for the entire alphabet.

The compilation of the C++17 warning in this round passed; a final core $106$ that includes all thirteen elements was tested in its entirety using an undefined behavior check. The $3904$ representatives were consistent in both sets of generators; short words were rejected without any detection of errors. This demonstrates the feasibility of the implementation. The overall conclusion is based on the complete runs and analytic proofs presented in the table above.

All necessary upper-bound sources are in `scripts/problem4/upper_bound/`. The command `python3 run.py eleven --threads 8` rebuilds the lower bound, graph classification, peeling controls, layer-six exclusion and the two expanded entrance domains. Assertions stay enabled and any positive survivor count causes a failure. Results print to the terminal. Intermediate data and binaries stay under the ignored `build/` directory. No saved certificate, enumeration inventory or external solver is required.
In paper `papers/problem4/main.tex`, this proof chain and the same precise counting method have been incorporated; for the two additional constructions, only one copy remains in the main manuscript, and duplicate sections that were not cited have been removed. The research status of the earlier conditional branches is explicitly noted in Chapter 5 as historical information. For detailed instructions on how to run the experiments, see [docs/RUNNING.md](../docs/RUNNING.md).

## Verification sources

- [check_eleven_lower.py](../scripts/problem4/check_eleven_lower.py)
- [full_fiber_flags.cpp](../scripts/problem4/upper_bound/full_fiber_flags.cpp)
