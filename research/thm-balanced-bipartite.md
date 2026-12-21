---
id: T-BALANCED-BIPARTITE
status: proved
statement: "For synchronizing P_h=K_{b,b} plus isolates, b≥3,h≥1, every (n−b−1)-set compresses within h+5."
requires: [T-MULTIPARTITE]
---

# Excluding balanced complete bipartite short-pair graphs

[Route](main-short-pairs.md) · Uses [T-MULTIPARTITE](thm-multipartite.md)

<a id="problem4-balanced-bipartite-paper-bound"></a>

**Theorem under synchronization.** If $b\ge3$, $h\ge1$, $P_h=K_{b,b}\sqcup J$ and $|S|=n-b-1$, then

$$
 \boxed{c(S)\le h+5.}                                  \tag{BBP}
$$

This is (MPN) with $p=2,q=0$, improving $\max(h,2b)+5$ to $h+5$ independently of rank drop (RD1). The two maximum sets each compress within $h+2$ letters. At most two deletion rows per side survive in $P_{h+2}$. If $c(S)\ge h+6$, the images through depth three exhaust these four rows. Each letter is injective on the maximum set of each side. The images of its two deletion rows intersect in $b+|J|-2>|J|$ points, so both outputs belong to the same part with $J$ adjoined. Their union is the image of the entire maximum set and is again maximum. Every letter preserves the family of two maximum sets, contradicting synchronization.

In particular $b=4,h=9$ gives $c(S)\le14$ for all later domains with $P_9=K_{4,4}$ up to isolates. More generally the balanced $t$-partite case gives $h+3t-1$ independently of part size, and $K_{b,b-1}$ gives $h+3$.
