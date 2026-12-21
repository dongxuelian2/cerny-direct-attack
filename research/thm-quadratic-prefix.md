---
id: T-QUADRATIC-PREFIX
status: proved
statement: "With adjacent transpositions and the unit 0→1, minimum time to corank ≥k is k(k+3)/2−1 for 1≤k≤n−1. For the unit n−1→0 it is k(k+1)/2. Linear corank can require quadratic time."
requires: [D-ACTIONS]
---

# Corank Prefixes, Rank-Two Cubic Collapses, and a Uniform Sub-Shitov Bound

[Route](main-prefix.md) · Uses [D-ACTIONS](def-actions.md)

<a id="direct-attack-e2-corank-prefix"></a>

This section continues after `#direct-attack-rv26-structural-reductions` (`deb593a`) and executes via `py run.py script scripts/direct_attack/check_e2_corank_prefix.py`. Let $\lambda_k$ denote the minimum word length reaching corank at least $k$, with $\operatorname{rt}(A)=\lambda_{n-1}$. Keep the Stage 1–2 notation for strongly connected simple automata $\mathcal E_2$ of former rank two with local group $C_2$: active pair count $P=|\Lambda|$, pair density $\gamma=P/\binom{n}{2}$, radical annihilator $T=V\operatorname{Jac}(R)$, radical dimension $h=\dim T$, head dimension $d=n-1-h$, and minimum rank-two singleton count $k_{\min}$. Define Shitov's 2019 benchmark constant
$$
S=\frac{7}{48}+\frac{15625}{798768}=\frac{8257}{49923}=0.165394707850089\ldots .
$$

<a id="direct-attack-e2-corank-prefix--refutation-and-fast-sweeps"></a>
## Refutation of the unrestricted linear-corank prefix conjecture and fast bounded-alphabet sweeps

Three explicit $\mathcal E_2$ families require $\frac12\varepsilon^2 n^2 + O(n)$ letters for corank $\lceil\varepsilon n\rceil$, including at $\gamma=1$ and at $h=1$ with $1-\gamma=O(n^{-2})$.

1. **Irreducible adjacent-transposition path families ($\gamma=1$, $h=0$, $k_{\min}=1$).** Let $Q=\{0,\ldots,n-1\}$, take all adjacent transpositions on $Q$, and take one unit fold $b$ fixing all states outside its source.
   - With $b(0)=1$, the exact corank profile is $\lambda_0=0$ and $\lambda_k=\frac{k(k+3)}{2}-1$ for $1\le k\le n-1$. Endow the hole set $Q\setminus X$ with weight equal to the sum of its labels. Each swap changes the weight by at most $1$; a productive $b$ adds hole $0$ with zero weight change, while a neutral $b$ moves hole $0$ backwards or leaves $X$ unchanged. The first step reaching corank $k$ is a productive $b$ whose holes include $0$ and exclude $1$, forcing at least $k$ productive folds and total hole weight at least $2+\cdots+k$. Equality maintains $\{0,2,\ldots,j\}$ at corank $j$ by shifting $\{2,\ldots,j\}$ right by one ($j-1$ descending swaps), moving hole $0$ to $2$ (two swaps), and applying $b$.
   - With $b(n-1)=0$ (`averaging/n`), reversed hole weights $n-1-i$ yield exact $\lambda_k=\binom{k+1}{2}$ for $0\le k\le n-1$, realized by keeping $0$ occupied and sliding all $j$ holes immediately left of $n-1$ before each productive $b$.
   - Because adjacent swaps generate $\mathrm{Sym}(Q)$, the group on the augmentation module is irreducible and conjugacy produces every unit fold, pair, pair swap, and singleton rank-two fibre, giving $(h,\gamma,k_{\min})=(0,1,1)$.

## Verification sources

- [check_e2_corank_prefix.py](../scripts/direct_attack/check_e2_corank_prefix.py)
