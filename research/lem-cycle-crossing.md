---
id: L-CYCLE-CROSSING
status: proved
statement: "For a singular transformation preserving exactly k+2 odd-cycle rows no kernel pair touches an isolate."
requires: [L-CYCLE-PRESERVATION]
---

# Equality forces the kernel into the cycle and limits crossings

[Route](main-odd-cycles.md) · Uses [L-CYCLE-PRESERVATION](lem-cycle-preservation.md)

<a id="problem4-odd-cycle-equality-crossing"></a>

Suppose a singular f preserves exactly k+2 members of F, and let its rank
defect be c. Every inequality in the sharp-threshold proof is then an
equality: the selected input span V has dimension k+2, its image has dimension
k+2−c, and V contains the entire c-dimensional row kernel of the transformation
matrix. In particular,

$$
 \boxed{\ker f\text{ has no pair touching }J,\qquad
         |f(J)\cap C|\le c-1.}\tag{OC-E}
$$

Here the first statement concerns distinct-state kernel pairs. Indeed, all
rows v in span F satisfy v_j=(Σ_(x∈C)v_x)/k for every j∈J. A fiber difference
e_x−e_y involving an isolated vertex cannot satisfy these equations, so it
cannot belong to V. Every such difference lies in the row kernel, proving
the first assertion. Thus f is injective on J and its images do not collide
with images of core inputs.

The image family has exactly ell=k+2−c distinct members, because every
subfamily of F is linearly independent. The intersection of ell distinct
cycle maximum sets has size at most k+1−ell: in step-two cyclic order these
are distinct intervals of length k. If their intersection is nonempty, cut
at a common point; their distinct starts span at least ell−1 positions, so
the intersection has at most k−ell+1 positions. If ell>k, each vertex belongs
to only k members and the intersection is empty. Since every image contains
f(J), this bounds |f(J)∩C| by c−1.

**Consecutive omitted outputs, for k≥2.** Equality also forces the omitted
cycle vertices to be

$$
 Z=\{z,z+2,\ldots,z+2(c-1)\}\pmod{2k+1}.\tag{OC-E2}
$$

Indeed, the c length-k incidence intervals of the omitted vertices have
union size exactly k+c−1. This is smaller than 2k+1 because c≤k+1.
Cut at a point outside the union. If its t components have lengths l_i,
they can contain at most Σ(l_i−k+1)=k+c−1−t(k−1) distinct length-k
intervals. Containing c of them forces t=1. A single interval of length
k+c−1 contains exactly c length-k subintervals, so all their consecutive
starting positions must occur. In the step-two indexing of the family,
this says precisely that the omitted vertices are consecutive in step-two
order. The output family is the entire k+2−c-member family avoiding Z,
since it has that cardinality and is contained in it. These conclusions
do not require a cycle-edge kernel. The unrestricted C5/C7 controls below
also check (OC-E2) on every equality case.

A permutation preserving at least k+1 members also preserves J setwise.
Otherwise its distinct output family members would all contain one cycle
point in f(J), but only k maximum sets contain any specified cycle point.
Therefore both a permutation and a rank-(n−1) map preserving k+2 members
must preserve J. This uses the equality argument for the singular case;
it does not follow merely from the number of preserved sets.

**The defect-two crossing obstruction is real, uniformly in k.** For any
k≥2 and nonempty J, choose j∈J and fix every state except

$$
 f(1)=f(2)=j,\qquad f(3)=4,\qquad f(j)=2.
$$

This map has rank n−2, exactly two nonperiodic states 1 and 3, and stable
kernel pairs precisely {1,2} and {3,4}, both cycle edges. All of J is
periodic, but j maps into the cycle. Nevertheless it preserves exactly
k+2 members of F: all k members containing 2 are fixed, and the other two
preserved core sets are {1,4,6,…,2k} and {1,3,6,8,…,2k}. Both map to
{2,4,6,…,2k}, with J adjoined. The only maximum set containing neither 1 nor 2
loses j; every remaining set containing 1 maps 3 to 4 while retaining 5,
creating an adjacent pair. This proves the count and attains the crossing
bound |f(J)∩C|=1=c−1.

For C7 plus isolate 7, a concrete instance is
f=(0,7,7,4,4,5,6,2). Thus one cannot conclude J-invariance for defect two
by adding periodic-isolate or stable-kernel conditions to the sharp
preservation count. This is a single-letter obstruction to that proposed
argument, not a synchronizing Problem 4 witness or a counterexample to a
stronger compression bound.
