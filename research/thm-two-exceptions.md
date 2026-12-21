---
id: T-TWO-EXCEPTIONS
status: proved
statement: "In a strongly connected synchronizing DFA suppose h≥2, P_h has vertex cover number ≥3 and a unique maximum independent set M of size α≥3. If exactly two independent (α−1)-sets are not contained in M, every (α−1)-set compresses within h+4 letters."
requires: [L-EXCEPTION-CONTAINERS, L-SUPPORT-CLOSURE, D-SHORT-PAIRS]
---

# Two exceptional rows at a unique maximum

[Route](main-short-pairs.md) · Uses [L-EXCEPTION-CONTAINERS](lem-exception-containers.md), [L-SUPPORT-CLOSURE](lem-support-closure.md), [D-SHORT-PAIRS](def-short-pairs.md)

<a id="problem4-two-exception-closure"></a>

**Theorem.** Let the automaton be strongly connected and synchronizing, with $h\ge2$, $G=P_h$ and $\tau(G)\ge3$. Suppose $G$ has a unique maximum independent set $M$, with $|M|=\alpha\ge3$, and exactly two independent $(\alpha-1)$-sets $B,C$ outside the subsets of $M$. Every $(\alpha-1)$-set $S$ satisfies

$$
 \boxed{c(S)\le h+4.}                                  \tag{TEC}
$$

No reachability of $S$, alphabet size bound, letter corank bound or upper bound on isolates or cover number is needed. Condition (SE0) is unnecessary. An $\alpha$-set inducing a single edge is permitted, and its origin under actual letters is taken into account. For $\tau(G)=3$ and $h=7$ this gives $c(S)\le11$, replacing the dynamic exclusions in all twelve layer-seven low-cover classes with a unique maximum and two exceptional rows.

*Proof.* Two general results suffice. If $B,C$ each have at least two points outside $M$, there is no one-point exception. In [ECC](lem-exception-containers.md) the number of containers is

$$
 t=1+\mathbf1_{\{|B\cup C|=\alpha\}}\le2\le h.
$$

Hence (ECC) gives $c(S)\le h+4$ under synchronization alone in this case. If there is a one-point exception, use the [pointwise support closure theorem](lem-support-closure.md#problem4-exception-support-bootstrap). At most two points outside $M$ enter the closure $W$, so $\tau(G)\ge3$ gives $W\ne Q$. At least one exception is contained in $W$, leaving at most one outside it. Thus (BJ0) holds automatically. The closure theorem with $\beta=2$ gives the same bound $h+4$, proving (TEC).

This keeps $h\ge2$, $\tau\ge3$, strong connectivity and synchronization throughout the theorem. Separate classifications of single-edge $\alpha$-images, two-set orbits and a further support closure proof are unnecessary. The two cited results use only uniqueness of the maximum, saturation (ES) and their own closure conditions, independently of (TEC).

**Reduction in computation.** In the existing classification of 117 layer-seven cores, the numbers with a unique maximum and exactly two exceptions on six, seven and eight points are respectively 2, 7 and 3. The existing `later_domains` routine reconstructs 167 named domains for them. Theorem (TEC) covers all 167 domains on the twelve cores with arbitrary isolates. Their action, distance and kernel-signature enumerations are no longer needed for this upper bound. The counts twelve and 167 measure coverage of the old finite domain. The theorem applies to every graph satisfying its hypotheses independently of that classification. The remaining cores retain their individual analytic or computer-assisted arguments.

**Next obstruction.** For $\beta=3$, a delay $c(S)\ge h+5$ forces only four later safe rows. It need not make all five rows safe (two deletions of $M$ and three exceptions). Even when the three deletion holes of the exceptions are pairwise disjoint, a four-row domain with two deletion rows and two exceptions remains. Excluding all five together would still leave twelve-step candidates. For the family with pairwise disjoint holes the [four-row JEB argument](thm-disjoint-holes.md) resolves this step.

**Related checks.** [check_two_exception_closure.cpp](../scripts/problem4/check_two_exception_closure.cpp)
