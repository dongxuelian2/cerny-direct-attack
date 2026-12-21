---
id: L-INTERSECTION-CAPACITY
status: proved
statement: "For a nonempty row family with union W and intersection I whose f-images are G-independent, Wf lies in C_G(If)={y:If∪{y} is independent}, so |C_G(If)|≥|W|−corank(f)."
requires: [D-AVOID-COMPRESS]
---

# Image capacity of the intersection under full support

[Route](main-short-pairs.md) · Uses [D-AVOID-COMPRESS](def-avoid-compress.md)

<a id="problem4-common-intersection-capacity"></a>

**Common intersection.** Let $G$ be any graph and $\mathcal A$ a nonempty family of sets, with $W=\bigcup\mathcal A$ and $I=\bigcap\mathcal A$. If a map $f$ takes every row to a $G$-independent set and has corank $\delta_f=n-|Qf|$, then

$$
 Wf\subseteq C_G(If),\qquad
 |W|-\delta_f\le |C_G(If)|,\qquad
 C_G(T)=\{y:G[T\cup\{y\}]\text{ is edgeless }\}.                \tag{IC-cap}
$$

Indeed, each $x\in W$ occurs together with the whole of $I$ in some input row, so $xf$ must be independent together with $If$. Now apply $|Wf|\ge|W|-\delta_f$. This requires neither synchronization nor strong connectivity nor even $G=P_h$. For $W=Q$ it turns a lower bound on the rank of every letter into a capacity bound on the image of the common intersection. To use [SUP](lem-support.md) one must still exhibit a particular proper subset closed under all letters.

**Complement at equality.** More generally, if $\delta_f\le r$, $Wf\subseteq T$ and $|T|=|W|-r$, then $Wf=T$, $\delta_f=r$ and $f$ maps $Q\setminus W$ injectively into $Q\setminus T$. Indeed,

$$
 n-r\le|Qf|\le|Wf|+|Q\setminus W|\le|T|+n-|W|=n-r. \tag{IC-eq}
$$

Equality holds at every step, so external inputs cannot duplicate an internal output or merge with one another.
