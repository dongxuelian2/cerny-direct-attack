---
id: T-QUADRATIC-EXIT
status: proved
statement: "For the specified family D of allowed independent rows with required and forbidden coordinates, a subalphabet of at most the quadratic row rank ρ preserves every first-exit distance from D, including infinity, without connectivity or synchronization."
requires: [D-AVOID-COMPRESS]
---

# A quadratic lift and sparse alphabets for common exits at all lengths

[Route](main-transversals.md) · Uses [D-AVOID-COMPRESS](def-avoid-compress.md)

<a id="problem4-quadratic-exit-sparsification"></a>

**Analytic proof; for any codimension and any finite alphabet.** This section increases the word length of (BW1), while ensuring that the exact shortest exit length for each member of the specified safe family is retained, and that all possible word lengths are covered in a single operation.
It does not provide a new globally upper bound for the parameter values, nor does it transform a finite reversed domain into a complete automaton. Nor is it required that the selected subset of letters remain synchronized.

Let G be a simple graph on Q, and s≥2, A⊆Q can be empty. Assume that the following family of sets is non-empty:

$$
 \mathcal D=\{T\subseteq Q:|T|=s,\ A\subseteq T,\ T\text{ in }G \text{ is independent }\}.
$$

**It is necessary to use this complete zero set; no safe subfamily can be selected arbitrarily.** The above exhaustive search covers all safe sets for G, A, and s; it is not required that D be closed with respect to all letters, and it is precisely the departure from D that constitutes the event to be measured.
If the definition of a complete family is omitted and the subsequent conclusion is interpreted as maintaining the original avoid-or-compress distance of any specified sub-family, then the conclusion is incorrect.

For example, on Q={0,1,2}, list the images in the order of 0, 1, 2. Take a=(0,2,1), b=(0,1,0), c=(1,0,2), S={0,1}, A={0}, G; these have no edges.
For the binary a, let S alternate between {0,1} and {0,2}, while b and c remain fixed at S.
The original exit distances for all binary sublists are ∞. Since ab compresses S into {0}, it follows that d_Σ(S)=2 and a, c are two permutations that generate the symmetric group, hence the automaton is strongly connected.
bab resets Q, and Qb=S; therefore, synchronization and initial image reachability are also satisfied.
If D'={S} is incorrectly chosen, then d'=ρ'=1 cannot maintain a distance of two using a single letter.
The correct family is D={{0,1},{0,2}}; when d=ρ=2 is taken, choosing Γ={a,b} ensures that the distances between the two starting points are maintained (which are 2 and 1, respectively).

The algebraic locations where failure occurs are also clear: denoted as Φ(x)=xᵀx, it can be seen that Φ(χ_{Sa}) is not within the single-row lifting space span{Φ(χ_S)}, but Sa={0,2} remains safe for the original G, A, and s. Therefore, the subsequent (QE3) does not hold true for any such arbitrarily selected subfamily. If leaving D' itself is considered an exit, then S has already exited in the step following a, and the distance measured in this case is different; these two concepts must not be confused.

Use the right action matrix M_a of DFA in practice. For the non-negative integer row x with quality s, define the homogeneous quadratic expression

$$
 \mathcal E_{G,A,s}(x)=
 \sum_i x_i^2-\frac{(\sum_i x_i)^2}{s}
 +\sum_{\{i,j\}\in E(G)}x_ix_j
 +\sum_{a\in A}\left(x_a-\frac{\sum_i x_i}{s}\right)^2.
                                                               \tag{QE1}
$$

For these rows, the first part is equal to Σ_i x_i(x_i−1), and the last part is equal to Σ_{a∈A}(x_a−1)². Thus, in the above rewriting, all terms are non-negative.

$$
 \mathcal E_{G,A,s}(x)=0
 \quad\Longleftrightarrow\quad
 x=\chi_T\quad\text{ for some }T\in\mathcal D.                       \tag{QE2}
$$

In this case, the condition of non-negative integers is applied. The actual orbital row χ_T M_w satisfies this condition, and its mass remains constant at s.
After compression, it is necessary to retain the multiplicity of the trajectory; the zero-one characteristic rows of the compressed set cannot be used to replace it.

Let Φ(x)=x^{\mathsf T}x be a space defined over the field of rational numbers.

