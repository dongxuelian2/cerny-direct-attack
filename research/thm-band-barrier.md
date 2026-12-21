---
id: T-BAND-BARRIER
status: proved
statement: "On the simple 3m-state rotation, unit and mod-m fold family for m≥2, the band graph of circular distances ≥m has at most 2k new preimage pairs through length k including diagonal preimages, yet some entry distances are quadratic."
requires: [T-FILTERED-DOUBLING]
---

# A simple band graph with bounded leakage

[Route](main-subcubic.md) · Uses [T-FILTERED-DOUBLING](thm-filtered-doubling.md)

**Theorem 10, part 3.** *(Simple $O(1)$-leaky band-graph barrier)* *For every $m\ge 2$ ($n=3m$), define $\mathcal B_m^{\mathrm{band}}=(\mathbb Z/n\mathbb Z,\{a,b,u\})$ by $xa:=x+1\bmod n$, $xb:=0$ if $x=n-1$ else $x$, and $xu:=x\bmod m$. Then $\mathcal B_m^{\mathrm{band}}$ is strongly connected, synchronizing, and simple with $D^{\mathrm{tr}}=0$. On $G_0:=G_{\mathrm{band}}(1/3)$ ($\{x,y\}\in E(G_0)\iff d_{\mathbb Z/n\mathbb Z}(x,y)\ge m$), which is $(m+1)$-regular with $|E(G_0)|=\frac{3m(m+1)}{2}=\frac{1}{6}n^2+\frac{1}{2}n$, $\alpha(G_0)=m=n/3$, all $u$-fibre pairs inside $E(G_0)$, and $e_{G_0}(Qu)=0$, the single-step backward leakages $|g^{-1}(G_0\cup\Delta)\setminus G_0|$ are $0$ for $g\in\{a,u\}$ and $2$ for $g=b$. Moreover, for every $k\ge 1$,*
   $$
   \Bigl|\bigcup_{|w|\le k}w^{-1}(G_0\cup\Delta)\setminus G_0\Bigr|\le 2k,
   $$
   *with exact shortest entry distance $\Phi(p,q)=\min\bigl(dn-p,\,(m-d)n-q\bigr)$ for every $\{p,q\}\in\overline{G_0}$ oriented as $q\equiv p+d\pmod n$ with $1\le d\le m-1$ and $p,q\in\{0,\ldots,n-1\}$.*

*Proof.* The restriction $(\mathbb Z/n\mathbb Z,\{a,b\})$ is $\mathcal C_n$, which is strongly connected, synchronizing, and simple with $D^{\mathrm{tr}}=0$. On $G_0=G_{\mathrm{band}}(1/3)$, $(m+1)$-regularity, $|E(G_0)|=\frac{3m(m+1)}{2}$, $\alpha(G_0)=m$ (since $3m-2\le n$), $u$-fibre containment in $E(G_0)$, and $e_{G_0}(Qu)=0$ follow directly from $d_{\mathbb Z/n\mathbb Z}(x,y)\ge m$. Because $a\in\operatorname{Aut}(G_0)$ and $Qu\subseteq\alpha(G_0)$, $a$ and $u$ have zero backward leakage, while $b$ maps $n-1\mapsto 0$ and fixes all remaining states, so $b^{-1}(G_0\cup\Delta)\setminus G_0=\{\{0,n-1\},\{2m,n-1\}\}$ (sent to $\Delta$ and $\{2m,0\}\in G_0$ respectively) has size $2$. For $\{p,q\}\in\overline{G_0}$ oriented as $q\equiv p+d\pmod n$ with $1\le d\le m-1$ and $p,q\in\{0,\ldots,n-1\}$, direct case checking yields $\Phi(pg,qg)\ge\Phi(p,q)-\mathbf 1_{g\ne u}$ (and $\{p,q\}g\in G_0\cup\Delta$ implies $\Phi(p,q)=1$): under $a$, $(p,q)$ shifts by $+1\bmod n$ with fixed $d$, reducing each coordinate by at most $1$ (with any wrapped coordinate resetting to $0$); under $b$, pairs avoiding $n-1$ are fixed, $p=n-1$ maps $(n-1,d-1)\mapsto(0,d-1)$ (entering $\Delta$ iff $d=1$, where $\Phi=1$, and replacing $dn-(n-1)=(d-1)n+1$ by $(d-1)n$ when $d\ge 2$), and $q=n-1$ maps $(n-1-d,n-1)\mapsto(n-1-d,0)$ (entering $G_0$ iff $d=m-1$, where $\Phi=1$, and replacing $(m-d)n-(n-1)=(m-d-1)n+1$ by $(m-d-1)n$ when $d\le m-2$); under $u$, setting $p'=p\bmod m\le p$ and $q'=q\bmod m\le q$, either $p'<q'$ preserves $d'=d$ or $p'>q'$ reverses orientation to $(q',p')$ with $d'=m-d$, giving $\Phi(pu,qu)\ge\Phi(p,q)$ in both cases. Conversely, $a^{n-1-p}b(a^{n-1}b)^{d-1}$ merges $\{p,q\}$ in $dn-p$ steps and $a^{n-1-q}b(a^{n-1}b)^{m-1-d}$ maps $\{p,q\}$ into $G_0$ in $(m-d)n-q$ steps. For every $t\in\{1,\ldots,k\}$, each condition $dn-p=t$ and $(m-d)n-q=t$ yields at most one pair via Euclidean division by $n$, proving $\bigl|\bigcup_{|w|\le k}w^{-1}(G_0\cup\Delta)\setminus G_0\bigr|=|\{\Phi\le k\}|\le 2k$.
