---
id: L-LOCAL-PROFILE
status: proved
statement: "For a synchronizing DFA with strongly connected quotient reset by u to T, if a length-L word has rank r on class D, then rt≤|u|+dist(T,D)+L+Σ_C Σ_{k=2}^{min(r,|C|)} binom(|C|−k+2,2)."
requires: [D-ACTIONS]
---

# A general charged local-word/profile lift

[Route](main-quotients.md) · Uses [D-ACTIONS](def-actions.md)

<a id="direct-attack-return-monoid-independent-audit--3-a-general-charged-local-wordprofile-lift"></a>

**PROVED (paper).** Let A synchronize and let its congruence quotient
be strongly connected, with class sizes s_1,...,s_m. The base DFA need
not itself be strongly connected. Let u reset the quotient to T, let D
be ANY class, and let v be ANY actual word, of original length L, whose
restriction to D has rank r. Define

    Phi_r(s_1,...,s_m)
      = sum_i sum_(k=2)^min(r,s_i) binom(s_i-k+2,2).

Then

    rt(A) <= |u|+dist_quotient(T,D)+L+Phi_r(s_1,...,s_m).   (A)

Proof of the compression ingredient: for a shortest word compressing a
k-set within a congruence class, all preterminal images S_i are k-sets
inside classes. Pull back a final merged pair along each injective
prefix to P_i subset S_i. If P_i were contained in an earlier S_j,
that earlier prefix followed by the suffix beginning at S_i would
compress sooner. Within a size-s class the standard Frankl renewing
sequence theorem bounds this subsequence by binom(s-k+2,2). Sum over
classes of size at least k. A synchronizing A guarantees compressibility
of every such set, so these bounds apply at each actual remaining rank.

Now u followed by the quotient route sends Q into D. Applying v sends
that image to rank at most r within one class. Compress at each rank
k=r,r-1,...,2, skipping ranks that do not occur. The displayed positive
rank budgets sum to Phi_r, proving (A). All routing, v, and compression
words are charged original words. No return condition is imposed on v.

If the quotient satisfies the square, coarsening only its reset and route
costs gives

    rt(A) <= m(m-1)+L+Phi_r.                              (B)

Thus in a state-minimal counterexample every actual local rank-r word
must satisfy the necessary condition

    L > (n-1)^2-m(m-1)-Phi_r.                            (C)

This is useful only when its right side is nonnegative; no unconditional
quadratic bound follows for arbitrary ranks or profiles.

## Compatibility

<a id="direct-attack-literature-and-bottlenecks--independent-continuation-and-a-quantified-compatibility-barrier"></a>
## Independent continuation and a quantified compatibility barrier

[Independent return-monoid audit and local-rank continuation](lem-first-return-generators.md#direct-attack-return-monoid-independent-audit) proves an exact confined-return
alphabet for every bijective-edge SCC and a charged arbitrary local-word
profile bound. The local-rank<=3 square lift applies to nonuniform
profiles as well, and its uniform rank threshold improves to 2m+1.
These are restrictions on class actions even when full-DFA letters
have high rank; priority is OPEN. They leave large local ranks and
simple automata unresolved. Low-rank-word methods are established
literature, including the Berlinkov--Szykula source already recorded;
the finite checks do not establish novelty.

[Exact barrier to terminal-window and rankwise worst-case budgets](lem-cerny-spectrum.md#direct-attack-terminal-window-cerny-barrier) gives a concrete all-n test of the
new refinement: on C_n, one new pair becomes terminal at each length,
so optimizing b cannot improve its wedge budget at any rank. Exact
reachable-image rank maxima are floor(n/k)[n-k+(n mod k)+1]. Their
sum exceeds the square at every n>=4 and grows Omega(n^2 log n).
Thus even an exact universal rankwise compression oracle lacks the
compatibility needed for a square proof. This is a reconstruction
and a method barrier, with an independent second proof audit.
