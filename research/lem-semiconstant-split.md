---
id: L-SEMICONSTANT-SPLIT
status: proved
statement: "Replace any selected semiconstants A→y (fixing Q∖A, y∉A) in a DFA by separate labelled units x→y for x∈A. For every subalphabet with all the units of each retained letter, splitting preserves the kernel graph. For any target set, a word after splitting has an original word of no greater length whose preimage contains its preimage. A synchronizing selection of split labels projects to a synchronizing selection of original labels."
requires: [D-DELETION-KERNELS]
---

# Splitting a semiconstant in an arbitrary alphabet

[Map](main-deletion.md) · Uses [D-DELETION-KERNELS](def-deletion-kernels.md)

A **semiconstant** $A\to y$ sends every point of a nonempty set
$A\subseteq Q\setminus\{y\}$ to $y$ and fixes all remaining states.
A **unit** has $|A|=1$. Keep the parent label of each split unit,
even when two units have the same action. Other letters can be
arbitrary transformations.

[Rystsov and Szykuła, Lemma 24](https://arxiv.org/pdf/2307.01302)
prove the synchronization equivalence for permutations and
semiconstants by simulating pairs. Here a comparison for arbitrary
target sets also keeps the length and the labels under control.

## A backward simulation

Start with a target $S\subseteq Q$ and process a split word from
right to left. Maintain an original suffix whose preimage $T$ of
$S$ contains the preimage under the processed split suffix.
For an unchanged letter prepend it to the original suffix and use
monotonicity of preimages. For a split unit $x\to y$ use these rules.

* If $y\in T$, prepend its parent $A\to y$. Its preimage of $T$
  is $T\cup A$, containing $T\cup\{x\}$.
* If $y\notin T$, prepend nothing. The unit's preimage of $T$ is
  contained in $T$.

This proves the preimage claim by induction. With a singleton
target it transfers every merger and every reset, using only the
parents of letters present and the unchanged letters of the word.
In particular domination holds for the minimum time to send any
specified set into a specified target.

Conversely each parent is the product of all its units, in any
order. Thus splitting preserves precisely the mergeable pairs for
each subalphabet with its full sets of units, including after a
deletion of an original label. It leaves state reachability unchanged
as well. The simulation from the original alphabet to the split
alphabet can increase lengths.

For a minimal original alphabet every synchronizing selection after
splitting must still use at least one label from each parent. This
is useful for transferring alphabet bounds. For permutations and
semiconstants the [orbit argument](thm-semiconstant-alphabet.md)
also gives equality conditions directly, retaining the original
sources of each letter.

## Why different targets matter

On four states take the idempotent $a=(0,1,0,1)$ and the permutation
$b=(2,3,1,0)$, in row notation. The two pairs $\{0,1\}$ and
$\{2,3\}$ form a closed family under both letters, so synchronization
fails even though $b$ cycles through all four states. Split $a$ into
$u=(2\to0)$ and $v=(3\to1)$. The word $uv$ leaves $\{0,1\}$.
The suffix $bubu$ successively gives $\{2,3\}$, $\{0,3\}$,
$\{0,2\}$ and $\{0\}$. Thus allowing two different targets in
one idempotent already invalidates the simulation.
