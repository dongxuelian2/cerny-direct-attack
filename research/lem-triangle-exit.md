---
id: L-TRIANGLE-EXIT
status: proved
statement: "For a strongly connected synchronizing DFA with n≥6, |S|=n−3 and delay ten in the triangle B2 test, neither the equal nor the unequal four-row domain can contain R₃."
requires: [L-THREE-DOMAIN-RANKS, L-SUPPORT]
---

# Actual exit words for the four triangle rows and closed T

[Route](main-low-defect.md) · Uses [L-THREE-DOMAIN-RANKS](lem-three-domain-ranks.md), [L-SUPPORT](lem-support.md)

<a id="problem4-paper-three-four-row-cases"></a>

The original triangle B2 test domain contains $R_3$. In either domain its four rows are linearly independent, so $V_3$ is exactly their row space. In the equality case the rows are $J$ with one of the four singletons $0,1,2,3$ adjoined. If any point of $J$ enters the core, all output rows must be the same singleton extension. This contradicts $\dim(V_2D_f)\ge2$. Since $n\ge6$ gives $J\ne\varnothing$, strong connectivity excludes this case.

In the unequal case label $v=3,u=4$. The rows are $X_1=J\cup24,X_2=J\cup13,X_3=J\cup04,X_4=J\cup03$. The only possible kernel direction is $k=e_0-e_1=\chi_{X_4}-\chi_{X_2}$. Independence of the four rows means that three of them span $k$ exactly when they include $X_2,X_4$.

Suppose $f$ sends some point of $J$ to a core point $z$. The output rows through depth three remain in this domain, each core point occurs in at most two rows and $\dim V_2\ge3$. Hence $f$ is singular, $\dim V_2=3$ and $k\in V_2$. By independence, $R_2$ consists of $X_2,X_4$ and one other row $X_i$. The output space has dimension at least two, so $z$ must lie on at least two core edges allowed by the missing output. Permutations and letters missing 1 preserve the original triangle $\{0,1,2\}$, so $J$ can enter only 3 or 4 under them. A letter missing 0 cannot enter 0 and has only one usable output edge at 1 or 2. In fact its only possible edges $24,13$ are disjoint, so any $z$ supplies at most one row. A letter missing 1 with $z=3$ has only $03$. All these cases are impossible.

Only a letter missing 1 with $z=4$ remains. Its outputs must be $J\cup24$ or $J\cup04$. By the triangle classification $f(0)=f(1)\in\{0,2\}$, so $X_2f=X_4f$ and exactly one allowed output row contains $f(0)$. If the third input is $X_3$, it too contains 0 and has the same output, giving rank one. If it is $X_1$, then $X_1\cap X_4=J$ and $f$ is injective on their union, which omits 1 while the sole kernel pair is $01$. Thus $|X_1f\cap X_4f|=|J|$. Equal outputs would give $|J|+2$, and distinct outputs intersect in $J\cup\{4\}$ of size $|J|+1$. Both are impossible. No point of nonempty $J$ can enter the core, contradicting strong connectivity. This completes B2 independently of the 11 or 38 actions and 24 distance arrangements.
