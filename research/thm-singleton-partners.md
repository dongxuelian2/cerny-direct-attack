---
id: T-SINGLETON-PARTNERS
status: proved
statement: "In a strongly connected synchronizing n-state DFA of diameter Δ let p∈Qv be separated on Qv through B, and |Ft∖{qt}|≤2. Let S contain h≥1 companions independent with a through H≤B, and J⊆C⊆S have sizes b,c. Put l=2n+|v| and L=Δ+(h+3bc)l. If L+|t|≤H then some |w|≤L sends a to q with either Cw disjoint from F or Sw meeting F only in the image of a single member of S∖J."
requires: [L-SWITCH-INTERVAL, T-ONE-REMAINING-OUTPUT]
---

# Only the possible single hits need a second branch

[Route](main-pair-orbits.md) · Uses [L-SWITCH-INTERVAL](lem-switch-interval.md) and [T-ONE-REMAINING-OUTPUT](thm-one-remaining-output.md)

Equivalently, suppose every successful first-coordinate test
must hit $C$, and any test hitting only one member of $S$
must hit a member of $J$. We obtain a contradiction in
$O((h+bc)(2n+|v|))$ letters. The set $S$ may be much larger
than $C$. Neither $F$ nor its outputs under $t$ have to give
the protection.

## Recording alternatives

*Proof.* Suppose neither conclusion holds for any test in
budget. Denote the moved first state by $x$. Keep a main
prefix applied to $a,S$, with their original labels.
We will construct a set $U$ of positions including the
current $S$ and independent with $x$ through the remaining
horizon. Initially use the empty prefix and $U=S$.
All references to $S,C,J$ at a new cut mean their images
on the main prefix.

Take as yet untreated members of $J$ as the first set of
[L-SWITCH-INTERVAL](lem-switch-interval.md) and the rest
of $C$ as its second set. Two words $s_1,s_0$ ending in $v$
of length at most $c\ell$ agree on $x$. On the first branch
one untreated member goes to $p$. On the second no member
of $C$ goes to $p$. Keep $s_1$ as the main extension and
treat this one member of $J$. Adjoin $Cs_0$ to $Us_1$.
The new points stay separate from the common first state
by independence on the second branch. They also stay
separate from $p$ by protection on $Qv$.

Make the union independent by routing the at most $c$ added
positions in succession through $p$ at cuts ending in $v$,
as in [T-ONE-REMAINING-OUTPUT](thm-one-remaining-output.md).
A new position which has coincided with an old one needs no
separate route. The old set remains independent. All routes
are common continuations of both choices, of total length
at most $c\ell$. Use the resulting union for $U$ and debit
the lengths using the larger bound on the two branches.

For every later test reading the treated member of $J$ on
the main branch, at least one other member of $U$ must be
read. Indeed use the alternative branch up to this cut with
the same later suffix. It still sends the original first
input to $q$. The original hypothesis forces a hit of $C$
on that branch. This hit has been kept in the union, and it
stays different from the treated member by protection at $p$.
No earlier alternative needs to be taken simultaneously
with this one.

After at most $b$ steps the cost is at most $2bc\ell$ and
$|U|\le h+bc$. Every remaining test at the common first
state reads at least two members of $U$. In fact a test
reading only one member of the main set $S$ must read a
treated member of $J$. We have supplied its second hit.

## Removing a position when two hits are compulsory

Apply the [two-prefix argument](thm-one-remaining-output.md)
to the entire current $U$ and $x$. It gives a common first
image and two sets $Us_1,Us_0$ with $p$ only in the first,
at cost at most $\ell$. No remaining test sending the new
first state to $q$ can read $p$. Otherwise after appending
$t$ the point $p$ uses one of the two available outputs in
$Ft\setminus\{qt\}$, by independence on the first branch.
Both required hits on the other branch must use different
available outputs by independence there. Neither can use
the output of $p$ by protection, a contradiction.

Continue with $Us_1\setminus\{p\}$. The requirement of at
least two hits persists. At most $(h+bc)\ell$ letters now
suffice to reach a set of size at most one. A route of
length at most $\Delta$ gives the contradiction. Every
stage reserved the terminal $|t|$ in the independence and
protection budgets, and the total cost is at most $L$.
$\square$

The case $b=0$ takes only the last argument. With $J=C=S$
the estimate is quadratic. Its useful range is a small set
of possible single hits, or a small mandatory set $C$
inside a much larger set $S$.
