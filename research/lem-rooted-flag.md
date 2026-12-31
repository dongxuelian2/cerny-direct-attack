---
id: L-ROOTED-FLAG
status: proved
statement: "If B is rooted in a minimal n-state alphabet and |Σ∖B|=n−1, then Σ is strongly connected and B has a unique minimum image I, equal to its sink. On I the letters of B generate a regular elementary abelian 2-group, so |I|=2^d with 1≤d≤|B|. More generally in the strict chain from B to Σ growing the minimum-image spans one dimension per letter, every intermediate restriction has minimum rank a power of two and its local group at each minimum image is regular elementary abelian."
requires: [D-DELETION-KERNELS, L-ROOTED-CLIQUES, T-MINIMAL-ALPHABET]
---

# A complete flag at equality

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[L-ROOTED-CLIQUES](lem-rooted-cliques.md) and
[T-MINIMAL-ALPHABET](thm-minimal-alphabet.md)

Assume $n\ge2$. Write $W(C)$ for the minimum-image span of a
restriction $C$. Call a rooted restriction tight here if
$$
 \dim W(C)+|\Sigma\setminus C|=n .
$$
The sink bound forces strong connectivity of $\Sigma$ and
$\dim W(B)=1$, since a minimum image is nonempty. Thus $B$
is tight. Its minimum images are all equal to a set $I$, as
they have proportional indicators of the same mass. This set
lies in the sink by the rooted clique lemma. Each letter of
$B$ permutes it, so it is the whole sink.

Whenever the current tight restriction $C$ is proper, some
letter $a$ outside it takes $W(C)$ outside itself by the
strict growth argument of the alphabet theorem. Any such
choice increases dimension by exactly one and the new
restriction is again tight. This follows from the bound for
the remaining letters. Continue to the full row space.

## Projecting a flag

At any tight stage $C$ take a minimum image $J$ and a word
$u$ over $C$ retracting $Q$ onto $J$, available by taking a power
of a minimum word. Project each subsequent space of the flag,
starting with $W(C)$, by right multiplication by $M_u$.
The first projection is the line of the indicator of $J$,
since every minimum image goes bijectively to $J$.
The last projection is $\mathbb R^J$. A step increases dimension
by at most one. Erasing repetitions gives a complete flag on $J$.

All these projected spaces are invariant under the local
permutations $(vu)|_J$, $v\in C^*$. Indeed a projected row
still lies in the original invariant space, so multiplying by
$M_v M_u$ lands in its projection. The local group is
transitive by the rooted clique lemma. It preserves every
one-dimensional orthogonal difference of consecutive spaces
and acts on it by signs. Therefore it is abelian of exponent
dividing two. In a transitive abelian action a point stabilizer
fixes every point. Thus this permutation group is regular
and $|J|$ is a power of two, including one at the last stage.

For $C=B$ the letters themselves permute $I$ and generate
the local group. At most $|B|$ independent binary generators
are available. As $B$ is proper it has rank at least two.
For [two letters](thm-rooted-two.md) this leaves just ranks
two and four. The same projection argument works at every
tight rooted restriction by growing a flag from that point.
