---
id: T-FIXED-ALPHABET
status: proved
statement: "The fixed ternary construction on 2p+1 states, p≥2, has reachable p-image T with e(T)=⌈p(p+4)/2⌉."
requires: [D-IMAGE-EXTENSION]
---

# Quadratic actual-image extension with fixed ternary and binary alphabets

[Route](main-extension.md) · Uses [D-IMAGE-EXTENSION](def-image-extension.md)

<a id="direct-attack-fixed-alphabet-quadratic-image-extension"></a>
<a id="direct-attack-fixed-alphabet-quadratic-image-extension--quadratic-actual-image-extension-with-fixed-ternary-and-binary-alphabets"></a>

Date: 2026-10-01. **PROVED (paper)** for every parameter below.
Every universal linear actual-image extension bound is **REFUTED** even
for strongly connected, irreducibly synchronizing BINARY automata.
The ternary family is additionally simple. Independent finite audits are
**COMPUTATIONALLY VERIFIED**. Priority is ** OPEN**; no ** FORMALLY VERIFIED**
claim. The unrestricted Cerny conjecture and global policy square are **OPEN**.

The preceding fold/path obstruction has a growing alphabet. This proof
removes that limitation. Neither family is a Cerny counterexample: explicit
common reset words below satisfy the square. No unrestricted minimum-state
claim, exact reset-threshold formula, or general quadratic reset bound follows.

<a id="direct-attack-fixed-alphabet-quadratic-image-extension--the-fixed-ternary-family-and-its-actual-image-boundary"></a>
## The fixed ternary family and its actual image boundary

Use right actions. For p>=2 let

    Q = C union D,
    C = {C_0,...,C_(p-1)}, D = {D_0,...,D_p}, n=2p+1.

The THREE original letters are

    a: C_i -> C_(i+1 mod p), D_j -> D_(j+1 mod (p+1));
    c: swap C_0 and D_0, fix everything else;
    b: C_i -> C_i, D_j -> C_(j mod p).

Thus a,c are permutations and b is an idempotent of rank p. The two
a-cycles and their c bridge give strong connectivity. Every word containing
b has rank at most p, while every other word is a permutation. The ONLY
actual image larger than any actual p-set is Q. We use exactly the repository
definition

    e(S)=min{|u|: R is actual, |R|>|S|, and Ru is contained in S}.

Strict containment, intermediate rank drops and arbitrary words are allowed.

Put s=floor(p/2), k=p-s=ceil(p/2). Define a contiguous coordinate interval

    A={s,...,p-1} if p is even;
    A={0,...,s-1} if p is odd,

and T=b^-1(A), interpreting A as the corresponding states of C. Explicitly

    p=2s:   T={C_s,...,C_(p-1),D_s,...,D_(p-1)};
    p=2s+1: T={C_0,...,C_(s-1),D_0,...,D_(s-1),D_p}.

In either case |A|=s and |T|=p. An explicit word below reaches T EXACTLY;
therefore T is actual before the larger-image boundary is used, and

    e(T)=min{|u|: Qu is contained in T}.                 (1)

<a id="direct-attack-fixed-alphabet-quadratic-image-extension--a-lower-bound-on-the-number-of-original-as-in-any-entering-word"></a>
## A lower bound on the number of original a's in ANY entering word

Define a coordinate projection to Z_p by

    pi(C_i)=i, pi(D_j)=j mod p.

Letters b,c preserve pi. Letter a increases pi by one except on the
transition D_p -> D_0, which preserves zero. Call precisely that original
a transition a stall. For the trajectory of an ORIGINAL state C_i in a
word u, let d_i count its stalls and let t be the TOTAL number of a's in u.
Even after trajectories merge, each original trajectory is still defined.
Consequently

    pi(C_i u)=i+t-d_i mod p.                            (2)

Before C_i can first enter D, it must reach C_0 and use c. Its first
entry into D is D_0, so at least (-i mod p) a's precede that entry.
From D_0 at least p a's are needed to FIRST reach D_p: b,c cannot enter
D_p, and before the first visit to D_p every a advances pi by one. The
first visit requires a positive multiple of p a's, hence at least p.
The stall itself uses one more a and returns the state to D_0.
The same argument applies between ANY two stalls of this same trajectory.
Exiting D by b or c cannot shorten it. Thus

    t >= (-i mod p)+d_i(p+1).                           (3)

