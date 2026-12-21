---
id: T-SYNC-COLLAPSE
status: proved
statement: "Under slack collapse let J=max_f |Af∖A|. A strongly connected synchronizing model with min(r,J+1) marks preserves m,q and ac."
requires: [T-SLACK-COLLAPSE]
---

# Preserving synchronization with one more protected state

[Route](main-protection.md) · Uses [T-SLACK-COLLAPSE](thm-slack-collapse.md)

<a id="problem4-synchronizing-slack-collapse"></a>

**Analytic proof.** Under the null hypothesis of this section, let $J=\max_f|f(A)\setminus A|$ and take $r''=\min(r,J+1)$.
There exist strongly connected and synchronizing automata and the set S'',A'' that satisfy

$$
\boxed{n''=q+r'',\quad |S''|=d+r'',\quad |A''|=r'',\quad
\operatorname{ac}(S'',A'')=\operatorname{ac}(S,A).}\tag{PSC9}
$$

It is still allowed to add more letters, but binary property is not guaranteed.**It is still not guaranteed that S'' is reachable.**.
Due to J≤k+1, the protection size of the new model is at most k+2; this represents a reduction in which an additional protected state is traded in for synchronization, and it serves a different purpose compared to the previously smaller but non-synchronization-guaranteeing value of (PSC1).

If r''=r, simply retain the original model. Otherwise, follow the method in (PSC1) to retain r''=J+1 protected states, but include all independent rearranged versions of the protected inputs and outputs for each original letter, and also add all letters that have been fixedly permuted U times or arbitrarily permuted A'' times.
The set of external exits and the groups of external protected entrances for each rearranged version remain unchanged;
Rearranging only the letters of the protected state results in an identity element for any A''∪T.
Therefore, the word-by-word security argument still yields an exact value of ac; similarly, the property of strongly connectedness remains unchanged as before.
All new letters are injective on A'', and the image of the protected input does not intersect with the image of the external input.
Any given letter will cause at most J<r'' protected inputs to leave the protected block; therefore, it is always possible to select a rearrangement such that any specified protected state remains within the protected block.

It is also necessary to use a fact that is even more effective than S'' in terms of avoidance:**There also exist words in the full state set Q'' that avoid at least one point in A''.** The original synchronizing automaton model contains such terms. As mentioned earlier, the word-for-word correspondence that purely avoids considering length allows the external T to be of any size; therefore, the same principle applies when starting from T=U. Before the first complete protection block is lost, independent rearrangements maintain the same external image, and the addition of new protection permutations has no effect on the entire set.
Therefore, the first avoidance length of the full state set is also precisely determined, rather than being inferred solely from the property of strongly connectedness.

The following lemma proves the synchronization of the new model. Suppose a strongly connected automaton satisfies the aforementioned conditions regarding protected permutations, independent rearrangements, collision-free protected inputs, and the requirement that “at least one protected input is retained for each letter”, and that Q can be avoided when starting from A.
Let ρ denote the minimum corank of all words, and G denote the short-pair graph that cannot be merged: the edge xy indicates that there is no word that can be used to merge x,y.
Each letter retains the edges of G; the protected permutations form an isomorphism of G. The image of the minimum rank is a point cluster of ρ, and since any cluster remains injective under the action of the minimum rank word, the size of the largest cluster in G is exactly equal to that in ρ.

Assume ρ≥2. First, use the property of strongly connectedness to ensure that some image with corank equal to the minimum corank intersects with A.
If this image contains only one protected state, it also includes an external point x.
Select a path from x to A that enters for the first time; gradually choose rearranged versions of the path, ensuring that the original protected state remains at A and that the position of x within U remains unchanged. In the final step, it is ensured that the protected inputs do not collide with any external inputs, thus obtaining a minimal rank image that contains two protected states.
Therefore, there is an unmergeable edge in A; considering all the protected permutations, the entire A forms an unmergeable clique.

Take any u∈U again, as well as the path from A to u, which leaves A and never enters A again.
Starting from a pair of protected states, in the first step, one state is selected and output along this path, while the other remains in A.
Subsequently, the latter approach is gradually retained. In this way, an irreducible edge connecting u and A is obtained.
The protective permutation fixes u, so every point in u is adjacent to every point in A. Consequently

$$
G=K_{|A|}\vee G[U],\qquad \rho=|A|+\omega(G[U]).
$$

Each cluster of points ρ must contain the entire set A; in particular, every image of minimum corank must include A.
However, if w causes Qw to omit a certain protected state, then for any image M with minimum corank, Mw will still be an image with minimum corank, and Mw⊆Qw will also omit that same state, which leads to a contradiction. Therefore, ρ=1 satisfies the synchronization property of the new model, thus proving (PSC9).

This proof does not establish the reachability of S'', nor can it be used to claim that its reachability has been restored.
The transitivity of the short-pair graph in h≤L−m−1 still holds: the newly added pure protection permutations are identity transformations outside the system, and the short merging trajectories cannot touch the protection blocks before collision occurs; therefore, these permutation letters can be removed.
The rank difference among all permutations of the original letter remains r−r''; the newly added protected permutation itself is a fully ranked letter.
This conclusion allows the direct application of the synchronization lemma to larger synchronizing contraction models, but it does not permit the unconditional substitution of extreme values for smaller parameters that are defined only with respect to “reachability to S ”.
