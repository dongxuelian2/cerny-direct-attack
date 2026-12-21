---
id: L-CYCLE-INTERIOR
status: proved
statement: "At maximal odd-cycle exit the common domain is k+2 consecutive rows or k+1 consecutive rows and one extra separated by one missing row."
requires: [L-CYCLE-PATH, L-EXIT-RIGIDITY]
---

# Excluding isolated interior rows with a common alphabet

[Route](main-odd-cycles.md) · Uses [L-CYCLE-PATH](lem-cycle-path.md), [L-EXIT-RIGIDITY](lem-exit-rigidity.md)

<a id="problem4-odd-cycle-interior-domain-exclusion"></a>

**Analytic proof.** In the case where the longest exit distance equality holds for (OC-D), the common support set D of the exceptional letters can only consist of consecutive k+2 rows, or consecutive k+1 rows plus an additional row that is exactly one row apart from that arc. In other words, the representation of (OC-P2) must necessarily include

$$
 t\in\{1,2,k-1,k\}.\tag{OC-P4}
$$

This holds for all k≥2; when k≤4 is considered, new t values are not excluded; however, when k≥5 is considered, all 3≤t≤k−2 values are excluded. Here, the shortest exit distances for all letters in the same alphabet are used, rather than just single-letter classifications.
This reduction does not exclude the aforementioned two boundary shapes; for their subsequent exclusion, see [proof of full cycle length](thm-all-odd-cycles.md#problem4-odd-cycle-all-lengths-bound).

**Proof.** Assume I={M_0, … ,M_k}, R=M_(k+t), 3≤t≤k−2, D=I∪{R}. R and I are separated by at least two rows in both directions. Since the distances between each row of (OC-D) and D are different, being 2, … ,k+3 respectively, the distances between all external rows are equal to one. No letter can send an input row from D outside D more than once; if this does occur, such an input row must be the only one that is separated by two rows.

Let’s start with the strange letter. Its image V consists of ell≥2 consecutive rows. If V contains R, then since the intervals on both sides of R are at least two, and at most one different image lies outside of D, it must be the case that ell=2:
V is composed of R and one of its adjacent rows. In this case, the corank of c=k is non-zero; the entire I projects into a single group, while the input R represents another single-point group. I has k+1 inputs, and it is impossible for all of them to be transmitted through D; therefore, all elements of I are mapped to R, and the input R is sent outside. As a result, for d(R)≤2 and all rows in I, the distance ≤3 is inconsistent with (OC-D). Consequently, the images of all compatible singular letters do not contain R.

Permuting letters represents the dihedral action on row cycles g. The interval g(I) has a length of k+1 and contains at most one row outside of D. Such an interval cannot include R: if it touches I, it must cross at least two external rows; if it does not touch I, it can contain at most two rows, which contradicts the properties of k+1≥6. Therefore, g(I) cannot contain R, and it can only be either I or I shifted one row to the left, or I shifted one row to the right.

Therefore, no letter can enter R from I. The longest and shortest exit paths both pass through all the k+2 rows of D, so the process must start from R and then d(R)=k+3. In particular, no letter is capable of sending the input R out of D.
For the permutation g, the shapes of the above three intervals also determine that g(R)=R cannot take the following forms: Translating ±1 would move R outside of D, so this option is not feasible; the images of the three possible reflections of R all lie outside of I, and if they were within D, they could only correspond to R.
In an odd cycle, the non-identical dihedral operation that fixes R consists only of a reflection, denoted as ρ. Therefore, all row operations that permute the letters are either identity operations or this same ρ.

Now consider the interval image V of the strange letter. It does not contain R, nor is it possible to send the input R outside of D.
If V contains an external row, then this row is one of the endpoints of V; the other endpoint is the image of the input R. Corresponding to the contraction path discussed in the previous section, the group of endpoints that are farthest from the input R must include at least

$$
 \min(t+1,k-t+2)\ge4
$$

For each input row: in the prefix case, it must contain at least M_0, … ,M_t; in the suffix case, it must contain at least M_(t−1), … ,M_k. All of them will be mapped to that external row, which contradicts the fact that only one input can result in D. Therefore, each exceptional letter maps D into I.

If ρ(I)=I, all letters remain in I, and no row starting with I will ever exit F, then there is a contradiction.
Therefore, ρ(I) represents a left-right translation of I. In this case, the only endpoint x that is sent from ρ to I is located two rows away; since ρ is an identity automaton, no row in I is sent from ρ to x.
The only decrease in supply that is three rows y away in distance can only originate from a certain peculiar letter f, such that f(y)=x is satisfied.
Since V⊆I and x is an endpoint of I, it is also an endpoint of V. It cannot be the image of the input R, since that would give f(y)=f(R) while R has a singleton projection group. Thus x is the image of the endpoint group farthest from R. At least four inputs in D map to x at distance two. All have distance ≤3, while (OC-D) gives only two rows of D at distance ≤3. This final contradiction proves the result.
