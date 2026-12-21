---
id: T-SELECTOR-WIDTH
status: proved
statement: "In the cubic rank profile let 1+γ<p<2, p<q<3 lie in one open interval of constancy. For fixed 0<η<min(q−p,(3−p)/2), no nonempty proper target with bounded mass and uniform discrepancy (AE10) has a selector of length ≤n^(1+η) for large n."
requires: [T-INTEGER-RATIOS, L-STABLE-COUPLING, T-PROTECTED-OUTPUT, T-FORWARD-ERASURE]
---

# The width of a constant interval bounds selector lengths

[Route](main-rank-ratios.md) · Uses [T-INTEGER-RATIOS](thm-integer-ratios.md), [L-STABLE-COUPLING](lem-stable-coupling.md), [T-PROTECTED-OUTPUT](thm-protected-output.md), [T-FORWARD-ERASURE](thm-forward-erasure.md)

<a id="global-selector-exponent"></a>

**Theorem LXI.** Keep the hypotheses of [Theorem LIX](thm-integer-ratios.md).
Suppose $1+\gamma<p<2$, $p<q<3$ and $p,q$ are in a common
open interval of constancy of $R$. Write
$$
                    \beta=\min\{q-p,(3-p)/2\}.                      \tag{AE9}
$$
For any fixed $0<\eta<\beta$, no target of [Proposition I](prop-inverse-mass.md) admits a
selector of length at most $n^{1+\eta}$ for large $n$.
The same conclusion holds for any nonempty proper target $F$
with a row $x\ge0$ of mass $n$ and constants $M,L,\sigma>0$
independent of $n$ satisfying
$$
       x(F)\le M,\qquad |xM_w b_F-x(F)|\le L\sqrt{|w|}/n
                                  \qquad(|w|\le\sigma n^2).         \tag{AE10}
$$
In particular the target and row used to test a selector may be
different from those used to obtain [(AE2)](thm-integer-ratios.md).

*Proof.* Take $X=Qa$ of minimum rank within $n^p$ letters.
By the proof of [(AE2)](thm-integer-ratios.md), for any fixed $D$ sufficiently close
to two from above the loss $r(n^p)-r(Dn^p)$ is at most
$n^{1-\beta'}$ with some $\eta<\beta'<\beta$ for large $n$.
Apply [(AD1)](lem-stable-coupling.md) to the row in (AE10), using
$T=\lceil 6n\log(2n)\rceil$. With $\rho=n/|X|$ the row $y$
is supported on $X$ and satisfies
$$
             \|y-\rho\mathbf1_X\|_1=O(n^{1-\beta'}).
$$
For $E=\{i\in X:|y(i)-\rho|>1/\log(2n)\}$ this gives
$|E|=O(n^{1-\beta'}\log(2n))$. On tests
$X\cap w^{-1}F$ of any prescribed subquadratic length
that miss $E$, the count is bounded and
$$
                 \rho\,|X\cap w^{-1}F|=x(F)+o(1).
$$
Indeed (AE10) applies to the mixture defining $y$ and all
the entries used in the count are at least $1-o(1)$.
The counts are therefore identical whenever such tests exist.

Suppose $Qv\cap F=\{p_*\}$ for $|v|\le n^{1+\eta}$.
Routing a largest atom into $F$ gives $x(F)\ge1-o(1)$,
and routing any atom after a word into $F$ gives a bounded
maximum mass throughout a fixed quadratic window. Thus
$P=v^{-1}F=v^{-1}\{p_*\}$ is unavoidable through a fixed
quadratic window and [(AA12)](thm-protected-output.md) gives [(AA13)](cor-quadratic-protection.md) there after a
possible constant reduction. The rank of $v$ is at least two.
Since $|E|(|v|+n)=o(n^2)$, [(AC2)](thm-forward-erasure.md) gives an inconsistent
certificate on $X$ missing $E$ with all lengths $o(n^2)$.
Appending $v$ to those tests gives tests of $F$. Their common
count is positive, so a constant row solves the equations,
a contradiction. $\square$
