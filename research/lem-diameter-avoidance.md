---
id: L-DIAMETER-AVOIDANCE
status: proved
statement: "In a strongly connected synchronizing DFA let b bound all pair merge times within a nonempty proper F. If Q cannot avoid F within H=s+r(n−1+b) letters, integers s≥0,r≥1,b≥0, then maximum defect D(H)≥D(s)+r."
requires: [D-RESET-PROFILE]
---

# Turning intervals of slow rank loss into avoidance of fixed sets

[Route](main-reset.md) · Uses [D-RESET-PROFILE](def-reset-profile.md)

<a id="global-diameter-avoidance"></a>

Consider a strongly connected synchronizing automaton. Keep the
notation $D(t)$ for maximum defect within $t$ letters and write
$\mu(p,q)$ for minimum merge time. For nonempty $F\subsetneq Q$
write $a(F)=\min\{|w|:Qw\cap F=\varnothing\}$ and define
$$
 b(F)=\max_{p,q\in F}\mu(p,q)
$$
with $\mu(p,p)=0$. This parameter allows a separate merger for
each pair. Write $A_j$ for the maximum of $a(F)$ over sets of
size $j<n$, with $A_0=0$. These maxima are finite, since one
can route a reset state outside any proper set.

**Lemma 6.** For integers $s\ge0$, $r\ge1$ and $b\ge b(F)$,
$$
 a(F)>s+r(n-1+b)\quad\Longrightarrow\quad
 D(s+r(n-1+b))\ge D(s)+r.                                           \tag{A1}
$$
Set
$$
 B(b)=\min_{s\ge0,\ r\ge1}
  \{s+r(n-1+b):D(s+r(n-1+b))-D(s)<r\}.
$$
Then $B$ is nondecreasing and
$$
       a(F)\le B(b(F)),\qquad A_{j+1}\le A_j+B(A_j)
                           \quad(0\le j<n-1).                       \tag{A2}
$$

*Proof.* Start with an image $X$ attaining defect $D(s)$.
If $|X|\ge2$, some word of length at most $n-1$ sends a number
of inputs from $X$ different from one into $F$, by the row span
argument in (S5). In the zero case we have avoided $F$. In the
other case two inputs already agree or their distinct outputs in
$F$ merge within $b$ letters. We obtain a strict rank drop in at
most $n-1+b$ steps. From a singleton we can route outside $F$
within $n-1$ letters. Iteration proves (A1). The defining minimum
exists by taking $r=n$. Decreasing $b$ preserves the strict test
for the same $s,r$ by monotonicity of $D$, proving monotonicity of
$B$.

For a set $F$ of size $j+1$, avoid all but one of its points with
a word $u$ of length at most $A_j$. If $Q u$ still meets $F$,
then $U=u^{-1}F$ is a fibre of $u$. If $U=Q$, the word $u$ is a
reset and appending at most $n-1$ letters avoids $F$. Otherwise
$b(U)\le |u|$, and a word avoiding $U$ followed by $u$ avoids
$F$. Since $B(b)\ge n-1$, both cases give (A2). $\square$

The recursion relates two questions in
[Szykuła's survey, Sections 2.2–2.4](https://arxiv.org/abs/2608.24245).
In particular the cost of the second step depends on the extra
defect on an interval, even if most of the defect is already
present at its left endpoint.
