---
id: L-TRACK-RIGIDITY
status: proved
statement: "In the specified t!·2^t colour-order, track and entrance variants with t,p≥2, every nonprototype table has c(P∪X)≤3t+1. For p≥4 only the prototype attains 3t+2."
requires: [T-TWO-BLOCK]
---

# Rigidity of the two-chain construction under colour order and track switches

[Route](main-problem4.md) · Uses [T-TWO-BLOCK](thm-two-block.md)

<a id="problem4-signed-chain-rigidity"></a>

**A full-parameter analytic proof for the family of restricted constructions.** Fix the local cycle letter and the P-chain in the two-block construction. The analysis covers all color reorderings, individual track switches and entrance choices for the other letter. The upper bound requires no synchronization, strong connectivity or reachability of S. It gives no classification of arbitrary automata and leaves the existing lower bound unchanged.

To make the calculation of subscripts transparent, this section changes the original subscripts X and Y to start from zero. Consider t≥2, p≥2, P={p₀, … ,p_{p−1}}, X={x₀, … ,x_{t−1}}, Y={y₀, … ,y_{t−1}}, and z.
a Swap the last two points on P, keep the remaining points unchanged, and perform cyclic operations on the active portion.

$$
 (x_0,\ldots,x_{t-1},y_0,\ldots,y_{t-1},z).
$$

Let S=P∪X, then m=t+1. Select any order of colors for o₀, … ,o_{t−1}.
b sends p_i to p_{i−1} ( i≥1 ), and sends p₀ to x_{o₀} or y_{o₀}.
Each color-edge o_j→o_{j+1} can either maintain or exchange simultaneously the two tracks X and Y; both terminals x_{o_{t−1}},y_{o_{t−1}} are directed towards p_{p−1}, while z remains fixed.
This explicit transition domain consists of t!·2^t b in total.

The prototype has the natural order of colors, all edges remain on two tracks, and the entrance is p₀b=y₀. That is,

$$
 \boxed{\text{ every transition table except the prototype has }c(S)\le3t+1=3m-2.}       \tag{CR1}
$$

In the p≥4 domain and the prototype c(S)=3t+2 for which the original two lower bound proofs are applicable, it is the only parameter type in this transition domain that achieves the maximum value 3t+2.
For p=2,3, this section only provides an analytic upper bound for (CR1), without expanding the parameter specification of the original lower bound theorem.

**A stronger bound that does not require track rearrangement.** If the entrance still leads to Y, and all edges remain in their original configuration, but o is not in a natural arrangement, then

$$
 \boxed{c(S)\le2t=2m-2.}                                        \tag{CR2}
$$

Let k be the position of the first o_k≠k, followed by v=o_k>k, i=v−1, and j=pos(i)>k.
The Y colors of Sa^k are 0, … ,k−1. After applying b, the colors of active element Y become {0, … ,k−1}∪{v}: The first color is applied to the entrance, and the last edge of the original natural prefix leads into v.
Therefore, Sa^k b also contains x_i,y_{i+1}. And

$$
 \{x_i,y_{i+1}\}a^t=\{y_i,x_i\}.
$$

Pairs of the same color merge after moving t−j steps along two b chains; therefore, the actual letter word a^k b a^t b^{t−j} is compressed, resulting in a length of 2t+k+1−j≤2t, which proves point (CR2).

**General proof involving track switching.** For all P points in 0≤k≤t and Sa^k b, the active portion B_k does not contain z, and exactly one point is selected from each color pair. Denote the y th bit as 1 and the x th bit as 0. Let the entrance color be v₀ and the entrance bit be β. The entrance bit is always β; for the remaining colors v, their bits are represented by 1_{pred(v)<k} XOR ε_{pred(v)} and ε, respectively, indicating whether the corresponding edge should change track or not.

If the bit string of some B_k is not composed of several 1 followed by several 0, then there must be adjacent bits 01, that is, those containing x_i,y_{i+1} ( 0≤i≤t−2 ). After coloration, changing tracks does not affect the two particles from following the same color path to the same destination. Therefore

$$
 a^k b a^t b^{\,t-\operatorname{pos}(i)}
