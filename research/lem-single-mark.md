---
id: L-SINGLE-MARK
status: proved
statement: "For fixed m≥4 the linear formula at all admissible n,r is equivalent to max_{n≥m+2} F(n,n−m,1)=3m−1. Reducing to one mark keeps n and m fixed and changes q."
requires: [D-AVOID-COMPRESS, T-TWO-BLOCK, T-COFINAL, T-FIRST-FACES]
---

# Reduction to one protected state

[Route](main-problem4.md) · Uses [D-AVOID-COMPRESS](def-avoid-compress.md), [T-TWO-BLOCK](thm-two-block.md), [T-COFINAL](thm-cofinal.md), [T-FIRST-FACES](thm-first-faces.md)

<a id="problem4-linear-conjecture-singleton-reduction"></a>

For the same automaton and the same $S$, it directly results from the union of failure events.

$$
 \operatorname{ac}(S,A)
   =\min_{a\in A}\operatorname{ac}(S,\{a\}).                  \tag{LC1}
$$

Therefore, $F(n,s,r)\le F(n,s,1)$, the same holds for the binary version. If a counterexample exists, retaining the original automaton, the original reachable image, and any one of the original protected states will still result in a counterexample; there is no need to modify the alphabet, and the codimension remains unchanged, but $q$ should be replaced by $n-1$. This does not imply that $r$ can be changed to one under the fixed condition of $q$.

Define the saturation value for the entire codimension

$$
 M_m=\max_{n\ge m+2}F(n,n-m,1).
$$

This maximum value is indeed attained on some finite set $n$: all the values that are maximized are integers, and the compression bounds defined by Frankl–Pin ensure that none of them exceed $\binom{m+2}{2}$. A construction for $M_m\ge3m-1$ has already been provided. Therefore, for each fixed value of $m\ge4$,

$$
 \boxed{\text{ (LC) holds for all parameters at this codimension }
           \quad\Longleftrightarrow\quad M_m=3m-1.}         \tag{LC2}
$$

For the reverse direction, simply use (LC1), $\operatorname{ac}\le q$, and all the existing lower bounds for the parameters.
Once the upper bound for any alphabet is established, the lower bound for binary alphabets is automatically satisfied; however, it is not possible to determine the $M_m$ value for any alphabet solely based on an exhaustive search of binary alphabets.

There is also a corollary regarding the propagation of counterexamples. If a length of $L$ is obtained for $n_0$ states and a single protected state, then, according to [Monotonicity of Fixed Codimension Parameters](thm-parameter-order.md#problem4-parameter-monotonicity), this holds true for all $q\ge n_0-1,r\ge1$.

$$
 F(q+r,q-m+r,r)\ge L.                                      \tag{LC3}
$$

In particular, when $n_0$ takes the value of $M_m$, the entire tail of this parameter is always equal to $M_m$.
The [first-appearance theorem](thm-arrival-cutoff.md#problem4-arrival-cutoff) gives an
explicit choice $n_0=N+B-1$ for a maximizer with one protected point.
The remaining question is whether $M_m=3m-1$ for $m\ge6$.
Both this choice and (LC3) use arbitrary finite alphabets.
