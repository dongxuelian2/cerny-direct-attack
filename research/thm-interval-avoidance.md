---
id: T-INTERVAL-AVOIDANCE
status: proved
statement: "In the same DFA take 1≤k<n, integers H_i>s_i≥0, e_i=D(H_i)−D(s_i), p_0=0, p_i−p_{i−1}=s_i+(e_i+1)(n−1+p_{i−1})≤H_i. Every i-set is avoidable within p_i for i≤k and R≤np_k+(⌊n/(k+1)⌋−1)binom(n,2)."
requires: [L-DIAMETER-AVOIDANCE]
---

# several intervals

[Route](main-reset.md) · Uses [L-DIAMETER-AVOIDANCE](lem-diameter-avoidance.md)

**Theorem 7 (several intervals).** For any $1\le k<n$ choose
integers $s_i\ge0$, $H_i>s_i$ and put
$e_i=D(H_i)-D(s_i)$ for $1\le i\le k$.
Starting at $p_0=0$, suppose
$$
   p_i=p_{i-1}+s_i+(e_i+1)(n-1+p_{i-1}),
       \qquad p_i-p_{i-1}\le H_i\quad(1\le i\le k).                  \tag{A3}
$$
Then $A_i\le p_i$ for $i\le k$. In particular, writing $N=\binom n2$,
$$
   R\le n p_k+\left(\left\lfloor\frac n{k+1}\right\rfloor-1\right)N.
                                                                         \tag{A4}
$$
For one common pair $s,H$ and $e=D(H)-D(s)$ it suffices that
$$
       p_k=\left(n-1+\frac{s}{e+1}\right)
                       ((e+2)^k-1)\le H .                           \tag{A5}
$$

*Proof.* The interval beginning at $s_i$ of length
$(e_i+1)(n-1+p_{i-1})$ lies inside $[s_i,H_i]$. Thus (A1) with
$r=e_i+1$ and (A2) give $A_i\le p_i$ by induction.
While the current rank exceeds $\lfloor n/(k+1)\rfloor$, some
fibre has size at most $k$. Prepend a word avoiding that fibre.
This reduces rank by at least one. Finish by pair mergers.
Solving the constant-coefficient recursion gives (A5). $\square$

**Consequences.**

* Suppose that for some $\delta>0$ there are integers
  $s=O(n^{2-\delta})$ with $D(n^2)-D(s)=n^{o(1)}$ or zero.
  Then $R=o(n^3)$, even for linear $D(s)$. For each fixed $k$,
  (A5) gives $p_k=o(n^2)$ with $H=n^2$. Apply (A4) and let $k$
  increase after taking the upper limit in $n$.
* More quantitatively, $R\ge\gamma n^3$ and $1/(2(k+1))<\gamma$
  force, for every $s\le n^2$,
  $$
     n(e+2)^k+s(e+2)^{k-1}\ \ge\ c_{\gamma,k} n^2,
     \qquad e=D(n^2)-D(s),                                          \tag{A6}
  $$
  where one may take $c_{\gamma,k}=(\gamma-1/(2(k+1)))/2$.
  Indeed, the expression in (A5) is at most twice the left side
  of (A6). If it exceeds $n^2$ the conclusion follows directly.
  Otherwise apply (A4). Thus a cubic sequence needs extra defect
  of order at least $\min(n^{1/k},n^{\delta/(k-1)})$ after every
  time $s\le n^{2-\delta}$, for fixed $k\ge2$ as above.
* At a fixed quadratic time, let $d(t)$ and $c$ be the profiles
  of (S6). If $d(t)=c$ at a positive continuity point, every proper
  set of pair diameter $O(n)$ is avoidable in $o(n^2)$ uniformly
  for each fixed diameter constant. Indeed choose $s=o(n^2)$ with
  $D(s)/n\to c$ and $H=\lfloor tn^2\rfloor$. Then
  $s+(D(H)-D(s)+1)O(n)=o(n^2)$ in (A1).
  More generally if sets of diameter at most $(b+o(1))n$ require
  avoidance time at least $Tn^2$, then
  $d(t_2)-d(t_1)\ge(t_2-t_1)/(1+b)$ at all continuity points
  $0<t_1<t_2<T$. Apply (A1) with as many complete steps as fit
  between the two times.

For an obstruction formulated using [disjoint inverse sets](https://github.com/dongxuelian2/cerny-direct-attack/blob/9964352812b6048f057a903197715c53b42b4063/global/PROOF.md#packing),
the diameter test applies to every preimage. If $a(F)>T$, then
$a(u^{-1}F)>T-|u|$ for every $|u|\le T$ with $u^{-1}F$ proper,
by concatenation. This lets one choose the suffix $u$ before
applying (A1).
