---
id: L-REFLECTION-DOMAIN
status: proved
statement: "At maximal exit for k≥4 one can orient the domain as M₀,…,M_k plus M_{k+2}. Every permutation letter acts by identity or the same reflection on core rows."
requires: [L-ZIGZAG-ORDER, L-CYCLE-INTERIOR]
---

# A common reflection and kernel pair for disconnected domains

[Route](main-odd-cycles.md) · Uses [L-ZIGZAG-ORDER](lem-zigzag-order.md), [L-CYCLE-INTERIOR](lem-cycle-interior.md)

<a id="problem4-odd-cycle-remaining-reflection-domain"></a>

**The necessary condition on paper is k≥4.** If the situation where the longest exit equality holds still occurs, then appropriate directions and numbers can be selected such that the common domain becomes D=I∪{R}, where I={M_0, … ,M_k}, R=M_(k+2).
At this time, the following conditions hold simultaneously:

1. The effect of each letter permutation on the kernel row is either identity or the same reflection ρ(i)=k+2−i, and at least one letter performs this reflection.
2. d(M_1)=2. Each singular letter maps the entire set D into I.
3. Each singular letter simultaneously combines E_0 and E_1; its complete kernel is
   {E_0,E_1}⊆K⊆{E_0,…,E_(k−1)}.
4. e_0=e_1=1, e_k=e_(k+1)=2. All forced output edges are within {E_2, … ,E_(k−1)}, and they cannot be part of the one-step kernel of any particular letter.

Therefore, the remaining branches must satisfy at least the condition that each singular letter has a corank of two, and they must share two specific two-point kernel blocks.
These are common constraints for any alphabet; it is not claimed here that they are inherently contradictory.

**Proof.** Other domain shapes have already been ruled out. Each permutation of letters can at most send one row from D out. By directly comparing the length intervals of k+1 with those of I and the isolated rows R and k≥5, there are only three possible dimer candidates: the identity permutation, ρ, and σ(i)=k−i. Among them, ρ sends M_1 to the external set M_(k+1), while σ sends R out of D. Specifically, if an image interval does not contain R, it can only be equal to I or represent a translation of one row; if it contains R, it can at most cross one empty row in between, so it can only be in the form of {M_2, … ,M_(k+2)}.
After including the images of the additional rows as well, each subsequent translation and reflection will result in at least two D inputs.
The length of the empty segment on the other side, k−2≥3, rules out candidates that cross from that side.
When k=4 is present, an additional reflection η(i)=3−i occurs; this reflection only sends M_4 to D and exchanges M_1 and M_2.
This is the only difference between this small cycle and the general list mentioned above: by comparing the rotation and reflection intervals of the nine cycles one by one, it can be seen that at most for one case among D, ρ, σ, and η, the function that maps the input domain to the output domain is identical to the identity function.

First, exclude d(R)=2. In this case, ρ cannot appear; similarly, when k=4 is present, η cannot appear either, because it sends M_4 rather than R to D. All other permutations maintain I unchanged. If the output range of a singular letter simultaneously includes rows from I and R, then the intermediate external rows must be located within this range; its preimage can only be the input R, but the image of R is an endpoint, which is a contradiction. If the output range contains only R and one external adjacent row, then there are only two possible projection groups, and the entire I would be mapped onto R, resulting in at least k+1 different rows from I being spaced apart by ≤3, which is also contradictory. Therefore, all singular letters map I into I, which makes I closed with respect to the entire alphabet, violating the principle of synchronization. As a result, d(R)>2 and σ cannot appear either.

In (OC-P3), there is t=2; therefore, all the strange letters are combined into E_1, which means that M_1 and M_2 are mapped to the same row. If there is no ρ or k≥5, only the identity permutation remains; in the case of k=4, there may also be an exchange of M_1 and M_2, resulting in η. In both cases, this forces the exit distances of these two rows to be equal. If one of the rows has a shorter distance, the first step of the shortest path cannot be either the identity permutation or an exchange that would result in the other row having a longer distance; it must necessarily involve a strange letter. However, if the other row also reaches the same successor through the same letter, its distance would at most be this shorter value, which leads to a contradiction.
Therefore, ρ exists, and d(M_1)=2. η of k=4 will send another row M_4 out of D, so it is also excluded at this point; the only remaining permutations are the identity permutation and ρ. A strange letter cannot either send M_1 out of D, because it would also send M_2 to the same place; thus, all D are mapped into D. Its image is a continuous interval consisting of at least two rows, and it can only be contained within I, which proves the first two points.

Kernel classification presents two options: including E_0, E_1, or including E_1, … ,E_(k−1).
All one-step kernels lie within {E_0, … ,E_(k−1)}, hence h≥2. The peripheral edge E_(k+1)={0,1} touches the common kernel block E_1={1,2}; under no singular letter can it provide the shortest merging path for reduction. If it were a kernel edge, it would also contain a non-cycle edge predecessor, resulting in a target distance of h. The only permutation that can achieve this is ρ, with an image of E_0. Therefore…

$$
 e_{k+1}=e_0+1.\tag{OC-R1}
$$

For each singular letter, the forced output edge is the difference between the row image of its single-point projection and the adjacent output row; therefore, it lies within the range E_0, … ,E_(k−1). If the kernel contains E_1, … ,E_(k−1), then the forced edge cannot lie on these one-step kernels (otherwise, h=1 would be valid), and can only be E_0; however, this contradicts e_0=h and (OC-R1). This rules out the second option, thus proving the existence of the common kernels E_0 and E_1.
Thus, e_0=e_1=1 and ρ map E_k onto E_1, and E_k is not a one-step kernel; this leads to e_k=2 and (OC-R1), which in turn yield e_(k+1)=2. Forced edges cannot be E_0 or E_1, nor can they be a one-step kernel for any letter; otherwise, the same result h=1 would be obtained, leading to the final item.
