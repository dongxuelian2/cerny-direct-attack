---
id: L-LATE-ROW
status: proved
statement: "In the unpadded two-block family k=m−1≥2, |P|≥4, the first compatible (s+1)-set is P∪Y∪{z} at k+2. A later row saves one letter compared with charging the first set alone."
requires: [T-PAID-FLAG, T-TWO-BLOCK]
---

# Why the late row matters on the sharp family

[Route](main-budgets.md) · Uses [T-PAID-FLAG](thm-paid-flag.md), [T-TWO-BLOCK](thm-two-block.md)

Use the unpadded [two-block family](thm-two-block.md#problem4-two-block-proof)
with chain length $k=m-1\ge2$ and $|P|\ge4$. Here $s=|P|+k$.
Take $g=1$, $D=s+1$, $h=k$ and use the $k$ blocks
$\{x_i,y_i\}$ with the remaining points singleton. Each block
merges by $h$ by rotating its pair to $\{x_k,y_k\}$ and
applying $b$.

The first compatible $D$-set is
$B=P\cup Y\cup\{z\}$ at $t=k+2$. For the lower bound on its
arrival, the first $2k$ backwards rotations of the kernel pair
give in $P_{2k}$ the odd cycle with just $\{y_1,z\}$ deleted.
This is a path on $2k+1$ vertices with a unique independent
$(k+1)$-set, containing both ends. By the known lower bound
$c(S)\ge3k+2$, any compatible $D$-set by $k+1$ must use that
set. But every word through $k$ just advances the initial
window, keeping $P$ full. The first possible $z$ at $k+1$
requires the final $a$, and $y_1$ is absent then. At $k+2$
the witnesses $a^k,a^{k+1},a^{k+1}b$ supply all pairs of $B$.

[The exact smaller-defect time](fail-three-step.md#problem4-linear-conjecture-induction-obstruction)
is $c(B)=2k+1$. Thus **any argument charging the full arrival
time and then bounding $c(B)$ alone** costs at least $3k+3$.
For the displayed partition the single-source first failure
has $\ell=k+1$, since an earlier failure would give $c(B)\le2k$.
Its proper prefixes are an integral basis by (PF5).

Now at $t+k-1=2k+1$ there is a second compatible row
$$
               Y_*=P\cup\{x_2,\ldots,x_k,y_1,z\}.
$$
Indeed $Sa^{2k}b$ supplies everything except the last point
of $P$, and each pair with that point was already seen by
$k+1$. Every row from $B$ through $k-1$ steps still gives
one per block after one more $a$. But $Y_*a$ uses both
$x_1,y_1$, from $z,x_k$. This separates $Y_*$ linearly from
the span of **all** those earlier continuations. In particular
(PF6) fails for $L=3k+3$ with no allowance. Equivalently the
first $k$ prefix rows together with $Y_*$ already fill the
$(k+1)$-dimensional space at $2k+1$. The next step forces
exit, giving
$$
                        c(S)\le 2k+1+1+k=3m-1 .
$$
The lower bound makes the one-letter saving exact. This also
shows why it is insufficient to prove a universal improvement
of the single-source bound by one.
