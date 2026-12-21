---
id: T-PAIR-COMMUNICATION
status: proved
statement: "For m>0 under Theorem IV or (U1), a family C of ordered distinct pairs in stable A has both degrees |A|−o(n) uniformly. Its members communicate in o(n²), have merge times (κ+o(1))n² and last return to C on a shortest merger at o(n²)."
requires: [L-SHORT-COMMUNICATION, T-PERSISTENT-MASS, T-SINGLE-JUMP, P-FIBRE-SEPARATORS, L-TUPLE-GAPS]
---

# An alternative for the directed graph on ordered pairs

[Route](main-incidence.md) · Uses [L-SHORT-COMMUNICATION](lem-short-communication.md), [T-PERSISTENT-MASS](thm-persistent-mass.md), [T-SINGLE-JUMP](thm-single-jump.md), [P-FIBRE-SEPARATORS](prop-fibre-separators.md), [L-TUPLE-GAPS](lem-tuple-gaps.md)

<a id="global-pair-orbit"></a>

Use distinct ordered pairs as vertices and letter transitions
which preserve distinctness as arcs. For an ordered pair $z$ write
$\mu(z)$ for its shortest merge time. The stable image is $A=Qv$,
with the notation of [(S5)](thm-compression-profile.md).

**Theorem XI.** Suppose $m>0$ and either the hypothesis of [Theorem IV](thm-single-jump.md)
or [(U1)](thm-persistent-mass.md) holds. There exist sets $\mathcal C$ of ordered distinct
pairs of $A$ with the following properties.

1. For every $p\in A$, both the number of pairs starting at $p$
   and the number ending there in $\mathcal C$ equal $|A|-o(n)$
   uniformly.
2. Every member of $\mathcal C$ can be sent to every other member
   by a word of length $o(n^2)$ uniformly. In particular all lie in
   one strongly connected component of the ordered pair graph.
3. Uniformly on $\mathcal C$, $\mu(z)=(\kappa+o(1))n^2$. On a
   shortest merger of a pair from $\mathcal C$, the last visit
   to $\mathcal C$ occurs by time $o(n^2)$.

*Proof.* In the case of [(U1)](thm-persistent-mass.md), use the construction in [Theorem IX](thm-persistent-mass.md),
passing to further subsequences as needed. We first prove the
distance hypothesis of [Lemma X](lem-short-communication.md) with $N=n^2$ and $X$ the ordered
distinct pairs of $A$. Suppose there are sets $U,V\subseteq X$
of positive limiting densities and distance at least $\gamma n^2$
for a fixed $\gamma>0$. For $0<t<\gamma$ let $B_t$ be the directed
zero-one relation on $A$ consisting of the members of $X$ reached
from $U$ in at most $\lfloor tn^2\rfloor$ steps. It contains $U$
and misses $V$. Extract the two monotone limits of the maximum
outdegree and maximum indegree divided by $n$, and fix a common
continuity point $t$.

The rows of $B_t$ have a common size $(d+o(1))n$ uniformly, and so
do its columns, with $0<d<m$. Indeed route a maximizing vertex at
the earlier time with $n+|v|$ letters subtracted to any prescribed
vertex by a return. At most $o(n)$ neighbours are lost since this
return misses $o(n)$ points of $A$, including the possible loss
of neighbours mapping to the image of the root. The same argument
applies to incoming arcs. The two limits agree by counting arcs.
For any return $g$ of length $o(n^2)$ the analogue of [(M1)](thm-stable-mixing.md) holds,
$$
       \max_{p\in A}\sum_{q\in A}
              |B_t(p,q)-B_t(pg,qg)|=o(n).
$$
Indeed the earlier arcs map forward, apart from the same possible
losses, and the rows have equal asymptotic sizes.

The proof of [(I5)](thm-single-jump.md) now applies to these rows. The mean row distance
is $2d(m-d)/m+o(1)$ by the column counts. The short returns
preserve row distance uniformly, and every edge of the graph in
[Proposition III](prop-fibre-separators.md) has row distance $o(1)$ by following its merger by
$v$. These are precisely the properties used in the ball estimate
and the sampled colouring in [Theorem IV](thm-single-jump.md). The resulting contradiction
proves the hypothesis of [Lemma X](lem-short-communication.md), giving the second assertion on a
set $\mathcal C_0$ omitting $o(n^2)$ pairs.

For uniformity in the first assertion choose $l_n=o(n^2)$ bounding
all the preceding distances and $n+|v|$. Take $\mathcal C$ to
consist of the pairs reachable from $\mathcal C_0$ and able to
reach $\mathcal C_0$, in at most $l_n$ steps each way. Given any
$p$, route a root with $|A|-o(n)$ outgoing pairs in $\mathcal C_0$
to $p$. All but $o(n)$ partners give pairs in the forward set.
Conversely route $p$ to such a root and lift the partners, giving
$|A|-o(n)$ in the backward set. Intersect and repeat with incoming
pairs. The second assertion still holds, with $3l_n$ as an upper
bound. The merge times differ by at most $3l_n$ on this set, so
[(T1)](lem-tuple-gaps.md) identifies their common limit after division by $n^2$.
Each step of a shortest merger decreases the remaining merge time
by exactly one, which proves the last assertion. $\square$

## Related structural results

- [Theorem IX](thm-persistent-mass.md#global-persistent-mass) supplies the
  selector alternative when a linear-length fibre retains a fixed
  positive mass under every short prefix and each output mass stays
  bounded. Maximize the number of disjoint pullbacks of that fibre
  inside one subquadratic fibre. A strict extra inclusion would
  create one more disjoint pullback. The maximizing word can be
  subquadratic because each actual elimination still uses the
  original linear word.
- [Lemma X and Theorem XI](lem-short-communication.md#global-dfs-communication)
  give a set of ordered pairs of $A$ with only $o(n)$ exceptions
  per row and column, all mutually reachable in $o(n^2)$ letters,
  under the selector hypothesis. The row argument works for directed
  reachability. A depth-first search stack upgrades short paths
  between any two dense sets to uniform short paths between almost
  all vertices. All distances count original letters.
- [Propositions XII and XIII](prop-priced-incidence.md#global-bounded-incidence)
  choose $z$ minimizing $|Qz|+K|z|/n$ and obtain bounded degree
  for the full fast graph at a fixed positive time on $Y=Qz$.
  All projected inverse tests have bounded size and each point
  belongs to boundedly many. The component bound persists. One
  can enlarge a set passing the tests by one point with a linear
  reduction of the testing window.
- [Theorem XIV](thm-fixed-powers.md#global-finite-powers) gives the same
  positive-density transfer on each fixed power and a zero or full
  limiting merger density in the selector case. The individual
  path bound in Theorem XI uses the quadratic size of the pair graph.
- [Theorem XV](thm-rank-interpolation.md#global-rank-interpolation) uses the whole
  fibre histogram of any subcubic word $W$. At ranks where $L$
  is strictly decreasing on the left, an optimal image loses
  $o(n)$ points under every subcubic continuation. This gives a
  partial transversal. If $\nu_r n$ counts the size-$r$ cells to
  leading order, put $\Phi_W(x)=\sum_r\nu_r\min(1,rx/m)$.
  Then $-L'(s)\le G_c(\Phi_W^{-1}(s))$ almost everywhere, with
  the leftmost inverse. This allows direct use of large fibres.