$$
 W=\operatorname{span}\{\chi_T:T\in\mathcal D\},\quad d=\dim W,
 \qquad
 W_2=\operatorname{span}\{\Phi(\chi_T):T\in\mathcal D\},\quad
 \rho=\dim W_2.
$$

(QE1) is a linear functional on Φ(x) that always equals zero on W₂. In combination with (QE2), this provides a precise criterion for identifying subspaces on the real orbit:

$$
 \boxed{\Phi(x)\in W_2
       \quad\Longleftrightarrow\quad x=\chi_T,\ T\in\mathcal D.}   \tag{QE3}
$$

Each original letter induces a linear operator L_a(Z)=M_a^{\mathsf T}ZM_a, and so does Φ(xM_w)=M_w^{\mathsf T}Φ(x)M_w. The same set of actual matrices is used for all compound words.
There is no identity that replaces the external state letter by letter. On the other hand,

$$
 \rho\le\min\{|\mathcal D|,\ d(d+1)/2\},                          \tag{QE4}
$$

Because all the lifting vectors are located in Sym²(W).

**Unified Letter Selection Theorem.** Let d_Σ(T) represent the shortest length obtained by performing the first compression on T, omitting a point from A for the first time, or including an edge from G for the first time; d_Σ(T)=∞ is allowed.

Here, “first time” refers to the earliest prefix before exit for all words, which is equivalent to the shortest final image that does not result in an unsafe word.
Any unsafe image ultimately has a prefix for the first exit that is not longer. It is not required that an image that has omitted a protected state or acquired a graph edge remain unsafe under subsequent letters.

There exists a subset Γ⊆Σ of the original letters such that

$$
 \boxed{|\Gamma|\le\rho,\qquad
 d_\Gamma(T)=d_\Sigma(T)\quad(T\in\mathcal D).}                   \tag{QE5}
$$

It is proved that strongly connectedness, synchronization, or reachability are not required. Define a descending chain of spaces.

$$
 V_0=W_2,\qquad
 V_{j+1}=V_j\cap\bigcap_{a\in\Sigma}L_a^{-1}(V_j).
$$

The inverse image here is a linear image; it is not assumed that L_a is invertible. V_j is precisely composed of vectors obtained by feeding into W₂ all words whose word length is at most j. Once V_j=V_{j+1} is determined, this space remains invariant with respect to all letters, and the chain becomes stable thereafter. Denote the stable spaces as V_∞ and δ_j=dim V_j−dim V_{j+1}.

At the fixed j th layer, start adding the conditions for the original image of letters one by one from V_j, retaining only those letters that actually cause a strict dimensionality reduction. If the current intersection space is not yet equal to V_{j+1}, there must be some original letter that contributes to its reduction in size.
Reduce the dimension by at least one each time; using at most δ_j letters, the intersection space of all letters can be obtained. Take the union of the letters selected from all the strictly descending layers to get

$$
 |\Gamma|\le\sum_j\delta_j=\rho-\dim V_\infty\le\rho.
$$

For each layer, Γ contains all the letters necessary to obtain the original V_{j+1}, and Γ is a subset of Σ.
Starting from the fact that V₀ has the same initial sequence, by successively including both sides layer by layer, it can be concluded that V_j^Γ=V_j^Σ holds for all j; any additional letters added later will not violate the equations that have already been established. After the original chain reaches the platform, this platform remains unchanged with respect to Γ, hence there is no word length restriction on this equation. Finally, (QE3) is used to determine each actual starting point, thereby obtaining (QE5).

(QE5) Records the minimum exit length for each starting point; it does not claim that the two alphabets possess the same safe language.
It cannot be inferred from this that the Γ automaton is synchronous. For example, in Q={0,1,2} and G, there are only edges 01 and D={02,12}; the original alphabet consists of three cycles, inverse cycles, and constant letters. Even if only two of these cycles are retained, both starting points of D can still be reached within a single step. However, this sub-automaton is entirely composed of permutations.

