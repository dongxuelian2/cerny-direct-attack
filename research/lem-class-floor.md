---
id: L-CLASS-FLOOR
status: proved
statement: "In a state-minimal counterexample every class of any nontrivial congruence has size at least seven."
requires: [T-MINIMUM-CLASS, T-SHORT-CLASS-RETURNS, L-LOCAL-PROFILE]
---

# A stronger all-profile minimal-counterexample reduction

[Route](main-quotients.md) · Uses [T-MINIMUM-CLASS](thm-minimum-class.md), [T-SHORT-CLASS-RETURNS](thm-short-class-returns.md), [L-LOCAL-PROFILE](lem-local-profile.md)

<a id="direct-attack-profile-class-compression--a-stronger-all-profile-minimal-counterexample-reduction"></a>

Now assume A is SC synchronizing. Once the first word from (1) drops
the whole class below h, the fiber-Frankl bound from
[Short first returns, compression of a block, and a stronger quotient lift](thm-short-class-returns.md#direct-attack-short-return-quotient-lift) applies at each remaining rank. With
J_(h-1)(s)=sum_(k=2)^(h-1) binom(s-k+2,2), this proves

    reset_A(C) <= N+rho+sum_D J_(h-1)(|D|).               (4)

There is a useful elementary refinement at the final pair step. Let
P=sum_D binom(|D|,2) be the number of pairs lying within classes,
and let K be the number of those pairs merged by at least one letter.
A shortest pair-compressing path cannot visit a pair of this terminal
kind before its last transition: at such a pair it could merge in
one step. The earlier pairs are distinct. Hence ANY synchronizable
pair inside a class compresses within P-K+1 steps.

In a synchronizing DFA K>=1. Also K>=s_max-h: follow a simple quotient
path from a largest class to a smallest one. On every decreasing-size
edge D->E, its letter collapses at least |D|-|E| pairs in D. Distinct
source classes have disjoint pairs, and the sum of positive size drops
on the path is at least s_max-h. With exactly two classes of sizes
(h,t), strong connectivity forces some letter to map the t-class
directly into the h-class. Writing t=qh+r, 0<=r<h, gives the stronger
balanced-fiber lower bound

    K >= K_0=max{1, r binom(q+1,2)+(h-r)binom(q,2)}.

For arbitrary profiles use K_0=max{1,s_max-h}. For h>=3, replacing the
rank-two term in (4) consequently proves

    reset_A(C) <= N+rho+sum_D J_(h-1)(|D|)-(K_0-1).      (5)

This terminal-pair count is a basic shortest-path refinement, not
a novelty claim. It is not applied at h=2, where (1) already resets C.
After quotient reset and routing, a square quotient gives the literal
reset upper bound

    m(m-1)+n-m(h-1)+(m-1)
        +sum_D J_(h-1)(|D|)-(K_0-1),    h>=3.            (6)

Take the minimum of (6), the short-return lift, and the old fiber
bound. The old two bounds already excluded every minimum-h=6 profile
except (6,14) and (6,15). Applying (4), WITHOUT needing a pair saving,
repairs exactly those two gaps:

    (6,14): rt<=337<361;  (6,15): rt<=388<400.

Thus in a STATE-MINIMAL Cerny counterexample every nontrivial
congruence has EVERY class of size at least SEVEN. This is an all-n
statement: for h=6,m>=4 the old minimum-n gap
35m^2-161m+126 is positive and increases with n; m=3 requires only
n=18..21 and m=2 only n=12..21, handled by the convex fiber sum and
the two repairs above. The use of the six-state square is supplied
by state minimality; (6) itself uses only the quotient square.

Combining this with the previous growing-size inequality gives the
stronger necessary condition on EVERY class:

    |D| >= max{7, ceil((3+sqrt(4n-3))/2)}.               (7)

It also excludes all nontrivial congruences at n<22 in a state-minimal
counterexample. After h<=6 is removed, n<=21 allows exactly twenty
two-class profiles with h>=7, plus (7,7,7). Applying (6) gives the
following maximum bounds over the two-class profiles at each n:

| n | maximum bound | square |
|---:|---:|---:|
| 14 | 115 | 169 |
| 15 | 141 | 196 |
| 16 | 171 | 225 |
| 17 | 206 | 256 |
| 18 | 246 | 289 |
| 19 | 291 | 324 |
| 20 | 341 | 361 |
| 21 | 397 | 400 |

The triple profile has bound 176<400. These are all the possible
profiles in that bounded range, not a claim that all automata with
n<22 satisfy Cerny. In particular simple automata are untouched.
At n=22 the combined bounds are still inconclusive for the two-class
profiles (7,15), (8,14), (9,13), (10,12), (11,11), with upper bounds
455,460,454,446,443 against the square 441. They are bound gaps, NOT
automata violating Cerny. Larger profiles remain open as well.

The independent checker verifies the two repaired bounds, 9900 h=6
integer cases, all twenty-one bounded profiles and the n22 arithmetic
gaps. The proof and profile convexity supply the all-n conclusion.

<a id="direct-attack-profile-class-compression--why-a-full-class-reset-bound-remains-a-major-problem"></a>
## Why a full class-reset bound remains a major problem

After the first drop, the current image is a proper subset of a class.
Returning it to C no longer forces the uniform row on ALL of C, so
the m(h-1) balance equations above cannot be reused at lower ranks.
The n=3 reachable-image counterexample in [Short first returns, compression of a block, and a stronger quotient lift](thm-short-class-returns.md#direct-attack-short-return-quotient-lift)
already refutes treating those proper subsets as nonsplitting classes.
Neither (1) nor its equality family supplies a compatible global chain.

One stronger sufficient statement would be

    reset_A(C) <= (h-1)(n-1).                            (3)

This is **OPEN**, with no all-n proof or counterexample supplied here.
If (3) held for every minimum congruence class in every SC synchronizing
DFA, a square quotient would lift strictly for EVERY size profile:
after quotient reset and routing the total would be at most

    m(m-1)+(h-1)(n-1) < (n-1)^2,  n>=mh, h,m>=2.

Indeed the gap is (n-1)(n-h)-m(m-1), increasing for n>=mh, and at
n=mh it is h(m-1)(mh-1)-m(m-1)>0. Singleton classes are handled
directly by quotient reset and routing.

But (3) itself would already give a UNIVERSAL QUADRATIC reset bound.
For any SC synchronizing h-state DFA D, form A on Q(D)x{0,1}. Lift
every original letter diagonally, add a block swap preserving q,
and add a block collapse (q,i)->(q,0). This is SC synchronizing and
has two congruence classes of size h. A word resets Q(D)x{0} exactly
when deleting the two new letters gives a reset word of D: those
new letters never change q. Thus reset_A(Q(D)x{0})=rt(D).
Applying (3) with n=2h would give rt(D)<=(h-1)(2h-1).

This exact reduction is **PROVED**, while (3) stays ** OPEN**. It
explains why improving the full class-reset cost cannot be treated
as a routine consequence of having solved its first compression.
No universal e(S)<=2n, universal linear extension constant, or
unrestricted Cerny square is established by this continuation.
