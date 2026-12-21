---
id: T-PAIR-FANS
status: proved
statement: "In a strongly connected synchronizing DFA suppose p∈Qv stays separate from all other points of Qv through B. For μ(a,b)>B, ℓ=2n+|v| and 0≤i≤⌊B/ℓ⌋, the orbit of (a,b) through iℓ contains i+1 pairs with the same first state and distinct second states, together independent through B−iℓ."
requires: [D-ACTIONS]
---

# Growth of the orbit of every pair that stays separate

[Route](main-pair-orbits.md) · Uses [D-ACTIONS](def-actions.md)

<a id="global-orbit-fans"></a>

The next argument uses a protected output as a possible **new**
neighbour of a point. Saturation of the number of independent
neighbours gives a linear identity for every word through length
$2n$. Testing that identity at a reset gives a contradiction.
Only the separation part of [(AA13)](cor-quadratic-protection.md) is required.

**Theorem LXVII.** Let a strongly connected synchronizing automaton
have a word $v$, a point $p\in Qv$, and a positive integer $B$ with
$$
              pw\notin(Qv\setminus\{p\})w\qquad(|w|\le B).          \tag{AG1}
$$
Put $l=2n+|v|$. Let $a,b$ be any two states with $\mu(a,b)>B$.
For every $0\le i\le\lfloor B/l\rfloor$ there are a state $x$
and $i+1$ different states $y_j$ with
$$
   (x,y_j)=(aw_j,bw_j),\qquad |w_j|\le il,
   \qquad \{x,y_1,\ldots,y_{i+1}\}
       \text{ independent through }B-il .                           \tag{AG2}
$$
Independence through $h$ means injectivity under each word of
length at most $h$. One can prescribe $x$ at the cost of adding
$\Delta$ to the length and subtracting $\Delta$ from the
independence horizon whenever $il+\Delta\le B$.

*Proof.* Let $E_i$ be the directed relation of all $(aw,bw)$
with $|w|\le il$. It has no loops. Let $d_i$ be the largest
size of a set $S$ of outneighbours of one $x$ in $E_i$ such
that $\{x\}\cup S$ is independent through $B-il$. Then
$d_0=1$ and the numbers are nondecreasing. Suppose
$d_i=d_{i+1}$ and take a maximizing $x,S$ at time $i$.
Write $P=\{q:(q,p)\in E_{i+1}\}$. Every word $u$ of
length at most $2n$ satisfies
$$
        \mathbf1_S M_{uv} b_{\{p\}}= e_x M_{uv} b_P .               \tag{AG3}
$$
Indeed the left side is zero or one by independence. If one,
the corresponding pair gives $xuv\in P$. Conversely if
$xuv\in P$ but $p\notin Suv$, then $p\ne xuv$ by the absence
of loops. Adjoin $p$ to $Suv$. The old points, including
$xuv$, stay separate through $B-(i+1)l$, and (AG1) keeps
$p$ separate from all of them. This contradicts maximality
at time $i+1$.

The rows $(\mathbf1_S M_u,e_x M_u)$ span a space of dimension
at most $2n$. Starting with one row at length zero, equality
of consecutive spans gives invariance under all letters acting
on both factors. The rows through $2n$ therefore span all rows.
Equation (AG3) extends to all $u$. Take $u$ resetting to any
preimage of $p$ under $v$. The two sides are $|S|$ and zero,
respectively. This proves strict growth, hence (AG2). A common
route starting at $x$ gives the prescribed first coordinate.
$\square$

In particular [Theorem XLIX](thm-polynomial-relation.md) gives some $\xi>0$ on a subsequence of
every cubic family such that every pair with $\mu>B$ has at
least $n^{\xi-o(1)}$ independent partners at **each** prescribed
first coordinate, reachable in at most $B/2$ letters and still
independent through $B/2$. Here $B=n^{2-o(1)}$ is the horizon
in [Theorem XLIX](thm-polynomial-relation.md). With a linear $|v|$ and quadratic $B$ the
number is linear. The words reaching the different partners
can be different.

## Pair orbits and individual selection

The general result to read first is
[Theorem LXVII](#global-orbit-fans). A protected state
$p$ in $Qv$ through $B$ exists by [Theorem XLIX](thm-polynomial-relation.md) with
$|v|\le n^{2-\xi}$ and $B=n^{2-o(1)}$. For any ordered pair
$(a,b)$ staying separate through $B$, form the relation of
pairs $(aw,bw)$ reached in at most $i(2n+|v|)$ letters.
Maximize the number of outgoing neighbours of a single point
that stay separate from it and each other through the remaining
horizon. **The maximum increases at every step.**

If the number stays fixed, take a maximizing root $x$ and
neighbours $S$. For every $|u|\le 2n$ the number of points
of $S$ sent to $p$ by $uv$ equals the indicator that $xuv$ has
$p$ as an outgoing neighbour in the next relation. Indeed if
that neighbour is available and absent from $Suv$, protection
allows adding it to the set. The equality is linear on two
copies of the row space. Its validity through $2n$ extends to
all words. A reset to a preimage of $p$ gives $|S|=0$.
The argument uses the same word on both copies. The words
that first produced the different neighbours can differ.

Use this fact for [Theorem LXIX](lem-transversal-union.md#global-small-transversals).
Suppose every word sending $a$ into $A$ also sends one of at
most $h$ independent companions into $F$. After a shift the
same assertion holds with the remaining budget. Whenever some
shift of length at most $L$ permits removing a companion, do
so and subtract $L$ from the budget. After fewer than $h$
steps all shifts of that length bound give inclusion-minimal
transversals at their new root. If these shifts end with $d$,
the ground set is $Y=Qd$. At any fixed new root all witnesses
come from a single family of inverse sets on $Y$. If these
have size at most $k$, the union of possible companions has
size at most $(2k-1)\binom{k+h-1}{k}$ by the set-pair count
[(AG4)](lem-transversal-union.md). Orbit growth exceeds this bound. Appending $d$ once
after growth suffices. See [(AG5)](thm-select-one.md) for the full budget.

Two applications require different sizes of the two parameters.

* For arbitrary diameter and fixed $h$, first make $k$ a
  small power of $n$ by [(AA3)](thm-universal-records.md) with singleton targets. Then
  [(AG11)](cor-prescribed-point.md#global-prescribed-point) sends one input
  of a short independent tuple to **any** prescribed state
  and simultaneously avoids polynomial-size forbidden sets
  on all the other inputs. The exponent depends on $h,\xi$.
* For [Theorem LXX](thm-many-exceptions.md#global-few-exceptions) fix $k$
  and vary $h$. A row of nearly integral positive weights
  outside $h$ exceptions gives bounded counts after routing
  the exceptions through the protected state. Their final
  positions stay separate. Select one at a time by [(AG6)](thm-select-one.md).
  To miss all of them, first enlarge their set by one via
  the [incidence lemma](lem-incidence.md) and the protected state. The nearly
  constant test sum and then each remaining weight must be
  near an integer. Rounding contradicts the [incidence lemma](lem-incidence.md).
  For $\Delta=n^{o(1)}$, a constant profile on $(1,2)$ would
  give $h\le n^\epsilon$ for arbitrarily small $\epsilon>0$,
  using [(AE2)](thm-integer-ratios.md) near one. Hence there is a strict integer rank
  drop **inside** $(1,2)$ and $R(1+)/\alpha$ is composite.
  See [Corollary LXXI](cor-early-rank-drop.md#global-first-rank-drop).

**Finite control.** [Coverage and reproduced counts](calc-count-transport.md) · [check_count_transport.py](../scripts/direct_attack/check_count_transport.py)