This counts repeated stalls on ONE original trajectory, not unrelated
stalls distributed over distinct states. It remains valid after collisions.

Let alpha be the first coordinate of A. If Qu is contained in T, (2)
belongs to A for EVERY i. Choose

    i=alpha-1-t mod p.

Before its stalls are subtracted, its final coordinate is alpha-1, at
the far end of the complementary contiguous interval. At least k=p-s
backward steps are needed to reach A, so d_i>=k. Equation (3) implies

    t >= B+(-i mod p),       B=k(p+1).                  (4)

In particular t>=B. The dependence of i on t strengthens this bound:

* If p=2s, write t=B+u. For 0<=u<=p-2, i=p-1-u, so (4) requires
  u>=u+1, impossible. The first possible u is p-1.
* If p=2s+1, for 0<=u<=s-2, i=s-1-u, and (4) requires
  u>=s+2+u, impossible. The first possible u is s-1. When s=1 the
  excluded interval is empty and this is still the same formula.

Both cases give the all-word lower bound

    #a(u)=t >= L_p=(p^2+3p-2)/2.                        (5)

No hypothesis about final rank equality, avoiding b, or an optimal
normal form was used. A reset landing at one state of T is also covered.

<a id="direct-attack-fixed-alphabet-quadratic-image-extension--independent-lower-bounds-on-c-and-b-and-a-matching-actual-word"></a>
## Independent lower bounds on c and b, and a matching actual word

Track the p original C identities which have NOT yet visited D.
Two such identities remain distinct: every original letter is injective
on C. Only c can export one of them into D, and one c exports at most
ONE previously unexported identity. Identities already exported and later
merged with an unexported one do not change this count. At the end, at
most s unexported identities can lie in the s states T intersect C.
Therefore EVERY entering word also satisfies

    #c(u)>=p-s=k.                                      (6)

At least one b is required since a,c are permutations and T is proper.
The three independent counts (5),(6) give

    |u|>=L_p+k+1=ceil(p(p+4)/2).                        (7)

Set M=L_p-k+1 and take the single actual word

    U_p=b (ca)^(k-1) c a^M.                            (8)

After b(ca)^(k-1)c, the image is

    {C_k,...,C_(p-1)} union {D_0,...,D_(k-1)}.

For even p=2s, M=2s(s+1), hence M=0 mod p and M=s mod (p+1).
For odd p=2s+1, M=2(s+1)^2-1, hence M=s mod p and M=p mod (p+1).
The final power of a therefore sends this image EXACTLY onto T in both
cases. It has L_p actual a's, k actual c's and one actual b. This proves
T's actual reachability and attains (7), establishing the exact theorem

    e(T)=ceil(p(p+4)/2),        n=2p+1.                 (9)

At p=5, n=11 and e(T)=23>2n=22. This is the first strict 2n violation
IN THIS specified ternary family, not an unrestricted minimum-state result.
Equation (9) is n^2/8+O(n), so it violates EVERY fixed linear coefficient
and additive slack with a fixed three-letter alphabet.

<a id="direct-attack-fixed-alphabet-quadratic-image-extension--a-charged-square-reset-and-the-simpleirreducible-boundary"></a>
## A charged square reset and the simple/irreducible boundary

On C, the actual word

    d=c a^(p+1) b

acts as C_0 -> C_0 and C_i -> C_(i+1 mod p) for i>=1. It is rooted
at C_0 with height p-1. Hence

    R_p=b d^(p-1)

resets Q to C_0 with its FULL original length

    |R_p|=1+(p+3)(p-1)=p^2+2p-2 <= (n-1)^2.           (10)

This is an upper bound, not a claimed exact reset threshold. Deleting b
leaves permutations; deleting c preserves C with a,b acting there as
permutations; deleting a preserves distinct C identities (only C_0 can
visit D_0, whose b-image is C_0). Thus every proper subalphabet is
nonsynchronizing: the ternary family is irreducibly synchronizing.

