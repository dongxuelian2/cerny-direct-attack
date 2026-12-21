---
id: T-MIXING-COEFFICIENT
status: computer-assisted
statement: "Over arbitrary finite alphabets, complete synchronizing DFAs satisfy limsup R_n/n³≤5786025327509/48000000000000<0.121."
requires: [T-SKEW-COEFFICIENT, L-ROOTED-THINNING]
---

# A uniform cubic coefficient from the two profiles

[Route](main-reset.md) · Uses [T-SKEW-COEFFICIENT](thm-skew-coefficient.md), [L-ROOTED-THINNING](lem-rooted-thinning.md)

<a id="global-mixing-coefficient"></a>

**Theorem 10.** For arbitrary finite alphabets,
$$
  \limsup_{n\to\infty}\frac{R_n}{n^3}
       \le\frac{5786025327509}{48000000000000}<\frac{121}{1000}.
                                                                        \tag{M8}
$$

*Proof.* Use the strongly connected reduction, subsequence extraction
and gap integration in Theorem 5. We can take $m>0$. Split the integral
at $s=m/2$. The part at higher ranks is bounded by
$$
 k(m/2-F_c(T-k))_+ .                                                  \tag{M9}
$$
Indeed it has height at most $k$ by (S6). The rank density
$m-F_c(T-k)$ can be reached up to arbitrarily small errors at cost
$O(n^2)$ by (M7), or by $v$ when $T\le k$. The sum of all gaps
at higher ranks is consequently negligible at cubic scale.

For $c\le1/2$ we can also bound the higher-rank part by
$$
       kc/2+\max_{0\le x\le 1/2-c}(1/2-c-x)\min(k,x).               \tag{M10}
$$
Indeed integrate $k$ from $m/2$ to $1/2$. For ranks above $1/2$ use
the first gap larger than $n$ in the prefix argument of Theorem 5.
If its defect is $\rho$, take a further subsequence with
$(\rho-C)/n\to x$. All earlier gaps after $C$ cost $O(n^2)$ in total.
Every later gap in this prefix is at most $\lambda_\rho+n\le(x+o(1))n^2$
and also bounded asymptotically by $kn^2$ by (S6).
An empty prefix or one with all gaps at most $n$ contributes zero.
The maximum is at $x=\min(k,(1/2-c)/2)$.

At lower ranks use $r=1-2s/m\in[0,1]$. The Jacobian is $m/2$.
By (S6) the integrand before this factor is at most
$$
 G(c,r)=\min\left(
 \frac{c+mr-c(m(1-r)-c)_+}2,\
 \frac12(c+m\min(1,q(1,r)))^2\right).
$$
It is nondecreasing in $r$ and $c$. For the first expression use
$c^2+(1-c^2)r/2$ on the region where the positive part is active.
Additionally cap the integrand by $T$ for $r<1/3$.
If $jk<T$, also cap it by $jk$ wherever $m(1-r)/2>B_j$,
by (M7). Endpoints of intervals have zero measure.

**Finite arithmetic.** The [integer check](../scripts/direct_attack/check_mixing_bound.py)
uses $2000$ equal intervals $[C,D]$ for $c\in[0,1]$ and $500$
equal intervals $[a,b]$ for $T\in[0,1/2]$. The following upper
enclosures cover each closed rectangle.

1. Put $M=1-C$ and round $K=D^2/2$ up. Bound (M9) using $K,M$
   and the lower estimate for $F_c(T-k)$ at $a-K$. In (M5)
   substitute $D$ for $c$ and $M$ for $m$ and round down.
   These substitutions give lower bounds since $Q_m(z)$ is
   nondecreasing in $z$ and nonincreasing in $m$. When $D\le1/2$,
   take the minimum with (M10) using $KD/2$ and length $1/2-C$
   in its maximum, with price $K$.
2. Use $2400$ equal intervals for $r$ and sum the right endpoint
   values of $G(D,r)$ rounded up, with prefactor $M/2$.
   Apply the cap $b$ on the first $800$ intervals.
3. For $D\le1/20$ set $j=\min(120,\lfloor0.63/D\rfloor)$.
   When $jK<a$, use (M6) with $M$ in place of $m$ and a lower
   degree estimate at $a-jK$ as in step 1. Round each removal down.
   This gives an upper bound $B$ on $B_j$, since $P_m(b',f)$
   is nonincreasing in $m$ for fixed $b',f$ and the update is
   nondecreasing in $b'$. Cap by $jK$ on the first $800$ intervals
   whose right endpoints satisfy $(1-D)(1-r)/2>B$.

All directed roundings use units of $1/12000000$ and integer
square roots. The sums and final products use exact integers.
The largest upper endpoint sum, including the higher-rank part, is
$83318764716129600/691200000000000000$, attained by the rectangle
with lower endpoints $C=0.493$ and $a=0.274$. This proves (M8).
The rectangle identifies the largest enclosure in this calculation.
Its attainability by automata is a separate question. $\square$
