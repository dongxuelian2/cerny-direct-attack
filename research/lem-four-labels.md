---
id: L-FOUR-LABELS
status: proved
statement: "Let C⊂A=C∪{a} be tight rooted restrictions of ranks four and two in a minimal alphabet, with C strongly connected and W(C)M_a not contained in W(C). Use any C-retraction u onto four points. The s=|Σ∖A|≥2 components j of the graph of A-minimum images admit signs y(j),z(x), both z-signs occurring in each j, with (y,z) determining xu. The 2s classes (j,z) form a congruence. In the rank-two chain order a₁,…,a_s, every letter except a₁ acts on components and every one except a_s preserves z up to a global sign. Every letter except a,a₁ preserves y up to a global sign. The letter a₁ maps onto four classes in two components of opposite y, acting on (y,z) by (±yz,±z) with fixed signs."
requires: [D-DELETION-KERNELS, L-ROOTED-CLIQUES, T-MINIMAL-ALPHABET, L-FOUR-STAGE, L-RANK-TWO-CHAIN]
---

# Four labels and a congruence at the rank drop

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[L-ROOTED-CLIQUES](lem-rooted-cliques.md),
[T-MINIMAL-ALPHABET](thm-minimal-alphabet.md),
[L-FOUR-STAGE](lem-four-stage.md)
and [L-RANK-TWO-CHAIN](lem-rank-two-chain.md)

Take $C,A,u$ as in the statement and let $I=Qu$. The arguments
on projection and support at the end of the four-point lemma
apply to these hypotheses. In particular $W(A)M_u$ gives two
disjoint pairs covering $I$. Write $y(x)=\pm1$ according to
which pair contains $xu$. Take a minimum kernel of $A$ by
prefixing a minimum word of $A$ with $u$. Use $z(x)=\pm1$ for
its two classes. Thus both labels are read from $xu$, and the
four combinations are distinct on $I$ since $z$ separates
each of the two pairs.

For the graph of $A$-minimum images, write $j(x)$ for the
component of $x$. Each edge has opposite $z$-signs and equal
$y$-signs. In particular $y=y(j)$ is constant on components.
There are $s\ge2$ components with both $z$-signs in each.
With columns on the right,
$$
 W(A)^\perp=\{z h(j):h\in\mathbb R^s\},\qquad
 W(C)^\perp=\mathbb R y\ \oplus\ W(A)^\perp .              \tag{1}
$$
The first identity is the edge test. For the second,
$W(C)M_u$ is the line of $[I]$, so $y$ annihilates $W(C)$,
and the two dimensions differ by one. Two useful consequences
are that a component-constant column in $W(C)^\perp$ is a
multiple of $y$, and that a sign column in this space is
either $\pm y$ or $z h(j)$ with all $h(j)=\pm1$. Indeed for
a coefficient $\alpha$ of $y$, the two values
$\alpha y(j)\pm h(j)$ must both have square one. Subtract
their squares to obtain $\alpha h(j)=0$ for each $j$.

## The missing kernel direction

Let $D_a$ be the kernel class-difference space of the deletion
at $a$. We claim $y\in D_a$. All $s+1$ deletion spaces outside
$C$ lie in $W(C)^\perp$ and their sum has dimension at least
$s+1$ by the alphabet theorem. All except $D_a$ lie in
$W(A)^\perp$. Thus some
$$
 f=\alpha y+z h(j)\in D_a,\qquad \alpha\ne0 .
$$
The space $D_a$ is invariant under all letters except $a$.
The local group on $I$ from $C$ acts transitively and permutes
the two pairs on $I$, by preservation of the projected
minimum images. The subgroup fixing the two pairs separately
is transitive on each. A group element taking a given point to
its mate must preserve that pair and hence also the other.
Average $f$ using its pullbacks by $u$ followed by representatives
of this subgroup. On each pair the $z h(j)$ values cancel,
and the average is $\alpha y$ as claimed.

## The first step after the rank drop

Use the order $a_1,\ldots,a_s$ of the rank-two chain with
kernel signs $z$. Every letter except $a_1$ maps whole components
into components, and respects the two $z$-signs within each,
possibly exchanging them. Every letter except $a_s$ acts by
a global sign on $z$. For a letter $g$ other than $a,a_1$
the column $M_g y$ is constant on components and in $D_a$.
By (1) it is $\pm y$.

The letter $a_1$ cannot also act by a global sign on $y$.
Otherwise the edges in the chain up to the final join would
all have equal $y$ at their two endpoints, by starting with
such an edge and following the ordered letters. That graph
is connected, whereas $y$ is nonconstant. Hence
$$
 M_{a_1}y=z h_0(j),\qquad h_0(j)\in\{1,-1\}.
$$
Since $s\ge2$, $a_1$ preserves the completed bipartite graphs
after the first join. Within each initial component the two
signs must now go to opposite $y$-values. The only available
target component after that join containing both $y$-values
is the union of the two components just joined. Call these
$R,S$. They have opposite $y$, and every point is sent into
$R\cup S$. Moreover the input $(j,z)$ determines both the
output component and the output sign. This proves the
congruence assertion, including the only letter that can
split an initial component.

## Identifying the sign multiplier

Let $U=D_a\cap W(A)^\perp$, containing $z h_0(j)$. There
exists $z h(j)\in U$ with $h(R)\ne h(S)$. Otherwise $U$
is invariant under all $a_1,\ldots,a_s$. For $i>1$ this
follows from preservation of the initial completed bipartite
graphs. For $a_1$ the hypothesis $h(R)=h(S)$ gives a multiple
of $z$ after pullback, since $a_1$ acts by a global sign on $z$.
In every case the pullback remains in $D_a$. But $U$ annihilates
$W(A)$, and adjoining the successive endpoint rows from the
chain through the final same-sign pair spans the entire row
space. Invariance would make $U=0$.

On $R,S$ write such an $h$ as $\alpha+\beta y$, with
$\beta\ne0$. Pullback by $a_1$ gives
$$
 M_{a_1}(z h(j))=\pm(\alpha z+\beta h_0(j))\in W(C)^\perp.
$$
By (1) the component-constant column $h_0$ is therefore
$\pm y$. So on labels $a_1$ acts by $(y,z)\mapsto(\pm yz,\pm z)$.
This is bijective on the four label pairs. Since they occur
on $I$, all four classes in $R,S$ occur as outputs. The
[quotient argument](lem-four-quotient.md) uses the last
letter to obtain the complementary change of signs.