$$

Compressed to S in length, with a length of 2t+k+1−pos(i)≤3t+1.

It is further assumed that each B_k consists solely of prefix bits, and that the set 1 of B₀ includes {0, … ,ℓ−1}.
For each bit of B_t except the entrance bit, it is exactly the opposite of the corresponding bit in B₀. Since both of these endpoints are also prefixes, there are only four possible shapes left:

| Entrance bit β | Entrance color v₀ | prefix length ℓ of B₀ |
|---:|---:|---:|
| 1 | 0 | 1 |
| 1 | 0 | t |
| 0 | t−1 | 0 |
| 0 | t−1 | t−1 |

Indeed, when β=1, the set 1 of B_t is {ℓ, … ,t−1}∪{v₀}.
If ℓ<t, which contains the last character, must be the entire set as a prefix, this forces ℓ=1 and v₀=0 to follow suit;
If ℓ=t, then the single-entry point can only be 0. When β=0, this set consists of {ℓ, … ,t−1}\{v₀}; if v₀≠t−1, it contains the last element but lacks intermediate entries, so it cannot be a prefix. When only v₀=t−1 remains, the possible values are either ℓ=0 or t−1.

In the first shape, there is no track change; the proof for (CR2) shows that any non-natural arrangement will result in a non-prefix B_k, making it the prototypical case. The second shape satisfies Sb=P∪Y, and its entrance is y₀.
Sbab contains z,y₀, and also {z,y₀}a^{t+1}={y₀,x₀}; therefore, b a b a^{t+1} b^t can be compressed to a length of 2t+4≤3t+1 ( t≥3 ).
When t=2, only the color order (0,1) can be selected; for the compression of b a b² a² b with a length of seven:
Sbab contains z,y₀; applying b to it yields z,x₁, applying a² gives x₁,y₁, and finally merging b results in the final outcome.

The entrances for the latter two shapes are both x_{t−1}. Sa^{t+1}b contains z,x_{t−1}, and after applying a, we obtain x₀,y₀; therefore, when a^{t+1} b a b^{t−pos(0)} is compressed, its length is at most 2t+3≤3t+1. All parameters have been processed up to this point, thus proving (CR1).

If the existing [protected subdivision](thm-two-block.md#problem4-two-block-proof--protected-subdivision-and-all-structural-requirements) is constructed along the entrance edge of p₀, and the set of subdivision points is defined as H, then p₀∈A₀⊊S (for example, A₀={p₀} ), S′=S∪H, A′=A₀∪H can be explicitly selected. For each T that contains p₀, both actual letters satisfy (T∪H)a′=Ta∪H and (T∪H)b′=Tb∪H; the fully occupied subdivision chain precisely replaces the original entrance edge.
Since the old safe prefix always contains p₀ in p₀∈A₀, these equations can be generalized back to the initial failure step, resulting in ac(S′,A′)=ac(S,A₀)≤c(S). Consequently, (CR1)–(CR2) also provides an upper bound for ac in the corresponding padded family; it should be noted that the pure compression length after padding is not necessarily equal to the value before padding.

**Independent control.** For the entire transition domain of check_chain_rigidity.py acting on t=2, … ,5, p∈{2,3,6,11}, which consists of 17120 tables in total, directly apply the proved words one by one, and use independent vertices to verify the shortest compression distance for BFS kernel. All 17104 non-prototypes pass the verification.
The 16 prototypes must retain the positive control. All endpoint branches and the t=2 special cases are covered.
A finite check is performed to verify that the subindex and boundaries are correct; (CR1)–(CR2) can be proven using any of the aforementioned parameters.
In addition, for all transition tables of t=2,3, and for the same four values of p, A₀={p₀}, or {p₀,p₁}, one or two protected subdivision points are added respectively; for the ordinary subset BFS, all comparisons involving 896 ensure that ac remains equal before and after the padding is applied. What is being verified here is the time of the first successful execution with protection enabled, and the equality of compression distances is not used as a substitute.

## Verification sources

- [check_chain_rigidity.py](../scripts/problem4/check_chain_rigidity.py)
