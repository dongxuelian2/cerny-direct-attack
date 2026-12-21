---
id: L-CRITICAL-CYCLE
status: proved
statement: "A graph on 2k+1 vertices with independence number k and maximum-independent-row rank 2k+1 is an odd cycle."
requires: []
---

# A graph classification used in the general reduction

[Route](main-cover.md)

<a id="problem4-odd-cycle-span-refinement--a-graph-classification-used-in-the-general-reduction"></a>

A graph on 2k+1 vertices whose maximum independent sets have size k
and full row rank 2k+1 is an odd cycle. Here we use the known theorem
that a connected alpha-critical graph with defect |V|-2alpha=1 is an
odd cycle. It is stated as Theorem 4 in Liptak--Lovasz,
Facets with Fixed Defect of the Stable Set Polytope, Math. Programming
88 (2000),33--44, DOI 10.1007/PL00011376. Primary preprint:
https://citeseerx.ist.psu.edu/document?doi=c4425177bf3185442a4b55623eedf7189d77f9c3&repid=rep1&type=pdf
The defect-one classification is also recorded in Section 2.1 of the
primary paper Doignon--Fiorini--Joret, arXiv:0809.3724:
https://arxiv.org/pdf/0809.3724
No novelty claim is made for this graph classification.

To derive the stated rank version, delete noncritical edges until a
spanning alpha-critical subgraph H remains, without changing alpha.
All former maximum sets remain maximum, so the full row rank is retained.
H is connected: distinct components impose a nonzero homogeneous equation
alpha(H2) sum_(H1) x - alpha(H1) sum_(H2) x=0 on every maximum row.
Hence the cited defect-one theorem makes H an odd spanning cycle.
Any additional edge in the original graph is a chord. Every pair of
nonadjacent cycle vertices extends to a maximum independent set (delete
their neighbors and fill the two remaining paths). Such a chord therefore
removes at least one of the cycle's exactly 2k+1 maximum sets. Fewer than
2k+1 rows cannot have full rank. No chord is possible, proving the claim.

The complete seven-vertex enumeration already in the investigation is
an independent finite control, rather than the justification of this
general classification.
