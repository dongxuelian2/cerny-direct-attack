---
id: T-DELETION-OBSTRUCTION
status: proved
statement: "Let a strongly connected synchronizing DFA have rt≥εn³, 0<ε≤1/2, n≥4/ε. Put k=⌈εn⌉, x=εn²/8, δ=ε/128, H=⋂ G(B) over all B whose finite pair mergers cost ≤x. Its k-clique indicators span ℝⁿ and each such B has r(B)>k. For 0<η<1 and any nonempty list of pairs of subalphabets, ≥x pairs e=pq of distinct merging lengths >2x satisfy all of the following. Every continuation through x letters puts e in a k-clique of H. At every integer t≥0 at most (24/ε)(2t+1) pairs have merging length within t of μ(e). For every j≥0 one point stabilizer component at e using all words through 2^j has size <3·2^j(j+1)^4/δ². For at least a 1−η fraction of list entries the two strong components of e on pairs intersect in >2δ²η² times the smaller size."
requires: [D-DELETION-KERNELS, T-DELETION-CLIQUES, T-PAIR-RETURN-COVER, L-PAIR-OVERLAP, T-PAIR-STABILIZERS, T-DELETION-ESCAPE]
---

# A common obstruction across all short deletion actions

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[T-DELETION-CLIQUES](thm-deletion-cliques.md),
[T-PAIR-RETURN-COVER](thm-pair-return-cover.md),
[L-PAIR-OVERLAP](lem-pair-overlap.md),
[T-PAIR-STABILIZERS](thm-pair-stabilizers.md) and
[T-DELETION-ESCAPE](thm-deletion-escape.md)

## A long interval of clique witnesses

Write $N=\binom n2$. Use $J_i$ and $t_j$ from the clique bound, with
$h=\lfloor x\rfloor$. Since $t_j$ decreases weakly with $j$ and each
$t_j\le N$,

$$
 \varepsilon n^3\le (k-2)N+(n-k+1)t_k,\qquad
 t_k\ge \varepsilon n^2/2=4x.
$$

Here $k-2\le\varepsilon n$ and $n-k+1\le n$. In particular
$t_k>h+n-1$ by the size assumption. The spanning argument gives
the full span on $k$-cliques. No chosen restriction can have rank
less than $k$ by the clique bound, or equal to $k$ by the class-difference
equation. Thus **any** subalphabet of minimum rank at most $k$ already
has a pair of finite merging length greater than $x$ in that subalphabet.

Take one pair $e_i$ in a $k$-clique of $J_i$ with merging length $i$
for every $2x<i\le t_k$, as in the clique bound. There are at least
$2x$ such indices. A word of length $\ell\le x$ maps the whole clique
injectively into $J_{i-\ell}\subseteq H$.

## The same witnesses at every scale

Discard indices by the following three tests. In each test it suffices
to bound the number of **distinct** distances that can fail.

1. Use the integer interval estimate of the distance cover with
   $A=24/\varepsilon$. It discards at most $3N/A\le x/2$ centres
   at which some radius violates the claimed bound.
2. For each integer $j\ge0$ use at each state all words fixing it
   through length $L_j=2^j$. For $e=pq$ consider the strong component
   of $q$ with $p$ fixed, and that of $p$ with $q$ fixed. Put
   $s_j=3L_j(j+1)^4/\delta^2$. By the simple graph overlap estimate,
   levels admitting an edge with both sizes at least $s_j$ number
   at most $4N\delta/(j+1)^2$. Summing over $j$ discards at most
   $8N\delta\le x/4$ levels. Here $\sum_{j\ge0}(j+1)^{-2}<2$.
3. For each entry $(B,C)$ of the given finite list use the two
   strong component partitions on unordered pairs, under $B$ and
   $C$ respectively. Use arcs with distinct outputs, so $L=1$.
   At a pair $e$ write $U,V$ for its parts. The bipartite overlap
   estimate with $\alpha=2\delta^2\eta^2$ bounds the number of levels
   admitting any $e$ with $|U\cap V|\le\alpha\min(|U|,|V|)$ by
   $8N\delta\eta$. Double counting levels and list entries, at most
   $8N\delta\le x/4$ levels fail for more than an $\eta$ fraction
   of entries. Discard these levels.

At least $x$ indices remain. The list may consist of all ordered
pairs of different one-letter deletions, or a single prescribed pair
of restrictions. The witnesses may depend on the list and $\eta$.
For an arbitrary word budget $L\ge1$ take $j=\lceil\log_2 L\rceil$.
At that budget at least one of the two component sizes is less than
$6L(j+1)^4/\delta^2$, by inclusion in the components at $L_j$.
The smaller endpoint may change with $L$.

These pairs are simultaneous witnesses for the full alphabet and for
the chosen family of restrictions. In particular all words of length
at most $x$ that have a return of length at most $t$ on one of these
pairs and cost at most $t$ themselves reach at most
$(24/\varepsilon)(2t+1)$ different pairs from it. This conclusion
uses neither a common inverse word nor a common starting word for the
different pairs.

## Directed restrictions

Each retained pair lies in $F_d$ of the escape theorem whenever
$dL(n-1)\le x$, using these $k,H$. Indeed each choice of endpoints of
the successive runs is realized within that total cost. Thus even
the small component from the second test lies wholly in the preceding
test $F_{d-1}$ at its anchor when $d\ge1$. In addition, for any
chosen word lists with $(d+2)L(n-1)\le x$, the escape bound with
$s=72L/\varepsilon$ implies

$$
 v\ge \frac{2x}{3L},\qquad b_s\ge x/2.
$$

Here $v$ counts point components whose entire stars lie in $F_d$ and
$b_s$ sums the sizes of those smaller than $s$. In fact the initial
cost in the escape bound is at most $2x$, while
$18L|F_d|/s\le 9Ln^2/s=x$ and $t_k\ge4x$.

For a hypothetical sequence with positive cubic delay one can first
apply the [iterated sink reduction](lem-deletion-sink.md), reducing
the constant by at most a factor of two for large orders. Then all
these conclusions coexist with minimality, the
[dimension inequalities](thm-minimal-alphabet.md), the
[intersection bound](thm-pair-incidence.md) and the
[point stabilizer constraints](thm-pair-stabilizers.md) on the same
automata.
