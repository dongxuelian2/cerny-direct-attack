---
id: D-RESET-PROFILE
status: proved
statement: "For a sequence of complete synchronizing DFAs, R_n is the maximum reset threshold at order n, D(L)=max_{|w|≤L}(n−|Qw|), and d(t) is a subsequential limit of D(⌊tn²⌋)/n at continuity points. Write c=d(0+), m=1−c. A stable image A=Qv has |v|=o(n²), |A|=(m+o(1))n and loses o(n) states under every subquadratic word."
requires: [D-ACTIONS]
---

# Reset time, defect and fast-pair conventions

[Route](main-reset.md) · Uses [D-ACTIONS](def-actions.md)

Use right actions and original letters. Write $\operatorname{rt}(\mathcal A)$ for the minimum length of a reset word and $R_n$ for its maximum over complete synchronizing automata on $n$ states and arbitrary finite alphabets. All states can be sent to the unique sink strongly connected component in at most $n(n-1)$ letters. Indeed every sink component is closed, and synchronization rules out two such components. Send one currently external state into the sink along a simple path at each step. States in the sink remain there. At cubic scale this additive cost vanishes.

On strongly connected sequences pass to a subsequence where the nondecreasing finite profiles $D(\lfloor tn^2\rfloor)/n$ converge at continuity points of a nondecreasing $d$. Choose continuity times decreasing to zero sufficiently slowly and words $v$ attaining the corresponding maxima. This gives $|v|=o(n^2)$ and $|Qv|/n\to m=1-d(0+)$. For any $k=o(n^2)$,
$$
0\le |A|-\min_{|u|\le k}|Au|
\le D(|v|+k)-(n-|A|)=o(n)
$$
by comparison with each fixed positive continuity time. The exceptional states can depend on $u$.

For distinct $x,y$, let $\mu(x,y)$ be their shortest merge time. The pair graph gives $\mu\le N=\binom n2$. Let $E_i$ contain the pairs with $\mu\le i$, and $G_i$ be its complement. Let $\tau(S)$ be the shortest length strictly reducing $|S|$. A shortest compression trajectory, followed on its final merging pair, realizes each positive remaining distance exactly. Its last $j\le\tau(S)$ positions give $j$ **distinct** pairs of $E_j$.

For $m>0$, put $H_t=E_{\lfloor tn^2\rfloor}[A]$. In the [return argument](thm-stable-mixing.md), after extraction all its degrees are $(f(t)+o(1))n$ at positive continuity times. The defect profile $d$ is global. The degree profile $f$ is internal to $A$. Here $m$ is a limiting density, whereas in [Problem 4](def-avoid-compress.md) it is an integer codimension.
