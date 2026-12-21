---
id: L-KERNEL-WEDGES
status: proved
statement: "For a partition of s states into r fibers, all within-fiber pair wedges are generically independent in dimension ≥s−r+1 over an infinite field. For t≥k−1 and letter rank ≤t, τ_D(1)≥K₀(s,t) from balanced subfibers, zero for t>s."
requires: [L-TERMINAL-WEDGE]
---

# A whole letter kernel gives independent terminal wedges

[Route](main-quotients.md) · Uses [L-TERMINAL-WEDGE](lem-terminal-wedge.md)

<a id="direct-attack-terminal-kernel-frankl--2-a-whole-letter-kernel-gives-independent-terminal-wedges"></a>

Partition s states into r nonempty fibers. The K=sum_f binom(|f|,2)
within-fiber pairs are a disjoint union of cliques. In a space of
dimension d>=s-r+1 their wedge vectors can be made ALL independent,
simultaneously with the general-position condition used in (1).

Proof. Initially choose one center in each fiber and give all centers
the vector e_0. Give each of the s-r other states a different vector
e_0+e_j. Center-leaf edges give the distinct coordinates e_0 wedge e_j.
Leaf-leaf edges additionally give the distinct coordinates e_i wedge
e_j for leaves of that fiber. Subtracting the center-leaf coordinates
shows that all K edge wedges are independent. The construction uses
1+(s-r) coordinates, within d. It need not itself be in general
position: a nonzero K-minor remains nonzero on an open set. Intersect
that open set with the finitely many open dense conditions asserting
independence of each d-subset of state vectors. Their intersection
is nonempty, and gives the required simultaneous properties.

For a letter on D of rank r>=k-1, d_D=s-k+2>=s-r+1, so its ENTIRE
K-pair kernel supplies tau_D(1)>=K. More generally, if the letter
has rank <=t with k-1<=t<=s, split its actual fibers into exactly t
nonempty subfibers. Their pairs remain terminal; their pair count
is at least

    K_0(s,t)=u binom(q+1,2)+(t-u)binom(q,2),
    s=qt+u, 0<=u<t.                                      (2)

Thus tau_D(1)>=K_0(s,t), even when the original rank is smaller.
If t>s, formula (2) gives K_0(s,t)=0 and the same inequality is
trivial; no split into more than s nonempty subfibers is used.
If a letter has rank <k on D, all k-sets in D are immediately
compressible; dropping this class from the early-index sum is an
additional possible refinement, not needed below.

One can select kernels of DIFFERENT letters in different classes.
Their lower bounds add. Several kernels in one class need a rank
calculation for their UNION; their pair counts cannot be added
without checking wedge independence.

<a id="direct-attack-terminal-kernel-frankl--exact-one-kernel-combinatorial-barrier"></a>
### Exact one-kernel combinatorial barrier

Let G be any graph, and let M_k(G) be the maximum length of a
sequence of k-cliques S_i with pairs P_i subset S_i which do not
occur in any earlier S_j. Then, exactly,

    M_k(G)=|E(G)|-wsat(G,K_k).                            (8)

Here weak saturation means adding missing edges one at a time so
that each new edge completes a k-clique. To prove (8), delete the
distinct witness edges P_i from G. Add them back in order: every
other edge of S_i is already present, because later witnesses cannot
occur in S_i. Conversely, each weak-saturation witness clique avoids
every future edge in that sequence and hence gives the required
renewing sequence. This is an exact translation, not a DFA
realizability claim.

For the complement of a SINGLE rank-r letter kernel, G is complete
r-partite. When r>=k, the bound in section 2 is EXACT:

    M_k(G)=binom(s-k+2,2)-K.                              (9)

For an elementary attaining construction, first coarsen the r parts
to k nonempty parts. Choose one base vertex in each. Start with the
base k-clique minus one edge; attach each nonbase vertex to k-2 base
vertices in other parts. This uses binom(k,2)-1+(k-2)(s-k) edges.
Restore the base edge, then each vertex's one missing base neighbor,
then all remaining cross-part edges, each completed by a base clique.
Finally restore any edges between original parts coarsened together,
using base vertices in k-2 other coarsened parts. This weakly
saturates G with exactly binom(s,2)-binom(s-k+2,2) initial edges.
The lower bound follows from the terminal-wedge argument. Equation
(9) follows from (8).

The complete-partite weak-saturation mechanism is established theory;
the k-partite case also follows from
[Bulavka--Tancer--Tyomkyn 2023, Corollary 1.2](https://doi.org/10.1007/s00493-023-00049-0).
The construction above is a reconstruction. Thus improving (3)
solely by squeezing the ONE-letter kernel set-pair bound is impossible.
Several terminal kernels or restrictions imposed by ACTUAL word
trajectories are needed. For general short-word terminal graphs,
one may replace T_D-tau_D(b) in (1) by the exact M_k(G_D(b)).
Computing this graph parameter does not bound it in n alone.

## Terminal kernels

<a id="direct-attack-literature-and-bottlenecks--terminal-kernels-and-the-exact-one-kernel-barrier"></a>
## Terminal kernels and the exact one-kernel barrier

The exterior-space proof in [Terminal kernels refine Frankl compression at every rank](lem-terminal-wedge.md#direct-attack-terminal-kernel-frankl) refines the
established skew set-pair argument by removing the entire span of
short terminal pairs. [Frankl 1982](https://doi.org/10.1016/0195-6698(82)90003-4)
is the underlying set-pair source. Priority of this precise terminal
formulation is OPEN; the proof is recorded without a novelty claim.
Its renewing-sequence parameter is exactly the number of edges
outside a smallest weakly saturated subgraph. The complete-partite
construction is established weak-saturation theory; see
[Bulavka--Tancer--Tyomkyn 2023](https://doi.org/10.1007/s00493-023-00049-0),
Corollary 1.2 for the k-partite case. Our elementary coarsening
argument reconstructs the formula for r>=k parts.

Consequently a single letter kernel already attains the whole
terminal-wedge allowance in the set-pair relaxation. Additional
savings need unions of short-word kernels or constraints on actual
word trajectories. The successive-rank compatibility gap remains
when these compression budgets are summed. This is why the new
profile exclusions do not constitute a general square proof.

[Short return monoids with bijective transport between equal classes](thm-return-monoid.md#direct-attack-bijective-fiber-return-monoid) generates the ENTIRE return monoid
under bijective transport, a stronger conclusion than a synchronizing
short-return basis. It does not erase path costs: actual generating
returns have length <=2m-1, while permutation inverses may require
powers in that generating monoid. Without the transport hypothesis
the cutoff cannot be bounded using m alone, even with m=2.
The general hereditariness problem and simple-automaton bottleneck
therefore remain OPEN.
