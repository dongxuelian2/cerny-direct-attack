---
id: L-KERNEL-AVERAGING
status: proved
statement: "For U⊆A at regular h, d_U(x)=|N_{H_h}(x)∩U|/n and continuous real φ on [0,1], a law on products g of returns of total length o(n²) satisfies ‖E φ(d_{Ug})−avg_A φ(d_U)‖₂=o(1) in uniform probability on A."
requires: [T-STABLE-MIXING]
---

# Averaging the positions of small kernel cells

[Route](main-kernel.md) · Uses [T-STABLE-MIXING](thm-stable-mixing.md)

<a id="global-kernel-averaging"></a>

The following averaging argument works on a stable image at a
regular time $h$. Use $H=H_h$, $f=f(h)$, and for $U\subseteq A$ put
$$
          d_U(x)=\frac1n\sum_{y\in U}H(x,y).
$$
All Hilbert space norms and averages on $A$ and its powers in the
next lemma use uniform **probability** measures. Densities of sets
and degrees elsewhere continue to use $n$ as divisor.

**Lemma VI.** Given $U\subseteq A$ and a fixed continuous real
function $\phi$ on $[0,1]$, there are probability laws on products
$g$ of returns of total length $o(n^2)$ such that
$$
 \left\|\mathbb E_g\phi(d_{Ug})-
           \operatorname{avg}_{x\in A}\phi(d_U(x))\right\|_2=o(1).
                                                                         \tag{T10}
$$

*Proof.* Write $\mathcal R$ for the returns $uv$, $|u|<n$. By [(M1)](thm-stable-mixing.md)
and the $o(n)$ lost points, for every $a\in\mathcal R$,
$$
                  d_{Ua}(xa)=d_U(x)+o(1)
$$
uniformly in $x,U,a$. This holds for products of length $o(n^2)$
in original letters by the same lifting argument. Choose
$L_n\to\infty$ with $L_n(n+|v|)=o(n^2)$. For $i=0,\ldots,L_n$,
minimize the squared norm over the convex hull of the functions
$\phi(d_{Ug})$ for products of at most $i$ returns. These minima
decrease from a bounded value. Choose $i<L_n$ where the decrease
is $o(1)$, and let $F$ attain the minimum at $i$.

Appending a fixed $a\in\mathcal R$ to each product in the average
for $F$ gives $F_a$ in the next hull with $F_a(xa)=F(x)+o(1)$
uniformly, by uniform continuity. The functions are bounded and $a$
misses $o(n)$ points, so $\|F_a\|_2^2=\|F\|_2^2+o(1)$. Apply the
next minimum to the midpoint of $F,F_a$. The parallelogram identity
gives $\|F-F_a\|_2=o(1)$ uniformly in $a$. In particular, with
$W=F-\operatorname{avg} F$,
$$
                       \|W(\cdot\, a)-W\|_2=o(1).
$$

For fixed $r\ge1$ take the averaging operator $K_r$ from functions
on $A^r$ to functions on $A$ with kernel
$\prod_{i=1}^r H(x,y_i)$. The kernel of $K_rK_r^*$ is
$$
           L_r(x,z)=
            \left(\operatorname{avg}_{y\in A}H(x,y)H(z,y)\right)^r .
$$
By [(M1)](thm-stable-mixing.md), $L_r(xa,za)=L_r(x,z)+o(1)$ uniformly. Replacing the average
over $z$ by one over $za$ costs $o(1)$ for bounded functions.
The preceding $L^2$ estimate now gives
$$
      (K_rK_r^*W)(xa)=(K_rK_r^*W)(x)+o(1)
$$
uniformly in $x,a$. Every $x$ can be sent to every point by a
single return. Hence the oscillation of this function is $o(1)$.
Pairing with the mean-zero $W$ gives $\|K_r^*W\|_2^2=o(1)$.

For an arbitrary fixed $\eta>0$ approximate $\phi$ uniformly within
$\eta$ by a polynomial. Each monomial $d_{Ug}^r$ is $K_r$ applied
to $(|A|/n)^r\mathbf1_{(Ug)^r}$, a function bounded by one.
Averaging and pairing with $W$ gives
$\|W\|_2^2=\langle W,F\rangle\le\eta\|W\|_2+o(1)$.
Let $\eta$ tend to zero. The average of $F$ differs from the average
of $\phi(d_U)$ by $o(1)$ by the uniform estimate for products.
This proves (T10). $\square$
