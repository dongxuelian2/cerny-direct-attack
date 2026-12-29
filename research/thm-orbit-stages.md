---
id: T-ORBIT-STAGES
status: proved
statement: "In a synchronizing n-state DFA with a permutation orbit P of size n−r, 1≤r≤n−2, let sᵢ be the other orbit sizes, C=∑sᵢ², q their lcm, B=1+ln n and R=r ln(nq)/n. Then rt/n³=O(C/n+min((RB¹³)^(1/4),(RB⁹)^(1/5)+(RB¹¹)^(1/4))) with an absolute constant. Thus C=o(n) and RB¹¹=o(1) suffice for subcubic reset. With bounded other orbit sizes r=o(n/(log n)¹²) suffices, with no conditions on stabilizers, connectivity or the singular letters."
requires: [D-ACTIONS, L-DELETION-SINK, T-PAIR-RETURN-COVER, T-DELETION-CLIQUES, L-LOCAL-RATE, L-PERMUTATION-AVERAGES, L-ORBIT-STAGES, L-ORBIT-STAGE-GAIN, T-PERMUTATION-ORBIT]
---

# A large orbit with coupled actions on the other orbits

[Map](main-deletion.md) · Uses [D-ACTIONS](def-actions.md),
[L-DELETION-SINK](lem-deletion-sink.md),
[T-PAIR-RETURN-COVER](thm-pair-return-cover.md),
[T-DELETION-CLIQUES](thm-deletion-cliques.md),
[L-LOCAL-RATE](lem-local-rate.md),
[L-PERMUTATION-AVERAGES](lem-permutation-averages.md),
[L-ORBIT-STAGES](lem-orbit-stages.md),
[L-ORBIT-STAGE-GAIN](lem-orbit-stage-gain.md)
and [the lcm estimate of T-PERMUTATION-ORBIT](thm-permutation-orbit.md)

We can take orbits of any designated subalphabet of permutation
letters. In particular all the permutations on the other orbits
can be tied to the action on $P$. Put $m=n-r$,
$\ell=\ln(nq)$, $\varepsilon=\operatorname{rt}/n^3$ and
$$
 F=\min\big(\varepsilon^{-2} B^8,\;
            \varepsilon^{-3} B^4+\varepsilon^{-2} B^6\big).
$$
It suffices to prove
$$
 \varepsilon^2 n=O(\varepsilon C + r\ell F B^5).           \tag{1}
$$
Indeed either $\varepsilon=O(C/n)$ or
$\varepsilon^2=O(RFB^5)$. Substituting the first bound for
$F$ gives the first fourth root. Substituting the other bound
and using the larger summand gives the alternative estimate.

Suppose (1) fails. Work along a sequence with $n\to\infty$,
$$
 C=o(\varepsilon n),\qquad r\ell F B^5=o(\varepsilon^2 n).
                                                               \tag{2}
$$
By the elementary pair bound $0<\varepsilon\le1/2$.
In particular $r\le C$, $\varepsilon n\to\infty$ and $m\sim n$.
If the sink misses $P$ then $\operatorname{rt}\le n^2+r^3$ by
the sink and pair bounds, contradicting (2). Otherwise it contains
$P$, and all states reach $P$.

## The two averaging budgets

Full shortest merging lengths have maximum at least
$\varepsilon n^2$. The corresponding shortest path visits
distinct pairs at distinct lengths, at most $rn$ of them
meeting the complement of $P$. Taking lengths greedily with
spacing $64n$ gives $\Omega(\varepsilon n)$ levels in $P$.
Each designated permutation drops the full length by at most one.
The local rate lemma on $P$ gives rate at least $c/(nF)$ for
squared displacement per letter times the squared norm of a
centered row, witnessed through $m$ letters.

Use the averages lemma on every orbit simultaneously. Its cost
parameter is $O(nF+C)=O(nF)$ by (2). Thus any two rows of
norms at most $5n$ can be averaged to accuracy $n^{-5}$
through length $L=O(nFB)$. For any integer $D\ge1$ the same
statement to accuracy $(nD)^{-15}$ costs
$L'=O(nF\ln(nD))$. We first use only the smaller budget.

Put $H=\lceil4/\varepsilon\rceil$. Each fibre $Y$ of any word
through $\varepsilon n^2/8$ satisfies $|Y\cap P|\le H$.
Indeed for $j=\lceil\varepsilon n\rceil$ the clique summation
gives
$$
 \varepsilon n^3\le(j-2)\binom n2+(n-j+1)t_j .
$$
Here $t_j$ is the greatest minimum merging length of a $j$-set.
It is at least $\varepsilon n^2/2$. A maximizing set meets $P$
in a set $A$ of size at least $\varepsilon n/2$. Each permutation
word through $L=o(\varepsilon n^2)$ can put at most one point of
$A$ into $Y$. Averaging $[A]$ gives
$|A|\,|Y\cap P|/m\le1+n^{-9/2}$ and the claimed cap.

## Cost of one strict gain

The stages lemma applies. We have $4HC\le m$ eventually, and
for $K=1+\lfloor\log_2 r\rfloor$ and $T=\lceil4r\ln n\rceil(L+r)$,
$$
 T=O(rnFB^2),\qquad K(T+L)=O(rnFB^3)=o(\varepsilon n^2).
$$
Take the resulting $k\le K$ stages and common denominator
$D\le 2^k(mq)^{k(k+1)}$. Put $U=\ln(nD)=O(k^2\ell)$.
For any $1\le t\le H$ we have $t<m$ and $r\cdot t/m\le1/16$
by (2). The stage gain lemma gives strict extension inside $P$
at cost
$$
 O\big(U(n+k(T+L'))\big)=O\big(nF k U(rB^2+U)\big).
$$
Here $k U r B^2=O(r\ell B^5)$. For the other term use
$\ell=O(B+\sqrt{rB})$ by the lcm estimate. Since $k=O(B)$
and $k=O(\sqrt r)$,
$$
 k U^2=O(k^5\ell^2)=O(r\ell B^5).
$$
In the last step bound $k^4$ by $O(B^4)$ and $k\ell$ by $O(rB)$.

Start at a singleton in $P$, prepend the extensions and retain
the preimage points in $P$. After at most $H$ steps the resulting
fibre has more than $H$ points of $P$ at total cost
$$
 O(nF r\ell B^5/\varepsilon)=o(\varepsilon n^2)
$$
by (2). This contradicts the fibre cap and proves (1).

## Examples of the range

For bounded other orbit sizes $C=O(r)$ and $\ell=O(B)$.
Thus $r=o(n/B^{12})$ suffices even if the stabilizer of one
outside point is intransitive on $P$. For comparison,
[integer transfer](thm-orbit-integer.md) has a smaller
logarithmic cost under its prescribed point condition.

The other orbits may also grow. For instance, if all their
sizes divide one integer of polynomial size, $q$ is polynomial
and the same range of $r$ suffices subject to $C=o(n)$.
This includes sizes at most $n^\gamma$ with
$r=O(n^{1-\gamma-\delta})$ for fixed $\gamma,\delta>0$
and $\gamma+\delta<1$ under that divisibility condition.
Without any restriction on the sizes, the
[two-entry bound](thm-orbit-residual.md) applies independently.
The [finite controls](calc-orbit-stages.md) test closure of
the remaining sets and the rank and denominator calculation.
