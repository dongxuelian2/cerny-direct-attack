---
id: T-SELECT-ONE
status: proved
statement: "Under (AG1), let Y=Qd, ∅≠A,F⊆Q and |Y∩w⁻¹F|≤k through H. If k,h≥1 and M=Δ+h(|d|+D(k,h)(2n+|v|))≤H≤B, any chosen point in a set of ≤h+1 points independent through H can be sent into A while all others avoid F in ≤M letters."
requires: [T-PAIR-FANS, L-TRANSVERSAL-UNION]
---

# Selecting one independent input by transversal bounds

[Route](main-pair-orbits.md) · Uses [T-PAIR-FANS](thm-pair-fans.md), [L-TRANSVERSAL-UNION](lem-transversal-union.md)

**Theorem LXIX.** Assume [(AG1)](thm-pair-fans.md). Let $Y=Qd$ and $A,F$ be
nonempty. Suppose every set $Y\cap w^{-1}F$ through length
$H$ has size at most $k$, with $k\ge1$. Let $h\ge1$ and put
$$
      L=|d|+D(k,h)(2n+|v|),\qquad
                \Delta+hL\le H\le B .                              \tag{AG5}
$$
For every set $Z$ of at most $h+1$ points independent through
$H$, and every $a\in Z$, there is a word $w$ with
$$
            |w|\le\Delta+hL,\quad aw\in A,\quad (Z\setminus\{a\})w\cap F=\varnothing. \tag{AG6}
$$
Here $Z$ may start anywhere in $Q$. Taking $A=F$ selects
one input, while $A=\{q\}$ prescribes the output of that input.

*Proof.* Suppose (AG6) fails. Then $C=Z\setminus\{a\}$
has the following property for $R=\Delta+hL$,
$$
       au\in A\quad\Longrightarrow\quad Cu\cap F\ne\varnothing
                                      \qquad(|u|\le R).             \tag{AG7}
$$
The set $C$ is nonempty by a route into $A$. Whenever
$|s|\le L$, the point $as$ and the set $Cs$ have (AG7)
through $R-L$. If some such $s$ allows a proper subset of
$Cs$ in this assertion, replace the point and set by that
pair and decrease $R$ by $L$. Independence through the
remaining horizon is preserved. Each step removes at least
one companion. A route of length at most $\Delta$ always
excludes an empty set. Thus after at most $h-1$ steps we have
a pair, again written $a,C$, with $R\ge\Delta+L$ for which
every $Cs$ is inclusion-minimal at its new point $as$ for
the **same** remaining length $R-L$, for all $|s|\le L$.

Fix $b\in C$. Use [(AG2)](thm-pair-fans.md) with horizon $R$ and $i=D(k,h)$
on this pair, and append $d$ to every word. This gives
$D(k,h)+1$ choices of $s$ of length at most $L$, with a
common first point $x=as$ and different second points $bs$.
Distinctness after $d$ follows from the remaining independence.
Now $Cs\subseteq Y\setminus\{x\}$ is an inclusion-minimal
transversal of the one family
$$
 \left\{ (Y\cap u^{-1}F)\setminus\{x\}:
                      xu\in A,\quad |u|\le R-L\right\}.
$$
Its members have size at most $k$. For $A\subseteq F$ a bound
of $k+1$ on the original tests suffices. All the different points
$bs$ belong to the union in [(AG4)](lem-transversal-union.md), a contradiction. $\square$
