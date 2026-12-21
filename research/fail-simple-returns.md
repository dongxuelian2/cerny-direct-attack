---
id: F-SIMPLE-RETURNS
status: proved
statement: "For every m≥2 a simple synchronizing DFA of former rank two on 2m+3 states has a rank-stable letter image A with minimum return rank ρ_K(A)=m for 1≤K≤m and rt=(m−1)(m+1)+binom(m,2)−1."
requires: [T-SHORT-RETURNS]
---

# Failure of the short-return hypothesis in simple reducible automata

[Route](main-subcubic.md) · Uses [T-SHORT-RETURNS](thm-short-returns.md)

For every $m\ge2$ there is a simple automaton in $\mathcal E_2$ on
$n=2m+3$ states with $h=1$ and a letter $v$ satisfying the stability
hypothesis of the second theorem, yet
$$
\rho_K(Qv)=m\quad(1\le K\le m),\qquad
\operatorname{rt}=(m-1)(m+1)+\binom m2-1.
$$

Take $A=\{0,\ldots,m-1\}$, a square $F=\{0,1\}^2$ sharing the vertex
$00=0$ with $A$, and a disjoint chain $z_1,\ldots,z_m$. Write $B$ for
the union of the square and chain. The alphabet is as follows.

* The map $v$ sends $B$ to $0$ and fixes the other states. Include
  also the letters $v(i\ i+1)$ for $0\le i<m-1$, with the transposition
  applied after $v$.
* On the square allow interchange of the two coordinates and a flip of
  the second bit as separate letters, fixing its complement.
* A letter $a$ sends the whole square to $z_1$ and advances along
  $z_1,\ldots,z_m,1$. A letter $t$ sends a square vertex to $0$ or $z_1$
  according as its first bit is zero or one, and the entire chain to $0$.
  Both letters fix $A\setminus\{0\}$.

The permutations induced on $A$, movement on the square and the path
along the chain give strong connectivity. Any distinct pair can reach
a distinct pair in $A$. Use $v$ if it separates the pair. For two points
of $B$ with at least one chain point, advance by $a$ until the leading
point reaches $1$, then apply $v$. For two square points first use the
coordinate interchange if needed and apply $t$ to obtain $0,z_1$.
Thus any nontrivial congruence identifies all of $A$ by the symmetric
group action. Applying the square permutations and powers of $a$ while
keeping $1$ fixed identifies every state with $1$.

On $A$, $a^{m+1}$ sends $0$ to $1$ and fixes the remainder. Conjugation
by permutations on $A$ gives every individual fold on $A$. Prepending
$v$ and using folds realizes a rank-two idempotent fixing $0,1$, with
a swap in its local group. Its image pair reaches every $\{1,p\}$ with
$p\ne1$ by permutations on $A$, square moves or powers of $a$.
Every nonconstant transformation separates some such pair. Starting
with the idempotent, move its image to that pair, apply the transformation,
then return the distinct outputs to $0,1$ in order as above. This puts
the idempotent in every nonzero ideal modulo resets. Thus it belongs to
the core, as does every rank-two map with outputs $0,1$, since
postcomposition by the idempotent fixes such a map.

The alternating vector on the square spans an invariant line, since each
letter preserves it up to sign or kills it. Every rank-two map kills this
line since its augmentation image is spanned by a state difference.
Conversely an augmentation vector killed by the core is killed by every
word ending in $v$. Subsequent folds and permutations can test each
singleton of $A$ against its complement with outputs $0,1$, and a
constant test already kills every augmentation vector.
Testing $v$ first leaves support in $B$ and total sum zero. Testing
$a^jv$ for $1\le j\le m$ forces all chain tail sums to vanish. Testing
$tv$ and its version preceded by coordinate interchange forces both
coordinate margins to vanish. This leaves exactly the alternating line,
so cut duality gives $h=1$.

Starting from $A$, every image contains at most one member of $B$.
Under projection by $v$ the occupied positions change by adjacent swaps
or a move from $0$ to $1$ when $z_m$ advances. Each such move costs
at least $m+1$ letters other than swaps since the last move or the
start, as a fresh chain traversal is necessary. Thus all words of length
at most $m$ returning $A$ into itself permute it. Moreover,
$D(L)\le n-m+\lfloor L/(m+1)\rfloor$, proving stability.

There must be $m-1$ moves that merge two positions. The last merger
leaves position $1$. The sum of occupied positions starts at $\binom m2$,
stays constant at each merger, increases at each unoccupied-target move,
and drops by at most one per swap. This proves the lower bound. Start
on $Q$ with $a^{m+1}$, obtaining $\{1,\ldots,m-1\}$. From
$\{1,\ldots,j\}$ for $j=m-1,\ldots,2$, shift left by the $j$ successive
adjacent swaps in increasing index order, then apply $a^{m+1}$ again.
The total swap cost is $\sum_{j=2}^{m-1} j=\binom m2-1$.
