---
id: T-SHORT-CLASS-RETURNS
status: proved
statement: "For a proper congruence class C of size h in a strongly connected synchronizing DFA, first returns of length ≤n−h+1 contain a synchronizing subalphabet of size ≤h² and give c(C)≤n−h+1 when h≥2."
requires: [D-ACTIONS]
---

# Short first returns, compression of a block, and a stronger quotient lift

[Route](main-quotients.md) · Uses [D-ACTIONS](def-actions.md)

<a id="direct-attack-short-return-quotient-lift"></a>
<a id="direct-attack-short-return-quotient-lift--short-first-returns-compression-of-a-block-and-a-stronger-quotient-lift"></a>

**Status update (2026-10-01).** The unrestricted linear actual-image
extension target is now **REFUTED** by
[Every universal linear actual-image extension bound fails](fail-linear-extension.md#direct-attack-quadratic-image-extension-obstruction).
Earlier universal-linear OPEN labels below are historical and superseded;
this document's stated subclass results retain their original scope.

Date: 2026-09-30. **PROVED on paper**, for arbitrary finite alphabets and
arbitrary state sizes under the stated hypotheses. The exact publication
priority is **OPEN**. The stationary-span ingredient and the Frankl
renewing-sequence bound are known; no novelty claim is made for them.
There is no **FORMALLY VERIFIED** or Lean claim. Independent finite checks
are **COMPUTATIONALLY VERIFIED** in their explicitly sampled scope.

The unrestricted Cerny conjecture, universal `e(S)<=2n`, existence of any
universal linear image-extension constant, and the best-policy square
remain **OPEN**. This is a general block/compression mechanism with
conditional quotient consequences, not an upper bound in `n` alone.

The later [Sharp profile-sensitive compression of a minimum congruence class](thm-minimum-class.md#direct-attack-profile-class-compression) strengthens first compression
for a minimum class, repairs the two h=6 profile gaps below, and raises
the current minimal-counterexample class floor to seven. It also
excludes nontrivial congruences below n22 in a state-minimal counterexample.

<a id="direct-attack-short-return-quotient-lift--1-a-short-return-reduction-valid-for-every-congruence-class"></a>
## 1. A short-return reduction valid for every congruence class

Let A be a strongly connected synchronizing n-state DFA. Let C be a
congruence class, `h=|C|<n`, and `d=n-h`. A **first-return word** w is
nonempty, satisfies `Cw subset C`, and satisfies `Cv intersect C=empty`
for each nonempty proper prefix v of w. A length-one letter mapping C
into C is included. Define B on the h states C, with one letter for each
distinct transformation of C induced by a first-return word of length
at most `d+1`. Then

    B is synchronizing.                                      (1)

Its alphabet may contain many words, but there is a synchronizing
subalphabet of at most `h^2` actual first-return transformations. Every
macro letter is charged at its original word length, at most `n-h+1`.
For h>=2, synchronization of B forces a nonpermutation macro letter.
Consequently a particularly direct compression theorem is

    c(C) <= n-h+1,                                         (2a)

with a compressing word that RETURNS the whole C into C. More generally,
for EVERY k-subset S of C, 2<=k<=h, apply the established Frankl
compression bound in the h-state B and expand its macro letters:

    c(S) <= (n-h+1) binom(h-k+2,2).                        (2b)

These are all-n, arbitrary-alphabet compression theorems under the
congruence hypothesis; S itself need not be Q-reachable. They are not
universal bounds for arbitrary subsets in arbitrary DFAs. The family in
section 2 makes (2a) sharp at unbounded n, already for h=2.

If H(h) is ANY proved reset upper bound for arbitrary h-state DFAs, then
EVERY subset of C can be reset in A within

    (n-h+1) H(h).                                            (2)

In particular the entire class C can be compressed/reset within that
budget. Neither a reset word for the quotient nor an arbitrary reaching
word is repeated inside (2).

<a id="direct-attack-short-return-quotient-lift--complete-proof-of-1"></a>
### Complete proof of (1)

Use row transition matrices `M_a`, and order coordinates as `C,O=Q\C`.
Let `E_a=(M_a)_(C,O)`, `D_a=(M_a)_(O,O)`, `R_a=(M_a)_(O,C)`, and
`I_a=(M_a)_(C,C)`. A congruence ensures every word sends the WHOLE
current class into one class. Thus a path starting in C either returns
with all its original trajectories together, or keeps them all outside;
there are no partial returns.

Fix ANY row g on C. The rows `g E_a` span a subspace `U_0` of R^d.
Put

    U_j = span{g E_a D_v : |v|<=j}.

If `U_0=0`, every outside excursion is zero. Otherwise `dim U_0>=1`.
As usual `U_j=U_(j+1)` implies invariance under all `D_a`, hence
stabilization forever. Therefore `U_(d-1)` spans EVERY outside excursion:
there are at most d dimensions, and a nonstabilized chain grows at each
step. Applying `R_b` shows that the output row of ANY first return of g
lies in the span of its outputs under first returns of length at most
`1+(d-1)+1=d+1`, together with immediate returns `g I_a`.

Products with an intermediate return are zero after the restriction to
O. Every nonzero restricted product corresponds to an actual first
return: the congruence rules out partial survival. Thus the spanning
rows are induced by legal actual words, rather than artificially gated
partial maps. Zero products do not change the span.

For a stochastic row g on C, let L be its orbit span under B. L is
invariant under every short first return by definition. Apply the
preceding argument separately to EACH row in L: it follows that L is
invariant under EVERY first return, of any length. An arbitrary word
mapping C into C factors at its consecutive class returns into such
first returns, so L is invariant under that word as well.

Strong connectivity and synchronization of A give, for every q in C,
an actual reset word z_q ending at q. It maps C into C and hence
`g M_(z_q)=[q]` lies in L. Consequently

    span{g M_w : w a B-word}=R^h
    for EVERY stochastic g on C.                           (3)

For clarity, the known stationary-span synchronization criterion used
to finish the proof can be derived directly. Choose a stationary
distribution alpha for the uniform random walk on B. Equation (3)
forces alpha to be positive: a zero coordinate of alpha stays zero
under every letter, by stationarity and positivity of letter weights,
and therefore under every word, contradicting (3). The ascending-chain
argument makes the orbit rows through B-length `h-1` span R^h.
For any proper nonempty X subset C, not all those rows have the same
mass on X; otherwise their span would satisfy the nontrivial homogeneous
equation `row(X)=alpha(X) row(C)`. Averaging equally over word lengths
0..h-1, and uniformly over letters at each length, gives alpha again.
Hence some such word has mass on X STRICTLY GREATER than alpha(X).
Its preimage of X has strictly greater alpha mass. Iterating this
inverse extension terminates at C, since only finitely many subsets
exist. This constructs a reset word for B and proves (1).

To obtain an alphabet of at most `h^2` words, choose a matrix basis from
the short first returns. Its span equals the original letter-matrix
span, so its orbit spans are the same; (3) and the preceding argument
still apply. Selecting a basis does NOT assert equality of the two
transition monoids or equality of their reset thresholds.

There is a polynomial construction of such a matrix basis. In the
space of `h by d` matrices, retain a basis of all restricted exit
products of depth at most d, with an actual representative word for
each basis member. Extend the basis by the matrices `D_a`, truncating
at that depth. Apply all final `R_b`, add the immediate-return matrices,
and choose a basis of the resulting `h by h` matrices. Both spaces
have polynomial dimension (`hd` and `h^2`), and d rounds suffice.
Unlike the row proof, the matrix space need NOT stabilize at depth
`d-1`; the construction is explicitly truncated. Every nonzero retained
representative is a legal first return. This distinction is audited by
exact rational arithmetic in `check_return_word_lift.py`.

The same proof holds for any nonempty proper C satisfying
`Cw subset C OR Cw intersect C=empty` for EVERY word w. We use a
congruence class as a readily certified instance of this nonsplitting
condition. In fact this semantic condition introduces no additional
scope: define p~q if, for every word w, `pw in C iff qw in C`.
This is a congruence, and the nonsplitting condition makes C exactly
one of its classes. When h>=2 and C is proper, the congruence is
nontrivial. Thus the mechanism cannot reach simple automata through
a different choice of a nonsplitting proper set.

The complementary linear separation fact is a reconstruction of DFA
partition refinement. If C is NOT nonsplitting, some word of length
at most `n-h` has both an inside and an outside image of its members.
Start refinement with the two classes C and Q\C. Before the first
split of C, there are at most n-h+1 blocks. A stable refinement never
splits later, so each earlier depth increases the block count. A first
split at depth T therefore has T+1<=n-h+1, proving T<=n-h. This is a
short membership-separation word, not a compressing or extending word.

## Verification sources

- [check_return_word_lift.py](../scripts/direct_attack/check_return_word_lift.py)
