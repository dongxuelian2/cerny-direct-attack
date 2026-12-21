---
id: T-TWO-TIME-INTEGRAL
status: proved
statement: "At continuity points x,ℓ,x+ℓ>0 put b=1−d(x), d₀=d(ℓ), e=d(x+ℓ)−d₀, r(t)=(ω(t)−b/2)₊. If 0<η<b, q=q(1−d₀,e+η)<1−d₀ and U≥(d₀+q)²/2 then 2r(t+x)≤(j−1)(r(t)−r(t+x))+b(1−η/b)^j for fixed j≥2 and a.e. t>U+ℓ."
requires: [T-FAST-CLOSURE, T-COMPRESSION-PROFILE, T-SKEW-COEFFICIENT]
---

# An integral comparison between two quadratic time budgets

[Route](main-kernel.md) · Uses [T-FAST-CLOSURE](thm-fast-closure.md), [T-COMPRESSION-PROFILE](thm-compression-profile.md), [T-SKEW-COEFFICIENT](thm-skew-coefficient.md)

<a id="global-two-times"></a>

Write $\omega(t)$ for the monotone subsequential limit of
$\omega(G_{\lfloor tn^2\rfloor})/n$ on the whole state set, using
continuity points as in [(S5)](thm-compression-profile.md). Set it to zero for $t>1/2$ by the
pair bound. For $k<t<1/2$ we have $\omega(t)\le1/2-t$ by applying
[(S6)](thm-compression-profile.md) to maximum cliques. Use $x,\ell>0$ with $x,\ell,x+\ell$
continuity points of $d$. Write
$$
 a=d(x),\quad b=1-a,\quad d_0=d(\ell),\quad
 e=d(x+\ell)-d_0,\quad r(t)=(\omega(t)-b/2)_+ .
$$

**Theorem XVI.** Suppose $0<\eta<b$, $q=q(1-d_0,e+\eta)<1-d_0$
with $q$ from [(S2)](thm-fast-closure.md), and $U\ge(d_0+q)^2/2$. Put $T=U+\ell+x$.
For each fixed integer $j\ge2$ and almost every $t>U+\ell$,
$$
     2r(t+x)\le(j-1)(r(t)-r(t+x))+b(1-\eta/b)^j.                      \tag{W1}
$$
In particular
$$
 \begin{split}
 \int_T^\infty r(t)\,dt\ \le\ \mathcal E
    &=\tfrac12(j-1)x(a/2-U-\ell)_+\\
    &\qquad +\tfrac12 b(1-\eta/b)^j(a/2-T)_+ .
 \end{split}                                                         \tag{W2}
$$

*Proof.* Choose words $z_x,z_\ell$ of minimum rank in the respective
time budgets and put $X=Qz_x$, $Y=Qz_\ell$. Take $t,t+x$ regular
for $\omega$, and assume $r(t+x)>0$. Fix $U<u<t-\ell$. A maximum
clique at time $\lfloor(t+x)n^2\rfloor+n$ maps under $z_\ell$
to a set in $Y$ with at least two points and compression time
exceeding $un^2$ for large $n$. Put $P=\lceil n^{5/4}\rceil$.
All $Yw$, $|w|\le P$, have size $(1-d_0+o(1))n$ uniformly.
On some such image the maximum degree in
$E_{\lfloor un^2\rfloor+P}$ exceeds $(e+\eta)n$ for all large $n$.
Otherwise along a subsequence [Theorem 3](thm-fast-closure.md) bounds the number of fast
pairs in all images of $Y$ by $(U+o(1))n^2$. The last
$\lfloor un^2\rfloor$ distinct pairs on a shortest merger of the
preceding slow pair in $Y$ contradict this.

For any prescribed $p\in X$ choose a route $v_p$ of length $<n$
to a preimage of the high-degree vertex under $z_\ell w$.
Then $Xv_pz_\ell w$ misses at most $(e+o(1))n$ points of $Yw$,
by continuity at $x+\ell$. Lifting the neighbours that it hits
shows that each point of $X$ has at least $(\eta-o(1))n$ fast
neighbours at time $\lfloor tn^2\rfloor$.

Let $C$ be the maximum clique at the shifted time used above.
For each $p\in X$ some translate $Cvz_x$, $|v|<n$, contains
$p$ by routing a fixed member of $C$. All these translates are
cliques on $X$ at time $\lfloor tn^2\rfloor$, of size
$(\omega(t+x)+o(1))n$. Choose one per $p$, and sample $j$ of them
independently using uniform points $p$. Hajnal's inequality from
[(S5)](thm-compression-profile.md), with union size at most $|X|$, gives intersection size at
least
$$
       \big(2\omega(t+x)-b-(j-1)(\omega(t)-\omega(t+x))-o(1)\big)n .
$$
For a fixed vertex to be in one sampled clique, the sampled point
must belong to its closed slow neighbourhood in $X$. Hence the
expected intersection size is at most
$(b(1-\eta/b)^j+o(1))n$. This proves (W1), also immediate if
$r(t+x)=0$.

Since $U\ge k$, on $t>U+\ell$ we have $r(t)\le(a/2-t)_+$
almost everywhere. Integrate (W1) from $U+\ell$ to $a/2-x$ if
this interval has positive length. The integral of the difference
on the right is at most $x(a/2-U-\ell)_+$. This proves (W2).
$\square$

Here is the precise way to charge (W2) against the rank integral.
For $s_0\in[b/2,m/2]$ the normalized cost from the gaps of
[Theorem 5](thm-skew-coefficient.md) on $[0,s_0]$ has limsup at most
$$
       \int_0^{s_0}(1/2-s)\,ds
       -\tfrac12\left((a/2-T)_+^2-(1/2-s_0-T)_+^2\right)
       +\mathcal E .                                                 \tag{W3}
$$
Indeed truncate the heights at $T$ on $[b/2,s_0]$. The linear
bound of [(S6)](thm-compression-profile.md) and reverse Fatou give the first two terms.
At height $t>T$, every gap above $t$ requires a clique at time
$\lfloor tn^2\rfloor$ as large as the upper rank of the gap.
Thus the total horizontal length above $t$ on the truncated
interval has limsup at most $r(t)$ almost everywhere. Integrating
in $t$ gives the final term by (W2). This argument works also
when the gaps above $\alpha$ have been set to zero.
