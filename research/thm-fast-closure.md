---
id: T-FAST-CLOSURE
status: proved
statement: "Let P=⌈n^(5/4)⌉. If all Au with |u|≤P have size |A|−o(n)∼bn and fast degree at time t+P at most (h+o(1))n, the union of fast pairs at time t in all Aw has size ≤((1−b+q)²/2+o(1))n², q=√(bh) for h≤b/16 and 2h+b/8 otherwise, q<b."
requires: [L-SKEW-RECOVERY]
---

# A finite-time closure bound

[Route](main-reset.md) · Uses [L-SKEW-RECOVERY](lem-skew-recovery.md)

<a id="global-skew-closure"></a>

Consider a sequence of automata. Fix $P=\lceil n^{5/4}\rceil$, a set
$A$ of size $(b_0+o(1))n$ and a time $t$ which may depend on $n$.
Suppose every $Y=Au$ with $|u|\le P$ satisfies
$$
       |Y|=|A|-o(n),\qquad
       \Delta(E_{t+P}[Y])\le(h+o(1))n                               \tag{S3}
$$
uniformly. Write $q=q(b_0,h)$, and assume $q<b_0$.

**Theorem 3.** The number of edges of $E_t$ lying in at least one
$Aw$, over words of arbitrary length, is at most
$$
                   \left(\frac{(1-b_0+q)^2}2+o(1)\right)n^2.          \tag{S4}
$$

*Proof.* Fix $\epsilon>0$ with $q+4\epsilon<b_0$. Use
$d=\lfloor(b_0-q-4\epsilon)n\rfloor$ and
$D=\lfloor(b_0-q-2\epsilon)n\rfloor$.
Every short image has minimum degree at least $D+\epsilon n$ in
$G_{t+P}$ for large $n$, since $q\ge h$. By Lemma 2, on each such
image the forms of $G_{t+P}$ span all its pair forms in dimension $d$.

We give the closure argument with the two separate thresholds.
At stage $i$, $0\le i\le P$, close a set $X$ by adding a vertex $y$
whenever some $|u|\le i$ has
$$
        |\{p\in A:pu\in X\cap N_{G_{t+P-i}}(y)\}|\ge D .
$$
Iterate to stability and write $C_i(X)$ for the resulting least closed
superset. The rule is monotone both in $X$ and in $i$.
Every added vertex has at least $d$ distinct earlier neighbours in $G_t$
by (S3). Also $C_i(X)a\subseteq C_{i+1}(Xa)$ for each letter $a$ and
$i<P$. Indeed every witnessing edge stays an edge after $a$ when the
time threshold decreases by one, and the same inputs witness the rule
with $ua$.

Partition the short images into boundedly many classes so that two in
one class satisfy
$\|B({\bf1}_X-{\bf1}_Y)\|_1\le \epsilon^2 n^2/8$,
where $B$ is the adjacency matrix of $G_{t+P}$. To see this, truncate
the spectral decomposition to eigenvalues of modulus at least
$\xi n$, $\xi=\epsilon^2/64$. The retained rank is at most $\xi^{-2}$
by the squared Frobenius norm. Cover the retained images of the
indicator columns, of norm at most $n^{3/2}$, by balls of radius
$\xi n^{3/2}$ in this space. Two in one ball have full images at
distance at most $4\xi n^{3/2}$ in Euclidean norm, as required.

If $X,Y$ in the same class both occur by length $i$, every vertex of
$Y$ except at most $\epsilon n/8$ has at least $D$ neighbours in $X$.
These vertices enter $C_i(X)$ using the word for $X$. Each remaining
vertex has at least $D$ neighbours among those just covered, using
the word for $Y$. Thus $C_i(X)=C_i(Y)$ by symmetry.
Track one earliest image per class, with closure empty before its
first appearance. Each sequence of closures grows at most $n$ times.
Since $P/n\to\infty$, at some step $i\to i+1$ they all stay fixed.
Their nonempty members at that step contain $A$ in one of them,
and each letter sends each member into a member by the shift inclusion
and the equality within classes. Consequently every $Aw$ lies in such
a closure.

On a set of at least $d$ points, vanishing of all pair forms means
$v_p=M z_p$ for one symmetric matrix $M$. Indeed, the values on a
basis define $M$, the pair constraints there give symmetry, and the
constraints against the basis then force each remaining value.
The same argument extends the formula to a new point with $d$
earlier neighbours. For a vector annihilated by all $G_t$ forms,
Lemma 2 gives this formula on each starting image and the rule extends
it to that closure. Thus every pair in the closure has its form in the
span of the $G_t$ forms. Each such pair from $E_t$ gives an independent
relation by its own coordinate. The full relation space has dimension
$\binom{n-d}2$. Divide by $n^2$ and let $\epsilon\downarrow0$.
$\square$
