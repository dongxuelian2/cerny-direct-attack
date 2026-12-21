---
id: T-CIRCULAR-PREFIX
status: proved
statement: "In C_n, λ_k=3k−2 for 1≤k≤⌈n/2⌉. A full cycle and any singular letter give λ_k≤k² through the same range."
requires: [D-ACTIONS]
---

# The exact interior prefix in Černý automata

[Route](main-prefix.md) · Uses [D-ACTIONS](def-actions.md)

- **Černý exact interior prefix ($\mathcal C_n$).** For $a:i\mapsto i+1\pmod n$ and $b(n-1)=0$, $\lambda_k=3k-2$ for $1\le k\le \lceil n/2\rceil$, uniquely realized by $b(a^2 b)^{k-1}$ with holes $\{n-1,1,3,\ldots,2k-3\}$. Through $k\le\lfloor n/2\rfloor$, all nonsingleton fibres are doubletons (zero fibre excess $\Delta=0$); at $k=\lceil n/2\rceil$ for odd $n$, one tripleton appears ($\Delta=1$).
- **Full-cycle + singular letter.** If $a$ is an $n$-cycle and $b$ collapses at least one pair, then among $a^0,\ldots,a^{2r}$ at corank $r<\lceil n/2\rceil$ at most $2r$ shifts put a chosen merged pair endpoint into a hole, yielding $\lambda_k\le k^2$ for $1\le k\le\lceil n/2\rceil$ (or $k+Lk(k-1)$ for a macro cycle of length $L$, and $(4k+1)(1+\lceil 4k/e\rceil)$ up to $\lfloor n/4\rfloor$ for defect $e$; for prime $n$ and defect $1$, Pin gives $O(k^2)$ globally).
- **Circular unit-fold sweep and four-letter cyclic $h=1$ lift.** For any $n$-cycle and any single unit fold $p\mapsto q$, traversing the $n$ rotations while firing $b$ whenever both endpoints are occupied creates a vertex cover of the disjoint-cycle displacement graph, guaranteeing $\lambda_k\le n-1+k$ for $1\le k\le \lceil n/2\rceil$ (and $\le mn+k$ along an Euler circuit when $m$ generators yield a regular permutation group; simultaneous linear-cycle endpoints of lengths $\ell_1,\ell_2$ yield $\min(\ell_1,\ell_2)$ disjoint steps). Replacing the exterior swaps of the Rystsov $h=1$ lift with a single exterior cycle produces a four-letter simple reducible $\mathcal E_2$ family with $(h,P,k_{\min})=(1,\binom{n}{2}-2,1)$ and linear sweep $\lambda_k\le 2k-5$ ($4\le k\le n-1$).
- **Support obstruction for bounded-alphabet path potentials.** When permutations plus one unit fold on $n$ states admit an integer state potential whose label sum increases by at most $M$ per letter, each permutation moves at most $2M$ states, while strong connectivity forces every state outside the fold pair to move under some generator, so $2mM\ge n-2$.

Finite controls clarify the open bounded-alphabet boundary: Kari ($n=6$) has $\lambda_4=17>16$ and $\mathrm{rt}=25$; all $780$ unit-fold circular sweeps ($2\le n\le 40$, $1\le d<n$) hit corank $\ge \lceil n/2\rceil$ in $n-1+k$; $566$ seeded synchronizing defect-1 circular controls across $n\in\{5,6,7,8,10,12\}$ satisfy $\lambda_k\le k^2$ through $\lceil n/2\rceil$ with observed $\lfloor n/2\rfloor$ maxima $(4,8,8,12,12,20)$; binary Dżyga controls (`figure3(p)`, $n=3p$, $p=3..6$) reach $\lambda_{2p-2}=2p-1$ (and $\lambda_{\lfloor n/2\rfloor}=5,7,7,9$) before jumping at $2p-1$ to $4p=\mu(0)\in\{12,16,20,24\}$; binary double-cycle DFAs ($n=2p+1$, $p=3..8$) achieve corank $p+1$ in one letter. Literature context: Pin ([HAL](https://hal.science/hal-00340771)), Berlinkov–Szykuła ([arXiv:1412.8363](https://arxiv.org/abs/1412.8363)), Szykuła ([arXiv:1702.05455](https://arxiv.org/abs/1702.05455), [arXiv:2608.24245](https://arxiv.org/abs/2608.24245)), Wang–Dong ([arXiv:2610.07044](https://arxiv.org/abs/2610.07044)).
