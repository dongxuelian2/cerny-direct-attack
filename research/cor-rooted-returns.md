---
id: C-ROOTED-RETURNS
status: proved
statement: "In a synchronizing n-state DFA let B be rooted of minimum rank m≥2 and let w∈B* have rank m and length L. For d the maximum distance from Qw to a point of the sink under B, rt=O((L+d+1)n^(17/6)(log n)^(1/3)). If every B-letter has rank m the factor L+d+1 can be replaced by 3. For complete multipartite G(B) one has rt=O(n(n+L)+n^(13/6)(n+L)^(2/3)(log n)^(1/3)), without a bound on d."
requires: [D-DELETION-KERNELS, L-ROOTED-CLIQUES, T-DELETION-FOREST, T-TRANSITIVE-RETURNS]
---

# Short access to the sink of a rooted restriction

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[L-ROOTED-CLIQUES](lem-rooted-cliques.md),
[T-DELETION-FOREST](thm-deletion-forest.md) and
[T-TRANSITIVE-RETURNS](thm-transitive-returns.md)

Let $I=Qw$ and $K$ be the unique sink of $B$. Then $I\subseteq K$.
Use the distance from a **set**,

$$
 d=\max_{z\in K}\min\{|u|:u\in B^*,\ z\in Iu\}\le |K|-m.
$$

Take the actions on $I$ of the words $uw$ with $|u|\le d+1$
over $B$. Minimum rank makes these permutations. They generate
a transitive group, even if the minimum kernels and images vary.

Indeed label each $z\in K$ by the orbit of $zw$ in that group.
Write $z=xu$ with $x\in I$, $|u|\le d$. For every $b\in B$,
the two points $zw=xuw$ and $(zb)w=xubw$ lie in the orbit of
$x$. Thus all arcs inside the sink preserve the label. The label
is constant on $K$ by strong connectivity. Since $Iw=I$, there
is only one orbit. This proves the first estimate by the return
theorem with $b=L+d+1$, $h\le n$ and $a\le n+L$.

If every letter of $B$ already has rank $m$, take any one for $w$.
Every point of $K$ is the endpoint of an arc inside $K$ since
$|K|\ge2$. For its letter $c$, $Ic=Qc$ by the common rank.
Thus $L=1$ and $d\le1$. In particular this case has uniform
subcubic reset for **all** values of $m$, with arbitrary additional
letters.

If $G(B)$ is complete multipartite, the kernel classes of $w$ are
its parts. All letters of $B$ permute them, and the action is
transitive since all parts can reach the part of a common target.
Use the kernel side of the return theorem with $b=1$. This gives
the stated bound, including uniform $O(n^{17/6}(\log n)^{1/3})$
for $L=O(n)$ even if every part has several points.

## Necessary conditions at cubic delay

If $\operatorname{rt}\ge\varepsilon n^3$ for fixed $\varepsilon>0$,
then for **every** such restriction and minimum word

$$
 L+d+1=\Omega_\varepsilon(n^{1/6}/(\log n)^{1/3}).
$$

For a multipartite graph necessarily
$L=\Omega_\varepsilon(n^{5/4}/\sqrt{\log n})$. In particular no
rooted deletion can consist entirely of maps of its own minimum
rank. This is complementary to the [linear rank deficit](thm-rooted-parts.md)
for multipartite graphs, which holds for every minimum word length.
The [two-copy family](ex-rooted-copies.md) illustrates short returns
in the presence of different minimum kernels.
For [parts of size at most two](thm-rooted-double.md), short words
realizing representatives in pairs suffice even when $L$ is quadratic.
The [local estimate](thm-local-returns.md) strengthens the necessary
lower bounds here to $\Omega_\varepsilon(n^{1/4}/(\log n)^{5/4})$
on $L+d+1$ and $\Omega_\varepsilon(n^{4/3}/(\log n)^{5/3})$
on $L$ in the multipartite case.