**Independent proof and computational methods for observation functions.** Let f_w(T)=E_{G,A,s}(χ_T M_w).
These are quadratic observation functions on D with a dimension at most ρ. Starting from the empty basis B₀=∅, the old basis is retained, and the basis is expanded to B_{j+1} using functions of the actual words a and av ( a∈Σ, v∈B_j ).
All new words have a word length of at most j+1, and each new word consists of an original letter added in front of only one selected suffix.
The common zeros of the function corresponding to B_j are precisely the safe starting points for all words with a word length at most j.
A one-step function first ensures the condition for Ta∈D, and only then can it use f_{av}(T)=f_v(Ta) and the zeros of the old basis to characterize the relationship on D. It does not attempt to extend the functional relationships that hold only on D back to the less secure intermediate image.
Each new independent function introduces at most one new letter, for a total of at most ρ letters; when the base set no longer grows, the common zeros already cover all letters. This once again demonstrates that all precise exit lengths are preserved.
For the purposes of this argument, only common zero-point equivalence is required; it is not claimed that each basis at each layer spans all short-word observation functions.

**Complete determination of termination, shortest word, and permanent safety.** Both of the above proofs adhere to the finite stopping criterion.
Let R=ρ−dim V_∞. A descending chain stabilizes after at most R strictly descending layers; if some actual starting point Φ(χ_T) is contained in V_R, then it is contained in all of V_j. Therefore

$$
 d_\Sigma(T)<\infty\quad\Longrightarrow\quad
 d_\Sigma(T)\le R\le\rho.                                    \tag{QE8}
$$

This only specifies the exit bound for family D, not the global bound for general case Problem 4; for general case D, ρ can still increase as n grows. V_∞ represents any linear combination, and it cannot be directly inferred from the concept of synchronization that it must be zero.

The observation algorithm retains the actual words through precise rational elimination, adding at most ρ independent functions. Subsequent expansions that do not result in further increases can then be terminated. To illustrate its correctness in detail, let Z_j be the common zeros of B_j.
When generating B_{j+1}, add all f_a while ensuring that each Ta remains within D; subsequently, for f_{av}(T)=f_v(Ta), add all aB_j to precisely ensure that Ta∈Z_j is obtained. Thus

$$
 Z_{j+1}=\{T\in D:Ta\in Z_j\text{ for all }a\in\Sigma\},
 \qquad Z_0=D.
$$

Elimination only replaces the linearly generated set of functions, while retaining this common zero point. By induction, Z_j is precisely the starting point with an exit length greater than j; when there is no growth, Z_j is closed with respect to all letters. Ultimately, the base B satisfies the requirement.

$$
 d_\Sigma(T)=\min\{|w|:w\in B,\ f_w(T)>0\},                    \tag{QE9}
$$

The minimum value of the right-side empty set is defined as ∞. If d_Σ(T)=j, T∈Z_{j−1}\Z_j, then there must exist a successful word in B_j with a length at most j; any word shorter than j cannot be successful, so such a word would be the shortest one, and all its true prefixes would still be within D. If all observations ultimately result in zero, then the proof of closure ensures permanent safety.
Each time a word is selected, only one original letter is added in front of any existing suffix, so at most one new letter is introduced.
Ultimately, Γ becomes the union of all the letters that appear in B, satisfying the condition |Γ|≤|B|≤ρ. This not only generates the actual sub-table of (QE5), but also determines the shortest exit word for all finite distances, while addressing all the safe cases in Γ=∅.
This algorithm requires a complete finite family D to be provided; it is not claimed that the cost of enumerating D with respect to m is polynomial.

**Full-parameter improvements to (BW1).** Take A=∅ from the family of largest independent sets D in the later layer, and set the graph corresponding to (QE1) as P_H such that its zero set is exactly D; do not mistakenly use the earlier P_h, as the latter may contain an additional independent set s-.
Since the two trees obtained from the supply of edge distances and the strongly connected quotient graph still need to be preserved separately, this approach can be used.

$$
 K\le |E(G)|+\rho+2b
   \le mt+\min\{|D|,\ d(d+1)/2\}+2b.
$$

