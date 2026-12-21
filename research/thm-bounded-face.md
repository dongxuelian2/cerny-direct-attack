---
id: T-BOUNDED-FACE
status: proved
statement: "For n≥2,1≤r<n,K≥2,δ≥1 and s=r+1, with each original letter of fibre size ≤K and corank ≤δ, both binary and unrestricted reachable extrema equal min(n−r,K+1,δ+2)."
requires: [T-PETAL-EXIT]
---

# Kernel size, corank and exact values on the first cardinality face

[Route](main-transversals.md) · Uses [T-PETAL-EXIT](thm-petal-exit.md)

<a id="problem4-bounded-kernel-first-face"></a>
Let K≥2, δ≥1, and in the definitions of F, F_bin, it is also required that each**original letter** The maximum kernel fibre size ≤K and corank n−|Qa|≤δ of; let the obtained extreme values be F_(K,δ) and F_bin,(K,δ). Then, for all
n≥2, 1≤r<n, s=r+1,

$$
 \boxed{F_{\mathrm{bin},(K,\delta)}(n,r+1,r)
 =F_{(K,\delta)}(n,r+1,r)
 =\min(n-r,K+1,\delta+2).}                         \tag{BKF}
$$

These are extreme values obtained after additional restrictions are applied, but the original definition of F remains unchanged. In particular, when only the size of the kernel is restricted, the corresponding value is min(n−r,K+1); when only the corank of the letter is restricted, the value is min(n−r,δ+2). The corank of each letter is at most one, and the exact value for the entire first cardinal plane is min(n−r,3). For any values of n and r, there exist binary cases that reach the boundary. This theorem provides the necessary structure and matching construction for the original letters in the first plane, but it does not address the remaining open issues in the original problems m≥6 and q≥3m; the codimension five can be determined through another complete exclusion method.

Upper bound: Taking I=A and X=Q\A, the safe set is exactly a single-point row family. The aforementioned proof provides d_D(S)=ac(S,A)≤K+1; a point kernel with a fibre of k contributes at least k−1 to the corank, so ac≤δ+2 also exists. Using the known value of ac≤n−r, the minimum value of the three can be obtained.

First, assume a lower bound for m=n−r−1≥2. Then, let k=min(m,K,δ+1) be such that 2≤k≤m is also satisfied.
Split Q using P={p₀, … ,p_(r−1)}, X={x₀, … ,x_m}, and denote A=P, S=P∪{x₀}.
Fix the letter a, maintain P, and repeat the sequence of X; define b as

$$
 p_0b=x_0,\quad p_ib=p_{i-1}\ (1\le i<r),\qquad
 x_jb=\begin{cases}p_{r-1}&0\le j<k,\\x_j&k\le j\le m.\end{cases}
$$

b contains only one non-trivial kernel fibre; {x₀, … ,x_(k−1)}, with the maximum kernel size being k and the corank being k−1. a is a permutation, thus it satisfies both restrictions simultaneously. The cycles in X, as well as the chains in x₀→p_(r−1) and P that lead back to x₀, prove its strongly connected nature.

Among the prefixes of length ≤k starting from S, the set is always P∪{x_j}, where j does not exceed the number of a that have already been used; as long as j<k and b are satisfied, the set is sent back to S. At least k a may be required to encounter j=k for the first time. Therefore, words of length ≤k are all safe, and while the image of a^k b is (P\{p_(r−1)})∪{x₀,x_k}, there are still r+1 points for which the protected state p_(r−1) has been omitted. Hence, ac(S,A)=k+1; here, the extreme value is achieved**omission** When this does not occur, it is referred to as compression.

It is also necessary to prove that S is reachable and that the automaton synchronizes properly. Let M=m+1, e=b^(r+1) be given. It fixes P and sends x₀, … ,x_(k−1) all to x₀, while keeping the remaining points X unchanged. Take the actual word

$$
 T=e(ae)^{M-k}.
$$

Starting from {x₀,x_k, … ,x_m} within the X portion of Qe, for each ae, remove the first point of the current tail interval and retain x₀; after the i th time, the sequence becomes {x₀,x_(k+i), … ,x_m}. Thus, T remains fixed, P is unchanged, and all X are moved to x₀, especially QT=S. Finally, let

$$
 f=a^m b^rT.
$$

On S, f fixes x₀, sends p_i to p_(i+1) ( i<r−1 ), and sends p_(r−1) to x₀: x₀ first goes through a^m to x_m, is then fixed by b, and finally returns to x₀ through T.
On P, move r steps along the r+1 cycle of b. Hence**Tf^r** It is an actual reset word, and all powers are expanded according to the word length of the original letter; T, e, and f are not considered as new letters.

For m=1 keep P and x₀,x₁. Let a swap x₀,x₁, let b cycle P∪{x₀}, and set x₁b=x₀. The largest kernel block has size two, the corank is one and Qb=S. Both a and b are safe for one step and ab compresses S, so the value is two. Put e=b^(r+1), t=aea. Then e moves only x₁ to p₀ and t moves only x₀ to p₀. Hence Qet=P, and et(bt)^(r−1) resets to p₀.
Strong connectivity can also be directly derived from the connection of two cycles. When m=0 implies S=Q, any synchronizing automaton necessarily contains a special original letter, which leads to immediate compression. By adding a unit letter to a full cycle and merging them, a binary synchronizing example that satisfies the constraints can be constructed, with a value of one. In this way, all valid parameters are covered.

Therefore, there is also one more point regarding**extreme instance of the original problem** A sharp necessary condition: When on the first face and m≥2, if ac(S,A)=n−r=m+1, then there must exist the same original letter that contains the kernel fibre of at least m points, hence the corank is at least m−1. Taking the construction of k=m mentioned above, both terms equality holds simultaneously.
This determines the minimum maximum kernel size and the minimum maximum corank of the original letter required for the first face to reach the upper bound.
It is not an isomorphic classification of all extremal automata.

For `check_sunflower_exit.cpp` with respect to r=1, … ,10, m=2, … ,12, K=2, … ,m+2, δ=1, … ,m+1**8140 ones** parameter combinations. Applying the actual words e,T,f state by state verifies QT=S, that Tf^r resets, strong connectivity and both letter restrictions. Expanding all safe images by layer and checking the original words a^k b gives the exact ac. A separate kernel-size construction covers 1,824 cases with r=1,…,12, m=1,…,16, K=2,…,m+2 and checks 420,048 actual conjugating words state by state.
The reachability and reset boundary controls of m=1 are retained in this case. Finite control does not replace the proof based on any of the aforementioned parameters.
In addition, the restricted extremals of the actually reachable starting points were completely determined for all binary alphabets with two to four states. The parameter values of 36 for n, r, K, and δ were all consistent with those of (BKF). This extremal value check was performed by constructing the completely reachable subset BFS from all possible states, without using unreachable starting points as a lower bound.

## Verification sources

- [check_sunflower_exit.cpp](../scripts/problem4/check_sunflower_exit.cpp)
