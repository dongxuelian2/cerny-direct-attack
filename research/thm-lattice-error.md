---
id: T-LATTICE-ERROR
status: proved
statement: "On strongly connected synchronizing sequences let p∈Qv stay separate from Qv∖{p} through B and ∅≠F⊊Q, |Ft|≤2. For arbitrary signed rows y and real c with |c| bounded below by a positive constant and yM_w b_F=c+o(1) uniformly through B, (1+∑ᵢdist(yᵢ,ℤ))(n+|v|+|t|)=o(B) is impossible."
requires: [T-WEIGHTED-ONE-OUTPUT, L-INCIDENCE]
---

# Total distance to the integers for a two-output test

[Route](main-pair-orbits.md) · Uses [T-WEIGHTED-ONE-OUTPUT](thm-weighted-one-output.md) and [L-INCIDENCE](lem-incidence.md)

The row may have arbitrarily many small entries of either sign.
The test value can grow. The argument only uses absolute errors
on tests and the total distance of the entries to integers.

*Proof.* Write $y=m+e$ by rounding each entry to a nearest
integer. Put $D=\|e\|_1$ and $b=n+|v|+|t|$. Suppose
$(1+D)b=o(B)$. We first prove the following assertion for
**every** prefix $s$ ending in $v$ with $|s|\le B/4$:
$$
                    \operatorname{dist}((yM_s)_p-c,\mathbb Z)=o(1).
$$
Fix $q\in F$. On $Qv\setminus\{p\}$ take the nonnegative row
of absolute values of $eM_s$, omitting $p$. It has mass at most
$D$. By [T-WEIGHTED-ONE-OUTPUT](thm-weighted-one-output.md),
applied after division by any fixed $\epsilon>0$, a word $r$ of
length $O_\epsilon((1+D)b)$ takes $p$ to $q$ and sends less
than $\epsilon$ of this absolute mass to $F$. Here the other
positions stay separate from $p$ by protection. Hence
$$
             \operatorname{dist}((yM_s)_p-c,\mathbb Z)
                                     \le \epsilon+o(1).
$$
This proves the assertion uniformly as
$\epsilon$ tends to zero after the limit in $n$.

We also have $\operatorname{dist}(c,\mathbb Z)=o(1)$.
Indeed $P=v^{-1}\{p\}$ is proper, since a reset $v$ followed
by a route outside $F$ contradicts the hypothesis. If
$\operatorname{dist}(c,\mathbb Z)\ge2\delta$ along a subsequence
for some fixed $\delta>0$, every prefix ending in $v$ through
$B/4$ sends at least $\delta$ of $|e|$ to $p$. Keep track of
positions already marked at $p$ at earlier cuts. They stay
separate. A word of length at most $n$ sends all these positions
outside $P$. Otherwise every test of $P$ through $n$ would
read exactly one of them, since two hits would coalesce after
$v$, contradicting [L-INCIDENCE](lem-incidence.md).
For the empty list take the empty word. Append the chosen word
and $v$ and mark the new $p$. Every step accounts for at least
$\delta$ more of the original mass $D$. Even
$\lfloor D/\delta\rfloor+1$ steps cost $o(B)$, a contradiction.

It remains to control the many small errors that can enter a
single test. Starting with the empty word, maintain a prefix $s$
and a set $Z$ of marked positions at its end, initially empty.
Each marked position stays separate from all other current
positions through the remaining budget. Its $yM_s$-weight is
within uniform $o(1)$ of an integer, by the two assertions just
proved at the marking cut and the absence of later mergers with
that position.

If a word $w$ through $n$ sends at least $1/8$ of
$|e|M_s$ **from outside $Z$** to $F$, append $wt$. At some
position at least $1/16$ of this mass has arrived, since
$|Ft|\le2$. Route that position into $P$ and append $v$.
Mark $p$ in addition to the transported old marks. The new
position cannot be an old mark by their separation. This costs
at most $2b$ and charges at least $1/16$ of previously unmarked
mass. At most $16D$ such steps are possible and their total
cost is $o(B)$.

At termination round $yM_s$ on $Z$ to nearest integers, and
on its complement use $mM_s$. Each test of $F$ through $n$
reads at most two marks by separation after $t$. On each such
test the integer row therefore reads $c$ with error at most
$1/8+o(1)$. Every reading equals the integer nearest to $c$,
which is nonzero eventually. Divide by this integer and apply
[L-INCIDENCE](lem-incidence.md) on $Q$. $\square$
