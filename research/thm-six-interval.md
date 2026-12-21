---
id: T-SIX-INTERVAL
status: computer-assisted
statement: "For 1≤r<n−6, min(n−r,17)≤F_bin(n,n−6,r)≤F(n,n−6,r)≤min(n−r,24)."
requires: [T-FIVE-EXACT, T-UNIFORM-COVER, T-TWO-BLOCK, T-COFINAL, T-FIRST-FACES, L-UNIVERSAL-BOUNDS]
---

# Bounds at codimension six

[Route](main-problem4.md) · Uses [T-FIVE-EXACT](thm-five-exact.md), [T-UNIFORM-COVER](thm-uniform-cover.md), [T-TWO-BLOCK](thm-two-block.md), [T-COFINAL](thm-cofinal.md), [T-FIRST-FACES](thm-first-faces.md), [L-UNIVERSAL-BOUNDS](lem-universal-bounds.md)

<a id="problem4-six-upper-twenty-four"></a>

**There are already analytic proofs based on computational auxiliary theorems.** For all valid $m=6$ parameters,

$$
 \boxed{\min(q,17)\le F_{\rm bin}(n,n-6,r)
       \le F(n,n-6,r)\le\min(q,24),\qquad17\le M_6\le24.}    \tag{LC4}
$$

Proof: When $n\ge16$, it follows that [Theorem of Codimension Five](thm-five-exact.md#problem4-five-exact-fourteen).
**all** $(n-5)$- provides a compression upper bound of fourteen. Therefore, $\tau(P_{14})\ge6$; otherwise, an independent set of size at least $n-5$ would violate this upper bound.
Applying [general coverage compression bound](thm-uniform-cover.md#problem4-odd-cycle-span-refinement--uniform-compression-consequence) to $m=6,h=14$ yields all $c(S)\le14+2\cdot6-2=24$ elements of the set $(n-6)$-.
$n\le15$ It has been shown that the origin can avoid the boundary at that time. $\operatorname{ac}\le q\le14$ has also been provided.
Combining the uniform lower construction with this computer-assisted
upper bound gives (LC4). At $q=18$ the interval for arbitrary finite
alphabets is $[17,18]$. The [binary value is 17](thm-strugacz-strip.md#problem4-strugacz-strip).
