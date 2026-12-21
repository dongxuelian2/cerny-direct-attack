---
id: T-SLACK-COLLAPSE
status: proved
statement: "For strongly connected synchronizing ac(S,A)≥L≥m+3, k=q−L, there is a strongly connected model with r′=min(r,k+1) marks preserving m,q and ac. Extra letters are allowed and synchronization and reachability require separate arguments."
requires: [D-AVOID-COMPRESS]
---

# Protected-set contraction with prescribed slack

[Route](main-protection.md) · Uses [D-AVOID-COMPRESS](def-avoid-compress.md)

<a id="problem4-protected-slack-collapse"></a>

**Analytic proof.** This section does not impose any restrictions on the codimension being four, nor does it require that the equality holds with respect to the original upper bound.
Suppose the original automaton is strongly connected and synchronizing, and that A⊊S⊆Q is non-empty. Let

$$
n=|Q|,\quad r=|A|,\quad m=n-|S|,\quad q=n-r,\quad
d=|S|-r=q-m.
$$

Given the integer L, assume ac(S,A)≥L≥m+3. Let k=q−L≥0 and $r'=\min(r,k+1)$. There exists a strongly connected automaton that allows the addition of letters, satisfying

$$
\boxed{n'=q+r',\quad |S'|=d+r',\quad |A'|=r',\quad
\operatorname{ac}(S',A')=\operatorname{ac}(S,A).}\tag{PSC1}
$$

Each new letter corresponds to an original letter f, and

$$
\operatorname{rank}f'=\operatorname{rank}f-(r-r').\tag{PSC2}
$$

In addition, between U=Q\A and the externally named points with the same name in the new model,

$$
P_h(\mathcal D')=P_h(\mathcal D)[U]\sqcup
\{\text{ r' protected isolates }\},\qquad 1\le h\le L-m-1.\tag{PSC3}
$$

**It does not claim that the new model possesses synchronization, nor does it assert that S' is reachable, nor does it maintain binary property.** Therefore, this reduction is a necessary condition for upper bounds based on any alphabet; it is not possible to simply substitute the F value of some smaller parameter. When applying the conclusions regarding synchronization to contracted models, it is still necessary to perform the transformation item by item.

## Each letter outputs at most k+1 protected states to the outside.

Any state can be reached from S within at most m steps. All words of length at most L−1 are safe, so a protected state cannot merge with another state within L−m−1 steps. In particular, each letter has a one-to-one correspondence on A, and the protected input does not collide with any other input.

The fixed letter f. Let the sets of points that it passes from A to U be denoted as Z and |Z|=j.
Exactly j protected outputs have no protected image; their non-empty and complete images B1, … ,Bj⊆U are pairwise disjoint. For each |w|≤L−2, write Sw=A∪Tw.
Then |Tw|=d, and |Tw∩Bi|=1. This also implies j≤d.

The original orbit space grows strictly faster than the entire space, hence dim V_(L−2)≥L−1.
Deleting duplicate protected coordinates results in a bijection on the linear packs of these safe rows:
If the external linear combination of a set of rows is zero, and the external coordinates together with d>0 ensure that the sum of their coefficients is zero, then the protected coordinates must also be zero. Consequently, the nullspace of the external row space has at most q−(L−1)=k+1 dimensions and contains

$$
h_i=d\chi_{B_i}-\mathbf1_U\quad(1\le i\le j).
$$

If j<d, then these j vectors are linearly independent. By checking $\sum_i c_i h_i=0$ on Bi, we obtain $d c_i=\sum_a c_a$, which implies that all ci are equal; further, it can be shown from j<d that they are all zero.
If j=d, then the same calculations indicate that the rank is at least d−1; however

$$
d-1=k+L-m-1\ge k+2,
$$

It exceeds the allowed k+1 dimensions. Therefore, j=d is impossible; it must not be the case.

$$
\boxed{j\le k+1.}\tag{PSC4}
$$

This argument considers all the protected outputs for the same letter, without assuming that the images before the entrance for different letters are the same.
k=0 ensures that each letter has at most one external exit; the uniqueness of the common entrance is further established by [equality holds contraction lemma](thm-twelve-strip.md#problem4-protected-collapse-strip).

Furthermore, let $\mathcal B$ perform the collection process**all letters** different external protective pre-images.
These sets correspond to $h_B=d\chi_B-\mathbf1_U$ which all lie in at most an k+1 -dimensional space.
Fix T=S\A. Each B intersects T at exactly one point tB; on T, hB is restricted to be $d e_{t_B}-\mathbf1_T$. Take any no more than d−1 different tB; the corresponding vectors are linearly independent.
Due to d≥k+3, the total number of different tB values is at most k+1; therefore, z∈T does not belong to any B.
The z coordinates of all hB are equal to −1, hence these hB lie in an affine space of at most k dimensions.
The same holds true for the corresponding zero-one column χB. In any e -dimensional affine space, e coordinates can be chosen to make the projection a bijection; therefore, at most 2^e zero-vector coordinates exist. Thus

$$
\boxed{|\mathcal B|\le2^k.}\tag{PSC5}
$$

In the special case k=0, all letters share at most one external entrance; in case k=1, they share at most two.
In the latter case, if two entrances intersect, they cannot simultaneously provide two protected outputs for the same letter;
If a certain letter has two external protected pre-images, then these two pre-images must correspond to two non-overlapping entrances.
Here, 2^k represents a necessary upper bound; it is not claimed that this bound can always be achieved for all parameters.
