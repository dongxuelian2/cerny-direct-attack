---
id: L-BACKWARD-FRAME
status: proved
statement: "Under the multiple-hole hypotheses with b named states, early graph G and later quadratic rank ρ, one may select ≤K=|E(G)|+ρ+2b letters and retain a shared backward frame of size ≤b(1+K+⋯+K^ℓ) through ℓ=H−h."
requires: [L-MULTIPLE-HOLES, T-QUADRATIC-EXIT]
---

# Finite letter selection and shared identities in short words

[Route](main-transversals.md) · Uses [L-MULTIPLE-HOLES](lem-multiple-holes.md), [T-QUADRATIC-EXIT](thm-quadratic-exit.md)

<a id="problem4-bounded-word-backward-frame"></a>

**Analytic proof of necessary reduction; it does not represent a new numerical upper bound or general parameter exclusion.** Continuing from the assumptions and notations of (MH1)–(MH2): G=P_h, t=τ(G), D are all the maximum independent sets of P_H in graph (n−m)-, namely W=V(G)∪Z, b=|W|, J₀=Q\W, ℓ=H−h≥1. All rows of D contain all elements of J₀.
The following reductions advance the single-step representation to**All actual compound words with a length of at most ℓ** Each auxiliary point shares the same identity among all the retained letters; there is no direct combination of representatives that involve re-naming each letter individually.

**Finite letter selection.** It is possible to select a subset Γ from the actual alphabet that satisfies the following conditions:

$$
 |\Gamma|\le K:=|E(G)|+\rho+2b
 \le mt+\min\{|D|,\ d(d+1)/2\}+2b,                   \tag{BW1}
$$

