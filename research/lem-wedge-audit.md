---
id: L-WEDGE-AUDIT
status: proved
statement: "Over an infinite field the terminal-wedge argument admits simultaneous generic choices. Splitting a class of size s into t subfibers requires t≤s, while for t>s the balanced bound is zero."
requires: [L-TERMINAL-WEDGE, L-KERNEL-WEDGES]
---

# Independent adversarial audit of the terminal-kernel continuation

[Route](main-quotients.md) · Uses [L-TERMINAL-WEDGE](lem-terminal-wedge.md), [L-KERNEL-WEDGES](lem-kernel-wedges.md)

<a id="direct-attack-terminal-kernel-independent-audit"></a>
<a id="direct-attack-terminal-kernel-independent-audit--independent-adversarial-audit-of-the-terminal-kernel-continuation"></a>

Date: 2026-10-01. Audited starting HEAD
`c05a8c49b286bb5cc8c6a5ff468a9636052c89fa` on
`scripts/cerny-direct-attack`. This audit changes no existing source or
ledger. Its own script, report, and finite data are confined to
`direct_attack/`. No historical expensive search was replayed.

**PROVED (paper audit):** the terminal-wedge bound, generic single-kernel
independence, complete-partite weak-saturation equality, conditional
uniform lift, and stated state-minimal-counterexample consequences have
valid arguments under their explicit hypotheses. I found no mathematical
counterexample or missing substantive step. **COMPUTATIONALLY VERIFIED**
below refers only to the separate finite tests and their stated scopes.
Publication priority is **OPEN**. No novelty, Lean, or ** FORMALLY VERIFIED**
claim is made. The unrestricted Cerny conjecture remains **OPEN**.

<a id="direct-attack-terminal-kernel-independent-audit--1-a-minor-quantifier-repair"></a>
## 1. A minor quantifier repair

The section-2 instruction to split a rank-at-most-t kernel into exactly
t nonempty subfibers requires `t<=s`. Its substantive application on a
decreasing-size quotient edge satisfies this automatically. For the
full written range `t>=k-1`, add the case `t>s`: then `q=0,u=s` in the
balanced-fiber formula, so `K_0(s,t)=0` and the claimed lower bound is
trivial without splitting. At `t=s` splitting into singletons works.
This is an exposition repair, not a refutation of the lower bound or any
downstream profile consequence. The root agent was informed before this
report was written.

The generic-vector argument should be understood over an infinite field,
for example the real numbers. An unrestricted finite field need not admit
arbitrarily many state vectors in the required general position. The
paper argument can choose real vectors, and its DFAs have no field
restriction.

<a id="direct-attack-terminal-kernel-independent-audit--2-independent-derivation-of-the-terminal-wedge-argument"></a>
## 2. Independent derivation of the terminal-wedge argument

Fix a shortest compression word of length L for a k-set S. Its images
before the last letter all have size k. Pull a pair merged by the last
letter back through the injective prefixes, obtaining P_i in S_i. If
`j<i` and `P_i subset S_j`, the prefix of length j followed by the suffix
after position i compresses S in `j+L-i<L` letters. Hence every later
witness pair avoids every earlier image, including earlier visits to
the same class separated by visits elsewhere.

For `L>b`, retain exactly `i=0,...,L-b-1`. If S_i contained a pair
merged by a word of length at most b, that word after the prefix would
compress S in at most `i+b<L` letters. Thus every retained image avoids
the entire short-terminal graph, not just a selected letter kernel.

In a class D of size s, put `d=s-k+2` and `B_i=D\S_i`. Wedge with the
`d-2` state vectors indexed by B_i, followed by a fixed volume form,
defines a functional on `wedge^2 R^d`. Its value on the wedge of P_i is
nonzero because the d involved vectors are independent. For `j<i`, P_i
meets B_j, making the jth functional zero on the ith pair wedge. The
resulting square evaluation matrix is triangular with nonzero diagonal,
so the functionals are independent. Each B_i hits every short-terminal
edge, so every functional annihilates that edge span. There are therefore
at most `binom(d,2)-tau_D(b)` retained indices in D. Summing over the
classes and charging the omitted b indices proves the displayed bound.
The case `L<=b` is immediate. No representation of the letter actions by
these vectors is used.

This also explains why b cannot be silently subtracted without its
charge, and why terminal pairs from several letters cannot have their
counts added without a union-rank calculation.

<a id="direct-attack-terminal-kernel-independent-audit--3-generic-independence-and-exact-weak-saturation"></a>
## 3. Generic independence and exact weak saturation

For one kernel partition into r fibers, give every fiber center e_0 and
give each remaining vertex its own `e_0+e_j`. Each center-leaf wedge has
a unique `e_0 wedge e_j` coordinate. After subtracting those coordinates,
each leaf-leaf wedge has a unique `e_i wedge e_j` coordinate belonging to
that fiber. This explicitly proves independence of all K kernel wedges
in dimension `1+s-r`, and hence in any larger dimension.

Take a K-minor nonzero at this configuration. It is a nonzero polynomial
in the vector entries. Each determinant requiring independence of a
d-subset is another nonzero polynomial. Their finite product is nonzero,
and consequently has a real point where all these conditions hold
simultaneously. This proves kernel independence together with general
position; it does not assume the displayed center configuration itself
has general position. For `r>=k-1`, the required dimension inequality is
`s-k+2>=s-r+1`.

For a rank at most t with `k-1<=t<=s`, split actual fibers until there
are t. Convexity of `binom(x,2)` makes the balanced sizes minimize the
total pair count. Those subfiber edges are still genuinely merged by
the letter. The preceding independence result applies with rank t.

For an arbitrary graph G, the exact translation
`M_k(G)=|E(G)|-wsat(G,K_k)` has the correct sequence orientation. Given
a renewing sequence, delete all its distinct witness edges. Restore them
in sequence order: later witnesses are absent from the current witness
clique, while earlier witnesses have already been restored. Each step
therefore completes a clique. Conversely, in a weak-saturation addition
sequence, the witness clique for an added edge cannot contain a future
missing edge, exactly the renewing condition. Both directions are needed
to get equality.

For a complete r-partite G with `r>=k`, coarsen its parts to k nonempty
groups, choose a base vertex per group, and start from the base clique
minus one edge. Give each nonbase vertex k-2 neighbors among the bases
outside its own coarse group. The initial edge count is

    binom(k,2)-1+(k-2)(s-k)
      =binom(s,2)-binom(s-k+2,2).

Restore the base edge, then each nonbase vertex's remaining base neighbor.
Restore all remaining edges between coarse groups using the other k-2
bases. Finally restore edges between original parts in the same coarse
group using any k-2 other coarse-group bases. Every stated witness is a
literal k-clique in the target graph. At k=2 the witness uses zero other
vertices, and the construction still works. This gives the attaining
weak-saturation bound. The wedge argument with the K independent
within-part edges gives the converse renewing bound, so

    M_k(G)=binom(s-k+2,2)-K.

Thus one cannot improve the one-kernel barrier by a sharper argument that
uses only the allowed set-pair sequences. A claim of DFA realizability of
the attaining sequence would require additional work and is not present.
