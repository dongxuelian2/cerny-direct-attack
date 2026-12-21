---
id: L-COMMON-HOLE-TWO-LAYERS
status: proved
statement: "Under the common-hole theorem hypotheses, if D comprises all independent |A|-sets of P_{h+2}, every |A|-set compresses within h+4."
requires: [T-COMMON-HOLE, L-PREFIX-CAPACITY]
---

# A complete common-hole family two layers later

[Route](main-short-pairs.md) · Uses [T-COMMON-HOLE](thm-common-hole.md), [L-PREFIX-CAPACITY](lem-prefix-capacity.md)

<a id="problem4-common-hole-two-layer-bound"></a>
**Two further layers.** Keep the graph, notation, corank bound and (CHH) of the [double-exit theorem](thm-common-hole.md). If the full family of $P_{h+2}$-independent $(|M|-1)$-sets is $D$, every $S$ of that size satisfies

$$
 \boxed{c(S)\le h+4.}                                  \tag{CH4}
$$

Neither $R_k=D$ nor reachability of $S$ is required. For $k=3,h=7$ this excludes the entire named domain with complete $P_9$-safe family $D$, including cases beyond $R_3=D$.

*Proof.* Suppose $c(S)\ge h+5$. All rows of $D$ are independent in $P_{h+2}$, so their letter images are independent in $P_{h+1}$. The pairs in rows of $D$ cover every nonedge of $G$ except those between $v$ and $A$. Thus all new $P_{h+1}$-edges must join $v$ to $A$. If there are at least two, no single deletion of $M$ containing $v$ remains independent. The $P_{h+1}$-safe family is then also $D$, with every letter sending $D$ into $D$, against synchronization. Strict growth excludes zero new edges. Thus there is precisely one new edge $vx$ with $x\in A$ and the full $P_{h+1}$-safe family is

$$
 F=D\cup\{B\},\qquad B=M\setminus\{x\},\qquad c(B)=h+2.
                                                               \tag{CHF}
$$

The final equality follows because $B$ is independent in $P_{h+1}$ but fails safety in $P_{h+2}$. Every row of $Df$ belongs to $F$. If $Af=B$, choose $q\in A$ with $qf=v$. At least $k$ rows of $D$ contain $q$, and $B$ is the only row of $F$ containing $v$. Thus at least $k$ rows map to $B$ and at most one misses $B$. With $d=\ell=1$ and $b=c(B)=h+2$, [PFX-hit](lem-prefix-capacity.md) gives $c(S)\le h+4$, a contradiction. This uses exit capacity for actual prefixes without requiring all of $D$ to be reachable.

Therefore $Af\in D$ for every letter. If distinct $C_i,C_j$ both map to $B$, then $A\subseteq C_i\cup C_j$ gives $Af\subseteq B$, and equality of sizes forces $Af=B$, impossible. Thus every letter gives at most one exit from $D$, contradicting double exit and proving (CH4).
