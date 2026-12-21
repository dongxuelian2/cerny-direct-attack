---
id: T-SMALL-GCD-POWER
status: proved
statement: "For fixed k some ε>0 gives rt≤n^(3−ε) for all large complete synchronizing automata admitting a word of length ≤n^ε with ≤k cycles if either it has ≤3 cycles or every two different cycles have lengths of gcd ≤n^ε."
requires: [T-PHASE-MASS, T-PERIOD-ISOLATION, T-MOVING-LEVELS]
---

# A power saving and longer words

[Route](main-phases.md) · Uses [T-PHASE-MASS](thm-phase-mass.md), [T-PERIOD-ISOLATION](thm-period-isolation.md), [T-MOVING-LEVELS](thm-moving-levels.md)

<a id="global-fixed-cycle-power"></a>

**Theorem XXXVII.** For each fixed $k$ there are $\epsilon>0$
and $n_0$ such that every complete synchronizing automaton
of size $n\ge n_0$ admitting a word of length at most $n^\epsilon$
with at most $k$ cycles satisfies
$$
                       \operatorname{rt}\le n^{3-\epsilon}          \tag{R18}
$$
under either of the following conditions.

* The word has at most three cycles.
* The gcd of the lengths of any two distinct cycles, including lengths
  of equal size on different cycles, is at most $n^\epsilon$.

*Proof.* Otherwise take $\epsilon\downarrow0$ along a sequence
of failures with $n\to\infty$. Here $S=n^3/\operatorname{rt}$
and $|g|$ are bounded by $n^{o(1)}$. The sink component has
$n^{1-o(1)}$ points by pair completion, since reaching the sink
costs $O(n^2)$. Its reset threshold is at least the original one
less $O(n^2)$. Thus the same subpower bounds apply on the sink,
including the gcd bound when assumed. Use $n$ for its size,
take the number of cycles fixed and pass to one of the two
cases on a subsequence. We detail the estimates where the
parameters in earlier arguments varied.

Use the proof of [Theorem XXVI](thm-moving-levels.md) with $\delta=1/S$, reducing it
to $1/3$ if larger. Then $D\le n^{1+o(1)}$,
$1/a,K_0,1/\eta\le n^{o(1)}$ in [(N4)](thm-moving-levels.md)–[(N5)](thm-moving-levels.md), since $k$ is
fixed. One can take $J,K\le n^{o(1)}$ satisfying all the
inequalities in that proof. The rank contradiction for an
active word still holds since $D=o(\delta n^3)$.
The remaining estimates there are finite, yielding a target
with $|U\cap C|,m,1/m\le n^{o(1)}$ and
$$
            |yw(U)-m|\le n^{o(1)} (|w|+D+1)/n^2 .                  \tag{R19}
$$
The target is nonempty and proper by this mass and $|y|=n$.

In [(Q2)](thm-cycle-densities.md) the upper bound on the densities up to time $n^2$
becomes $n^{o(1)}$, which gives the same limiting exponents.
The lower bound $1/n$ and [(Q3)](thm-cycle-densities.md) still hold, since averaging
costs $n^{1+o(1)}$ and (R19) bounds every tested mass on the
quadratic window by $n^{o(1)}$. The pairing of each count
difference through length $n$ is $O(n^{-1+o(1)})$.
Thus [(Q5)](thm-cycle-densities.md) and the sum bound in [(Q4)](thm-cycle-densities.md) still hold. Appending
$g^n$ in [(Q6)](thm-cycle-densities.md) costs $n^{1+o(1)}$. For $|I_0|=1$ the count
on its cycle at the empty test is positive, since $m\ge n^{-o(1)}$
and the other cycles contribute polynomially little.
Consequently [(Q7)](thm-weighted-cancellation.md) holds on this one reference with, for example,
$\xi=1/2$ and $\eta=a_*/2$. All expression norms in the proof
of [(Q7)](thm-weighted-cancellation.md) remain $n^{o(1)}$ and the final discrepancy using (R19)
divided by $m$ is polynomially small. This proves $|I_0|\ge2$.

