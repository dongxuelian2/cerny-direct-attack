---
id: L-COMMON-SPLITS
status: proved
statement: "Under (PF7), if partition blocks and the k marked columns from one first failing word all have size ≤2, the successive split weights of (PF11) satisfy w₁≥⋯≥w_k."
requires: [L-FAULT-BASIS]
---

# One language per depth, including first omissions

[Route](main-budgets.md) · Uses [L-FAULT-BASIS](lem-fault-basis.md)

The first $i$ factors in (PF8) describe **every linear
observation** that changes for the first time at step $i\le k$.
Indeed if a column $v$ is constant on the rows through $i-1$,
then
$$
 (\chi_B D_{a_1\cdots a_i}-X_0)v
                = (X_i-X_0)v\prod_{j=1}^i\sigma_j(a_j).
$$
This follows by the leading coefficient calculation in (PF8)
and the fact that the coefficients sum to one. Let $L_i$ be
the states at distance $i$ from $B$, with $L_0=B$, and
$O_i\subseteq B$ the states first omissible at $i$. For any
$i\ge1$ with $L_i\cup O_i$ nonempty, all these first events
occur on **exactly the same words** of length $i$. Take the
individual coordinate columns. Each first change is $+1$ or
$-1$ in its prescribed direction, so no negative product is
possible. By varying one letter at a time, $\sigma_j$ takes
only $0,1$ for every $j\le i$. The words in question are the
Cartesian product of the sets of letters with value one.
In particular the shortest arrival languages for different
depths are successive initial segments of a common list.

There is also a condition on the original state graph. For
$0\le i<\max\{l:L_l\ne\varnothing\}$ and any letter $f$,
$$
 L_i f\cap L_{i+1}=
 \begin{cases}L_{i+1}&\sigma_{i+1}(f)=1,\\
 \varnothing&\sigma_{i+1}(f)=0 .
 \end{cases}
$$
Append $f$ to the chosen $i$-letter prefix, which contains
all of $L_i$ in its image from $B$. Only these states can
supply $L_{i+1}$, and the action is injective on the image.
Thus $|L_{i+1}|\le |L_i|$. None of these conclusions requires
binary blocks.

## The common sequence of splits

There is an additional interpretation of (PF7) when the
partition blocks and the $k$ marked columns $Z_1,\ldots,Z_k$
have size at most two. For instance, this holds if $U_t=Q$
and $G_t$ is triangle-free, since every such column is a
clique of $G_t$. The assumption on the columns is only needed
for **one** choice of the first failing word and mark.

Write $C'=Q\setminus B$ and use a symbol $0$ outside $Q$.
Each partition block contains a label $b\in B$ and at most
one other point $x_b\in C'$, putting $x_b=0$ for a singleton.
A transversal has coordinates $y_x$ on $C'$, with $y_0=0$,
and coordinate $1-y_{x_b}$ at $b$. Each marked column $Z_j$
for $1\le j\le k$ also contains one $b\in B$ by (PF4) on
$X_0$. Write its other point as $x$, again using $0$ if
necessary. The condition of hitting this column once reads
$$
                            y_x=y_{x_b}.
$$
Draw the edge $\{x,x_b\}$ with index $j$. The $k$ equations
are independent on the transversal directions by (PF9).
Thus there are no loops, repeated edges or cycles, and these
edges form a tree on $C'\cup\{0\}$.

At step $i$ delete the edges numbered $1,\ldots,i$. The remaining
components are exactly the classes of coordinates which agree
on **every** compatible $D$-set at $t+i$, with the zero class
consisting of coordinates still absent. Indeed (PF6) forces
the remaining equations, and the affine dimension $i$ in (PF7)
is the dimension of their full solution space in the $y$
coordinates. This proves in particular that the sequence of
partitions is intrinsic. The tree representing it need not be
unique. At each step a single class splits into two.

Orient the edge numbered $i$ so that its coordinate difference
is $+1$ on $X_i$. This is possible by (PF4). The difference is
zero on $X_0,\ldots,X_{i-1}$. The proof of (PF8) therefore gives,
for its oriented endpoints $x,x'$,
$$
 y_x(Ba_1\cdots a_i)-y_{x'}(Ba_1\cdots a_i)
                 =\prod_{j=1}^i\sigma_j(a_j).                   \tag{PF10}
$$
When the class of $0$ splits, the detached class is $L_i$.
At other steps the product detects the first distinction of
previously inseparable states.

There is a single monotone quantity for both kinds of steps.
Let $w_i$ be the size of the detached class for a split at
$0$, and the smaller child size for every other split. Then
$$
                      w_1\ge w_2\ge\cdots\ge w_k.               \tag{PF11}
$$
In fact put $H_i=\operatorname{aff}\{X_0,\ldots,X_i\}$.
The $\ell_1$ distance from $X_i$ to $H_{i-1}$ is $2w_i$.
On the split class the two new values are zero and one.
The old common value is fixed at zero in the class of $0$,
and otherwise can be chosen freely to minimize total absolute
error. The other classes can stay unchanged, and each varying
coordinate costs twice its change because its partner changes
oppositely. Finally $D_{f_{i+1}}$ sends $X_i$ to $X_{i+1}$
and $H_{i-1}$ into $H_i$ by (PF7). It contracts the $\ell_1$
norm weakly, proving (PF11).
