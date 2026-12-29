---
id: E-ROOTED-COPIES
status: proved
statement: "For each multiple m≥60 of 30 and 4≤d≤m there is a strongly connected minimal three-letter DFA on m+d states with ranks m,m,m−1 and rt=Θ(m²) uniformly in d. Deleting the last letter leaves a strongly connected alphabet of minimum rank m, exactly two minimum images intersecting in m−d points, two minimum kernel partitions and a kernel graph with nontransitive nonadjacency."
requires: [D-DELETION-KERNELS, L-DELETION-GRAPHS]
---

# Two moving cliques with quadratic reset time

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md)
and [L-DELETION-GRAPHS](lem-deletion-graphs.md)

Take $m$ original states labelled by $\mathbb Z/m$ and a second
copy of each label in $\{0,\ldots,d-1\}$. Write $I_0$ for the
originals and $I_1$ for the set using a second copy whenever
available. Each contains one state of each label. Let $\tau$ exchange
labels $0,3$ and fix the others.

* The letter $a$ sends either version of $i$ to label $i+5$ in $I_0$.
* The letter $b$ sends an original $i$ to label $i+6$ in $I_1$,
  and a second copy of $i$ to label $\tau(i)+6$ in $I_1$.
* The letter $c$ sends both versions into $I_0$, retaining the
  label except for $m-1\mapsto0$.

## Deletion graphs and minimality

Each of $a,b$ is injective on both $I_0$ and $I_1$ and has rank $m$.
Every nonempty word over $B=\{a,b\}$ has the image of its last
letter and the kernel of its first. Thus the two minimum images
meet in $m-d$ states. The two minimum kernels differ on the
copies of $0,3$. In $G(B)$ the second copy of $0$ is nonadjacent
to both originals $0,3$, which are adjacent. This excludes a
complete multipartite graph.

From $I_0$, the words $a$ and $b a^{m/5}$ act there by adding $5$
and $6$, which together generate the entire cyclic group. One $a$
brings any starting state into $I_0$, and $I_0 b=I_1$. Hence $B$
is strongly connected. Without $a$, the original labels $0,1$
remain in their two respective residue classes modulo three under
$b,c$, since the fold acts only on residue two. Without $b$, use
the same two residues modulo five under $a,c$. Deleting $c$ leaves
minimum rank $m$.

## Upper and lower bounds

From $I_0$ the word

$$
 v=(ba)^4 a^{m/5-9}
$$

adds $m-1$ and returns to $I_0$. The exponent is nonnegative, and
each $b$ starts on originals. Its length is $m/5-1$.
After $c$ the occupied labels are $0,\ldots,m-2$. Each $vc$
shortens such an initial interval by one while it contains at
least two labels. This gives the reset $c(vc)^{m-2}$ of length
$1+(m-2)m/5$ and proves minimality.

Track the original points $0,m/2$ in integer lifts of their labels.
Use nominal increments $5,6,0$ for $a,b,c$. The actual increments
are nonnegative and at most nine. Deviations from the nominal
increments can occur only at positions

$$
 jm-1,\quad jm,\quad jm+3\qquad(j\in\mathbb Z),
$$

where their absolute values are at most $1,3,3$, respectively.
A nonzero deviation strictly advances the point, so each indicated
position contributes at most once per trajectory. Over a word of
length $L$ there are at most $2+9L/m$ relevant values of $j$ per
trajectory. Thus the difference of the two deviations accumulated
along the word has absolute value at most $14(2+9L/m)$. A merger
requires at least $m/2$, since the nominal increments agree. This
proves the uniform quadratic lower bound.

For $d=\lfloor\sqrt m\rfloor$ every letter has growing defect and
the [rooted theorem](thm-rooted-subcubic.md) applies. Here $s=2d$
attains the upper bound on points outside the common set. At
$d=m$ that set is empty. All three letters are singular throughout.
The [return bound](cor-rooted-returns.md) applies at **all** $d$,
since the two letters in $B$ have its minimum rank.
