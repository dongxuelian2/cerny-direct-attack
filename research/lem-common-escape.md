---
id: L-COMMON-ESCAPE
status: proved
statement: "In a synchronizing DFA every R⊆Q with |R|≥2 and e=n−|R| loses a point from Qw within one letter for e=0 or e²−e+2 letters for e≥1."
requires: [D-AVOID-COMPRESS]
---

# Polynomial exit from a common image core

[Route](main-cover.md) · Uses [D-AVOID-COMPRESS](def-avoid-compress.md)

<a id="problem4-common-image-core-escape"></a>

**A known special case of synchronization where boundary sets are avoided; accompanied by a proof.** Let R⊆Q, |R|≥2; denote e=|Q\R| as such. There exists an actual word w such that R is not contained in Qw, and moreover

$$
 |w|\le T(e),\qquad
 T(0)=1,\qquad T(e)=e^2-e+2\quad(e\ge1).\tag{CIE}
$$

Strong connectedness is not required, and R does not necessarily have to be an accessible image. In this case, if at least one point in R is omitted, it is considered an exit; there is no requirement that the entire image be disjoint from R.

The formula for e≥1 is simply a special case of Szykuła [*Improving the Upper Bound on the Length of the Shortest Reset Words*, Corollary 5](https://arxiv.org/pdf/1702.05455).
The original conclusion only required that the non-empty proper subset R contain at least one state that could be avoided, and gave an example of (n−1−|R|)(n−|R|)+2=e²−e+2. In a synchronizing automaton, |R|≥2 ensures that at least one point can be omitted by some reset word; e=0, on the other hand, allows for exit in a single step using any singular letter.
Therefore, it is not recommended to consider this numerical range as a new result. Below is a self-contained proof suitable for further use.

Proof: Consider any current actual image X that contains R; denote it as t=|X\R|. If 0<t<e is such that all subsequent images that still have the same size as |X| and contain R satisfy the following condition: the coordinates on R are equal, and the sum of the coordinates on their complement sets E=Q\R is equal to t times the coordinates of any R. The dimension of this homogeneous space is e. If, in the subsequent e steps, neither X is compressed nor R is omitted, then the corresponding orbit space of row families cannot remain stable: a stable state would mean that all letters remain unchanged, but the row |X|e_q of synchronizing words does not belong to this space. Using |R|≥2 in step q∈R and the equation relating the sum of complement coordinates in step q∈E leads to contradictions. Therefore, at most e steps will be required before compression or exit occurs.

When it is t=0 or t=e, the corresponding set family that is neither compressed nor exits has only one member. An identical argument reduces the length bound of the next event to one. Starting from Q, the first event takes at most one step;
If exit has not yet occurred, each compression will cause the integer t to decrease strictly. At most, e−1 internal t layers will be traversed, with each layer containing at most e steps. Finally, in the t=0 th step, exit can be achieved in at most one more step, resulting in 1+e(e−1)+1=T(e). By the time e=0 is reached, the first event has already led to exit, yielding T(0)=1.

Therefore, as long as all words of length ≤T(e) satisfy R⊆Qw, it is sufficient to conclude that synchronization does not hold.
|R|≥2 Cannot be deleted: An automaton in which all state constants are mapped to a single R point undergoes synchronization, but this process never
Do not omit it. This lemma is used in the following quantifications, and it is not claimed that T(e) represents an exact extreme value.

`check_rank_descent.py` Using the ordinary image subset BFS, all binary and ternary-state synchronizing binary automata were checked, as well as all |R|≥2 selections on C4, … ,C9, for a total of 3171 instances. In addition, the aforementioned single-point counterexamples and the non-synchronization of negative controls in identity automata were also examined. However, this does not constitute an exhaustive search of all nine-state automata.

## Verification sources

- [check_rank_descent.py](../scripts/problem4/check_rank_descent.py)
