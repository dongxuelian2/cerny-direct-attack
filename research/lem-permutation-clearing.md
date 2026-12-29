---
id: L-PERMUTATION-CLEARING
status: proved
statement: "In a synchronizing n-state DFA assume the permutation orbit P, m,r,J,λ,A of L-PERMUTATION-AVERAGES. Put O=Q∖P, let q be the lcm of the orbit sizes in O (1 if empty), τ=1/(128 q n⁵), L=n+⌈8A ln(8n²/τ²)⌉ and b=⌈2 log_n(2nq)⌉. If a word w sends O into P, then every S⊂P with 1≤t=|S|<m and r·t/m≤1/(8√n) has |P∩v⁻¹S|>t for some word v of length ≤2n+(b+2)(|w|+L)."
requires: [D-ACTIONS, L-PERMUTATION-AVERAGES]
---

# Extending inside one orbit after moving the exceptional states

[Map](main-deletion.md) · Uses [D-ACTIONS](def-actions.md) and
[L-PERMUTATION-AVERAGES](lem-permutation-averages.md)

The word $w$ sends $O$ into $P$. It may send points of $P$ out
again. A row accounting exactly for this loss will first give
a strict weighted gain. We then convert the gain into an extra
point of $P$. The logarithm in $b$ has base $n$.

Use $[U]$ for an indicator row and $\mathbf1_U$ for the corresponding
column. An averaging operator $R$ below comes from the averages
lemma with $B=2n$ and tolerance $\tau$. Thus on either prescribed
row its output approximates the orbit average to within $\tau$
in Euclidean norm. Testing against any indicator column costs
at most $\sqrt n\,\tau$ in absolute error. Each factor uses
permutation words through length $L$.

## A row preserved by one operation

Let $c$ be the row $[P]M_w$ on $O$, extended by zeros on $P$,
and $d=c\mathbf1_O$. Put

$$
 \pi=[P]+cJ.
$$

The row has mass $m+d\le2n$, has denominators dividing $q$, and
satisfies
$\pi M_w J=\pi$. Indeed all mass sent to $O$ comes from the unit
entries on $P$ and is exactly $c$. Averaging the remaining mass $m$
over $P$ restores the unit entries there. For any word $u$ write

$$
 d_u=\pi M_u\mathbf1_O,\qquad
 \pi M_u J\mathbf1_S=t+(d-d_u)t/m.                       \tag{1}
$$

We first find $u$ with $\pi M_u\mathbf1_S>t$ within
$2n+|w|+2L$ letters.

## Producing a strict gain

If $d>0$, choose a word $f$ of length at most $n-1$ with
$\pi M_f\mathbf1_S\ne t$. If $d=0$, the word $w$ sends all
states into $P$. In this case choose $f=f_0w$ with $|f_0|\le n-1$
and $\pi M_f\mathbf1_S\ne t$, so $d_f=0$. In both cases take the
column $\mathbf1_U-(t/(m+d))\mathbf1$ for $U=S$ or $w^{-1}S$,
respectively. A reset sends this column to a nonzero constant,
since $0<t<m$. Its orbit span is generated through length $n-1$
by successive spans, as a repeated span is invariant. Thus some
word through that length gives a nonzero evaluation against $\pi$.

* If $d_f<d$, (1) gives a gain at least $1/(qm)$. Use $R$ on
  $\pi M_f$ and take a term giving strict gain.
* If $d_f>d$, then $d>0$. The mass on $P$ after $f$ and averaging
  is $m+d-d_f$. Since $w$ sends $O$ into $P$,
  $$
    \pi M_f J M_w\mathbf1_O=d-d(d_f-d)/m\le d-1/(qm).
  $$
  Approximate $J$ on $\pi M_f$ and test against the indicator of
  $w^{-1}O$. Some word $g$ through length $L$ gives $d_{fgw}<d$.
  Apply the preceding case to $fgw$. All rows still have
  denominators dividing $q$ after actual words.
* If $d_f=d$, the row $z$ equal to $\pi M_f-[P]$ on $P$ and
  zero on $O$ has $zJ=0$, $\|z\|\le2n$ and $z\mathbf1_S\ne0$.
  Choose a basis of the span of the permutation translates of
  $\mathbf1_S$ consisting of columns $M_a\mathbf1_S$ with
  $|a|\le n-1$, again by successive spans. For each permutation
  word $g$, at least one $zM_gM_a\mathbf1_S$ is nonzero since
  the inverse translate belongs to the span. If all evaluations
  were nonpositive for $|g|\le L$, their sum over the basis
  would be at most $-1/q$ for each $g$. Averaging via $R$ on $z$
  makes the absolute value at most $n^{3/2}\tau<1/q$. Hence some
  $fga$ gives strict gain. Only the action on $P$ enters this
  last test.

In the second case the initial $f$ costs at most $n-1$. In the
third case it costs at most $n-1+|w|$. Thus the stated budget
covers each case.

## Turning weight into cardinality

Start with $T=u^{-1}S$ and $e=\pi\mathbf1_T-t\ge1/q$. If
$|T\cap P|>t$ we are done. Otherwise apply one common averaging
operator $R$ to the two rows $\pi M_w$ and $[O]M_w$. The mean over
its terms $g$ of the new surplus for $T_g=(wg)^{-1}T$ is at least

$$
 \pi M_w J\mathbf1_T-t-\sqrt n\,\tau\ge e/2 .
$$

At the same time the mean number of points of $O$ in $T_g$ is at
most

$$
 [O]M_w J\mathbf1_T+\sqrt n\,\tau
 =r|T\cap P|/m+\sqrt n\,\tau\le1/(4\sqrt n).
$$

Here the hypothesis uses the product $r\cdot t$. If no term gives
more than $t$ points of $P$, a positive surplus requires at least
one point of $O$. Such terms have total coefficient at most
$1/(4\sqrt n)$. Therefore some term has surplus at least
$2\sqrt n\,e$. Select it and repeat.

After $b$ such increases the surplus would exceed $2n$, which is
impossible. A successful term occurs within $b$ steps. All selected
words are prepended to the current word. The total length is at most
$2n+|w|+2L+b(|w|+L)$, proving the claim. This amplification avoids
a separate growth step for each possible value of the weighted
cardinality. The [large orbit theorem](thm-permutation-orbit.md)
constructs $w$ and supplies the rate.

## A fractional gain with no extra point in the orbit

Take $P=\mathbb Z/m$, $m\ge300$, and $O=\{a,b\}$. Use the rotation
of $P$ fixing $O$, the transposition of $a,b$ fixing $P$, and a
letter $w$ sending $0$ to $a$, both outside points to $1$, and
fixing $P\setminus\{0\}$. Then $w^2$ maps everything into $P$
and acts there by $0\mapsto1$ alone. The rotation and this fold
synchronize $P$ by successively folding into the next occupied
point around a consecutive arc. The full DFA is strongly connected.

Here $\pi$ has weight $1/2$ at both outside points. Add a letter
$f$ fixing $P$, taking $a$ to $1$ and $b$ to $2$. This keeps the
permutation orbits. For $S=\{1\}$ its preimage $\{1,a\}$ has
weight $3/2$ with only one point of $P$. Prepending $w$ includes
both $0$ and $1$ in the preimage. This is precisely the distinction
between the two growth tests in the proof.
