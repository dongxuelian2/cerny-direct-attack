---
id: L-MINIMAL-PACKING
status: proved
statement: "For least block size k admitting a linear disjoint packing with o(n) blocks missed by each subcubic word on a subsequence, every subcubic v satisfies |v⁻¹F|≥k for all but o(n) blocks."
requires: [T-PACKING]
---

# What a smallest obstruction forces

[Route](main-inverse.md) · Uses [T-PACKING](thm-packing.md)

Fix the least $k$ for which (4) holds along any subsequence of the
given sequence with a positive density of disjoint $k$-sets. Use a
witness $\mathcal F$ on that subsequence. After a common further
subsequence the following three conclusions hold.

1. For every $|v|=o(n^3)$,
   $$
   \#\{F\in\mathcal F:|v^{-1}F|<k\}=o(n). \tag{5}
   $$
   Empty sets are covered by (4). A positive density of any smaller
   positive size contradicts minimality by the suffix observation.
2. For any fixed $\beta>0$ there is a constant $\eta>0$ and a budget
   $h_n=o(n^3)$ such that the following works for **every** choice of
   at least $\beta n$ distinct blocks and one marked point $q_F$ per
   chosen block. A single word $w$ of length at most $h_n$ satisfies
   $$
   Qw\cap F=\{q_F\},\qquad |w^{-1}\{q_F\}|\ge k \tag{6}
   $$
   on at least $\eta n$ chosen blocks.
3. Given any $\beta>0$, a bounded number of words of length $o(n^3)$
   suffice to realize (6) for every mark in every block outside at most
   $\beta n$ blocks. One can also require all these words to have
   asymptotically minimum rank on this time scale in the sense below.

The compactness argument handles choices of marks depending on the automaton.

**Finite unions.** Let $E_n$ have size $O(n)$, and let each word $w$
mark a subset $T(w)\subseteq E_n$. For fixed positive integers $b,j$
take the maximum normalized size (divide by $n$) of a union of $b$
such sets for words of length at most $n^3/j$. Pass to a subsequence
on which all these quantities converge to $u_{b,j}$. Write
$u_b=\inf_j u_{b,j}$ and $u_*=\sup_b u_b$. Every fixed $b$ admits
$b$ sequences of words of length $o(n^3)$ attaining union size
$(u_b+o(1))n$, by increasing $j$ sufficiently slowly. Every fixed
$b$-tuple of such sequences has upper limit at most $u_b$ after
normalization.

Apply this to the $k|\mathcal F|$ marked pairs $(F,q)$, with success
defined by (6). Pass also to a limit $e$ of $k|\mathcal F|/n$.
We build nested unions to handle all subcubic sequences at once.

For each integer $i$ take a fixed finite tuple of subcubic words
whose union $V_i$ has limiting normalized size at least $u_*-1/i$.
Take cumulative unions $W_i=V_1\cup\cdots\cup V_i$ and pass to a
subsequence with all normalized sizes convergent. Their limits lie
in $[u_*-1/i,u_*]$. Choose $i(n)\to\infty$ slowly so that
$W=W_{i(n)}$ has normalized size tending to $u_*$. Any subcubic
word marks at most $o(n)$ pairs outside $W$. For each fixed $i$
the upper limit divided by $n$ is at most $u_*-(u_*-1/i)$ by
adjoining that word to the fixed tuple defining $W_i$.

If $u_*<e$, select one uncovered mark in each block with such a mark,
obtaining a positive density of blocks. For $k=1$ the empty word
marks everything. For $k>1$ remove each selected point from its block.
Any subcubic word missing the remainder either succeeds at its mark
or has $|w^{-1}F|<k$. Both exceptions have size $o(n)$ by construction
and (5). This gives (4) at size $k-1$, a contradiction. Hence $u_*=e$.
A fixed finite tuple now covers all but $\beta n$ marks, for each
fixed $\beta>0$. Using $\beta/2$ and pigeonholing the tuple proves 2.

**Minimum rank and simultaneous transversals.** On a further subsequence
let $\alpha_j$ be the limit of the minimum rank divided by $n$ within
$n^3/j$ letters. Put $\alpha=\sup_j\alpha_j$. Every subcubic word has
normalized lower limit at least $\alpha$. By a slow diagonal choice
there are subcubic words $a$ with $|Qa|=(\alpha+o(1))n$. Call any
such sequence minimizing. Condition (4) gives $\alpha>0$. Prepending
$a$ to each of the finitely many selectors preserves every successful
mark except $o(n)$ by (5), since $Qaw\subseteq Qw$. All the resulting
words are minimizing. This proves 3.

Here is a second application of finite unions. It identifies where the
selected points can live. Apply the construction to $E_n=Q$ and
$T(w)=Qaw$, retaining the cumulative union $W$ as a set $C\subseteq Q$.
It has the following properties, for all sequences of subcubic words $w$.

* $|Qaw\setminus C|=o(n)$. For every fixed $\xi>0$ a fixed finite
  union of minimizing images contained in $C$ eventually covers all
  but $\xi n$ of $C$.
* $|Cw\setminus C|=o(n)$. Also $|C\cap w^{-1}B|=o(n)$ whenever
  $|B|=o(n)$. Indeed on each of the finitely many covering images
  $P=Qat$ the loss $|P|-|Pw|$ is $o(n)$ by minimality. Thus
  $|P\cap w^{-1}B|\le |B|+o(n)$. Let $\xi$ tend to zero.
* Every minimizing image $P=Qv$ lies in $C$ up to $o(n)$ points,
  since $Qav\subseteq P$ has the same limiting density. Consequently
  all but $o(n)$ blocks of the least-size packing lie entirely in $C$,
  by 3 applied at arbitrarily small fixed tolerances.
* For every minimizing word $v$, every minimizing image $P$ meets
  all but $o(n)$ fibres of $v$ exactly once. The total number of
  missing fibres plus the total excess over one in occupied fibres is
  $|Qv|+|P|-2|Pv|=o(n)$. This works simultaneously for any fixed
  number of images and words. It applies also to $wv$ for every
  subcubic $w$.

Thus the common object is a family of images and partitions linked by
actual word composition. The error estimates hold for each sequence of
words. A union of a growing number of exceptional sets requires a
separate bound.

**Density bound.** For every minimizing $v$, all but $o(n)$ fibres of
$v$ contain at least $k$ points of $C$. Indeed a subfamily of smaller
fixed positive size after restriction to $C$ would satisfy (4). Indeed $Qaw$
lies in $C$ up to $o(n)$ points and hits all but $o(n)$ fibres by the
transversal identity. Empty intersections are negligible by the same
argument. Thus $k\alpha\le\lim |C|/n$. At equality, all but $o(n)$
restricted fibres have size exactly $k$, since the total deficit below
$k$ is $o(n)$. This applies to every subcubic precomposition of $v$.
