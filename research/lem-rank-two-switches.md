---
id: L-RANK-TWO-SWITCHES
status: proved
statement: "In L-RANK-TWO-TREE write B=supp(w), T=Σ∖B, k=n−1 and suppose |B|≥2. Each b∈B yields a different index d in {1,…,k−1} and a nonempty proper set C. Every letter except b and a_d fixes membership in C, and b changes it. The endpoint count of C on E₀,…,Eₖ is either one before d and zero thereafter, or zero before d and one thereafter."
requires: [D-DELETION-KERNELS, L-ROOTED-CLIQUES, T-TRANSITIVE-ALPHABET, L-RANK-TWO-TREE]
---

# A cut for each letter in the support

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[the spaces of L-ROOTED-CLIQUES](lem-rooted-cliques.md),
[T-TRANSITIVE-ALPHABET](thm-transitive-alphabet.md)
and [L-RANK-TWO-TREE](lem-rank-two-tree.md)

Fix $b\in B$. We use a column space $U$ invariant under all
letters except possibly $b$, with
$$
 \mathbf1\notin U,\qquad 1\le d=\dim U\le n-2 .
$$
First try the kernel class-difference space of the deletion
at $b$. It is nonzero by minimality, is invariant by prefixing
a minimum word, and annihilates all minimum images. The constant
column is excluded. If its dimension is $n-1$ all the minimum
images coincide, since their indicators span a line. Each
remaining letter permutes that image $I$ by postcomposition.

If $I=Q$, all letters of $T$ are permutations and act transitively
by rootedness of $T$. The transitive alphabet theorem would give
$|\Sigma|\le n$ whereas $|B|+k\ge n+1$. For a proper $I$ take
$U$ to consist of all columns vanishing on $I$. This has the
required dimension since $2\le|I|<n$. In particular the
construction always uses $d<k$.

## A column fixed by all but two letters

For any $T$-invariant column space $V$ the restrictions of the
first $\dim V$ rows $p_0,p_1,\ldots$ form a basis of its dual.
Indeed if a prefix span stops increasing upon restriction before
reaching full dimension, it is then invariant under every letter
of $T$. Each row $p_i$ goes only into the span through $p_{i+1}$.
Starting with $p_0$ this invariant space would contain the
restrictions of all $p_i$ by the successive letters, a contradiction.
This also applies to a zero first row via the empty span.

Apply this observation to $U$ and $V=\mathbb R\mathbf1\oplus U$.
There is a unique $f\in\mathbf1+U$ with
$$
 p_0 f=\cdots=p_{d-1} f=0,\qquad p_d f\ne0,
$$
where nonvanishing follows from the basis on $V$. Each letter
other than $b,a_d$ preserves $\mathbf1+U$ on columns and
$P_{d-1}$ on rows. By uniqueness it fixes $f$.

For any column $g$ fixed by $T\setminus\{a_d\}$, the numbers
$p_i g$ are constant for $i<d$ and constant for $i\ge d$ by
the ordered steps of the tree. As the rows are a basis, the
space of such columns has dimension at most two. It contains
the constants and the nonconstant $f$. Each indicator of a
level set of $f$ is fixed as well, so $f$ has exactly two
values. Choose either of its two level sets.

## The counts and the two exceptions

The endpoint counts of this set are constant before $d$ and
constant from $d$ onward, with different values. Counts zero
and two as the two values would disconnect the tree, because
both phases occur among its edges and no edge would cross.
Complement the set if necessary to make the values zero and
one. Call this set $C$.

Every letter of $B$ except possibly $b$ preserves membership
in $C$. If $b$ also did so then $w$ would preserve it. Since
$Qw=E_0$, the pair $E_0$ would have one endpoint in $C$, and
$C$ would have to be a whole class of the kernel of $w$. But
each tree edge crosses that kernel cut while some tree edge
has both endpoints outside $C$. This proves that $b$ changes
membership.

The same $d$ for two different letters would give the same space
of fixed columns of $T\setminus\{a_d\}$, of dimension two.
Its nonconstant columns all define the same cut. Each of the
two letters would then preserve the cut of the other, which is
impossible. Thus the indices are distinct.

The [two-cut comparison](thm-rank-two-support.md) excludes two
such letters at once.
