---
id: L-LAYER-ENTRY
status: proved
statement: "In a synchronizing DFA with incomplete P_h, h≥1, some letter sends a nonedge to an edge of P_h."
requires: [D-AVOID-COMPRESS]
---

# An entrance outside an actual short-pair layer

[Route](main-five.md) · Uses [D-AVOID-COMPRESS](def-avoid-compress.md)

**Later result.** See [the exact codimension-five theorem](thm-five-exact.md) for the final bound. The domain below is an intermediate step.

<a id="problem4-proper-pair-layer-entrance"></a>
Assume that the automaton is in synchronization. Let h≥1 and G=P_h be complete short-pair layers on Q, and let G be a non-complete graph. Define for the letter f …

$$
 F_G(f)=\{\{xf,yf\}\in E(G):\{x,y\}\notin E(G),\ x\ne y\}.
$$

Then at least one actual letter satisfies F_G(f)≠∅. In fact, take the pairs of points with a merging distance of d>h and their shortest merging words. After considering the first d−h−1 letters of these words, pairs of points with a distance of exactly h+1 can be obtained; further processing yields G edges with a distance of exactly h. This also proves that the true short-pair layer cannot stop prematurely.
Equivalently, if all letters send the non-edge G to the non-edge G, then no initial non-edges will ever merge, which violates the principle of synchronization; the mere merging of two non-edges already violates condition P₁⊆G.

Therefore, the compatible letter pool for the joint distance SAT must contain at least one signature of `forced!=0`.
Existence is required across the alphabet. Individual letters need not supply an entrance, and strong connectivity of the quotient graph does not imply this pair condition. If every letter of the complete one-letter domain has `forced==0`, reject immediately. Otherwise add one SAT clause disjoining the selection variables of letters with nonempty forced sets.
This condition is only applicable to complete and non-complete P_h, and is not automatically extended to any abstract signature control schemes.
