---
id: L-TIGHT-CORE
status: proved
statement: "In a strongly connected synchronizing DFA, if incomplete P_h has h≥2 edges and an isolate, some nonisolated vertex has degree at most two."
requires: [D-AVOID-COMPRESS]
---

# Entry from isolates in tight distance layers

[Route](main-low-defect.md) · Uses [D-AVOID-COMPRESS](def-avoid-compress.md)

Let $G=P_h$ be incomplete with $|E(G)|=h\ge2$ and a nonempty set $J$ of isolates. Under strong connectivity and synchronization the nonisolated core of $G$ has a vertex of degree at most two. Each short-pair distance layer has exactly one edge, so each original letter misses at most one output. By strong connectivity some $j\in J$ enters the core under an original letter $f$, say at $v=jf$. If $\deg_G(v)\ge3$, at least two distinct neighbours belong to $Qf$. Their preimages each form a $G$-nonedge with the isolate $j$, but the images form $G$-edges. Thus two distinct edges must lie precisely in layer $h$, which has only one edge.

Among the tight layers under the ten-step hypothesis in codimension three, this excludes $K_4$ at $h=6$, $K_5$ minus two disjoint edges at $h=8$, and $K_5$ minus one edge or $K_{3,3}$ at $h=9$, whenever isolates are present. This excludes whole graph cores without increasing the coverage count of named domains in later layers.

Two independent finite checks of original word actions are also retained for the type 7 four-cycle exit. The main proof already handles its $C_V$ application by [low rank](lem-three-domain-ranks.md). These checks add no premise to the main theorem and no analytic coverage in codimensions four and five.
