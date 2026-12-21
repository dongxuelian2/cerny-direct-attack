---
id: L-CYCLE-RIGIDITY
status: proved
statement: "For t,p≥2 with fixed chain b, arbitrary permutation on P and one active (2t+1)-cycle σ, c(P∪X)≤3t+2 and ≤3t+1 if σ differs from the prototype cycle."
requires: [T-TWO-BLOCK]
---

# Rigidity under active cycle order and protected permutations

[Route](main-problem4.md) · Uses [T-TWO-BLOCK](thm-two-block.md)

<a id="problem4-arbitrary-core-cycle-rigidity"></a>

**Analytic proof: For any t≥2 and p≥2, synchronization or reachability is not required.** The degrees of freedom that have changed in this section are different from those in the previous section: now, the chain letter b is fixed, while the cyclic letter can undergo any permutation within P and can be any cycle among (2t+1)-. The letters P={p₀, … ,p_(p−1)}, X={x₀, … ,x_(t−1)}, Y={y₀, … ,y_(t−1)}, z, S=P∪X are also fixed.

$$
 p_0b=y_0,\quad p_ib=p_{i-1}\ (i\ge1),\quad
 x_ib=x_{i+1},\ y_ib=y_{i+1}\ (i<t-1),\quad
 x_{t-1}b=y_{t-1}b=p_{p-1},\quad zb=z.
$$

Let a maintain the relationships between P and U=X∪Y∪{z}; a|P can be any element, and a|U=σ is a simple cycle. Denote the prototype cycles as α=(x₀, … ,x_(t−1),y₀, … ,y_(t−1),z). Then…

$$
 \boxed{c(S)\le3t+2;\qquad
 \sigma\ne\alpha\Longrightarrow c(S)\le3t+1.}                 \tag{ACR1}
$$

Therefore, when p≥4, the pure compression extreme of this entire family of parameters containing p!·(2t)! transition tables is exactly 3t+2=3m−1; the permutation of the prototype cycle with the original P endpoint provides a lower bound for the matching.
In general, P permutations may not result in equality holds even if the original cycle structure is preserved. The order of the colors in b can also be changed arbitrarily at the same time: if two chains both use the permutation sequence o₀, … ,o_(t−1) and have the entrance at y_(o₀), they can be renamed using the same color to restore them to the aforementioned definition; S=P∪X remains unchanged. Therefore, the only possible sequence of active cycles that satisfies the boundary conditions becomes (x_(o₀), … ,x_(o_(t−1)),y_(o₀), … ,y_(o_(t−1)),z).
This simultaneously allows for these degrees of freedom within the two letters, but does not include edge-by-edge track changes, nor does it cover the case where σ contains multiple cycles.

**Step 1: A short-pair orbit forces the coexistence of odd cycles.** Assume the opposite of c(S)≥3t+2, and then write N=2t+1.
Any color pair E_i={x_i,y_i} can be merged through b^(t−i). Therefore, for each 0≤j<N, Xσ^j does not contain any E_i; otherwise, a^j b^(t−i) would have a length at most equal to 3t, and S would already have been compressed.

Use σ to label U as Z_N. Let the difference between the two endpoints of E_(t−1) be δ, g=gcd(N,δ). All the rotations of this edge result in g non-overlapping odd cycles of length N/g, and the independent set size is (N−g)/2.
The size of X is t=(N−1)/2, hence g=1; the rotated graph H is a cycle of type N, and X is its largest independent set.
The interval of the largest independent set on the cycle is three, while all the others are two. Therefore, there exists v such that

$$
 X=\{v+2j\delta:0\le j<t\},\qquad
 (X-X)\setminus\{0\}=\mathbb Z_N\setminus\{0,\delta,-\delta\}.
$$

The latter equation can also be directly used to determine 2jδ ( −t+1≤j≤t−1 ): these N−2 distinct residue classes exactly omit ±δ. Therefore, any rotational orbit must avoid the pairs of points in X, and the difference between them can only be ±δ.
All E_i are edges of H, resulting in the fixed match M={E₀, … ,E_(t−1)}⊆H.

**Step 2: The prefix of the chain uniquely determines the odd cycle.** For 0≤k≤t, when b acts directly on it

$$
 Sb^k=P\cup X_k,\qquad
 X_k=\{y_0,\ldots,y_{k-1},x_k,\ldots,x_{t-1}\}.
$$

All b^k a^j b ( 0≤j<N ) have a length at most 3t+1, therefore no rotation of X_k will include E_(t−1). Thus, each X_k constitutes the independent set of H of maximum size. In particular, both X and Y are independent.
If H contains x_i y_j and also j<i, then X_(j+1) must contain both of these elements as well, which is contradictory.

In H, each point has a degree of two, and all matching edges have already been included. After removing M, each point in X and Y needs one additional neighbor, while z requires two neighbors. x_(t−1) cannot be connected to any other point in Y, and y₀ cannot be connected to any other point in X; therefore, both of them are connected to z. The remaining edges must ensure that {x₀, … ,x_(t−2)} are perfectly matched with {y₁, … ,y_(t−1)}, and at the same time satisfy the condition for j>i.
By reverse induction starting from x_(t−2), this match is unique; it can only be x_i y_(i+1). Therefore

$$
 E(H)=M\cup\{x_i y_{i+1}:0\le i<t-1\}
       \cup\{x_{t-1}z,zy_0\}.                                  \tag{ACR2}
$$

α is an N -order automorphism of this odd cycle. σ also satisfies H and has an order of N; the automorphisms of a cycle consist only of rotations and reflections, and when N≥5, the reflection has an order of two. Therefore, σ=α^k, where gcd(k,N)=1.
This reduces any cycle order to the coprime powers of the prototype cycle, rather than making an extrapolation based on the results of a finite number of scans.