Here, d represents the characteristic row rank of D, while ρ denotes its quadratic lifted row rank. In the subsequent sections for [Joint exit from letter sparsification](thm-quadratic-exit.md#problem4-quadratic-exit-sparsification) and m≥2, K≤mt+min{2^m,m(2m−1)}+2b can also be utilized.
The selected sub-table retains the following three properties simultaneously:

- The precise merging distances of each edge in G, as well as the entire short-pair graph P_h=G;
- The exact shortest length d_T required for each member of D to leave D for the first time;
- The state diagram represents the strongly connected quotient graph on each individual point in W and on J₀ (when non-empty, these points are combined into a single entity).

here**no** It is claimed that after removing other letters, the entire actual automaton remains strongly connected or synchronizing.
What is saved are the necessary data listed above, which are sufficient to project any word over the original alphabet or its counterexample into a relaxed domain defined over a bounded alphabet.

Proof: For each edge G, select the first letter of the actual shortest merging word; this will reduce the target pair distance by one, or enable immediate merging. By applying the induction principle to distances, the selected letter will still maintain the original exact distance. Deleting a letter will not convert a non-edge into an edge that can be merged within one step of h. For each T∈D, synchronization ensures that it will eventually leave D, and the shortest exit path will not contain any repeated members, thus satisfying 1≤d_T≤|D|. Select another actual letter that reduces the exit distance by one, and applying the same induction principle will ensure that all d_T are preserved. This process initially provides the |D| item.
[quadratic lifting theorem](thm-quadratic-exit.md#problem4-quadratic-exit-sparsification) By further using at most ρ≤min{|D|,d(d+1)/2} original letters while retaining all d_T, the strengthened form obtained here is derived.
Every strongly connected finite directed graph possesses both a root-in tree and a root-out tree. The quotient graph contains at most b+1 vertices, and the two trees together have at most 2b edges; each edge requires the selection of an additional actual letter for representation. When J₀ is empty, the original graph consists of at most b vertices, and the two trees still satisfy this constraint.
Finally, the union of these three sublists of original letters is taken, and its size does not exceed the sum of the sizes of the three sublists. Adding an original letter to the exit sublist will not increase the exit distance, and the resulting sublist will still be contained within Σ, and the exit process will not occur earlier than that for Σ.
Therefore, the precise exit property of quadratic sparsification still holds even after adding edge supplies and tree edges.

Finally, for Δ(G)≤m, arbitrarily select t points to form a vertex cover and sum their degrees to obtain |E(G)|≤mt.
Fix I∈D, C=Q\I, |C|=m. The X=T∩C part of C for any T∈D uniquely determines T: maximality forces the inclusion of T∩I=I\N_I(X); otherwise, another I point could be added. This establishes a one-to-one correspondence between D and 2^C, hence |D|≤2^m. It represents a direct upper bound for the size of the maximum independent set, but it does not constitute a new classification theorem in graph theory. Substituting the appropriate values yields (BW1).

**The reverse domain that preserves identity.** Define the set of actual states for the selected Γ.

$$
 B_0=W,\qquad B_j=W\cup\bigcup_{f\in\Gamma}f^{-1}(B_{j-1}),
 \qquad 1\le j\le\ell.
$$

Equivalently, B_j is the set of states into which at most j letters can be inserted in W. The layers are nested within each other. Due to P₁⊆G, no outer state of W forms a letter correspondence with any other state; in particular, each letter induces a bijection on Q\W. Therefore, for each point in f and B_(j−1), at most one outer preimage exists in W. Thus

$$
 \boxed{|B_\ell|\le b(1+K+\cdots+K^\ell).}             \tag{BW2}
$$

Its right end depends only on m, h, H, as well as t and b that have already been bounded, and does not depend on n. Assign a separate label to each actual state in B_ℓ\W and use the same label for all letters. Each letter only needs to record:

1. For each y∈B_(ℓ−1), all its image points f⁻¹(y)⊆B_ℓ;
2. The kernel equivalence relation of f on W;
3. The actual arrows in the common block quotient graph of the aforementioned single point —.

The preimage data do not define a transformation obtained by identifying all unrecorded outputs. In particular, unknown outputs cannot all be treated as one state. The kernel on W must be retained separately. We can impose consistency of the data with the layers, functionality, kernels and quotient arrows. Retaining data without a realization only enlarges this necessary domain. A global synchronizing realization is not required for every admissible record.

**The accuracy of the short-word verification.** For T∈D, assign the member value 1 to all B_ℓ\W tags, and retain the member values in W according to T. For any word w of Γ, |w|≤ℓ, by tracing back letter by letter using the recorded preimages, it is possible to accurately determine whether w⁻¹(x)∩T (or x∈W ) is non-empty; when querying the j th layer, only the previously recorded information from the lower layer is used. Since each preimage being queried actually lies within B_ℓ, no significant amount of common states from external sources is lost. Therefore:

- Tw contains the edge xy of G if and only if T encounters both w⁻¹(x) and w⁻¹(y) at the same time.
- w compresses T if and only if, after some prefix v and before the next letter f, T encounters both v⁻¹(x) and v⁻¹(y), where x≠y and xf=yf. All such checks are performed within W and |v|≤ℓ−1; thus, all data corresponding to the same finite original image is covered. The necessity of this property can be established by a single collision.
  Once a collision occurs, the subsequent letters will not return to their original base values, thus providing sufficiency.

This proves that for finite data, the assertion that “all words of length ≤ℓ are not compressed to T and are independent in G ” is consistent with the behavior of actual automata.**identical** The judgment is as follows. T is an independent set in graph P_H, and ℓ+h=H ... Therefore, the original candidate must pass the verification: if a certain word compresses T, or if T is sent to an edge of G and at most h letters are added, then in step H, a pair of vertices T will be merged, which leads to a contradiction.

The alphabet size, number of named states, reverse depth and amount of data per letter are finite. The bounds above also control the quotient graph, pair distances and set-exit distances. For fixed parameters this gives a finite**necessary dynamic domain** covering mixed words, stronger than the one-step domain (MH2). It need not be a quotient automaton of the original DFA. It retains neither arbitrarily long words nor synchronization or strong connectivity of the full state graph. Finiteness alone does not exclude candidates. An exhaustive rejection of this relaxed domain would yield the corresponding upper bound.

**The precise size of the candidate with a codimension of fifty-five steps.** When n≥11, m=5, c(S)≥15 are chosen, then h=9, H=11 are taken. The independence of the codimension-three nine-step boundary with S leads to t∈{4,5};
[codimension forty-one](thm-four-exact.md#problem4-four-exact-eleven) ensures C₄≤H, hence the aforementioned assumption holds.
(AMH5) gives b≤11 at t=4 and b≤10 at t=5. Since |D|≤32, the respective bounds are K≤74 and K≤77. As ℓ=2, we obtain

$$
 |B_2|\le\max\{11(1+74+74^2),10(1+77+77^2)\}=61061.
$$

This very coarse necessary bound gives short mixed words a finite representation independent of n. Exhaustive enumeration at this scale was neither proposed nor performed. The later proof in [fourteen-step theorem](thm-five-exact.md#problem4-five-exact-fourteen) settles codimension five using a smaller complete necessary domain and a final structural argument.

**Independently finite control.**`check_backward_word_frame.cpp` Completely traverse the ordered binary transition tables for states two and three, ensuring strongly connected synchronization of inputs. Additionally, check C4 to C12 as well as the control mechanisms for duplicate letters; a total of 260 inputs are involved. For the 144 qualified later layers with the largest set domains, reselect letters and verify the distance between origin pairs, the exit distances of each row, and the strongly connected property of the quotient graph. For each domain, traverse all subsets containing states other than W as well as words consisting of at most three letters, and compare them item by item with the finite set of reverse data: 35604 checks are performed, 22586 times the safety conditions are satisfied, 13018 times they are not; in all cases, the results are consistent. The B_ℓ of the 49 domains are true subsets of Q. This control mechanism utilizes C++17; it does not replace the analytic proof of general parameters, nor does it exhaustively search for counterexamples in domains with a codimension five.

```sh
python3 run.py script scripts/problem4/check_backward_word_frame.cpp
```

## Verification sources

- [check_backward_word_frame.cpp](../scripts/problem4/check_backward_word_frame.cpp)
