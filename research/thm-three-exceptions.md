---
id: T-THREE-EXCEPTIONS
status: proved
statement: "With a unique maximum, strong connectivity, h≥4, cover number ≥4 and β=3, every (α−1)-set compresses within h+5."
requires: [T-TWO-EXCEPTIONS, L-EXCEPTION-CONTAINERS, L-SUPPORT-CLOSURE, L-FAR-EXCEPTIONS, L-SUPPORT]
---

# Four-step kernel constraints for three exceptions

[Route](main-short-pairs.md) · Uses [T-TWO-EXCEPTIONS](thm-two-exceptions.md), [L-EXCEPTION-CONTAINERS](lem-exception-containers.md), [L-SUPPORT-CLOSURE](lem-support-closure.md), [L-FAR-EXCEPTIONS](lem-far-exceptions.md), [L-SUPPORT](lem-support.md)

<a id="problem4-three-exception-closure"></a>

**Theorem.** Suppose the automaton is strongly connected and synchronizing, $h\ge4$, $G=P_h$ and $\tau(G)\ge4$. If $G$ has a unique maximum independent set $M$ of size $\alpha\ge3$ and exactly three independent $(\alpha-1)$-sets outside the subsets of $M$, then every $(\alpha-1)$-set $S$ satisfies

$$
 \boxed{c(S)\le h+5.}                              \tag{THC}
$$

This imposes no reachability on $S$, no bound on letter corank or isolates and no upper bound on cover number or $\alpha$. The same $h+5$ bound holds with fewer exceptions. Two give the stronger $h+4$ by (TEC). With at most one, counting later rows for a unique maximum suffices. In particular $h=9$ and $\tau(P_9)=4$ give $c(S)\le14$ as required in codimension five.

**Proof by reduction to one far Johnson edge.** With no one-point exception, (ECC) gives the result since $t\le1+\binom32=4\le h$. Now suppose $c(S)\ge h+6$ with a one-point exception. By (ES), both deletions of $M$ and all three exceptions are independent in $P_{h+1}$. Their union $Z$ contains $M$ and all exceptions, covering every near-maximum row of $G$. Each original letter therefore sends $Z$ into $Z$, and (SUP) gives $Z=Q$.

Apply [pointwise closure](lem-support-closure.md#problem4-exception-support-bootstrap) from $M$. At most three points enter, so $\tau\ge4$ implies $W\ne Q$. If at most one exception remains outside $W$, or if the remaining exceptions have no Johnson edge, (BJ0) holds and the closure theorem gives a contradiction. Thus there is precisely one one-point exception

$$
 U=(M\setminus\{a,b\})\cup\{u\},\qquad W=M\cup\{u\},
$$

and the other two exceptions $B,C$ each have at least two points outside $W$ with $|B\cup C|=\alpha$. Otherwise closure continues or (BJ0) already holds. By $Z=Q$, the unique far container $K=B\cup C$ satisfies

$$
 K\setminus W=Q\setminus W,\qquad |K\setminus W|=\tau(G)-1\ge3.
$$

All hypotheses of the [far-exception clique theorem](lem-far-exceptions.md#problem4-exception-cluster-kernel) hold. The far Johnson graph is one edge, $E=1$ and $h\ge4=E+3$. Its bound with $\beta=3$ gives $c(S)\le h+5$, proving (THC). The four-step kernel argument occurs only in the independent proof of (ECK), which makes no use of (THC).

**Finite dependencies replaced.** The existing layer-nine cover and named-domain generators reconstruct the following counts.

| Core size in $P_9$ | Unique-maximum branch | Cores | Original named domains | Dynamic domains after the old static filter |
|---|---|---:|---:|---:|
| 5–10 | $\beta=2$ by (TEC) | 167 | 861 | 861 |
| 5–10 | $\beta=3$ by (THC) | 340 | 7,065 | 6,638 |
| 11 | $\beta=3$ by (THC) | 14 | 34 | 20 |
| Total | Two disjoint branches | 521 | 7,960 | 7,519 |

Independent sets were enumerated afresh on all 521 cores, checking $\tau=4$, uniqueness of $M$ and the exact exception count. The 7,499 domains on five through ten points were included in the 3,206,988 dynamic domains. The 20 on eleven points belong to a separate 3,595-domain branch and must not also be subtracted from 3,206,988. These counts identify parts of the former proof covered by analytic theorems. None of (TEC), (ECC) or (THC) depends on the classification. In codimension four a twelve-step candidate forces only four safe rows, so (THC) leaves the general three-exception branch open in that argument. The distinction between four and five rows still matters.

**Related checks.** [check_three_exception_closure.cpp](../scripts/problem4/check_three_exception_closure.cpp)
