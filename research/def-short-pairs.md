---
id: D-SHORT-PAIRS
status: proved
statement: "For each integer h≥0, the graph P_h on Q joins distinct states merged by a word of length at most h. For |S|≥2, c(S)>h iff S is independent in P_h. Thus every (n−m)-set compresses by h iff τ(P_h)≥m+1."
requires: [D-AVOID-COMPRESS]
---

# Short-pair layers and the cover convention

[Route](main-short-pairs.md) · Uses [D-AVOID-COMPRESS](def-avoid-compress.md)

Let $d(x,y)=\min\{|w|:xw=yw\}$, with $\min\varnothing=\infty$. Take $P_0$ empty and use the same symbol $P_h$ for the graph and its edge set. The **core** is the subgraph induced by nonisolated vertices. Write $\alpha$ for the independence number and $\tau$ for the minimum size of a vertex cover.

A word compresses a set precisely when it identifies two distinct members. Hence $c(S)>h$ is equivalent to independence in $P_h$. Since $\alpha+\tau=n$, absence of an independent $(n-m)$-set is equivalent to $\tau\ge m+1$ for $0\le m\le n-2$.

For $j\le h$, every $Sw$ with $|w|\le j$ is an $|S|$-set independent in $P_{h-j}$ if $c(S)>h$. A collision or a pair merging in at most $h-j$ further letters would contradict the delay. Conversely, independence of the actual images at every required depth is a constraint on **one common alphabet**. Membership in a static list of independent sets by itself gives no realizing word.

The notation $E_h$ in [merge-graph arguments](main-subcubic.md) uses the same pair relation. A subscript in a different route can instead denote an individual edge, so retain the local definition.
