---
id: T-RESIDUE-SELECTION
status: proved
statement: "On strongly connected synchronizing sequences let ∅≠P⊊Q, |Pt|≤2 and p∈Qv stay separate from Qv∖{p} through B. Put l=2n+|v|+|t|. For a real row y put D=∑ᵢdist(yᵢ,ℤ), h=1+#{i:yᵢ∉ℤ}. If |yM_w b_P−k|≤ε for every |w|≤H with a nonzero integer k and ε→0, then hl=o(H) and (1+εD)l=o(B) cannot both hold."
requires: [L-RESIDUE-MERGERS, L-HALF-INTEGERS, L-INCIDENCE]
---

# Different budgets for mergers and separation

[Route](main-pair-orbits.md) · Uses [L-RESIDUE-MERGERS](lem-residue-mergers.md), [L-HALF-INTEGERS](lem-half-integers.md) and [L-INCIDENCE](lem-incidence.md)

The longer test window pays for all real mergers. Protection
is needed only during a short block, whose cost depends on
the number of residues in a narrow interval. Both signs of
the row are allowed.

*Proof.* Assume both small-cost conditions and take
$0<\epsilon<1/1000$, increasing a zero tolerance by an
arbitrarily small amount if necessary. Put
$A=\{i:y_i\notin\mathbb Z\}$. At the end of an actual
prefix $s$ track $As$, including positions whose labels
have become integral. Label each position by the entry of
$yM_s$ modulo one, writing $d_i$ for its distance to zero
in $\mathbb R/\mathbb Z$. All positions outside $As$ have
zero label. At every cut $\sum_i d_i\le D$ by the triangle
inequality. Initially $|A|=h-1$.

If some word through $l$ merges two of the tracked positions,
append it and start again. Otherwise all these positions
are independent through $l$. In particular every test of
$P$ through $n$ reads at most two of them, since $|Pt|\le2$.

For **each** $a\in[1/8,1/5]$ there must be a position
with $|d_i-a|\le\epsilon$. Indeed otherwise round entries
of $yM_s$ with $d_i<a$ to nearest integers and the others
to the half-integer between their floor and ceiling. For
a test with two tracked inputs their distances differ by at
most $\epsilon$, since their sum modulo one has distance at
most $\epsilon$ to zero. They use the same rule. In the
integer case the change is at most $2/5$, and in the other
case their fractional parts sum to within $\epsilon$ of one.
A single tracked input must use the integer rule. These are
the threshold steps of [L-HALF-INTEGERS](lem-half-integers.md)
and also work for negative entries. Thus all the rounded
tests through $n$ read exactly $k$. Dividing by $k$
contradicts [L-INCIDENCE](lem-incidence.md) on $Q$.

Only $10D$ positions at most have $d_i\ge1/10$.
Integrating over $a\in[1/8,1/5]$ gives a choice with
$$
                  \#\{i:|d_i-a|\le 2\epsilon\}
                              \le 600\epsilon D.
$$
Choose a position within $\epsilon$ of this $a$ and call
its label $z$. Route this position to a preimage of $p$
under $v$ and append $v$. This costs at most $l$ and
preserves every tracked label by the independence just
checked. The distinguished position is now $p$ and stays
separate from all others through $B$.

Fix any $q\in P$. Every short continuation taking $p$ to
$q$ must send a sum of the other labels to $P$ in the set
$$
           \mathcal D=\{z':\operatorname{dist}(z'+z,0)
                                                      \le\epsilon\}.
$$
This excludes zero. Every label in $\mathcal D$ has
distance within $2\epsilon$ of $a$. Thus there are at
most $600\epsilon D$ of them. Use
[L-RESIDUE-MERGERS](lem-residue-mergers.md) on the remaining
tracked positions with $m=\lceil 1200\epsilon D\rceil+2$.
Since $(m+1)l=o(B)$, the lemma gives a word of length at
most $ml$ with at least $m/4$ actual mergers, counted as
the decrease in the number of tracked positions. Append
it and start again, forgetting the distinguished position.

Each block thus costs at most $6l$ times its actual decrease
in $|As|$, including the route to $p$. The total length of
completed blocks is at most $6hl$. Every test in the next
block fits through $H$, since $m=O(h)$ and $hl=o(H)$.
Only one block at a time uses protection. The construction
would strictly decrease a nonnegative integer indefinitely,
a contradiction. $\square$

## Truncating a row with bounded counts

Suppose $y$ is supported on $X$ and each tested inverse of
$P$ meets $X$ in at most a fixed $K$ points. Round all
entries with distance at most $\tau$ to a nearest integer.
The test error increases by at most $K\tau$, the total
distance does not increase and at most $D/\tau$ nonintegral
entries remain. For original error $O(\tau)$ with
$\tau\to0$, the contradiction therefore applies under
$$
           (1+D/\tau)l=o(H),\qquad (1+\tau D)l=o(B).
$$
