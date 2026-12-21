---
id: L-NEUTRAL-LIFT
status: proved
statement: "For m≥2 in the reachable collapse theorem min(r,m+J−1) marks suffice."
requires: [T-REACHABLE-COLLAPSE]
---

# Saving one protected state by replacing neutral permutations

[Route](main-protection.md) · Uses [T-REACHABLE-COLLAPSE](thm-reachable-collapse.md)

<a id="problem4-neutral-reachability-lift"></a>

**Analytic proof.** Under the assumption of (PSC10), further assuming m≥2, its protection size can be enhanced to

$$
\boxed{r_* = \min(r,m+J-1).}\tag{PSC10a}
$$

It also maintains strongly connectedness, synchronization, S reachability, and precise ac, and allows for arbitrary specified unified expansions of r*≥m+J−1. Here, J≥1 originates from strongly connectedness and A⊊Q, while m+J−1≥J+1 ... Therefore, the proof of synchronization for the backup protected states is still applicable. The correspondence between safe words and full-state avoidance also remains unchanged.

It is only necessary to prove again that the word ascent is achieved. For each prefix of the original word over the original alphabet, let the number of missing protected states still be h, the number of exits occupied be e, and the total number of exits for that letter be j≤J. If r*−h≥e is sufficient, the rearrangement in (PSC10) can be directly applied. If not, the unique possible solution can be obtained from h≤m, e≤J, and r*≥m+J−1.

$$
r_*=m+J-1,\qquad h=m,\qquad e=j=J.
$$

Since the total number of missing elements in the current image does not exceed m, h=m forces its external part T=U to conform to this limit.
As a result, all j external protected entrances were hit, that is, b=j. Let the rank of the letter f be n−δ.
The protective input function is injective and does not collide with external inputs; therefore, the external part of f(U) contains q−j−δ points.
After applying f, the protected image still contains r−m points, while the external image has q−δ points; the total size is n−m−δ.
This is the image of the prefix before reaching the target of size n−m, hence δ=0.
Therefore, f is a permutation, and its quotient transformation is precisely (U,m)→(U,m).

If the alphabet is expanded to include the identity protection permutation, then it becomes an identity mapping on Q*.
Replacing this original step with this equivalent letter maintains the external image and the number of missing protected states, while the word length remains unchanged.
Further inductive steps can then be taken; ultimately, h=0 is obtained, leading to the complete target S*.
This only replaces a quotient cycle in the process of word elevation; it does not combine multiple original letters into a new one, nor does it alter the previously proven result ac. m=1 is not within the scope of this enhancement.

Therefore, when m≥2 occurs, (PSC11) can change the unified value M to m+k; at the same time, when the actual value of J is smaller, m+J−1 can be chosen. This enables the adjustment of both the new and old thresholds for the twelve existing constructions, involving a total of 1693 step-by-step enhancement processes. In addition, there are two explicit controls: one for exit and one for exit, each forcing the execution of an identity substitution once.
These improvements to the control check implementation do not regard the synchronizing automaton itself as a new extreme value construction.
