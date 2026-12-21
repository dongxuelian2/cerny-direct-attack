---
id: T-OVERFLOW
status: proved
statement: "For a complete synchronizing n-state DFA, 0<a<1 and λ>0, some row 0≤x≤1−a has 2(1−a)|x|≥min_v(rank(v)+λ|v|)−2an and ∑ L_a((xw)_q)≤λ|w| for every w, where L_a(t)=(t−1+a)₊²−(t−1)₊²."
requires: [D-RESET-PROFILE]
---

# Reset time, total excess mass and a common cover of the states

[Route](main-reset.md) · Uses [D-RESET-PROFILE](def-reset-profile.md)

<a id="global-capacity"></a>

Use right actions on a complete synchronizing automaton with $n\ge2$ states,
arbitrary finite alphabet, reset threshold $R$ and $N=\binom n2$.
Write $xw$ for the pushforward of a nonnegative row $x$ and $|x|$ for
its total mass. A fibre of $u$ is a nonempty set $u^{-1}\{q\}$.
The [fibre discrepancy argument](https://github.com/dongxuelian2/cerny-direct-attack/blob/07d6b70fed48e7b0295f427236b8efc4a23ca5f8/PROOF.md#cycle-rank)
uses a prescribed total mass. Here we price the initial mass as well.
This gives a common cover of the states and a bound on the total
overflow at every intermediate word.

**Theorem 1.** Let $0<a<1$ and $\lambda>0$. There exist a nonnegative
row $x$ and a probability law on words $u$ with $|u|\le n/\lambda$
having the following properties. Write $F_u(i)$ for the fibre at input
$i$, $m_F=x(F)$, $t_F=(xw)(F)$, $d_F=(1-m_F)_+$ and
$g_i=\mathbb E d_{F_u(i)}$.

1. Each $x_i\le1-a$, and
   $$
   2(1-a)|x|\ \ge\
   \min_v\{\operatorname{rank}(v)+\lambda |v|\}-2an .
   \tag{C1}
   $$
2. Every word $w$ satisfies
   $$
   \sum_{q\in Q} L_a((xw)_q) \le \lambda |w|,\qquad
   L_a(t)=\begin{cases}
   (t-1+a)_+^2&0\le t\le1,\\
   a^2+2a(t-1)&t\ge1 .
   \end{cases}                                                   \tag{C2}
   $$
3. We have $0\le g_i\le a$ with equality $g_i=a$ on the support of
   $x$. For every word $w$,
   $$
   2\sum_i(xw)_i(a-g_i)+
   \mathbb E\sum_{F\text{ fibre of }u}
       \left( ((1-t_F)_+-d_F)^2+2d_F(t_F-1)_+\right)
      \le\lambda |w| .                                            \tag{C3}
   $$
   In a strongly connected automaton with $|x|>0$, the same cover
   satisfies $a-g_i\le n(n-1)\lambda/(2|x|)$ at every state.

*Proof.* Set $f(t)=1-(1-t)_+^2$ for $t\ge0$, and maximize
$$
 J(z)=\min_v\left\{\sum_q f((zv)_q)+\lambda |v|\right\}-2a|z|
 \quad(z\ge0).
$$
The empty word bounds the minimum by $n$, so a finite set of words
suffices. For any row $y$ clip each entry at $1-a$, obtaining $y'$.
For each $v$ the loss in the sum of $f$ under clipping is at most
$\sum_i(f(y_i)-f(y'_i))$, by decreasing marginal increments.
Hence $J(y')-J(y)\ge\sum_i L_a(y_i)$. Compactness on the clipped
box gives a global maximizer $x$. The all-ones row and $f(t)\le2t$
give (C1). Since $J(xw)\ge J(x)-\lambda|w|$ by concatenation,
clipping $xw$ gives (C2).

Call a word active if it attains the minimum at $x$. At the maximum,
a convex combination of the active gradients has entries zero
where $x_i>0$ and nonpositive elsewhere. Indeed, if their convex hull
missed this closed cone, strict separation would give a direction
nonnegative at zero coordinates with positive derivative for every
active word. A sufficiently small move in that direction increases
the finite minimum. The gradient for $u$ has entries
$2d_{F_u(i)}-2a$, giving the desired law and the assertions on $g$.
For $m,t\ge0$ and $d=(1-m)_+$ we have
$$
 f(m)+2d(t-m)-f(t)=((1-t)_+-d)^2+2d(t-1)_+ .
$$
Compare each active $u$ with $wu$, sum this identity over its fibres,
and average. The linear term is $2(xw-x)g=-2\sum_i(xw)_i(a-g_i)$.
This proves (C3). Routing an atom of mass at least $|x|/n$ to any
state within $n-1$ steps proves the last assertion. $\square$

**Consequences at the cubic scale.** Every pair merges in at most $N$
letters by a shortest path of distinct unordered pairs. Thus
$R\le |v|+(\operatorname{rank}(v)-1)N$ for all $v$.
If $R\ge\delta n^3$ for a fixed $0<\delta<1/2$, take
$\lambda=1/N$ and $a=\delta/2$. Then $|x|\ge\delta n/2$,
$g_i=a+O_\delta(1/n)$ under strong connectivity, and
$$
 \sum_q ((xw)_q-1)_+\le |w|/(2aN).
$$
In particular, for every $s>0$, the number of coordinates above
$1-a+s$ is at most $|w|/(N L_a(1-a+s))$. The same estimate applies
to one word chosen after inspecting the entire row and the law.
Conversely, any sequence with $|x|\ge c n$ and
$\sum_q((xw)_q-1)_+\le C|w|/n^2$ for every $w$, with fixed
$c,C>0$, has $R\ge(cn-1)n^2/C$ by evaluation at a reset.
