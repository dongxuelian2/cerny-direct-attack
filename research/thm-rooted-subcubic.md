---
id: T-ROOTED-SUBCUBIC
status: proved
statement: "In any synchronizing n-state DFA containing a rooted subalphabet B of minimum rank n−r, rt=O(n³ ((√n+r) log(n)/n)^(1/3)), with an absolute constant. In particular r=o(n/log n) gives uniform subcubic reset, even for all-singular alphabets. A sequence with rt≥εn³ for fixed ε>0 must have n−r(B)=Ω_ε(n/log n) for every rooted B, including every rooted one-letter deletion."
requires: [D-DELETION-KERNELS, L-DELETION-GRAPHS, L-ROOTED-CLIQUES, T-PAIR-RETURN-COVER, L-ROOTED-RATE, L-ROOTED-CONTRACTION, L-ROOTED-EXTENSION]
---

# Subcubic reset from a rooted subalphabet of high minimum rank

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[L-DELETION-GRAPHS](lem-deletion-graphs.md),
[L-ROOTED-CLIQUES](lem-rooted-cliques.md),
[T-PAIR-RETURN-COVER](thm-pair-return-cover.md),
[L-ROOTED-RATE](lem-rooted-rate.md),
[L-ROOTED-CONTRACTION](lem-rooted-contraction.md) and
[L-ROOTED-EXTENSION](lem-rooted-extension.md)

Here $B$ can be a one-letter deletion or a smaller subalphabet.
Rootedness requires just one state reachable from every state under
$B$. The parameter $r$ is the largest defect of a **word** over $B$.
All other letters are unrestricted. The proof permits several
minimum images and several optimal kernel colourings.

## The part common to every minimum clique in the orbit

Write $m=r(B)=n-r$, $C=\bigcap_{I\in\mathcal I(B)} I$ and
$s=n-|C|$. In one minimum kernel partition there are at most $r$
classes of size at least two. Every minimum image meets each class
exactly once. Thus the at least $n-2r$ singleton classes belong to
$C$, giving $s\le2r$.

Let $D$ be the largest pair merging length for the full alphabet.
Put $d=D/n^2\le1/2$. The direct pair bound is
$\operatorname{rt}\le dn^3$. If $D\le128n(s+1)$ this already gives
the result, since $s\le2r$ and the pair bound also gives
$\operatorname{rt}\le n^3/2$.

Suppose $D>128n(s+1)$. In particular $|C|\ge2$. A shortest merger
of length $D$ visits distinct pairs at all lengths $1,\ldots,D$.
At most $sn$ of these pairs touch $Q\setminus C$. Among the other
lengths choose a list with spacing at least $8n$ by repeatedly
taking the smallest and discarding the next $8n-1$ possible
integers. Its size $K$ satisfies

$$
 K\ge(D-sn)/(8n)\ge D/(16n),\qquad K\ge 8s.
$$

## Two ways to spend the length budget

The rate lemma on $C$ now gives the displacement hypothesis of
the contraction lemma with $\lambda=c d^2/(n(\sqrt n+s))$
for some absolute $c>0$. The contraction pays for motion within
$C$ and separately for mass on the remaining coordinates. Its
parameter satisfies

$$
 1/\rho=O(n(\sqrt n+s)/d^2).
$$

The extension lemma supplies a word of rank $m$ within $rs$ letters.
The contraction on rows supported on its image costs
$T=O(n(\sqrt n+s)\log(n)/d^2)$. Using the extension lemma again
and $rs\le ns$ gives

$$
 \operatorname{rt}
 \le O\!\left(\frac{n^2(\sqrt n+s)\log n}{d^2}\right).
$$

Multiplying this upper bound by two copies of $dn^3$ and taking
a cube root proves the theorem. Equivalently, at cubic delay
every rooted subalphabet must admit a word losing at least
$c_\varepsilon n/\log n$ states for all sufficiently large $n$.

In particular for a rooted deletion $B_a$, the clique and chromatic
numbers of $G_a$ are both at most $n-c_\varepsilon n/\log n$.
The proof has no hypothesis on the rank of the removed letter $a$.
The [two-copy examples](ex-rooted-copies.md) have several optimal
colourings and attain $s=2r$. With a unique kernel partition,
the [quotient estimate](thm-rooted-parts.md) removes the logarithmic
loss from the necessary rank deficit.
For $r=0$ one recovers the exponent $17/6$ in the
[transitive theorem](thm-transitive-subcubic.md), whose direct
proof also retains a diameter parameter.

## The remaining loss

The estimate charges up to $s$ states outside $C$ on a path
crossing a gap of coordinate values. The contraction also permits
the energy outside $C$ to be concentrated on just one of many
moving images. These two costs matter when $r$ becomes large.
A minimum kernel with no singleton class need not supply even one
point of $C$. The [two-copy construction](ex-rooted-copies.md) has
$C=\varnothing$ when all labels have copies.
