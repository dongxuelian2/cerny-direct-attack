# Cuts of a shortest odd relation of inverse sets

## Question and scope

Consider the [uniform subcubic reset problem](../research/main-subcubic.md)
for complete synchronizing automata on $n$ states, with arbitrary finite
alphabets. Use [right actions](../research/def-actions.md). All lengths
count original letters.

The [incidence argument](../research/lem-incidence.md) gives inconsistent
equations. [Elimination](../research/prop-column-elimination.md) and
[polynomial protection](../research/thm-polynomial-relation.md) show
that inconsistency can require many equations. Here we use the length of
a *shortest* inconsistency as a distance. A long distance gives a large
Hamming cube on which we can compare **every** linear combination, even
between different words. The estimates below concern arbitrary actions
of the original letters. In particular the number of states omitted by
a letter does not enter.

The structural conclusion is in [Section 6](#6-cutting-the-list-and-choosing-states).
The list is fixed once. Different cuts of its indices can be prescribed
successively, with states witnessing the cuts that must stay distinct
under a common continuation. There is also a law on matchings that
works in expectation for all cuts simultaneously. The
[three-list construction](#5-three-lists-in-a-synchronizing-automaton)
explains why the short word producing the protected point matters.
The unrestricted reset bound remains open.

## 1. An extra coordinate

Let $Q$ be the state set. Suppose $n\ge2$ and the automaton is strongly
connected and synchronizing. Fix $\varnothing\ne P\subsetneq Q$. In
$V=\mathbb F_2^Q\oplus\mathbb F_2$ put
$$
 c(w)=(\mathbf1_{w^{-1}P},1),\qquad e=(0,1),\qquad
 T_u(f,s)=(M_u f,s).
$$
Thus $T_uc(w)=c(uw)$ and $T_u e=e$. For $t\ge n$ define
$$
 d(t)=\min\{r:e=c(w_1)+\cdots+c(w_r),\quad |w_i|\le t\}.       \tag{1}
$$
The last coordinate makes $r$ odd. In the first $n$ coordinates
each state must belong to an even number of the inverse sets.
In particular $d(t)=1$ exactly when a word through $t$ avoids $P$.

**Lemma 1.** The minimum exists, is nonincreasing and satisfies
$1\le d(t)\le n+1$. Every minimizing list is linearly independent
in $V$.

**Proof.** The spans of the $c(w)$ through successive lengths start
in dimension one. Equality at one step makes the span invariant under
every $T_a$ and hence final. By dimension the span through $n$ is
final. It contains $e$ since a reset followed by a route to a state
outside $P$ avoids $P$. Now use a basis. A dependence among terms of a
shortest expression would allow deletion of a nonempty sublist. This
also excludes repetitions. $\square$

Fix one minimizing list in (1), write $r=d(t)$, and set
$$
 C_u a=\sum_{i=1}^r a_i c(uw_i)
 \qquad(a\in\mathbb F_2^r).
$$
In particular $C_u\mathbf1=e$ for every $u$. For $L\ge0$ write
$D=d(t)-d(t+L)$. Let $\ell(z)$ be the fewest summands expressing
$z$ using columns $c(w)$ through $t+L$, with $\ell(0)=0$ and
$\ell(z)=+\infty$ outside their span. Write $|a|$ for Hamming weight.

## 2. All the losses caused by one prepend

**Theorem 2.** For every $|u|\le L$ and every $a$,
$$
             |a|-D\le \ell(C_u a)\le |a|.                       \tag{2}
$$
There is a set $E_u\subseteq [r]$ with $|E_u|\le 2D$ such that
every vector of $\ker C_u$ is supported in $E_u$. In particular, for
$i\notin E_u$ the column $\mathbf1_{(uw_i)^{-1}P}$ in the original
state space occurs in **no even dependence** on the list. For all
suffixes of a given $u$ the same $E_u$ works.

**Proof.** Express $e$ by using a shortest expression of $C_u a$ and
the $r-|a|$ unused terms of the transported list. This costs at least
$r-D$, proving (2). It also gives the same estimate for the distance
between any two images, by adding their coefficient vectors.

Take $E_u$ to be the union of supports in the kernel. Each of these
coordinates is nonzero with probability $1/2$ in a uniform kernel
vector, by translation by a witness. Its expected weight is
$|E_u|/2$, and (2) bounds every such weight by $D$. The kernel can
only grow as letters are prepended. Thus $E_u$ contains $E_v$ for
every **suffix** $v$ of $u$, including the empty word. $\square$

Here the order of reading matters. The nested sequence starts at
the empty word and prepends the letters of $u$ from right to left.

For example, if several of the inverse sets have become equal,
every index in a repeated class belongs to $E_u$. Dependencies
among four or more distinct columns are charged to the same set.
For $i\notin E_u$ one can recover $a_i$ from $C_u a$ by a linear
functional on $V$. Indeed the coordinate functional descends to
the image and can be extended from that subspace.

## 3. One matching for every common reading

The next assertion compares two different prepends. The two
coefficient vectors may differ even when their readings agree.

**Theorem 3.** For any $|u|,|v|\le L$ there is a permutation $\pi$
of $[r]$ and a set $B\subseteq[r]$ of size at most $2D^2$ such that
$$
   C_u a=C_v b \quad\Longrightarrow\quad
           a_i=b_{\pi(i)}\quad(i\notin B).                       \tag{3}
$$
The choices work for all $a,b$ simultaneously. For each matched
$i\notin B$ a single linear functional on $V$ reads $a_i$ on the
first list and $b_{\pi(i)}$ on the second.

**Proof.** Work on the vector space
$K=\{(a,b):C_u a=C_v b\}$. By (2),
$\big||a|-|b|\big|\le D$ everywhere on $K$. For a linear form $f$
on $K$ let $m_f$ be its multiplicity among the coordinate functions
$a_i$ minus its multiplicity among the $b_j$, restricted to $K$.
Then
$$
   \sum_f m_f(-1)^{f(a,b)}=2(|b|-|a|).
$$
Distinct characters are orthogonal for the uniform law on $K$.
Indeed a translation where the two forms differ negates their
product. Squaring and averaging gives $\sum_f m_f^2\le4D^2$.
Match equal forms, including zero forms. The unmatched count on
each side is $\frac12\sum_f|m_f|\le2D^2$ by integrality. Complete
the matching arbitrarily. For a matched pair the functional
$(a,b)\mapsto a_i+b_{\pi(i)}$ vanishes on $K$ and hence factors
through $(a,b)\mapsto C_u a+C_v b$. Extend it from the image to $V$
and set one of $a,b$ to zero in turn. $\square$

This proof is the character argument for extension of binary
linear Hamming isometries, with the loss retained in the sum of
squared multiplicity differences. The matching compares coefficient
positions. It need not match the physical subsets themselves.

## 4. A fixed cost for the number of terms

Choose a positive real $\lambda$ and an integer $t\ge n$ minimizing
$d(t)+\lambda(t-n)$. This minimum exists and
$$
      t\le n+n/\lambda,\qquad
      d(t)-d(t+L)\le\lambda L\quad(L\ge0).                       \tag{4}
$$
These follow by comparison with $n$ and $t+L$, using Lemma 1.
Both distances are odd. In particular there is **no** loss at all
if $\lambda L<2$.

Suppose now that a word $v$ and a point $p\in Qv$ satisfy
$$
 p\in Qwv,\qquad pw\notin (Qv\setminus\{p\})w
                                  \qquad (|w|\le H).              \tag{5}
$$
Take $P=v^{-1}\{p\}$, assuming $|Qv|\ge2$, and write $b=|v|+n-1$.
Fix a list as above. At each state $q$ put
$$
           I(q)=\{i:q w_i\in P\}.
$$
Every such set has even cardinality, and their union is $[r]$
if $t\le H$.

**Lemma 4.** If $t+L+b\le H$, then for every word $a$ of length
at most $L$ and every $q\in Qa$ there is a word $s$ through $b$
such that
$$
               c(sa w_i)=c(\varepsilon)\qquad(i\in I(q)).
                                                                    \tag{6}
$$
In particular $|I(q)|\le d(t)-d(t+|a|+b)$.

**Proof.** Route $p$ by a word $g$ through $n-1$ to a preimage
of $q$ under $a$, and use $s=vg$. For a listed $i$, the word
$ga w_i v$ sends $p$ to $p$. Its length is at most $H$. By (5)
it sends no other point of $Qv$ there. This gives (6). Delete
all $|I(q)|$ equal terms of this even sublist from the transported
expression for $e$. The remaining terms prove the bound. $\square$

The same deletion works at several positions, provided each
position is chosen in the current image. After each prepend, every
earlier equality survives. If the new row of indices meets an
already deleted class, retain only the indices still in the
expression. Their number is even, since the retained terms
still sum to $e$. Thus after $j$ such operations at least
$d(t+jb)$ terms survive, whenever $t+jb\le H$. In particular
$$
           d(t)\ge 3+2\lfloor(H-t)/b\rfloor\qquad(n\le t\le H).
                                                                    \tag{7}
$$
At each step some state sees a remaining term by (5), hence sees
at least two. At the end an odd expression cannot have a single
term by (5). This recovers the binary case of
[P-COLUMN-ELIMINATION](../research/prop-column-elimination.md).

**Corollary 5.** Suppose an extracted strongly connected
synchronizing sequence has reset time at least $\delta n^3$ with
$\delta>0$ fixed. After further extraction there is a constant
$A$ and a choice of $P,t$ and one list at each $n$ such that
$r\to\infty$. For **every** fixed $K>0$ and all words $u,v$ of length
at most $Kn$, Theorems 2 and 3 hold with $D\le AK$. Thus at most
$2AK$ indices support all the new even dependences for one word
and at most $2A^2K^2$ matches may fail for two words. The list
precedes the words. If $AK<2$, both conclusions are exact.

Indeed take $H=\lfloor\sigma n^2\rfloor$ and $b=o(n^2)$ from
[R-QUADRATIC-PROTECTION](../research/cor-quadratic-protection.md).
Use $\lambda=A/n$ with $A>4/\sigma$. Now (4) gives $t\le H/2$
eventually, so (7) gives $r\to\infty$. The claimed bounds follow
from (4).

One can instead take the choice of $v,p$ in
[T-POLYNOMIAL-RELATION](../research/thm-polynomial-relation.md)
with $H=n^{2-o(1)}$ and $b=O(n^{2-\xi})$. At price $\lambda=4n/H$
we get $r\ge n^{\xi-o(1)}$. For all $L\le n^{1+\eta}$ the common
exception in Theorem 2 has size at most $n^{\eta+o(1)}$ and the
exception in Theorem 3 has size at most $n^{2\eta+o(1)}$.
Both are $o(r)$ for every fixed $0<\eta<\xi/2$. The two
extractions may use different targets.

## 5. Three lists in a synchronizing automaton

There is a substantial obstruction to extending Theorem 3 by just
adding a third list. It occurs for actual words, even on a long
interval of **zero** loss. We first give the statement to specify
exactly which inference it rules out.

**Theorem 6.** For every sufficiently large odd $r$ and every
integer $m\ge 1000r^2$ there is a strongly connected synchronizing
automaton on $n=\Theta(mr)$ states, a nonempty proper $P$, and
$r$ one-letter words $w_i$ such that, with $H=\lfloor m^2/(4r)\rfloor$,

* $d(t)=r$ for $n\le t\le H$, attained by the $w_i$.
* There are three prepends $u_j$ of lengths zero, one and one.
  For any two lists Theorem 3 gives exact simultaneous readings.
  Yet for **every** linear form $l$ on $V$ with $l(e)=1$,
  $$
             \sum_{j=1}^3
                  \big|\{i:l(c(u_jw_i))=1\}\big|
                      \ \ge\ r/1024 .                             \tag{8}
  $$

In particular even one form reading a single coordinate on each
list is impossible for large $r$. Such a form would automatically
take value one on $e$ and have left side three. We can let $r$ grow
and take $m=2^r$, obtaining $H=n^{2-o(1)}$. Taking $m$ of order
$r^a$ for fixed $a>2$ gives $r=\Theta(n^{1/(a+1)})$ and
$H=\Theta(n^{2-3/(a+1)})$.

### 5.1. A binary space with two weight bounds

Choose a subspace $L\le\mathbb F_2^r$ containing $\mathbf1$ with
$$
 \begin{split}
  |h|&\le 2r/3 &&(h\in L^\perp),\\
  |z|&\ge r/1024 &&(z\in L,\ |z|\text{ odd}).                     \tag{9}
 \end{split}
$$
For existence take $d=\lfloor r/32\rfloor$ independent random
draws from the uniform law on even vectors, and let $L$ be the
orthogonal complement of their span. Any fixed nonempty sum of
the draws is uniform on the same space. Its chance of weight
above $2r/3$ is at most $2\exp(-r/18)$. Indeed for independent
fair bits the exponential moment of their centred sum at $s$ is
$\cosh(s/2)^r\le\exp(rs^2/8)$, by the power series. Use $s=2/3$
and condition on even weight. A union bound over fewer than $2^d$
sums costs $o(1)$. For any odd $z$ of weight below $r/1024$ the
linear form given by $z$ on even vectors is nonzero. The chance
of $z\in L$ is $2^{-d}$. For $\delta=1/1024$ there are at most
$(\mathrm e/\delta)^{\delta r}$ vectors of weight at most $\delta r$
by the binomial expansion of $(1+\delta)^r$. Since
$\delta\log(\mathrm e/\delta)<(\log 2)/32$, the second failure
probability also tends to zero.

Consider the space of triples
$$
  W=\{(v_1,v_2,v_3): v_j\in\mathbb F_2^r,\ |v_j|\text{ even},
                               \quad v_1+v_2+v_3\in L\}.
$$
Every member of $W^\perp$ has the form
$$
    (h+s_1\mathbf1,h+s_2\mathbf1,h+s_3\mathbf1),\qquad
                h\in L^\perp,\quad s_j\in\mathbb F_2.             \tag{10}
$$
Indeed the defining equations of $W$ are the three parity checks
and the checks $(h,h,h)$ for $h\in L^\perp$. Since $|h|$ is even
and $r$ is odd, an odd vector in (10) has either one or three
of the $s_j$ equal to one. Its weight in the first case is
$r+|h|$, and in the second is $3(r-|h|)$. Both are at least $r$.

### 5.2. Realizing the readings

Take a basis of $W$, include its cyclic rotations of the three
positions, and adjoin the zero vector. Denote the resulting set
by $E$. Thus $|E|\le 9r+1$, and $|E|\ge 2(r-1)$ by considering
$(v_1,v_2,v_1+v_2)$ for arbitrary even $v_1,v_2$.

The states are
$$
             (v,b,j)\in E\times\mathbb F_2\times
                                         \mathbb Z/(3m)\mathbb Z .
$$
Take $P$ to be the states with $b=1$. Letter $w_i$ sets $b$ to
$(v_1)_i$, leaving everything else fixed. Use the empty word
$u_1$ and two letters $u_2,u_3$ cyclically rotating the triple
so that its second or third entry respectively comes first.
They leave $b,j$ unchanged. Thus $c(u_kw_i)$ reads $(v_k)_i$
at each state, with last coordinate one. Each list sums to $e$.

Every form $l$ with $l(e)=1$ adds the last coordinate to some
sum of state evaluations. Its readings on the three lists are
therefore $(\mathbf1+v'_1,\mathbf1+v'_2,\mathbf1+v'_3)$ for some
$v'\in W$. Their binary sum belongs to $L$ and has odd weight.
By (9) its weight is at least $r/1024$, which proves (8).

### 5.3. Adding synchronization without shortening the expression

Use representatives $0,\ldots,3m-1$ of the phase $j$. A letter
$a$ advances the phase by one and changes nothing else. For
each $s\in E\times\mathbb F_2$ include a letter $b_s$ acting as
follows.

* At phase zero replace $(v,b)$ by $s$ and set the phase to $m+1$.
* At every other phase keep $(v,b)$ and set the phase to
  $m+(j\bmod m)$.

Routing any phase to zero, applying $b_s$ and rotating again
proves strong connectivity. For synchronization first apply
any $b_s$. All phases now have the form $m+i$ for $0\le i<m$.
For $0\le i<m-1$ the word
$$
                   a^{2m-i}b_s a^i b_s
$$
acts on this interval by moving $m+i$ to $m+i+1$ and fixing the
other phases. The first rotation sends just $m+i$ to zero and
the second rotation never reaches zero on the interval. Apply
these words in increasing order of $i$. Rotate the resulting
common phase to zero and apply $b_s$ once more.

Finally follow the $m$ initial phases $m,\ldots,2m-1$ through
a word, dropping a path when a letter $b_s$ is applied to it at
zero. Surviving phases have distinct residues modulo $m$. Thus
each such letter drops at most one path. After any such letter
at least $m$ advances are needed before another drop. A word
of length at most $H$ therefore drops at most $1+H/m$ paths.

For any list of at most $r$ words through $H$ we have
$r(1+H/m)<m$, so some initial phase survives **all** the words.
Restrict to states at that phase. On them each word reads either
the initial bit $b$ or one coordinate of the triple $v$, with
the choice independent of $v,b$. In an expression for $e$ the
initial bit must occur evenly often, by varying that bit alone.
The remaining coordinate occurrences, counted modulo two, give
an odd vector orthogonal to all of $E$, hence in $W^\perp$.
By (10) they require at least $r$ terms. This proves Theorem 6.
$\square$

This example concerns the passage from (2) to simultaneous
decoding. It gives no cubic lower bound. In fact the displayed
synchronization procedure costs $O(m^2)$. Also, a word of
length at most $H$ cannot collapse $P$ to a point here. More
than one initial phase survives it with distinct final residues,
and each includes an input in $P$. Thus the short fibre in (5)
is extra information that an argument past this obstruction
can use.

## 6. Cutting the list and choosing states

Return to (5). There is a way to compare **many** readings that
uses the short word $v$ directly. We now make cuts of the same
set of $r$ indices. A state $q$ crosses a cut $S\subseteq[r]$
in odd numbers if
$$
                          |I(q)\cap S|\ \text{is odd}.
$$
The number on the other side is then odd too. Put
$m(S)=\min(|S|,r-|S|)$. A set of states is independent through
$h$ if every word of length at most $h$ is injective on it.

Fix $t,T$ with $n\le t$ and $t+T\le H$. Use (1) and put
$D=d(t)-d(t+T)$. We do not assume a price in this section.

**Theorem 7.** Start with any word $z$ of length at most $T$.
In each of
$$
                    1+\left\lfloor\frac{T-|z|}{b}\right\rfloor   \tag{11}
$$
rounds one may prescribe a cut $S$ with $m(S)>D$, after seeing
all earlier choices. It is possible to reply with a state of
$Qz$ crossing that cut in odd numbers so that

* all replies together are independent through $H-T$,
* their sets $I(q)$ are pairwise disjoint.

Consequently the replies give a matching on $[r]$ with one
edge crossing each prescribed cut, in order. An edge for a
round may be chosen immediately, before the next cut.

There is also a conclusion allowing a deletion before the cuts.
Let $E\subseteq Qz$ contain no independent set through $H-T$ of
size (11). There is a **single** $J\subseteq[r]$ with
$|J|\le 2D$ such that
$$
 \begin{split}
   \big(|I(q)\cap S|\text{ even for every }q\in Qz\setminus E\big)
    \quad\Longrightarrow\quad
   S\subseteq J\ \text{ or }\ [r]\setminus S\subseteq J .        \tag{12}
 \end{split}
$$
Each such cut in fact has $m(S)\le D$. Equivalently for the
common exception in (12), the span over $\mathbb F_2$ of the
rows $\mathbf1_{I(q)}$ on $Qz\setminus E$ contains $e_i+e_j$
for all $i,j\notin J$, where $e_i$ are coordinate vectors in
$\mathbb F_2^r$.

**Proof.** Keep a current word $a$ ending in $z$, initially
$z$ itself. The set of available states $Qa$ can only shrink.
For any chosen $q\in Qa$ with $|a|+b\le T$, prepend the word
$s=vg$ of Lemma 4, so $q=pga$. It follows from (5) that
$$
      q\in Qsa,\qquad qh\notin (Qsa\setminus\{q\})h
                                      \quad (|h|\le H-T).        \tag{13}
$$
Indeed $|ga|+|h|\le H$. Also every test containing $q$ meets
$Qsa$ just in $q$, by (6). These exclusions persist on every
later, smaller image even if $q$ itself disappears.

At any stage, delete from the list all indices in the $I(q)$
of the previously chosen states. When choosing states for this
procedure we always exclude previous choices. Their $I(q)$
are therefore disjoint, since all their tests have been isolated.
Each deleted group has even size and its columns agree on the
current image. They agree as augmented columns after prepending
the current $a$, so the remaining columns still sum to $e$.

Suppose that a cut $S$ has no new state crossing in odd numbers
on the current image. In the remaining list each side of the
cut sums to zero in the state coordinates after prepending $a$.
This holds at earlier choices still present too, because all
their incident indices were deleted. One side has odd size, hence
sums to $e$ in the augmented space. It uses at most $r-m(S)$
columns through $t+T$. Therefore
$$
                         r-D\le r-m(S).                          \tag{14}
$$
This contradicts $m(S)>D$. We can thus answer every round,
prepending only after the rounds before the last. Equation
(13) gives independence, and the disjointness gives the
matching by taking one incident index on either side.

For (12) use the same procedure to choose any as yet unchosen
point of $E$ still present, with or without incident indices.
By (13) we cannot make (11) choices. Hence each choice can
be followed by its prepend, and the terminal image contains
no other point of $E$. Equation (14) proves the bound on each
cut in (12). To see the common exception take $J$ to be the
union of the supports of $\ker C_a$ for the **one final word**
$a$. By Theorem 2, $|J|\le 2D$. Every deleted group belongs
to $J$, since its indicator is a kernel vector. For a cut
as in (12), after these deletions the two sides sum to zero
on the state coordinates as before. The even side now lies in
the kernel, so the entire original side lies in $J$. Finally
a vector is in the span of the indicated rows exactly when it
is orthogonal to every vector in their common nullspace. This
gives the assertion about $e_i+e_j$. $\square$

The deletion cost in (12) is measured by the size of an
independent set. For example, if $E$ is a union of $k$ cliques
of pairs mergeable through $H-T$, only $k$ prepends need be
budgeted regardless of the sizes of the cliques.

### 6.1. A common random matching rule

Fix $Z\subseteq Q$ of size $R$, independent through $H+|v|$.
Fix an integer $1\le l\le n$ and $U\ge0$ with $l(n-1)+U\le T$.

**Theorem 8.** One can sample a word $g$, $|g|\le l(n-1)$,
before seeing either $u$ or the cut, so that for each
$|u|\le U$ there is a matching $M(g,u)$ on $[r]$ with
$$
 \mathbb E_g |M(g,u)\cap\partial S|\ \ge\
   \frac{R}{n}\big(1-(1-1/n)^l\big)
       \left(1+\left\lfloor
              \frac{T-U-l(n-1)}{b}
         \right\rfloor\right)
                      \qquad(m(S)>D).                            \tag{15}
$$
Here $\partial S$ is the set of unordered pairs with one index
on each side. Each matched pair has a witnessing state in $Zgu$
belonging to both tests. The rule producing the matching from
$g,u$ is independent of $S$. In particular its expected edge
weights have weighted degree at most one at every index.

**Proof.** At every state $q$ fix an arbitrary pairing of $I(q)$.
No two distinct states of $Zgu$ share an index since $guw_i v$
is injective on $Z$. Take the union of the pairings at these
states. Any state crossing in odd numbers contributes at least
one crossing edge no matter how its pairing was fixed.

Apply [L-SUFFIX-DOMINATION](../research/lem-suffix-domination.md)
with the rows $(n/R)\mathbf1_Z$ and $\mathbf1_Q$ and $l$ steps.
It gives a word $g$ of the indicated length and a random suffix
$f$ with
$$
        \mathbb E\,\mathbf1_Z M_g
          \ \ge\ \frac Rn\big(1-(1-1/n)^l\big)
                                 \mathbb E\,\mathbf1_Q M_f
$$
coordinatewise, where indicators here are rows. Multiply by
$M_u$ and by the column of states crossing $S$ in odd numbers.
The left side counts those states in $Zgu$ in expectation.
For each realization the right-hand count, before its scalar
factor, is at least the number of such states in $Qfu$, since
multiplicities can only increase it. Apply Theorem 7 with
$z=fu$ and the same cut at every round. This proves (15).
$\square$

### 6.2. How large a cut can be tested

**Corollary 9.** Under the cubic hypothesis of Corollary 5, after
extraction there are one list of $r$ tests, a constant $\xi>0$,
and a length $T=n^{2-o(1)}$ with $r\ge n^{\xi-o(1)}$. For all
$|u|\le T/4$ the following hold.

1. In Theorem 7 with initial word $u$ one can play at least
   $n^{\xi-o(1)}$ rounds with arbitrary cuts for which
   $m(S)\ge r/\log(n+1)$. The chosen states are independent
   through $n^{2-o(1)}$.
2. The law in Theorem 8 gives expected crossing count at least
   $n^{\xi-o(1)}$ on every such cut. The bound is on the number
   of edges, without division by $r$.
3. On the same list, for each $|z|\le T/4$ one may delete any
   set as in Theorem 7. All but $o(r)$ indices retain all their
   pair differences in the span asserted there.

**Proof.** Use polynomial protection as in Corollary 5.
Decrease $H$ if necessary to at most $n^2/4$ and to have
a set $Z$ of size $\Omega(n)$ independent through $H+|v|$,
by [R-CUBIC-PRICE](../research/cor-cubic-price.md). This still
gives $H=n^{2-o(1)}$ and $b=O(n^{2-\xi})$. Write $L=\log(n+1)$
and minimize
$$
                 \log d(t)+(4L/H)(t-n)\qquad(t\ge n).
$$
Then $t\le n+H/4$ by comparison with $n$, and (7) gives
$r\ge n^{\xi-o(1)}$. With $T=\lfloor H/(16L^2)\rfloor$ we have
$$
       D\le r(1-\exp(-4LT/H))\le r/(4L).
$$
Now use $U=\lfloor T/4\rfloor$ and $l=\lfloor T/(4n)\rfloor$.
In (15) the parenthesis involving the floor is at least $T/(2b)$,
and $1-(1-1/n)^l\ge l/(2n)=n^{-o(1)}$. The other claims follow
from (11)–(12). $\square$

## 7. A space that survives all the deletions

The cuts can be chosen to be the supports of the nonzero
members of a subspace. This gives a single space in the
original state coordinates. Its dimension is proportional to
the number of terms in the relation. Its lower bound on
distance uses the cost of the selector, which can be a
different scale.

For a set $B\subseteq Q$ put
$$
           \nu_h(B)=\max\{|Y|:Y\subseteq B
                                    \text{ independent through }h\}.
$$
Let $A_i=w_i^{-1}P$.

**Corollary 10.** In Theorem 7 suppose $D<r/4$ and $r$ is
sufficiently large. There is a space
$$
          L\ \le\ \operatorname{span}_{\mathbb F_2}
                         \{\mathbf1_{A_i}:1\le i\le r\},
         \qquad \dim L=\lfloor r/10\rfloor
$$
such that simultaneously for every nonzero $f\in L$ and
$|z|\le T$,
$$
        \nu_{H-T}(Qz\cap\operatorname{supp} f)
                       \ge 1+\left\lfloor\frac{T-|z|}{b}\right\rfloor.
                                                                    \tag{16}
$$
In particular $M_z$ is injective on $L$. One can first erase
any subset of $Qz$ of smaller $\nu_{H-T}$ and still read all
the coefficients of $f$ from the surviving state values.
For $|u|\le U$ in Theorem 8 the fixed law of $g$ also satisfies
$$
   \mathbb E\,|Zgu\cap\operatorname{supp} f|
     \ \ge\ \frac{R}{n}\big(1-(1-1/n)^l\big)
        \left(1+\left\lfloor\frac{T-U-l(n-1)}{b}\right\rfloor\right).
                                                                    \tag{17}
$$
The same bounds apply to the support of the difference of
any two distinct members.

**Proof.** Map $\mathbb F_2^{\lfloor r/10\rfloor}$ to
$\mathbb F_2^r$ by a matrix of independent fair bits.
For each fixed nonzero input its image is uniform. The
exponential moment estimate from Section 5.1 bounds the
chance of weight outside $[r/4,3r/4]$ by $2\exp(-r/8)$.
The union bound over all nonzero inputs tends to zero.
Fix a matrix avoiding these failures. To an image vector
$a$ associate $f=\sum_i a_i\mathbf1_{A_i}$. A state is in
its support exactly when it crosses $\operatorname{supp}a$
in odd numbers. Theorem 7 gives (16), which also proves the
injectivity of this second map. The count before passing to
matching edges in the proof of Theorem 8 gives (17). $\square$

Thus in Corollary 9 there is a space of dimension at least
$n^{\xi-o(1)}$ retaining information after all the erasures in
(16). Its generators are combinations of inverse fibres of
short words. Each $A_i$ can be merged by $w_i v$. Covering the
support of a nonzero member on $Qz$ by cliques of pairs that
merge through $H-T$ requires at least as many cliques as the
right side of (16).
The word, erased set and pair of members being compared can
all be chosen after the space.