Since p,p+1 are coprime, conjugates of the single c by actual powers of a
are every cross transposition C_i <-> D_j. Their abstract group generates
S_n, so the DFA is simple. For image membership, this also implies that
every k-set, 1<=k<=p, is actual: transport an actual k-set to one with
exactly one b-kernel pair and distinct remaining b-values, apply b to
drop one rank, and transport again. Thus the complete actual family is

    {Q} union {S:1<=|S|<=p}.

Abstract group membership is used ONLY for existence of these images and
absence of nontrivial congruences. No such conjugate or inverse is charged
as a free letter in (8),(10). All length bounds use original a,b,c.

## Fixed alphabets and group costs

Fixed-alphabet status update 2026-10-01:
[Quadratic actual-image extension with fixed ternary and binary alphabets](#direct-attack-fixed-alphabet-quadratic-image-extension) now **REFUTES** every
universal linear image-extension bound even for binary SC irreducibly
synchronizing inputs. Ternary exact costs are ceil(p(p+4)/2) on n=2p+1;
the exact cyclic-selector encoding gives N^2/24+O(N) on N=6p+3.
The primary 2016 Section 3.1 actual-target/larger-actual-parent definition
was reread and matches this theorem. Existing two-cycle constructions and
alphabet reductions are acknowledged; priority of the precise family,
costs and image-policy coding identity remains OPEN. No absence-of-search-hit
novelty inference is made. General Cerny and global policy square are OPEN;
earlier fixed-alphabet universal-linear OPEN labels are historical.

Status update 2026-10-01: unrestricted linear actual-image extension is
**REFUTED** by [Every universal linear actual-image extension bound fails](fail-linear-extension.md#direct-attack-quadratic-image-extension-obstruction), with exact
e(H)=n^2/8+3n/4 for a growing-alphabet SC simple family. We rechecked
[Kisielewicz--Szykula 2016, Section 3.1, Conjecture 1](https://arxiv.org/pdf/1608.01268):
its arbitrary-finite-alphabet quantifier is the reachable-source and
preimage-containment condition used here. No prior-publication claim
about the refutation follows. Historical universal-linear OPEN labels
in this note and prior records are superseded, now including fixed-alphabet
variants. Global compatible image-policy square and general Cerny remain OPEN.
[A connected transposition alphabet and any singular letter satisfy the square](thm-transpositions.md#direct-attack-connected-transposition-square) proves a fully charged forward square
bound for actual connected single-edge transposition alphabets and any
singular letter. The word costs remain essential, as in the established
[Arnold--Steinberg group-diameter theorem](https://u.cs.biu.ac.il/~margolis/Representation%20Theory%20Seminar/Monoid%20Representations%20and%20Applications/synchronizing%20groups.pdf).

Literature checked on 2026-09-28. This is a source audit of the proof chain,
not a claim that every related publication has been exhausted.

| Mechanism | Established theorem used | Where this attack still loses |
|---|---|---|
| Pin--Frankl compression | c(S)<=binom(n-\|S\|+2,2) | Summing independent worst phase costs is cubic. A globally compatible choice of phases is absent. |
| Kernel/transversal escape | k-set and k-block partition: escape within n-k+1 | Appending a rank-k word costs its full length; repeated reuse doubles prefix costs. Larger starting sets do not inherit the linear escape. |
| Avoid-or-compress | A proper nonempty part of S can be avoided or S compressed within n-\|A\| | Avoidance alone may preserve rank. Obtaining useful repetition across later images still costs too much. |
| Singleton-rich rank plateau | At corank r<n/2, singleton fibers enable a splice after a long plateau | It does not constrain the whole low-rank tail. The saved abstract relaxation has a cubic endpoint. |
| Averaging/extension | Weighted dimension growth can force a change in mass | A mass change need not be an unweighted cardinality increase for a general DFA. We have not removed that bias. |
| Multi-subset dimension growth | More initial independent vectors shorten escape | A useful vector may belong to a different current subset. Cardinality growth does not ensure full independence of history vectors. |
| Forward/backward meet | R contained in a singleton preimage T yields a reset word | Complete search is exact; greedy frontiers do not preserve a square guarantee, even with a phase-interior meet. |
| Genealogy/potential | Reset histories give merge trees and Bellman lower certificates | Tree depth alone does not charge transport between subsets. A lower-feasible LP potential proves no upper bound. |
