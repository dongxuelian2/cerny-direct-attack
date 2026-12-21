---
id: P-COLUMN-ELIMINATION
status: proved
statement: "Assume the distinct inverses w⁻¹F through B are a nonempty-set antichain, |Qv∩F|=1 and |v|≤B. On X=Qz at h≥n with h+|z|≤B every real certificate has size ≥3+2J and contains ≥1+J mutually non-coincident points, J=⌊(B−|z|−h)/(|v|+n−1)⌋."
requires: [L-INCIDENCE]
---

# Eliminating intersecting columns by one prefix

[Route](main-incidence.md) · Uses [L-INCIDENCE](lem-incidence.md)

<a id="global-inverse-elimination"></a>

Call $v$ a selector for $F$ if $Qv\cap F=\{p\}$ for some $p$.
The word $v$ may depend on $F$. Set $\ell=|v|$ and $b=\ell+n-1$.
Suppose all $w^{-1}F$, $|w|\le B$, are nonempty and their distinct
values form an antichain, with $\ell\le B$. Put $P=v^{-1}F$.
In particular $P$ is precisely the fibre of $v$ over $p$.

**Proposition II.** For $X=Qz$, $h\ge n$, $h+|z|\le B$, every
certificate on $\mathcal H_h(X,F)$ has size
$$
        r\ \ge\ 3+2\left\lfloor\frac{B-|z|-h}{b}\right\rfloor .     \tag{I4}
$$
The union of its columns contains at least
$1+\lfloor(B-|z|-h)/b\rfloor$ points, no two in one member of
$\mathcal H_h(X,F)$.

*Proof.* Start with the certificate on $X$ and a point $q$ of
its union. Route $p$ by a word $t$ of length at most $n-1$ to
a preimage of $q$ under $z$. Prepend $vt$ to $z$ and put
$Y=Qvtz\subseteq X$. Whenever $U=X\cap w^{-1}F$ contains $q$,
$$
       P\subseteq(vtz w)^{-1}F\quad\Longrightarrow\quad
       (vtz w)^{-1}F=P ,
$$
provided $|z|+h+b\le B$. Thus every such $U$ restricts to exactly
$\{q\}$ on $Y$. Their coefficients sum to zero by the equation
at $q$, so all of them can be discarded. Every other column remains
nonempty. The relation on the new ground set still has the original
nonzero coefficient sum. Combine identical columns and discard zero
coefficients. At least two columns have disappeared.

Repeat with the updated suffix. After the indicated number of steps
a certificate of distinct nonempty columns still has size at least
three. This proves (I4). Each chosen point belongs to the original
union, and every member of the entire original family containing it
meets the new image only there. The remaining columns exclude the
chosen point. Take one more point of the final union. These points
prove the last assertion. $\square$

The combination of avoidance and merging for a single state gives an
example of the hypotheses. Suppose $F=\{p\}$ is hit by every word
of length at most $B$, and no such word merges $p$ with any other
input. Here and below a word hits a set if its image of $Q$ meets it.
For the antichain assertion use the shorter budget $B-n+1$.
If $u^{-1}F\subsetneq w^{-1}F$, route $p$ to a point of the
difference $w^{-1}F\setminus u^{-1}F$ in at most $n-1$ letters by
$t$. Then $(tw)^{-1}F=\{p\}$ by the prohibition of a merger.
The nonempty set $(tu)^{-1}F$ lies inside it and excludes $p$,
a contradiction. The empty word is a selector.
