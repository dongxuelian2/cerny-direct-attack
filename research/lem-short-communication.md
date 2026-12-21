---
id: L-SHORT-COMMUNICATION
status: proved
statement: "For digraphs of order ≤N→∞ and |X|=Ω(N), if on every subsequence all U,V⊆X of size Ω(N) have directed distance o(N) from U to V, then deleting o(N) points of X leaves all ordered distances uniformly o(N) in the whole digraph."
requires: []
---

# Short communication between almost all pairs

[Route](main-incidence.md)

<a id="global-dfs-communication"></a>

We use an elementary fact about directed distances. It allows paths
through vertices outside the set on which distances are measured.

**Lemma X.** Let directed graphs have at most $N$ vertices,
$N\to\infty$, and distinguished subsets $X$ of size $\Omega(N)$. Suppose
that on every subsequence, for all $U,V\subseteq X$ of sizes
$\Omega(N)$, the directed distance from $U$ to $V$ is $o(N)$.
Then there are $X'\subseteq X$ with $|X\setminus X'|=o(N)$ such
that all ordered pairs in $X'$ have directed distance $o(N)$
uniformly, measured in the whole graph.

*Proof.* Fix $\epsilon>0$, let $h=\lfloor\epsilon N\rfloor$ and
take a constant $K$ with $K(h+1)\ge N$ for large $N$.
We first show that for every $\eta>0$ all but at most $\eta N$
vertices of $X$ reach at least $\eta N/(8K)$ vertices of $X$
within $2h$ steps. Otherwise take a set $B\subseteq X$ of at
least $\eta N$ exceptions. Run depth-first search on the whole
directed graph, starting new roots as necessary. Stop just when
$\lfloor |B|/2\rfloor$ vertices of $B$ have finished.

The active stack is a directed path, which we cut into at most $K$
segments of at most $h+1$ vertices each. In each segment the first
member of $B$, if present, reaches all subsequent members in at most
$h$ steps. Thus fewer than $\eta N/8$ members of $B$ are active.
At least $\eta N/4$ remain undiscovered. No edge goes from a
finished vertex to an undiscovered vertex, by the search rule.

By hypothesis all but $o(N)$ of the undiscovered members of $B$
are reachable in $\lfloor h/2\rfloor$ steps from the finished members of $B$.
Otherwise the exceptions would give a pair of large sets violating
the hypothesis. Each of these paths visits the stack. For every
segment visited, choose its earliest vertex in stack order visited
by any such path and a source reaching it in at most
$\lfloor h/2\rfloor$ steps.
From this source one can follow the stack forward to any other
visited vertex of this segment, then follow the corresponding
remaining path in at most $2h$ steps altogether. The resulting $K$ or
fewer sources in $B$ reach at least $\eta N/4-o(N)$ vertices of
$X$ in $2h$ steps, contradicting the definition of $B$.

Apply the same result to reversed edges. Except for at most
$2\eta N$ vertices, each vertex of $X$ has both a forward and a
backward ball of radius $2h$ containing at least $\eta N/(8K)$
vertices of $X$. For any two retained vertices, link the forward
ball of the first to the backward ball of the second by an $o(N)$
path. This estimate is uniform by the subsequence hypothesis.
Let $\epsilon,\eta$ tend slowly to zero. $\square$
