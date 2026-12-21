---
id: L-ATOM-KERNEL
status: proved
statement: "For paired input/output partitions I_i,O_i with f(I_i)⊆O_i, a sole kernel pair e is realizable iff e⊆I_j for some j and |I_i|−1_{i=j}≤|O_i| for every i."
requires: []
---

# Exact rank-n-1 kernels in a membership-atom field

[Route](main-entrances.md)

**Scope.** This local argument records an intermediate restriction. The full $(13,9,1)$ calculation is in [the entrance audit](thm-eleven-audit.md). For all codimension-four parameters see [the final bound](thm-four-exact.md).

<a id="problem4-exact-atom-kernel-compatibility"></a>
<a id="problem4-exact-atom-kernel-compatibility--exact-rank-n-1-kernels-in-a-membership-atom-field"></a>

Let (I_i) and (O_i) be indexed partitions of a finite nonempty Q,
allowing empty atoms. A field requires f(I_i) contained in O_i.
A permutation realizes the field exactly when |I_i|=|O_i| for
every i. For a specified unordered pair e, a rank-|Q|-1 map with
that sole kernel pair realizes it exactly when:

* both endpoints of e belong to one input atom I_j;
* |I_i|-1_(i=j) <= |O_i| for every i.

Necessity follows from the disjoint output atoms and injectivity on
the quotient identifying e. Sufficiency follows by injecting each
input-atom quotient into its corresponding output atom independently.
These injections have disjoint images; the sole repeated fiber is e.
The statement applies to arbitrary atom counts, overlaps in the sets
defining memberships, and empty atoms. It asserts exact letter
realizability only, never realizability of an automaton or equality.

For a nonempty guard set K and protected set J, a realizable
permutation or specified-kernel letter can satisfy f(K) not contained
in J exactly when some output atom corresponding to a K endpoint
has an element outside J. If no such element exists, every K image
is protected. Conversely choose one guard quotient block's image
outside J, and complete the remaining injections in each atom.
The atom capacity conditions ensure completion after this choice.
If both guards belong to e, they represent the same quotient block.

At(13,9,1), retain only third geometries with an explicit two-state
P5 cover K after stripping their literal mandatory core J. Unique
P1 forces every letter to be a permutation or a rank12 map with
one global kernel e, meeting K and avoiding J. Cover transfer forbids
f(K) contained in J, since J is isolated in P7, hence P3. Apply the
exact atom criteria to each native field and each proposed global e.
Every actual equality alphabet must have all three entrance suppliers
and at least one singular letter in one surviving e class. A formal
binary pair must have both compatible fields and at least one possible
singular field in the same class. These are necessary overapproximations
of automata; no SC or subset-reachability claim follows from admission.
All covered Boolean companion fields remain in the inventory.

Seven newly removed current unrestricted types have short direct
reasons, independently matched by the finite field audit:

| type | contradiction |
| b1_out_c4_third1 | C=K={0,1} enters protected B={4} |
| b1_in_c3_third7 | global kernel14 is forced by preB=C14, but supplying preC=D125 must collide inside D125, which omits4 |
| b1_in_c4_third1 / third2 | C=K={1,2} enters protected B={0} |
| b2_in_c1_third1 / b2_in_c2_third1 / b2_in_c4_third1 | B=K={0,1} enters protected A={3} |

For D125 above, mapping three inputs into the two C14 outputs forces
a collision. Its pair cannot be the global14 kernel. Supplier letters
may coincide or differ; the global kernel is common to all singular
letters. The cover-image arguments use the actual supplier mappings.

The complete atom control compares the criteria with every labelled
map for n2..4 and one through four indexed atoms, including all
protected sets for fixed two-state K. The third checker independently
reconstructs every literal mandatory family and membership atom,
then checks all global kernels on the intact historical inventory.
Current counts are computed separately against previous cuts. These
results do not determine F(13,9,1), a full formula or alphabet separation.
