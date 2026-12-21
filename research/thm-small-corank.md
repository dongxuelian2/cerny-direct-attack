---
id: T-SMALL-CORANK
status: proved
statement: "For strongly connected synchronizing automata, if maximum corank D(L)=o(n) for every L=o(n²), then uniformly every set of size ≥εn compresses in o(n²) for each fixed ε>0 and rt=o(n³)."
requires: [D-RESET-PROFILE]
---

# Subcubic reset under sublinear short-word corank

[Route](main-subcubic.md) · Uses [D-RESET-PROFILE](def-reset-profile.md)

<a id="direct-attack-multiscale-merge-graphs"></a>

For a sequence of strongly connected synchronizing automata on $n\to\infty$
states over arbitrary finite alphabets, put
$$
D(L)=\max_{|w|\le L}(n-|Qw|).
$$
Write $E_t$ for the simple graph on $Q$ joining pairs mergeable in at most
$t$ letters. Write $c(S)$ for the length of a shortest word reducing the
cardinality of $S$, for $|S|\ge2$.

**Theorem.** Suppose that $D(L_n)=o(n)$ for every sequence $L_n=o(n^2)$.
For every fixed $\varepsilon>0$ and $\eta>0$, eventually every set of at
least $\varepsilon n$ states compresses within $\eta n^2$ letters. Consequently
$\operatorname{rt}=o(n^3)$.

The proof uses degree transport from [Hong, Lemma 2](https://hexagonmath.org/pdf/2611.00172v1)
and the common-neighbor idea of [Borisov, Lemma 3.7](https://hexagonmath.org/pdf/2611.00932v1).
We prove both estimates on a word image. The new step iterates matchings at
different times while keeping the number of internal edges negligible at
every fixed later time.

## Transport on a word image

Let $v$ be a word, $A=Qv$, $l=|v|$, $m=|A|$, and
$$
b(k)=m-\min_{|w|\le k}|Awv|.
$$
For $G_t=E_t[A]$ denote the minimum and maximum degrees by $d_t,M_t$
and the open neighborhoods by $N_t(x)$. For $k\ge n-1$ we have
$$
M_t\le d_{t+n-1+l}+b(n-1),\qquad
|N_{t+k+l}(x)\cap N_{t+k+l}(y)|\ge d_t-b(k)
\quad(xy\in G_k).
$$

Indeed, for $x,z\in A$, choose a path of length at most $n-1$ from $x$
to a preimage of $z$ under $v$. Appending $v$ gives a map $A\to A$
sending $x$ to $z$ and missing at most $b(n-1)$ points. Lift one preimage
of each hit neighbor of $z$ to obtain the first inequality, choosing $x,z$
of minimum later and maximum earlier degree. For the second, append $v$ to
a word merging $x,y$ within $k$ letters. Lift neighbors of their common
image in the same way. Each lift differs from both $x$ and $y$.

## A matching argument

Assume now that $v=v_n$, $l=o(n^2)$ and $b(k_n)=o(n)$ whenever
$k_n=o(n^2)$. After passing to a subsequence, there is a bounded
nondecreasing function $f$ on $(0,\infty)$ such that at every continuity
point $t>0$,
$$
M_{\lfloor tn^2\rfloor}/n,\ d_{\lfloor tn^2\rfloor}/n\longrightarrow f(t).
$$
To see this, extract convergent normalized maxima at all positive rationals
by diagonal selection and take the supremum of those limits at rationals
strictly below $t$. Squeezing between rationals gives convergence at
continuity points, even with an $o(n^2)$ perturbation of the time. Degree
transport at the earlier time $\lfloor tn^2\rfloor-(n-1+l)$ gives the
same limit for the minima.

**Claim.** If $f(t)>0$ for every $t>0$, then for every $T>0$,
$\alpha(G_{\lfloor Tn^2\rfloor})=o(n)$, where $\alpha$ denotes independence
number.

Suppose along a further subsequence that sets $S\subseteq A$ have
$|S|\ge\varepsilon n$ and are independent at time $\lfloor Tn^2\rfloor$.
Call a sequence of sets $B\subseteq A$ admissible if the number of
internal edges $e_i(B)$ is $o(n^2)$ at $i=\lfloor tn^2\rfloor$ for
each fixed $0<t<T$. The sets $S$ are admissible. We show that every
admissible sequence with $\liminf |B|/n>0$ admits an admissible
enlargement of size at least $2|B|-o(n)$.

Choose continuity points $s_j\downarrow0$ in $(0,T)$.
At $k=\lfloor s_j n^2\rfloor$ for fixed $j$ we have
$d_k/M_k\to1$ and $e_k(B)/(nM_k)\to0$ since $f(s_j)>0$.
Thus one can choose $k=k_n=o(n^2)$ with $k\ge n$, $M_k>0$ and both
limits still valid. Explicitly, use $s_j$ from an increasing threshold
$n_j$ up to $n_{j+1}-1$, taking $n_j$ large enough for both errors to be
at most $1/j$ and for the two inequalities on $k,M_k$.

In the bipartite graph of $G_k$ between $B$ and $A\setminus B$, every
$X\subseteq B$ has at least
$$
\frac{|X|d_k-2e_k(B)}{M_k}\ge |X|-o(n)
$$
neighbors across the cut, with uniform error. Hall's theorem gives a
matching from $B_0\subseteq B$ onto $C\subseteq A\setminus B$ missing
$o(n)$ vertices of $B$ (add that many universal vertices on the right,
rounding up, then discard them).

Fix a continuity point $0<t<T$, $i=\lfloor tn^2\rfloor$.
Every matched pair $x,y$ satisfies
$$
|N_i(x)\mathbin{\triangle}N_i(y)|
\le 2(M_i-d_{i-k-l}+b(k))=o(n).
$$
Here $i-k-l\ge0$ eventually. We applied common-neighbor lifting with
earlier time $i-k-l$, so the estimate holds uniformly over the matching.
Writing $a_i$ for the adjacency matrix and
$P_i(U,V)=\sum_{x\in U,y\in V}a_i(x,y)$, replacing each row in $C$ by
its matched row in $B_0$ gives
$$
P_i(C,B)\le P_i(B,B)+o(n^2),\qquad
P_i(C,C)\le P_i(B,C)+o(n^2).
$$
Both bounds use injectivity of the matching. Symmetry and admissibility
give $P_i(B\cup C,B\cup C)=o(n^2)$. By monotonicity and density of
continuity points this holds for every fixed $0<t<T$. This proves the
enlargement assertion. Iterating a fixed number $r$ of times with
$2^r\varepsilon>1$ contradicts $|A|\le n$, proving the claim.

## Proof of the theorem

Take $v$ empty, so $b(k)=D(k)$. If the compression assertion fails,
pass to a sequence with an independent set of size at least $\varepsilon n$
in $E_{\lfloor\eta n^2\rfloor}$ and take the preceding subsequence.
A shortest word merging a pair from this set traces a path of distinct
unordered pairs at all remaining distances down to $1$. Indeed a shorter
continuation at any step would shorten the whole word. Hence
$|E_i|\ge i$ for $1\le i\le\lfloor\eta n^2\rfloor$, counting edges.
Thus $M_i\ge 2i/n$, giving $f(t)>0$ for all $t>0$. The claim contradicts
the independent set. For the reset bound, compress greedily down to fewer
than $\varepsilon n$ states and use at most $\binom n2$ letters per
remaining drop by the same pair argument. The upper limit of
$\operatorname{rt}/n^3$ is at most $\eta+\varepsilon/2$ for arbitrary
positive $\eta,\varepsilon$.