**Step 3: All explicit short words that are not prototype powers.** Let r∈{1, … ,N−1} satisfy kr≡1 (mod N); then set A=tr mod N and B=N−r, so that 1≤A≤N−1 is obtained. The following two terms both compress S:

$$
 w_1=a^B b a^A b,\qquad w_2=a^{N-A} b a^B b.                    \tag{ACR3}
$$

Here, it is actually the power of a, with α not being considered as a letter over the original alphabet. In the active parts, we have a^B=α^(2t), a^A=α^t, a^(N−A)=α^(t+1). For w₁ and Sa^B b, their active parts include {x₁, … ,x_(t−1),y₀,z}; after applying α^t, they also include x_(t−1) and y_(t−1); finally, b is merged in.
For w₂ and Sa^(N−A)b, both contain z and y₀; after applying α^(2t), they become {y_(t−1),x_(t−1)}; finally, b is merged. These inclusion relationships do not depend on a|P.

Due to min(A,N−A)≤t, the term with the shorter word length satisfies the condition.

$$
 \min(|w_1|,|w_2|)=B+\min(A,N-A)+2\le3t+3-r.                  \tag{ACR4}
$$

At time r≥2, the value on the right side is at most 3t+1, which contradicts the assumption. Therefore, the slow candidate can only have the value r=k=1, that is, σ=α.
Now w₁=a^(2t)b a^t b has length 3t+2, giving the prototype upper bound directly. If compression already costs less than 3t+2 then the nonprototype bound holds. The argument also rules out infinite compression distance.
By combining the existing analytic proof of the lower bound for the prototype, the full-parameter proof of (ACR1) and the matching extreme values for this restricted family can be established.

**Limited computational range.**`two_block_cycle_orders.cpp` fixes x₀ as the first point of the cycle and enumerates every permutation of the other points, hence every N-cycle exactly once. The program can also enumerate every permutation of P.
The first two successors on the cycle partition the work into disjoint thread tasks. Reverse pair BFS computes the shortest compression distance for the fixed S. A distance below target permits immediate rejection. Only high-scoring cases require synchronization checks on all pairs.
These tables are not considered to represent all automata in general, and no proof has ever been found to establish a general upper bound.

During the first round of complete scanning, all 203212800 tables of (p,t)=(7,4) were checked, and it was found that S of them did not meet the requirement of having fifteen elements.
Fix the permutation of the original end of P, and for all 3628800 cycles in (p,t)=(8,5), the sum does not equal eighteen in S.
The maximum finite compression values for the two domains are 14 and 17 respectively, and the prototype provides a sharp example of truly strongly connected synchronizing automata with reachable properties.
Subsequently, the explicitly compressed words were directly checked table by table according to the above proof: The same 203212800 table passed the verification completely in 7.121 seconds; the 3628800 cycle of (p,t)=(8,5) also passed the verification completely in 0.259 seconds.
All 17280 tables corresponding to (4,3) also pass the verification. The counts of active cycles for the four proof branches (early color pair collisions, prefix collisions in chains, prototypes, and non-protoype powers) are as follows:
(12,8,1,3), (648,66,1,5), (39960,354,1,5), (3625200,3590,1,9),
Corresponding to t=2,3,4,5; these represent the number of cycles, not the number of permutations multiplied by P.

Domain control of size (p,t)=(4,2), complete verification 576: For ordinary subsets BFS, independently compare the shortest compression lengths, and traverse from Q to perform individual checks on synchronization; 24 eight-step positive examples are retained. When extending this process to the entire set of permutations in U and considering the 2880 table, the control mechanism still passes, and 24 positive examples are maintained. However, 264 inputs are identified that either do not exhibit finite compression or meet the threshold but lack synchronization. These latter cases are not used to determine the lower bound of the synchronizing automaton.

**In the case of multiple cycles, only a finite number of results are possible.** Release the single-cycle constraint on σ, apply all 9! permutations on U, and simultaneously iterate through all 7! permutations on P; for (p,t)=(7,4),**1828915200 tables** The process ended completely in 49.243 seconds. There were no fifteen-step candidates that achieved strongly connected synchronization; among them, 2232720 cases with long distances or uncompressed inputs did not satisfy the synchronization criteria. The maximum finite initial compression value was fourteen.
This represents a complete restricted scan for the fixed chain letter b and the fixed S. It has not been proven that there exists an upper bound on the number of cycles for any arbitrary t, nor has the [14,15] interval for the original Problem 4 been improved. The proof of the odd-cycle orbit theorem for single cycles cannot be directly applied to multiple cycles, because a pair of points on an orbit may span two cycles of different lengths.

Fixing P also results in the complete termination of the larger cyclic domain with the original end positions reversed:

| p,t | number of states, codimension | Complete U permutation number | compression target | strongly connected synchronizing target candidate | maximum finite initial compression |
|---|---|---:|---:|---:|---:|
| 8,5 | n=19,m=6 | 39916800 | 18 | 0 | 17 |
| 9,6 | n=22,m=7 | 6227020800 | 21 | 0 | 20 |

The two runs took 1.568 and 222.228 seconds respectively; the number of tables that were either not compressed or had reached the threshold but were not synchronized was 4283 and 50363 respectively. The threads divided the remaining permutations according to the first two fixed outputs, and the total number of tables in all cases was equal to the factorial count. Here, the remaining permutations of P were not examined, nor were the chain structures of b or the initial state of S altered; negative results did not change the general parameter extreme value boundaries of m=6 and 7.

## Verification sources

- [two_block_cycle_orders.cpp](../scripts/problem4/two_block_cycle_orders.cpp)
