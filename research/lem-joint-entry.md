---
id: L-JOINT-ENTRY
status: proved
statement: "In a synchronizing DFA with G=P_h and h≥2ℓ≥2, let I be core outputs of any selected isolates under a length-ℓ word. Then |E(G[I])|+|N_G(I)∖I|≤|E(G)|−h+2ℓ."
requires: [L-ENTRY-DEGREE]
---

# A joint budget for multiple entrances and actual short words

[Route](main-five.md) · Uses [L-ENTRY-DEGREE](lem-entry-degree.md)

<a id="problem4-joint-short-word-entry"></a>
(ENT) It can be extended to cover the entire set of entrances, and the billing is based on the word length of the word over the original alphabet. Assuming the automaton is synchronizing, G=P_h has a non-empty set of isolated vertices, and the word length of w is ℓ≥1, h≥2ℓ. Take any set of G isolated vertices; the images of these vertices under w that fall into the G non-isolated support set are denoted as I. Then

$$
 \boxed{|E(G[I])|+|N_G(I)\setminus I|
        \le |G|-h+2\ell.}                       \tag{JEN}
$$

I need not be independent. **Proof.** Put d=n−|Qw|, let μ count all pairs merged by w and let F count distinct G-edges with a G-nonedge preimage. Since ℓ≤h, no isolated input merges with any other input. Each G-edge within I is a forced target edge of this kind. Each G-neighbor outside I that remains in Qw supplies at least one further distinct forced target edge. At most d neighbors are missing, so

$$
 |E(G[I])|+|N_G(I)\setminus I|\le d+F\le\mu+F.
$$

The distance ≤ℓ of the merged pairs is used, while the distance >h−ℓ of the target edges is enforced; h≥2ℓ ensures that the two sets do not intersect.
The h−2ℓ intermediate distance layers are all non-empty, because the system is synchronizing and P_h is still not a complete graph. Thus, μ+F≤|G|−h+2ℓ is established. Words of length ℓ were not considered as additional letters at a cost of one.

If I is independent, the size of the entire neighborhood on the left side is |N_G(I)|, rather than the maximum degree of a single entrance.
In particular, in the step where the isolated vertex of the common G in the later layer D is input, I must be independent; therefore
For |N_G(I)|≤|G|−h+2 and `low_cover_actions.cpp`, this is the only optional entrance filtering option available.
The necessary budget excludes impossible input signatures; signatures that are not required to be retained can be used to form complete short words.
Previously, the domain exclusions in (ENT), (KLE), and the already completed 747 did not rely on this new filtering mechanism.
For the same small graph —, verify again that the function domain of 177749 non-empty joint entrance sets all satisfy the previous d+F combination of inequalities, with 54225 equality holds. The actual number of layers of the word is still determined by the analytic proof. After applying the positive control entrance filtering for the twelve-state Černý, the number of tasks is reduced from 46640 to 1650. The retained 101584 mappings still produce the same 4117 signatures and maintain the original letter order.

**The layer bound of the truly complete core.** In a strongly connected synchronizing automaton, if P_h is precisely the complete graph K_v of the set v≥2 together with a non-empty set of isolated vertices, then

$$
 \boxed{h\le\binom v2-v+3=\binom{v-1}2+2.}          \tag{KLE}
$$

Proof: Let V be a tight core, and J=Q\V ... Strong connectedness implies the existence of a letter f such that Jf∩V is non-empty. P₁⊆P_h ensures that f is a one-to-one function on J, and that Jf and Vf do not intersect.
Let κ=|Jf∩V|≥1, t=|Vf|, ... be given. Jf occupies |J|−κ of the outputs in J; therefore, at most κ different outputs of Vf can enter J; hence, q=|Vf∩V|≥t−κ.

f The number of point pairs directly merged within V is μ, which is at least v−t; namely, the number of merges per kernel block is binom(b,2)≥b−1. On the other hand, all point pairs within Jf∩V, as well as all point pairs between it and Vf∩V, are kernel edges that have an P_h non-edge image. Therefore, the actual distance must be exactly h.
These forced edges in the last layer form a complete connection between the κ point cluster and the q independent set; hence they are connected, and their number is F≥κ+q−1≥t−1. Thus, μ+F≥v−1.

When h≥2, the merging edges are in the first layer, while the forced edges are in the h layer; the two layers do not intersect. The intermediate h−2 layer is also non-empty in both cases, because the short-pair layers of a synchronizing automaton cannot remain stationary before reaching a complete graph. Thus, binom(v,2)≥μ+F+h−2≥v+h−3. When h=1, the target statement holds directly, completing the proof.
This argument does not assume that corank of the letter set is one or that the binary alphabet or initial set is reachable.

Therefore, it is impossible to add an isolated vertex to P₁₀=K₅, and the case where the vertex cover number of a low-cover static graph field is zero can be directly excluded.
In general, the numerical range of v does not correspond to the structure of a matching automaton; for v=3, there exist actual positive examples where equality holds, such as a=(3,3,2,0) and b=(2,0,1,3). In the case of P₃=K₃, adding an isolated vertex makes it strongly connected with four states and synchronization is also maintained.
`short_pair_entry_control.cpp` All 1747187 functions that completely traverse v=2, … ,6, have either one or two isolated vertices, and have at most seven total states; 429368 functions that possess an entry edge and do not have a non-edge kernel all satisfy μ+F≥v−1. Among them, 225640 functions have non-intersecting initial and final edges, while 116416 functions achieve equality holds in this local count.
The equality holds for the local function count, but not for the entire automaton; the result is (KLE).

## Verification sources

- [low_cover_actions.cpp](../scripts/problem4/low_cover_actions.cpp)
- [short_pair_entry_control.cpp](../scripts/problem4/short_pair_entry_control.cpp)
