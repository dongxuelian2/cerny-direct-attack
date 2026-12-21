---
id: L-TRANSVERSAL-UNION
status: proved
statement: "For a finite family of sets each of size ≤k, k≥1, the union of all inclusion-minimal transversals of size ≤h, h≥1, has size at most D(k,h)=(2k−1)binom(k+h−1,k)."
requires: []
---

# A bound for the possible companions of one point

[Route](main-pair-orbits.md)

<a id="global-small-transversals"></a>

**Lemma LXVIII.** In a finite family of sets of size at most
$k\ge1$, the union of all inclusion-minimal transversals of
size at most $h\ge1$ has size at most
$$
                    D(k,h)=(2k-1)\binom{k+h-1}{k}.                  \tag{AG4}
$$
A transversal meets every member of the family.

*Proof.* For each point $z$ of the union take such a transversal
$C_z$ and a witness $A_z$ with $A_z\cap C_z=\{z\}$. Join
two points if either lies in the witness of the other. Every
induced subgraph has average degree at most $2(k-1)$ by counting
the witnesses, so a greedy colouring uses $2k-1$ colours. In
one colour class the pairs $(A_z,C_z\setminus\{z\})$ are
disjoint within each pair and intersect across every two
pairs in both orders. In a uniform random ordering the events
that all points of $A_z$ precede all points of
$C_z\setminus\{z\}$ are therefore disjoint. Each probability
is at least $1/\binom{k+h-1}{k}$. Sum and then take all colours.
$\square$

**Finite control.** [Coverage and reproduced counts](calc-count-transport.md) · [check_count_transport.py](../scripts/direct_attack/check_count_transport.py)
