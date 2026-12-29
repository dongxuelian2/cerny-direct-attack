---
id: T-ROOTED-TWO
status: proved
statement: "In a minimal n-state synchronizing alphabet, n≥2, any rooted subalphabet B with |B|≥2 omits at most n−2 letters. More generally n−1 omissions are possible for a rooted B only when B is a single letter of minimum rank two under powers. If some rooted subalphabet uses at most two letters then |Σ|≤n, sharp for every n≥3."
requires: [D-DELETION-KERNELS, L-ROOTED-CLIQUES, T-MINIMAL-ALPHABET, T-RANK-TWO-SUPPORT, L-ROOTED-FLAG, L-FOUR-STAGE, L-FOUR-LABELS, L-FOUR-QUOTIENT, L-QUOTIENT-FLAG, E-DELETION-RANK-FOUR]
---

# The sharp alphabet bound from two letters with a common reachable state

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md),
[L-ROOTED-CLIQUES](lem-rooted-cliques.md),
[T-MINIMAL-ALPHABET](thm-minimal-alphabet.md),
[T-RANK-TWO-SUPPORT](thm-rank-two-support.md),
[L-ROOTED-FLAG](lem-rooted-flag.md),
[L-FOUR-STAGE](lem-four-stage.md),
[L-FOUR-LABELS](lem-four-labels.md),
[L-FOUR-QUOTIENT](lem-four-quotient.md),
[L-QUOTIENT-FLAG](lem-quotient-flag.md)
and [E-DELETION-RANK-FOUR](ex-deletion-rank-four.md)

A rooted $B$ has a common reachable state, allowing a different
word for each starting state. No strong connectivity of $B$
or of the full alphabet is assumed. On two states a minimal
alphabet consists of a single constant and the claim holds.
Assume $n\ge3$. The assertion is immediate for $B=\Sigma$.
Otherwise the alphabet theorem gives
$|\Sigma\setminus B|\le n-1$. Suppose there is equality.
By the flag lemma the full alphabet is strongly connected
and $B$ has a unique minimum image $I_0$, equal to its sink,
of size a power of two greater than one.

## A tight quotient budget

First suppose $|I_0|\ge4$. Reach the rank-four stage $C$
and the rank-two stage $A=C\cup\{a\}$ from the four-point
lemma. Use the notation of the four-label lemma. There is
a congruence with $2s$ classes $(j,z)$, where $s\ge2$,
and the letters outside $C$ are $a,a_1,\ldots,a_s$.
Take
$$
 F=B\cup\{a,a_1,\ldots,a_s\}.
$$
This alphabet is rooted on $Q$ since it contains $B$.
By the quotient construction it is synchronizing and
strongly connected on the $2s$ classes. The quotient
flag lemma gives
$$
 n-2s\ \ge\ |\Sigma\setminus F|=n-1-(s+1)=n-s-2 .
$$
Thus $s=2$ and $F$ attains equality in the quotient flag
lemma. In particular there is exactly one $F$-minimum image
per class.

If $r(F)=1$ then $F=\Sigma$ by minimality, and equality
implies $n=2s$. The quotient classes are singletons. But
the letters outside $C$ already synchronize the quotient
and $C$ is nonempty, contradicting minimality.

## Two permutations that would have to commute

We have $r(F)\ge2$. Take the union of the four $F$-minimum
images in the classes hit by $a_1$. The two return words
$a_1$ and $a_2\cdots a_s a_1$ permute these four classes.
Each word sends a minimum image onto the unique minimum
image in the target class, so acts as a permutation on the
union. These permutations commute by the quotient flag lemma.
This contradicts their noncommuting actions on the four
classes proved in the quotient construction.

In fact for **any** such stage $C$ and **any** rooted
$B\subseteq C$ the argument excludes equality in the quotient
budget for $F$. Hence $|\Sigma\setminus B|\le n-s$.
The special case needed here rules out $|I_0|\ge4$.

## Rank two and the sharp examples

For $|I_0|=2$ take a minimum word over $B$ and append any
unused letters of $B$. The rank remains two. This word has
support $B$ and omits $n-1$ letters, so the rank-two support
theorem forces $|B|=1$. This proves the improved count for
every rooted $B$ of size at least two, and $|\Sigma|\le n$
whenever some rooted $B$ has one or two letters.

The bound is attained for every $n\ge5$ by the
[chain of deletions](ex-deletion-rank-four.md). Its letters
$a,b$ make the triple $p,q,x_0$ strongly connected and send
every state into it. For $n=3$ the two transpositions in the
[star example](thm-minimal-alphabet.md) are transitive.
For $n=4$ one may use the same construction as the chain
with $L=2$. Explicitly on $p,q,x_0,x_1$ the rows are
$1022,0211,0132,0121$ with indices starting at zero.
The first two letters are rooted. The word $ac_1c_2bac_1c_2$
resets. Without $a$ the point $p$ and its complement are
closed, and without $b$ the pair $pq$ is preserved. Without
$c_1$ the first three points are permuted by each remaining
letter, and without $c_2$ the three parts
$\{p\},\{q\},\{x_0,x_1\}$ are permuted. This verifies minimality.

The [finite controls](calc-four-labels.md) test the two
permutations, the tree colouring and the lifting step.
