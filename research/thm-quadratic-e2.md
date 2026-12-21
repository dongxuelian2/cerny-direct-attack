---
id: T-QUADRATIC-E2
status: proved
statement: "Reducible simple E₂ families with h=1 have exact thresholds n²−5n+7 for ternary n≥4 and n²−6n+11 for binary n≥6. Both ratios rt/d² tend to one."
requires: [D-RADICAL-HEAD]
---

# Extremal reducible $\mathcal E_2$ families and exact classification for $d\le 3$

[Route](main-e2.md) · Uses [D-RADICAL-HEAD](def-radical-head.md)

<a id="direct-attack-open-problem-81--extremal-families-and-d3"></a>

**Theorem (Ternary and binary quadratic families attaining $\operatorname{rt}/d^2\to 1$ and $\operatorname{rt}/(n-1)^2\to 1$).**
1. *Ternary family ($n\ge 4$).* Put $m=n-2$, $C=(0,4,5,\ldots,n-1,2)$ with cyclic successor $r$, $a=(1\,3)$, $b|_S=(0,1,1,0)$ on $S=\{0,1,2,3\}$ fixing $O$, and $c|_C=r$, $1c=0$, $3c=r(0)$. Then $A\in\mathcal E_2$ is simple with $T=\mathbb C(\delta_0-\delta_1+\delta_2-\delta_3)$, $(h,d,|\Lambda|,k_{\min})=(1,n-2,\binom n2-3,1)$ for $n\ge 5$ ($k_{\min}=2$ at $n=4$), and exact reset threshold
   $$
   \operatorname{rt}(A)=m(m-1)+1=n^2-5n+7=d^2-(n-3).
   $$
   Its two shortest reset words are $(ba c^{m-1})^{m-2}ba x$ ($x\in\{b,c\}$), both killing $T$ at step $1$.
2. *Binary family ($n\ge 6$).* Put $m=n-2$, $C=\mathbb Z/m\mathbb Z$, $A=m$, $B=m+1$, $p=m-1$, and $x=m-2$. Let $K$ act as $r$ on $C$ with $AK=1,BK=0$, and let $P$ swap $p,A$, map $x\mapsto B$, and fix all other states. Then $A\in\mathcal E_2$ is simple with $T=\mathbb C(\delta_0+\delta_B-\delta_p-\delta_A)$, $(h,d,|\Lambda|,k_{\min})=(1,n-2,\binom n2-3,1)$, and exact reset threshold
   $$
   \operatorname{rt}(A)=(m-1)^2+2=n^2-6n+11=d^2-(2n-7).
   $$
   The word $PK^m(PK^{m-1})^{m-3}PK$ is one of exactly $2^{m-2}$ shortest reset words, all beginning with $PK$ and killing $T$ at step $2$.

*Proof.* In the ternary family, every reset word factors on $C$ into blocks $uc$ ($u\in\{a,b\}^*$) inducing $r$ or $fr$ ($f:2\mapsto 0$ fixing $C\setminus\{2\}$) plus a suffix $v\in\{a,b\}^*$; realizing $fr$ costs at least $bac$ and terminal reset from $\{0,2\}$ costs $bab$. Taking preimages backward from the terminal singleton keeps every intermediate subset a cyclic interval of $C$, and each of the $m-1$ strict expansions moves the interval's left endpoint from $0$ to $2$ while inverse rotations step it back by $1$, forcing $(m-1)(m-2)+2(m-2)+3$ letters; equality is attained by $(bac^{m-1})^{m-2}bax$. Simplicity follows because $(C,r,f)$ makes all ordered pairs in $C$ mutually reachable, every outside pair enters $C$ via $c$ or $ac$, and $\{0,2\}b,\{0,2\}ba$ force $1,3$ into the collapsed class of $0$. Rank-two images omit precisely $\{1,2\},\{1,3\},\{2,3\}$, while exterior singleton cuts and $\{1,2\},\{0,3\},\{2,3\}$ span $W_{\mathcal F}$ of rank $n-1$, giving $h=1$ and $k_{\min}=1$ ($n\ge 5$).

In the binary family, blocks $P^jK$ act on $C$ as $r$ ($j=0$), $Ur$ ($j$ odd, $U:x\mapsto p\mapsto 0$), or $Vr$ ($j\ge 2$ even, $V:x\mapsto p$). Backward preimages on $C$ remain cyclic intervals whose strict expansions start at $s_i\in\{0,-1\}\bmod m$ ($1\le i\le e$, $e\ge m-1$), with at least $m-1+s_i-s_{i+1}$ inverse rotations between successive expansions, $s_e=-1$, and a $V^{-1}$ charge when $s_1=-1$, summing to at least $(e-1)(m-1)+e+2\ge(m-1)^2+2$. Simplicity, $(h,|\Lambda|,k_{\min})=(1,\binom n2-3,1)$, and equality via $PK^m(PK^{m-1})^{m-3}PK$ (with $2^{m-2}$ shortest words from choosing $s_1,\ldots,s_{m-2}\in\{0,-1\}$) follow analogously. $\square$
