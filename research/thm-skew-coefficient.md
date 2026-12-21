---
id: T-SKEW-COEFFICIENT
status: proved
statement: "For complete synchronizing DFAs over any finite alphabet, the maximum reset threshold R_n satisfies limsup R_n/n³<0.12499."
requires: [T-COMPRESSION-PROFILE]
---

# An explicit uniform bound

[Route](main-reset.md) · Uses [T-COMPRESSION-PROFILE](thm-compression-profile.md)

<a id="global-skew-explicit"></a>

**Theorem 5.** For the maximum reset threshold $R_n$ over complete
synchronizing automata with $n$ states and any finite alphabet,
$$
              \limsup_{n\to\infty}R_n/n^3<0.12499 .                  \tag{S7}
$$

*Proof.* Strong connectivity suffices. Indeed there is a unique sink
component, since a reset state is reachable from every state. Send
the current image into that component in at most $n(n-1)$ steps by
routing one outside state at a time, then reset the component. A
positive limiting cubic ratio requires the component size to tend
to infinity. Suppose there is a strongly connected sequence with
limiting ratio at least $0.12499$, and extract the profiles in (S6).

**Summation.** Let $\lambda_i$ be the minimum length to reach defect
at least $i$, and $\Delta_i=\lambda_{i+1}-\lambda_i$ for $i\le n-2$.
A positive gap forces every minimizer at $i$ to have rank $n-i$
exactly and the gap is at most the compression time of its image.
Put $C=n-|A|$ for the subquadratic word chosen above.
Since $\lambda_C=o(n^2)$ and all gaps are at most $\binom n2$,
we have $m>0$. We may integrate the upper bounds in (S6) on $[0,m]$.
Indeed put $\Delta_i/n^2$ on $((n-i-1)/n,(n-i)/n]$ for $i\ge C$
and zero elsewhere. The integral is $(R-\lambda_C)/n^3$ and bounded
reverse Fatou applies. The same reasoning applies to any truncated
sum and to bounds valid along further subsequences.

