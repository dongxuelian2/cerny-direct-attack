---
id: L-ENTRY-DEGREE
status: proved
statement: "If a letter sends a P_h-isolate to a nonisolated x in a synchronizing DFA, h≥2, deg(x)≤|P_h|−h+2."
requires: [L-GLOBAL-LAYERS]
---

# Low-degree entry into a short-pair core

[Route](main-five.md) · Uses [L-GLOBAL-LAYERS](lem-global-layers.md)

<a id="problem4-proper-clique-layer-bound"></a>
Let G=P_h, h≥2, the non-isolated support V be proper subsets of Q, and E=|G|. If a certain letter f causes the isolated vertex of G to be moved to x∈V, then

$$
 \boxed{\deg_G(x)\le d(f)+F(f)\le\mu(f)+F(f)\le E-h+2.}\tag{ENT}
$$

Here, d(f)=n−|Qf| and μ(f) represent the number of pairs of letters that are directly merged to form that letter, while F(f) denotes the different numbers of target edges G that have the non-edge image G. Proof: For each neighbor y of G that is still within Qf for x, any preimage of y will form a non-edge G with the given isolated vertex; therefore, xy must belong to the h th layer.
At most d(f) out of the G neighbors of an element do not belong to Qf, which leads to the first equation. Since each kernel block contributes at least as many merging pairs as its corank, we have d(f)≤μ(f). The first layer and the last layer do not intersect, and the intermediate h−2 layers are all non-empty, which results in the last equation. In particular, if δ(G)>E−h+2 is true, then the kernel would have no external entrances, which contradicts the property of being strongly connected. This condition is necessary for all graphs, and it does not require a fixed alphabet or initial set.
In the 4143 ten-layer graphs with low vertex cover numbers, this minimum degree criterion excludes one five-point class and three six-point classes.
For the general entrance inequality, it is necessary to thoroughly check all graphs with two to four points and no isolated vertex labels, as well as the 2054828 graphs with one or two isolated vertices and the — function inputs. The 244243 qualified entrance targets should be verified item by item.
