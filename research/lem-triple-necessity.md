---
id: L-TRIPLE-NECESSITY
status: proved
statement: "In a strongly connected synchronizing n-state DFA of diameter Δ let Y=Qd and F⊊Q have size k≥1. If every fibre of every word of length ≤(6n+3|d|)(6^k−1)/5 on Y has size ≤2, then some word of length ≤(6n+3|d|)(6^k−1)/5 avoids F."
requires: [L-INCIDENCE]
---

# Small sets force a triple on every short image

[Route](main-selectors.md) · Uses [L-INCIDENCE](lem-incidence.md)

For the full state set the free triple problem is studied
in [Perera's preprint](https://www.alphaxiv.org/abs/2612.triple-rendezvous-synchronizing-automata).
Here the three inputs must belong to a supplied word image.
The proof below uses an unavoidable set and is independent
of the full-state bound.

Start by bounding the cost of avoiding a fibre. Take any word
$v$, $p\in Qv$ and $P=v^{-1}\{p\}$. If $P=Q$ then $v$ is
already a reset and a route of length at most $\Delta$ suffices
after it to avoid any prescribed proper set. Consider $P\ne Q$.
Put
$$
             H_v= 2(2|v|+2\Delta+|d|+n)+|v|.
$$
Suppose every word through $H_v$ has fibres of size at most
two on $Y$. Then $P$ can be avoided within $H_v+|d|$ letters.

Indeed suppose otherwise. For $|i|\le n$ the tests
$U_i=Y\cap i^{-1}P$ are nonempty by testing $di$.
They have size at most two since each collapses under $iv$.
There must be $U_i\subsetneq U_j$. Otherwise every singleton
is disjoint from the other distinct tests. Give those singleton
points weight one and all other points weight $1/2$. This
contradicts [L-INCIDENCE](lem-incidence.md) on $Y$.

Choose a route $t$ of length at most $\Delta$ taking $p$ to a
preimage under $d$ of a point of $U_j\setminus U_i$, and
a route $r$ of length at most $\Delta$ taking $p$ into $P$.
Define
$$
                    E=(vtdi)^{-1}P,\qquad g=vtdjvr .
$$
The sets $E$ and $P$ are disjoint by the choice of $t$.
The word $g$ sends both into $P$, using $Qvtd\subseteq Y$
and $U_i\subset U_j$ for the first. Thus $P,E,g^{-1}E$
are disjoint and lie in a single fibre of $g^2v$.
Each meets $Y$ by unavoidability of $P$, as seen by testing
$d$, $dvtdi$ and $dgvtdi$. All three lengths are at most
$H_v+|d|$, and $|g^2v|\le H_v$. This is a contradiction.

For the stated bound use induction on $k$. Put $l_0=0$ and
$l_k=6l_{k-1}+6n+3|d|$. The empty set requires no letters.
First avoid all but one point of $F$ by a word $v$ of length
at most $l_{k-1}$. If it still hits $p\in F$, then either
$v$ is a reset, handled above, or prepend a word avoiding
$P$. The required fibre bound is available since
$$
                H_v+|d|+|v|\le l_k .
$$
This is also enough for the final length, proving the claim.
$\square$

The factor depending on $k$ will only be used at fixed $k$.
The argument needs two successive applications of $g$. A
single application gives only two distinct inputs in a fibre.