Integration of $g_c$ gives [Gu's estimate](https://doi.org/10.5281/zenodo.25196201)
$$
 I(c)=\frac{1-c^2}8-\frac{c(1-2c)_+^2}8+\frac{c^2(1-c)}4,
 \qquad
 8I(c)-1=\begin{cases}
 -c(1-2c)(1-3c)&c\le 1/2,\\
 c^2(1-2c)&c\ge 1/2 .
 \end{cases}
$$
On $[0.0001,0.3]$ the product $c(1-2c)(1-3c)$ has concave
logarithm and both endpoint values exceed $0.00008$. Also
$I(c)<0.12499$ for $c\ge0.7$.

For $0.3\le c<1/2$ bound the cost of reaching defect
$H=\lfloor n/2\rfloor$ by Shitov's argument. If all gaps from $C$
to $H-1$ are at most $n$, this cost is $O(n^2)$. Otherwise let $\rho$
be the first index there with $\Delta_\rho>n$. An image $X$ of a
minimizer at $\rho$ is injective under each word of length at most
$n$, and $\lambda_\rho\le o(n^2)+n(\rho-C)$. At a positive gap
$\Delta_i$ for $\rho\le i<H$, a minimizer has a singleton fibre
$\{q\}$ since its rank exceeds $n/2$. Some word of length at most
$n-1$ sends $X$ away from $q$, by the linear span argument in (S5)
and injectivity. Prepending the word for $X$ and this avoiding word
to the minimizer gives $\Delta_i\le\lambda_\rho+n$. Hence
$$
 \lambda_H\le n(H-\rho)(\rho-C)+o(n^3)
 \le (\tfrac14(1/2-c)^2+o(1))n^3.
$$
Adding $\int_0^{1/2}g_c(s)\,ds$ to this coefficient gives
$1/8+(1/2-c)(c^2-2c+1/2)/4\le1/8$.
On $[1/2,0.7]$ use $I(c)\le1/8$.

Over the entire range $0.3\le c\le0.7$ the strip
$m/2-0.005<s<m/2$ is in the integrated part. Here $m-2s<0.01\le m/16$,
so $q<0.084$. On this strip $g_c(s)\ge\min(c^2,c/2)$ and
$$
 \min(c^2,c/2)-(c+0.084)^2/2>0.016,
$$
by monotonicity up to $1/2$ and concavity thereafter. The second
bound in (S6) therefore saves at least $0.00008$ on integration.

**Consequences of near equality at small defect.** We are left with
$0\le c<0.0001$. For every fixed $0.24\le s\le0.494$, eventually
there is a set $S$ of size $\lceil sn\rceil$ with
$$
        \tau(S)>T(s)n^2,\qquad T(s)=1/2-s-0.005 .                    \tag{S8}
$$
Otherwise along a subsequence every larger set also compresses
by that time. Integrating $1/2-s$ below $m/2$ and $c^2/2$ above it
gives at most $1/8+c^2/4$. The extra bound on $[s,s+0.005]$ saves
a triangle of area $0.005^2/2>0.00001+c^2/4$, impossible.
By (S6) applied to maximum cliques and by (S8) at $s=0.494$,
$$
 \limsup_n\omega(G_{\lfloor tn^2\rfloor})/n\le1/2-t
      \quad(c^2/2<t<1/2),\qquad
 d(t)\le0.506\quad(0<t<0.001).                                       \tag{S9}
$$

**An initial increase.** Choose $\ell_0\in(9.5\cdot10^{-9},10^{-8})$
so that $\ell_i=2.01^i\ell_0$, $0\le i\le9$, are continuity points of
$d$, and put $d_i=d(\ell_i)$. We show $d_0\ge0.090$.

In $A=Qv$ extract the monotone profile $f(t)$ of the maximum degree
of $E_{\lfloor tn^2\rfloor}[A]$ divided by $n$. At continuity points
the minimum degree has the same limit. Indeed every point can be
sent to the maximizing vertex by a return of length at most $n+|v|$
missing $o(n)$ points of $A$. Lifting its neighbours costs that
additional length, so compare with the maximum at the correspondingly
earlier time. Choose a continuity point $k\in(6\cdot10^{-9},8\cdot10^{-9})$.
Then $f(k)>0$. Otherwise any $k'$ strictly between $c^2/2$ and $k$
satisfies (S3) at time $\lfloor k'n^2\rfloor$ with $h=0$, by lifting
from $Au$ back to $A$ along $u$. Theorem 3 and the last distinct
pairs for $Sv$ from (S8) at $s=0.4$ would give $k'\le c^2/2$.

Let $B=Sv$ for this $S$. Then $|B|/n\to0.4$ and $B$ is independent
at every fixed normalized time below $0.095$ for large $n$.
The neighbours $W$ of $B$ in $E_{\lfloor kn^2\rfloor}[A]$ lie outside
$B$ and number at least $(0.4-o(1))n$, by counting the incident
edges using the common degree limit $f(k)>0$.
Choose $t\in(0.092,0.094)$ with $t,t-2k$ continuity points and
$f(t)-f(t-2k)<0.001$. The integral of the difference over this
interval is at most $2k$ by monotonicity. The distinct pairs at
the end of a shortest compression give
$$
  f(t)\ge \frac{2t-(1-m^2)}m>0.183 ,
$$
by discarding all pairs outside the complete graph on $A$.

For each $y\in W$, choose $x\in B$ and a word $u$ of length at most
$kn^2$ merging them. The map $uv$ sends $A$ into $A$ missing at
most $(d_0-c+o(1))n$ points, by the length of $vuv$. Lift the
neighbours of the common output at time $\lfloor(t-2k)n^2\rfloor$.
They give at least $(f(t-2k)-d_0+c-o(1))n$ common neighbours of
$x,y$ at time $\lfloor tn^2\rfloor$, all outside $B$.
Thus each $y\in W$ has at most $(a+o(1))n$ neighbours in $B$ there,
where $a=f(t)-f(t-2k)+d_0-c$. Counting all edges incident to $B$
at that time gives, when $a\le f(t)$,
$$
            0.4 f(t)\le0.4a+(m-0.8)f(t).
$$
Consequently $a\ge(3-m/0.4)f(t)\ge f(t)/2$ in either case.
This proves $d_0>0.0905$.

**Nine further increases.** Use the following rational constants.
In row $i$, assume $a_i\le d_i\le0.506$. We prove
$d_{i+1}-d_i>e_0$. Here $a_{i+1}=a_i+e_0$ and $a_9=0.524$.

| $i$ | $a_i$ | $e_0$ | $\xi$ | $w$ | $j$ | $\eta$ |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0.090 | 0.028 | 0.001 | 0.001 | 1500 | 0.006 |
| 1 | 0.118 | 0.038 | 0.001 | 0.001 | 1500 | 0.006 |
| 2 | 0.156 | 0.049 | 0.001 | 0.001 | 1500 | 0.006 |
| 3 | 0.205 | 0.054 | 0.001 | 0.001 | 1500 | 0.006 |
| 4 | 0.259 | 0.056 | 0.002 | 0.002 | 1100 | 0.007 |
| 5 | 0.315 | 0.056 | 0.002 | 0.002 | 1100 | 0.007 |
| 6 | 0.371 | 0.055 | 0.003 | 0.003 | 900 | 0.008 |
| 7 | 0.426 | 0.053 | 0.003 | 0.003 | 900 | 0.008 |
| 8 | 0.479 | 0.045 | 0.006 | 0.004 | 500 | 0.012 |

Put $d=d_i$, $\ell=\ell_i$, $b=1-d$, $e=d_{i+1}-d$,
$L=10^{-8}\cdot2.01^i$ and $h=e_0+\eta$.
The table satisfies
$$
\begin{aligned}
 &2\xi-(j-1)\frac{L(w+0.005+5L)}{w-L}>(1-\eta)^j,\\
 &d/2-\xi-0.005-w-4L>
          \tfrac12(d+(1-d)/8+2h)^2 .                              \tag{S10}
\end{aligned}
$$
For the second inequality the difference is concave in $d$,
so it suffices to substitute $a_i$ and $0.506$.
We have $\ell<L<w$, $2h+b/8<b$ and $s=b/2+\xi\in[0.24,0.494]$.
The [rational check](../scripts/direct_attack/check_skew_reset_bound.py)
verifies these comparisons by integer arithmetic.

Take a word $z$ of length at most $\ell n^2$ attaining the largest
defect by that time and put $X=Qz$. For all $|u|\le P$,
$Y=Xu$ has size $(b+o(1))n$ uniformly, by continuity at $\ell$.
Use (S8) at $s$, write $T=T(s)$ and put $t=T-w-4\ell>0$.
Suppose $e\le e_0$. We claim
$$
  h_*=\limsup_n\ \max_{|u|\le P}
          \Delta(E_{\lfloor tn^2\rfloor+P}[Xu])/n\le e+\eta .
$$
Otherwise on a subsequence choose a maximizing $y\in Xu$.
From each $p\in X$ route to a preimage of $y$ under $zu$ in at
most $n-1$ steps and append $zu$. This sends $X$ into $Y$ missing
at most $(e+o(1))n$ points because the total length including the
first $z$ is below $2.01\ell n^2$. Lifting the hit neighbours gives
closed degrees at most $(b-h_*+e+o(1))n$ in every
$G_{\lfloor\theta n^2\rfloor}[X]$ for $\theta\ge t+2\ell$.

Partition $[t+2\ell,T-2\ell]$ into $\lceil w/\ell\rceil-1$
equal intervals, each of length strictly above $\ell$.
The normalized clique number on $X$ starts at most
$s+0.005+w+2\ell+o(1)$ by (S9) and ends at least $s$ by $Sz$.
Thus on some interval $[\theta_1,\theta_2]$ it drops by at most
$\delta+o(1)$, where
$$
 \delta=\frac{\ell(w+0.005+5\ell)}{w-\ell}.
$$
A maximum clique at $\theta_2$ has size $k\ge sn$, and all its
translates by words $rz$ with $|r|\le n-1$ are cliques of size
$k$ at $\theta_1$. These translates cover $X$ by routing.
For each $p\in X$ choose one containing $p$ and independently draw
$j$ such cliques using uniform $p$. By Hajnal's inequality in (S5)
their intersection has size at least
$(2\xi-(j-1)\delta-o(1))n$ for every draw.
For any vertex to be in a drawn clique, $p$ must belong to its
closed neighbourhood. Thus the expected intersection size is at
most $(b(1-\eta/b)^j+o(1))n\le((1-\eta)^j+o(1))n$.
This contradicts the first inequality in (S10), proving the claim.

The hypotheses of Theorem 3 now hold for $X$ with parameters $b,h$
at time $\lfloor tn^2\rfloor$, since $q(b,h)\le 2h+b/8<b$.
Also $\tau(Sz)>(T-\ell)n^2>tn^2$. Counting the last distinct pairs
as in (S6) gives
$$
      t\le\tfrac12(d+q(b,h))^2\le\tfrac12(d+b/8+2h)^2 ,
$$
contrary to the second inequality in (S10). This proves the row.
Induction gives $d_9>0.524$, whereas $\ell_9<0.001$ implies
$d_9\le0.506$ by (S9). This proves (S7). $\square$
