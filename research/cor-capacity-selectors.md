---
id: R-CAPACITY-SELECTORS
status: proved
statement: "Under Theorem LIV every retained target meets every image through Cn in at least two points for fixed C and large n, so b_*≥2α. If (AA13) holds for quadratic B and |v|=O(n), or density drops below m at arbitrarily small positive quadratic budgets, then m≥2α."
requires: [T-INTEGER-CAPACITY, T-FORWARD-ERASURE, T-PROTECTED-OUTPUT, P-FIBRE-SEPARATORS]
---

# Consequences for the ranks and for selectors

[Route](main-selectors.md) · Uses [T-INTEGER-CAPACITY](thm-integer-capacity.md), [T-FORWARD-ERASURE](thm-forward-erasure.md), [T-PROTECTED-OUTPUT](thm-protected-output.md), [P-FIBRE-SEPARATORS](prop-fibre-separators.md)

**Corollary LV.** Under [Theorem LIV](thm-integer-capacity.md) the following hold.

1. For every fixed $C$ and all large $n$, each $F\in\mathcal F'$
   meets every image of length at most $Cn$ in at least two
   points. In particular $b_*\ge2\alpha$.
2. If some $k_F=1$, then $G$ is independent through
   $\sigma n^2-n$. The minimum rank density is $m$ throughout
   a fixed positive interval of quadratic budgets. In this case
   [(AA13)](cor-quadratic-protection.md) with $B=\Omega(n^2)$ and $|v|=O(n)$ is impossible even
   for an unrelated target.
3. If [(AA13)](cor-quadratic-protection.md) holds with these last two bounds, or the rank density
   falls strictly below $m$ at arbitrarily small positive quadratic
   budgets, then $m\ge2\alpha$.

*Proof.* A contrary selector for the first assertion would give
$Qv\cap F=\{p\}$ with $|v|\le Cn$. By [Proposition I](prop-inverse-mass.md) its fibre
$P=v^{-1}F$ is unavoidable through a fixed quadratic window.
By [(AA12)](thm-protected-output.md) with the atom bound from [Proposition I](prop-inverse-mass.md) it satisfies
[(AA13)](cor-quadratic-protection.md) through a possibly smaller fixed quadratic window.
The image rank is at least two. Now apply [(AC2)](thm-forward-erasure.md) with $X=A$,
$E=A\setminus G$. All the tests of that certificate have length
$o(n^2)$ even after appending $v$. Since they miss $E$, each
has exactly $k_F$ points by [(AD2)](thm-integer-capacity.md) applied to the word ending
in $v$. The real row constant $1/k_F$ on $A$ solves those
equations, a contradiction. Counting the targets from
[Proposition I](prop-inverse-mass.md) and letting its $\epsilon$ decrease proves
$b_*\ge2\alpha$.

If $k_F=1$, follow any merger in $G$ by a route into $F$ in
at most $n-1$ letters. This contradicts [(AD2)](thm-integer-capacity.md). The rank lower
bound $|G|$ and the word $a$ give the plateau. If [(AA13)](cor-quadratic-protection.md) holds
for any $P$ with a linear selector and a quadratic window,
[Proposition III](prop-fibre-separators.md) on $A$ gives a linear number of disjoint
triples merged in $O(n)$ letters. This contradicts independence
after deleting $o(n)$ points. Finally, when the second case is
excluded, counting the disjoint sets $A\cap F$ gives the third
assertion, again letting $\epsilon$ decrease. $\square$
