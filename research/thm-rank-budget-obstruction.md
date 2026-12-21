---
id: T-RANK-BUDGET-OBSTRUCTION
status: proved
statement: "On C_n every nonempty subset is reachable, and separate worst-rank compression costs have a harmonic lower bound of order n² log n on their sum."
requires: [L-CERNY-SPECTRUM]
---

# Even exact terminal graphs cannot rescue separate worst-rank sums

[Route](main-compression.md) · Uses [L-CERNY-SPECTRUM](lem-cerny-spectrum.md)

<a id="direct-attack-terminal-window-cerny-barrier--3-even-exact-terminal-graphs-cannot-rescue-separate-worst-rank-sums"></a>

Define R_k=max{c(S):S is a reachable k-image of C_n}. Every nonempty
subset is reachable: the conjugate unit sending i to i+1 and fixing
the others is a^(n-1-i) b a^(i+1). For any target S, delete each
run of states in Q\S in circular order toward its succeeding state
in S. Every deleted state maps into a still-present successor, so
each unit reduces the image by one. Their product maps Q onto S.
These are existence words, not a claimed short reaching bound.

In fact the exact maximum has a closed form. Set g=floor(n/k),
e=n-gk and t=k-e. Then

    R_k = g(n-k+e+1) = g(n-t+1).                        (4a)

For k=2 this equals binom(n,2), already proved in section 1.
For k>=3, a set with minimum circular gap d<g has compression
at most dn<=(g-1)n, strictly below the displayed value. For a set
with minimum gap g, at most e of its k gaps can exceed g, so at
least t gaps equal g. Their starting labels x, in increasing
ordinary order, are separated by at least g. Thus their maximum
label is at least (t-1)g. From (1), the pair corresponding to a
gap starting at x has phase n-1-x, so its distance is gn-x.
All other pairs have separation at least g+1 and larger distance.
The set therefore compresses in at most gn-(t-1)g. Attain this
by the circular gap sequence consisting of t gaps of length g
followed by e gaps of length g+1, starting at zero. Its tight-gap
starts are exactly 0,g,...,(t-1)g, proving (4a).

The half-orbit ambiguity occurs only at k=2 and was handled above.
At e=0 the same expression is n(g-1)+g, so no extra exception
is needed. A set compresses exactly when some pair in it merges.
In particular

    R_k >= n(floor(n/k)-1)+1.                           (4)

Even before the asymptotic consequence, (4a) gives
R_k>=2(n-k)+1: at g=1 this is equality; at g>=2 the difference
is (g-1)[(g-2)k+2e+1]>0. At n>=4, k2 has g>=2, so

    sum_(k=2)^n R_k > sum_(k=2)^n [2(n-k)+1]
                   = (n-1)^2.                          (4b)

Thus separate rankwise worst-case budgets already exceed the square
at EVERY n>=4, not merely at an asymptotically large size.

Thus any method which proves separately valid budgets B_k for ALL
reachable k-images and then pays every rank must have

    sum_(k=2)^n B_k >= n sum_(k=1)^n floor(n/k)
                        -2n^2+2n-1
                     >= n^2(H_n-3)+2n-1.               (5)

The last inequality uses floor(n/k)>=n/k-1. H_n>=log(n+1), so
this is Omega(n^2 log n). Already for every n>=32, H_n>4,
and the lower bound exceeds the square. A finite check of smaller
n can sharpen that threshold, but is unnecessary for the all-n
barrier. Replacing the wedge allowance by exact graph sequence
capacities still gives valid all-image budgets and cannot evade (5).

This does NOT forbid a square proof using terminal information,
rank jumps or adaptive budgets. The obstruction is the sum of
independent worst phases; the equally spaced worst sets at different
ranks need not occur together in a shortest reset. A successful
general proof needs their compatibility or a different global invariant.

<a id="direct-attack-terminal-window-cerny-barrier--verification-boundary"></a>
## Verification boundary

check_terminal_window_barrier.py independently recomputes original
pair-graph distances, verifies the entire Bellman/word certificate,
counts terminal layers and checks the rank sums. For small n it
enumerates ordinary reachable images and computes every R_k exactly.
The all-n conclusions (1)--(5) rest on the proofs above, not the
finite calculations. This is separate from the earlier circular
rank-area barrier: (3) tests the new optimized terminal-window bound;
(5) excludes EVERY independently valid worst-rank sum on actual C_n.
The exact formula (4a) and both barriers received an independent
adversarial derivation in [Independent adversarial audit of the terminal-kernel continuation](lem-wedge-audit.md#direct-attack-terminal-kernel-independent-audit).

## Verification sources

- [check_terminal_window_barrier.py](../scripts/direct_attack/check_terminal_window_barrier.py)
