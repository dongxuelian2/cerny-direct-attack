---
id: F-THREE-STEP
status: refuted
statement: "A per-machine recursion C_{t+1}≤C_t+3 for worst pure compression length at defect t fails. For each t≥2,p≥4 the unpadded binary two-block DFA on p+2t+1 states has C_t=2t+1 and C_{t+1}≥3t+2, witnessed by reachable images."
requires: [T-TWO-BLOCK]
---

# Unbounded jumps disprove the automaton-wise three-step recurrence

[Route](main-problem4.md) · Uses [T-TWO-BLOCK](thm-two-block.md)

<a id="problem4-linear-conjecture-induction-obstruction"></a>

A seemingly natural proof approach would be to define $C_j=\max_{|T|=n-j}c(T)$ for the same automaton and then attempt to prove $C_j\le C_{j-1}+3$.
**This recurrence relation is false, even if strongly connectedness and synchronization are preserved, and a truly reachable image is used as the lower bound.**

Consider the un padded case of [two-piece construction](thm-two-block.md#problem4-two-block-proof), $t\ge2,p\ge4,n=p+2t+1$. Let their two reachable images be denoted as

$$
 S=P\cup X,\quad |S|=n-(t+1),\qquad
 R=P\cup Y\cup\{z\}=Qb^t,\quad |R|=n-t.
$$

The existence of a potential function has already been proven for $c(S)=3t+2$. Furthermore, here

$$
 \boxed{C_t=c(R)=2t+1,\qquad C_{t+1}\ge3t+2.}               \tag{LC5}
$$

**An upper bound for all larger subsets.** Label $\mathbb Z_{2t+1}$ on the active cycle $U=X\cup Y\cup\{z\}$ in the cyclic order of $a$. The difference between the unique $b$ and $\{x_t,y_t\}$ is $t$. All the reverse rotations under $a$ form an $C_{2t+1}$ due to $\gcd(t,2t+1)=1$. The $j$ -th rotation is merged with the word over the original alphabet $a^jb$, resulting in $0\le j\le2t$; therefore, the entire odd-cycle is contained within $P_{2t+1}$.
Any subset of $n-t=p+t+1$ points contains at least $t+1$ active points, while the independent set of an odd-cycle graph has size $t$; such a subset necessarily contains the aforementioned short-pair graph. Therefore, $C_t\le2t+1$. This argument is applied to all subsets of corresponding sizes, and it checks not only $R$ but also any restricted safe family.

**Matching lower bound.** For any pair of points within $R$, the original two-piece potential function takes a value of at least $2t+1$.
$P$–$P$ is equal to $3t+2$, $P$–$Y$ is at least equal to $2t+2$, $P$–$z$ is at least equal to $2t+2$, $Y$–$Y$ is at least equal to $2t+2$, and $Y$–$z$ is exactly equal to $2t+1$.
The inequality for the word-length potential function gives $c(R)\ge2t+1$; by merging $a^{2t}b$ and including $\{y_1,z\}$ within it, equality holds. This proves (LC5).

Let $m=t+1$; then this family has

$$
 C_{m-1}=2m-1,\qquad C_m-C_{m-1}\ge m.                     \tag{LC6}
$$

The increment is unbounded with respect to the codimension; it is not an accidental exception due to some small parameter. Taking $p=t+3$ to be $n=3m+1$, this phenomenon has already been observed at the first unknown $q=3m,r=1$ boundary of (LC).
For example, when $p=8,t=5,n=19$ is true, then $C_5=11$ and $c(S)=17$ are also true.
Here, there is no need, nor is it possible, to infer from the fixed value of $S$ that $C_6$ is exactly equal to seventeen.

**Even if it is allowed to bypass or required to be reachable, this local recursion cannot be restored.** If there is $p\ge t+2$, then there are also $\operatorname{ac}(R,\{p_0\})=2t+1$ and $\operatorname{ac}(S,\{p_0\})=3t+2$. The second equation is derived from the original Two-Piece Theorem.
The compressed lower bound for the first formula has been established; to avoid using the lower bound, the identity equation for the original colors can be applied.
The initial color count of $R$ consists of an entire row plus one non-negative color unit row.
All negative corrections can still only start from color two and require at least $p+t-2$ suffix letters to reach $p_0$. Since the number of correction positions is at least one, the earliest possible omission of $p_0$ occurs at least after $p+t-1\ge2t+1$; the initial additional unit row and other positive corrections do not reduce this count.
The word $a^{2t}b$ has been compressed at the equality holds position. Therefore, replacing $C_j$ with the maximum ac among all reachable images and all single protected states on this machine still results in the same lower bound for the unbounded jump.

What (LC6) is refuting is**within the same automaton** It involves a three-step recursive process. Global extreme values with different codimensions can be obtained by different automata; therefore, this argument does not refute (LC), nor does it challenge the separate proof that the increment between adjacent global extreme values is necessarily three.

**Actually, the verification and search scope are limited.**`check_linear_codimension_conjecture.py` Independently reconstruct the transition process by comparing each starting point with BFS, the ordinary subset BFS, and the word over the original alphabet that undergoes direct transformation. Verify the twenty sets of parameters obtained after removing duplicates from $t=2,\ldots,8$ and $p\in\{4,t+2,t+3\}$.
All 3275 point pairs, 6550 potential function inequalities, and 226 edges of rotating cycles are satisfied.
Additionally, verify the properties of strongly connectedness, reachability words, reset words, and exact ac for the above three counterexamples with low codimension.
These are implementations controlled by analytic proofs, rather than exhaustive searches performed by fully automatic machines.

In order to actively search for counterexamples of (LC), this round also makes use of the existing C++17 multi-threaded program, starting from nine different binary seeds (six two-block constructions with different chain lengths, codimension-two and three constructions, and the Černý automaton); for three-letter seeds, an identity letter is either added or an original letter is duplicated, resulting in a total of twenty-seven seeds. The state outputs of all original letters are allowed to vary, and the shape of the double chain is not fixed.

| n,m,r | number of letters | Proposals per thread, number of threads | initial seed | master proposal | maximum pure compression value |
|---|---:|---:|---:|---:|---:|
| 19,6,1 | 2 | 100000, 8 | 20261020 | 800000 | 17 |
| 20,6,1 | 3 | 1000000, 8 | 20261120 | 8000000 | 17 |
| 19,6,1 | 3 | 1000000, 8 | 20261220 | 8000000 | 17 |
| 20,6,1 | 2 | 1000000, 8 | 20261320 | 8000000 | 17 |

There were 24,800,000 proposals. For each that passed the strong connectivity and synchronization tests, the maximum pure compression cost was computed exactly over all $(n-6)$-sets. The automaton search follows random trajectories and includes duplicates and rejected proposals. This count gives neither the number of distinct automata nor exhaustive coverage of the domain.
None of these runs contained candidates with a purity compression of at least 18; therefore, the protected state / reachability post-review was not triggered. For `maximum_audited_ac=0`, it indicates that the post-review was not called; for ac, its maximum value is zero.
The negative search has not narrowed down the range of (LC4); so far, neither a counterexample for the general term of $m\ge4$ nor a proof regarding the remaining codimension have been found. For commands to recompute the results, see [operation instructions](../docs/RUNNING.md).

## Verification sources

- [check_linear_codimension_conjecture.py](../scripts/problem4/check_linear_codimension_conjecture.py)
