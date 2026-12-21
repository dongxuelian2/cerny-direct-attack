---
id: R-MIDDLE-DENSITY
status: proved
statement: "For m/3<α≤m/2, ρ=(3α−m)/m, regular h and subcubic word image Y⊆A, liminf e(Y,Y)/n²≥ρ²f(h)² and liminf Δ(H_h[Y])/n≥ρ f(h)²/m."
requires: [T-KERNEL-TAIL, P-PRUNE-NEIGHBOURS, T-STABLE-MIXING]
---

# Middle-density internal degrees and gap bounds

[Route](main-kernel.md) · Uses [T-KERNEL-TAIL](thm-kernel-tail.md), [P-PRUNE-NEIGHBOURS](prop-prune-neighbours.md), [T-STABLE-MIXING](thm-stable-mixing.md)

Here $\rho=(3\alpha-m)/m$ and $w=2\rho$. At each regular time $h$
write $f=f(h)$. For every subcubic word image $Y\subseteq A$,
$$
 \liminf\frac{e(Y,Y)}{n^2}\ge\rho^2 f^2,\qquad
 \liminf\frac{\Delta(H_h[Y])}{n}\ge\frac{\rho f^2}{m}.                \tag{T13}
$$
Indeed put $W=W_{m/2}(Y)$. Successive applications of [(T12)](thm-kernel-tail.md) give
$e(Y,Y)\ge 2\rho e(W,Y)-o(n^2)$ and
$e(W,Y)\ge 2\rho e(W,W_{m/2}(W))-o(n^2)$. The last two half-sized
sets have at least $(f^2/4-o(1))n^2$ ordered incidences by [(M2)](thm-stable-mixing.md)
with $p=f/2$. Also if the normalized maximum degree on $Y$ tends
to $D$, then all but $o(n)$ points of $W$ have $d_Y\le D+\epsilon$
for any fixed $\epsilon>0$. Indeed use [(T11)](thm-kernel-tail.md) just above $D$, where
the tail on $Y$ vanishes. Thus $e(W,Y)/n^2\le mD/2+o(1)$, proving
the second assertion along a minimizing subsequence.

For $Y=Qz$ of limiting density $b<2\alpha$ with $|z|/n^2\to l$,
[(T7)](prop-prune-neighbours.md) improves to
$$
        D_*\le l+J_c\left(\min\left\{m-2\alpha,\
                           \frac{b-\alpha}{\rho}\right\}\right).
                                                                         \tag{T14}
$$
To see this, take regular $0<h<D_*-l$ with $f>0$. Pass to limiting
distributions for $d_Y$. Let $x_0$ be the mass at zero on $A$.
By [(T4)](prop-prune-neighbours.md), the mass at zero on $Y$ is at least $2\alpha-b>0$,
since the sum of $d_Y$ on $C_Y$ is $o(n)$. Thus $x_0>0$ and
[(T11)](thm-kernel-tail.md), at continuity levels tending down to zero, gives
$$
                 2(b-\alpha)\ge 2\rho(m/2-x_0)_+ .
$$
Take $Z$ of density $x_0$ with $e(Z,Y)=o(n^2)$ by choosing a
threshold tending to zero slowly. By [(T12)](thm-kernel-tail.md),
$e(Z,W_{m/2}(Z))=o(n^2)$. Now [(M2)](thm-stable-mixing.md) with $p\downarrow0$ gives
$x_0+m/2+f\le m$. Therefore $f\le(b-\alpha)/\rho$.
Combine with [(T5)](prop-prune-neighbours.md) and [(T2)](lem-tuple-gaps.md), also valid for the required upper
bound on $h$ if $f=0$, and take $h\uparrow D_*-l$.
