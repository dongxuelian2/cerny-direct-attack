---
id: L-SHORT-HOLES
status: proved
statement: "For synchronizing τ(P_h)=t, H>h≥1, C_t≤H,n−t≥3, P_H has ≤|B_h|+2|M_h| independent (n−t−1)-sets, counting maximal core sets one below maximum and maximum core sets respectively at h."
requires: [L-PERSISTENT-HOLES, L-COMMON-DOMAIN]
---

# Actual short words across gaps in the compression spectrum

[Route](main-four.md) · Uses [L-PERSISTENT-HOLES](lem-persistent-holes.md), [L-COMMON-DOMAIN](lem-common-domain.md)

**Later result.** The [exact codimension-four theorem](thm-four-exact.md) gives the final bound. The reduction below has its own hypotheses.

<a id="problem4-short-word-persistent-holes"></a>

**Paper-based generalization.** (LCS7) It is not necessary to impose restrictions on C_t=h+1. Suppose the synchronizing automaton satisfies τ(P_h)=t, h≥1, C_t≤H, H>h, and n−t≥3. Let ℳ_h and ℬ_h denote the family of largest independent sets and the family of slightly smaller maximal independent sets of the tight core of P_h, respectively. Define D as the set of all independent sets of size n−t−1 within P_H; then…

$$
 \boxed{|D|\le|\mathcal B_h|+2|\mathcal M_h|.}\tag{LCS9}
$$

In D, there may be at most 2|ℳ_h| missing P_h isolated vertex labels. This does not mean that the same single letter is used for all maximum sets simultaneously; each maximum set can choose its own actual short word.

Proof: For each maximum independent set R of P_h, let its actual compression length be denoted as c_R; thus, h<c_R≤H is obtained. Take the first c_R−h letters of the shortest compressed word to form u_R.
It has not been compressed yet on R, and therefore is a one-to-one function on R; its image Ru_R contains an edge from P_h. The two original letters of this edge in R are denoted as x_R,y_R. If T=R\{z} belongs to D, then T cannot be compressed within step H, so Tu_R must be independent in P_h; otherwise, the total length would at most
Word compression of |u_R|+h=c_R≤H results in T. Therefore, z∈{x_R,y_R}. The rest of the classifications are the same as those in (LCS7).
Identity: An independent set that is slightly smaller than any maximum set must contain all isolated vertices and must be a subset of ℬ_h.

Equivalently, D represents the portion of the corresponding independent set families of P_h that remain safe under all actual words of length ≤H−h; iteration (LCS8) yields this identity. The process of taking word prefixes always preserves the true state, without any representation through composite anonymization steps. If D is non-empty and C_t≤H satisfies certain conditions for τ(P_H)=t+1, then D encompasses all the maximal independent set families of P_H. Synchronization thus provides a count bound c(S)≤H+|ℬ_h|+2|ℳ_h| for each S∈D. This generalization can be applied to branches where there are multiple steps between adjacent compressed spectra, but it does not address the case where S has two or more fewer maximal independent sets than P_h.

`check_short_pair_core_bounds.py` tests twelve parameter choices with H−h≥2 on the preceding automata layer by layer. For each maximum set it constructs prefixes of actual shortest words, checking injectivity, entry into a P_h edge and the bound of two deletion rows per maximum set. It never iterates anonymous maps.

## Verification sources

- [check_short_pair_core_bounds.py](../scripts/problem4/check_short_pair_core_bounds.py)
