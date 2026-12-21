---
id: T-MANY-EXCEPTIONS
status: proved
statement: "Under (AG1) on a strongly connected synchronizing sequence, take ∅≠F⊊Q, |Ft|≤j fixed with |t|=o(B). For y≥0 on X=Qa satisfying (AG8) and uniformly o(1) from positive integers off E, h=max(1,|E|), k=j+⌈2(M+1)⌉, the budget h|a|+h^(k+1)(n+|v|)=o(B) is impossible."
requires: [T-SELECT-ONE, T-FORWARD-ERASURE]
---

# Removing an arbitrary fixed bound on the number of outputs

[Route](main-pair-orbits.md) · Uses [T-SELECT-ONE](thm-select-one.md), [T-FORWARD-ERASURE](thm-forward-erasure.md)

<a id="global-few-exceptions"></a>

**Theorem LXX.** On a strongly connected synchronizing sequence
assume [(AG1)](thm-pair-fans.md), and take nonempty proper $F$ with $|F|\le j$ for
some fixed $j$. Let $X=Qa$, and let a nonnegative row $y$
supported on $X$ satisfy, for fixed $0<c_0\le M$,
$$
       yM_w b_F=c+o(1),\qquad c_0\le c\le M,\qquad |w|\le B,        \tag{AG8}
$$
uniformly. Suppose outside $E\subseteq X$ every entry of $y$
is within uniform $o(1)$ of a **positive integer**. Put
$h=\max(1,|E|)$ and $k=j+\lceil 2(M+1)\rceil$. Then
$$
                h|a|+h^{k+1}(n+|v|)=o(B)                          \tag{AG9}
$$
is impossible. In particular if $B=n^{2-o(1)}$ and
$|a|+|v|\le n^{2-\xi}$ for a fixed $\xi>0$, a subpower
number of exceptions is impossible. The conclusion also
holds with a fixed output bound $|Ft|\le j$ for a word $t$
of length $o(B)$.

*Proof.* Use a shorter horizon, say $\lfloor B/3\rfloor$.
As in [(AC2)](thm-forward-erasure.md), successively route each current position of an
exceptional input into $v^{-1}\{p\}$ and apply $v$. Let $s$
be the resulting word of length at most $h(\Delta+|v|)$.
Distinct points of $Z=Es$ stay separate from all other
points of $Y=Xs=Qas$ through the shorter horizon by [(AG1)](thm-pair-fans.md).
The same holds after an extra $|t|$ letters, taking $t$ empty
when $|F|\le j$. Thus every test on $Y$ through the shorter
horizon has at most $j$ hits on $Z$, since the hits go to
$Ft$ after appending $t$. The other points of $Y$ have
mass at least $1-o(1)$ in $yM_s$. There are at most
$2(M+1)$ of them in any such test by (AG8). Their masses
are uniformly within $o(1)$ of integers. Indeed each point
of $Y$ receives bounded total mass by routing it to $F$
in at most $\Delta$ letters, hence at most $2(M+1)$
contributions from $X\setminus E$.

First $c$ is within $o(1)$ of a positive integer $m$. If
$Z$ is empty, use the empty test word. Otherwise put $P=v^{-1}\{p\}$.
It is proper, since a reset $v$ followed by a route outside
$F$ contradicts (AG8). Through length $n$ each inverse of
$P$ contains at most one point of $Z$, by independence
after appending $v$. The [incidence lemma](lem-incidence.md) applied to
$\mathbf1_Z$ on $Z$ gives a word $r$ of length at most $n$ with
$Zr\cap P=\varnothing$. Thus $Zrv\cup\{p\}$ is independent
through $\lfloor B/4\rfloor$ by [(AG1)](thm-pair-fans.md). Apply [Theorem LXIX](thm-select-one.md)
to this set with $A=F$, image $Y=Qas$ and horizon
$\lfloor B/4\rfloor$, selecting $p$. Indeed (AG9) and
$D(k,h)=O_k(h^k)$ give [(AG5)](thm-select-one.md) also with $d=as$. The
resulting word after $rv$ misses $Z$ on the test of $F$.
In both cases (AG8) gives the assertion about $m$.

For each point of $Z$ separately, use [Theorem LXIX](thm-select-one.md) on $Z$
itself with the same $Y$ to select that point. By (AG8)
its mass in $yM_s$ must be within uniform $o(1)$ of an
integer, by subtracting the other contributions from the
test value. This proves the estimate on all of $Y$. Round
every mass there to a nearest integer. Each test through
length $n$ reads at most $k$ such entries, so its new sum
equals $m$ exactly. Divide by $m$ and apply the incidence
lemma. $\square$