It has already been shown that when [Theorem on the Row Rank of the Maximum Independent Set](lem-short-span.md#problem4-short-pair-span--2-rank-of-maximum-independent-sets) is given m≥2, then d≤2m−1 follows; taking |D|≤2^m into account as well,...

$$
 \boxed{K\le mt+\min\{2^m,\ m(2m-1)\}+2b.}                       \tag{QE6}
$$

What is improved here is the number of terms related to the letter length, which increases with the codimension. When m=5, 2⁵=32 is less than 45; therefore, it cannot be claimed that the original necessary domain boundary of 61061 has automatically decreased. The reverse domain of fixed ℓ remains b(1+K+⋯+K^ℓ), and even when ℓ also increases, it still does not represent a polynomial state boundary with respect to m.

If a later layer family containing the protected set A is used, simply take its actual elements d and ρ; when A≠∅ and |A|<s are also present, all rows satisfy the conditions Σ_i x_i=s x_a and a∈A, so d≤n−|A| can also be used.
In the case of the empty graph G, what (QE5) precisely preserves is the original distance of avoid-or-compress;
At this point, there is no reason to assume that d must always be equal to O(m).

**The sharpness and limitations of the static quadratic rank.** The smaller conjecture ρ≤1+m+binom(m,2) does not hold. Take two disjoint sets C₅, and add two isolated vertices, n=12 and m=6.
The five rows corresponding to the characteristics of the largest independent set for each C₅ form the invertible matrix I+P²:
The fifth-order unit roots z all satisfy 1+z²≠0. The evaluation matrix of the secondary coordinates between the two blocks is the Kronecker product of these two invertible matrices; therefore, the 25 enhancement rows are all independent, ρ=25>22.

Generally, k disjoint sets C_{2t−1} ( t≥2 ), along with k isolated vertices, m=kt, and n=2m, are taken.
The 2t−1 largest independent set rows of each odd cycle form a reversible cyclic matrix:
Its polynomial 1+z²+⋯+z^{2t−4} is equal to (1−z^{−1})/(1−z²) at the non-trivial (2t−1) th root of unity and equal to t−1 at z=1, and in both cases it is not zero.
Let e=2t−2. All functions on a cycle consist of constants and e -dimensional centered linear coordinates.
On the Cartesian product of the maximal sets of each cycle, the quadratic coordinates precisely form the tensor product of constant functions, single-cycle functions, and centering function vectors for two different cycles; the direct sum of these components yields

$$
 \rho=1+ke+\binom{k}{2}e^2.
$$

Let k=t and m=k²; then we obtain

$$
 \rho=2m^2-6m^{3/2}+8m-4\sqrt m+1,\qquad
 \frac{\rho}{m(2m-1)}\longrightarrow1.                           \tag{QE7}
$$

Adding isolated vertices additionally does not change these ranks; therefore, they can be included in the denser n>3m parameter set.
Static geometry of maximum independent sets alone therefore cannot replace the leading coefficient two in the quadratic rank bound used by (QE6) by a smaller fixed constant. The minimum number of retained letters need not be quadratic on this evidence. These graphs need not all occur as actual short-pair layers of long-delay examples.

**Lightweight and independent control.** check_quadratic_exit_sparsification.py Use the standard library to implement the suffix observation basis, and use ordinary subsets to independently verify all exit distances. Fraction BFS
Originally, there was no protected control to ensure that all graphs ( α≥2 ) containing n=2,3 and ordered binary automata covered a total of 5119 domains. In the 486 domain, multi-step exits were possible; in the 526 starting states, safety was guaranteed permanently. In the 3775 domain, letters could be deleted accordingly.
In addition, 24 non-empty families are obtained on all graphs of n=3, s∈{2,3}, and all non-empty and valid A, including cases involving non-maximal independent sets and multiple protected states; complete single-letter, binary sequences, as well as explicit three-letter, repeated four-letter, and fully transformed alphabet sequences cover a total of 19464 domains. All exact distances, ∞ cases, and
|Γ|≤ρ Verification is successful. The quadratic ranks of one, two, and three C₅ blocks are 5, 25, and 61 respectively.
The two C₇ blocks are equivalent to 49, and this can also be independently verified through exact elimination. These finite controls do not replace the aforementioned proof.
Every automaton domain above also passed pointwise tests of (QE9), direct application of the shortest words found, safety of all proper prefixes and the permanent safety test. A further family of 125 members from three C₅ components and three isolates has ρ=61<125. A six-letter control consisting of three block rotations, one point merger, the identity and a repeated merger selects two original letters. All starting sets exit within three steps and the exact shortest words agree with independent BFS.
The three-state example mentioned earlier, where "deleting a letter may result in the loss of synchronization," was also directly verified to confirm the existence of this negative control.

## Verification sources

- [check_quadratic_exit_sparsification.py](../scripts/problem4/check_quadratic_exit_sparsification.py)