With at most three cycles, [(Q4)](thm-cycle-densities.md) now leaves exactly one cycle
in $J_0$, with $a_i=1$ there. Its mass is bounded by $n^{o(1)}$.
Apply the proof of [Theorem XXXV](thm-phase-mass.md), dividing [(R3)](thm-phase-mass.md) by $m$ and
using $Z/m$ and the vector with first entry one and other
entries $\rho_i/m$ throughout. [Lemma XXXIV](lem-count-separation.md) uses just the
first-entry bound and the integer minors, so this vector is
allowed even for subpower growth of its other entries.
All errors through [(R3)](thm-phase-mass.md) remain polynomially small by (R19),
including the $g^j$ cost $n^{3/2+o(1)}$. This is the same
contradiction by [(R7)](thm-phase-mass.md).

Under the gcd hypothesis use the singleton groups of Theorem
XXXVI. For the growing word length take the $r_j$ in [(R13)](thm-period-isolation.md)
through $\lfloor n^{1-2\theta}\rfloor$ so the total cost of
the shifts is at most $N$. The final parenthesis in the
estimate there becomes $n^{a_*-\eta}+O(n^{2\theta})$,
still giving a polynomial saving. Fixed references now have
length $n^{1+o(1)}$, also valid for [(R12)](thm-period-isolation.md), and each polynomial
in [(R14)](thm-period-isolation.md) uses at most $n^{1+o(1)}$ letters per monomial.
Each round fits in $6N$ additional letters, and (R19) supplies
the initial error on any fixed multiple of $N$.
Equation [(R17)](thm-period-isolation.md) and the final minors again give a contradiction.
$\square$

## Extending the induction to a power saving

[Theorem XXXVI](thm-period-isolation.md#global-iterated-isolation) handles
residual mass up to $n^{1-a_*+o(1)}$. The key is the invariant
[(R10)](thm-period-isolation.md). On the current window, an unknown signed row $z$ on
$L$ satisfies
$$
             z u_w=M+\beta^{\mathsf T}A u_w+O(n^{-\delta}).
$$
Here $M$ is a nonzero integer, $\beta$ contains one and the
normalized initial densities on $H$, and $A$ is integral with
$A u_w$ of subpower size. Initially use $z=y|_L/m$.

1. Apply [(Q6)](thm-cycle-densities.md) to the absolute values of $z$. For $Z=zv$ the
   remaining mass on $L$ falls by a power of $n$. To iterate
   one must remove the term from $H$ while retaining a common
   matrix $A$.
2. Partition $I_0$ into groups satisfying [(R9)](thm-period-isolation.md) with independent
   count rows inside each group. On a fixed shifted reference,
   use the product of differences $(1-T^{r_jl_j})$ over cycles
   outside the group. This cancels every outside term. For an
   inside cycle $i$ any nonempty shifted term costs a factor
   $\gcd(l_i,l_j)/l_i+O(n^{-1+\theta})$ per hit in expectation.
   Thus the group reading is approximated by a short integer
   combination of the entries of $\beta$. The choices can vary
   between references.
3. In [(R14)](thm-period-isolation.md) keep the variable part of the elimination as a
   polynomial $P_G$ in the rotation. Its coefficient sum is
   nonzero. The other terms are fixed shifted references with
   linear multipliers. Substitute the readings from step 2 in
   those terms. This gives one matrix $A_G$ valid on **every**
   variable test. The polynomials commute, so apply their product
   to [(R10)](thm-period-isolation.md) and subtract the group corrections as in [(R17)](thm-period-isolation.md).
   The residual becomes $(Z|_L)\prod P_G$ and its norm still
   falls by a power. Repeat a fixed number of times, then use
   integer minors as in [(P6)](thm-three-directed-cycles.md).

[Theorem XXXVII](#global-fixed-cycle-power) applies
the proofs on a hypothetical sequence with $S=n^3/\operatorname{rt}$
and $|g|$ both at most $n^{o(1)}$. The constants of [(N1)](thm-moving-levels.md)
grow at most as a fixed power of $S$ for fixed $k$. Thus
the same contradictions yield existence of a positive exponent
in (R18). The argument supplies an explicit exponent for
two cycles in [(K0)](thm-two-directed-cycles.md) and an existence statement in (R18).
