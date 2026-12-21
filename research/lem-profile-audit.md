---
id: L-PROFILE-AUDIT
status: proved
statement: "The quotient path argument supplies max(1,s_max−h) terminal dimensions at every rank 2 through h even without a direct largest-to-smallest class transition."
requires: [L-PROFILE-SAVINGS, L-WEDGE-AUDIT]
---

# Profile and uniform-lift quantifiers

[Route](main-quotients.md) · Uses [L-PROFILE-SAVINGS](lem-profile-savings.md), [L-WEDGE-AUDIT](lem-wedge-audit.md)

<a id="direct-attack-terminal-kernel-independent-audit--4-profile-and-uniform-lift-quantifiers"></a>

On a simple quotient path from a largest class to a minimum h-class,
select kernels only at decreasing-size edges. Each source class is used
at most once. Since `binom(a,2)>=a-1` for `a>=1`, its balanced subfiber
kernel contributes at least the source-target size drop. The sum of all
positive drops is at least `s_max-h`. At every remaining rank `k<=h`,
all these classes have size at least k and all selected target sizes are
at least h, so the same savings apply. If all classes have equal size,
synchronization implies a singular class restriction somewhere: otherwise
every word would remain injective on each class. This supplies the one
terminal wedge needed for `K_*=max(1,s_max-h)`.

For exactly two classes, a shortest quotient path from the larger to the
smaller consists of a single letter. The direct balanced-kernel count is
therefore legitimate. For more classes this direct-letter assertion is
not used.

The full-class first-compression theorem also checks out independently.
Under its contradiction assumption, each return map r_D surjects D onto
C because a short C-to-D path followed by r_D maps the whole C bijectively
onto C. The h-1 balance forms on each D are independent: all h fibers are
nonempty, and evaluating a linear relation on the last fiber first forces
the sum of its coefficients to zero, then evaluation on the other fibers
forces each coefficient to zero. Supports in different D are disjoint.
The common kernel has dimension N. The orbit span through length N lies
there, so some ascending-span step must stabilize and make every later
orbit row lie there. A compressed C-return row has mass one but support
smaller than h; the balance equations on C require it to be uniform on
all of C, a contradiction. This uses quotient strong connectivity and C
compressibility, and does not need strong connectivity or synchronization
of the whole base DFA.

After this first drop, compression at each actually visited remaining
rank gives the stated tail sum. Skipped ranks can be omitted because every
displayed rank budget is at least one: it is b plus a sum of annihilator
dimensions. Formula (5) additionally assumes a square quotient and pays
both the quotient reset and its one subsequent route.

For a uniform profile, choose a class D carrying a singular restriction;
one exists by synchronization. Reset the quotient, route its endpoint to
D in at most m-1 letters, and pay one singular letter. All h-classes are
minimum classes, so this choice does not conflict with the first-drop
argument. The unrefined Frankl tails total
`m[binom(h+1,3)-1]`, including the empty h=2 tail. This gives

    rt(A)<=(m-1)^2+m binom(h+1,3).

The square gap is exactly
`m(h-1)[(h+1)(6m-h)-12]/6`. On the integer interval
`2<=h<=6m-1`, the concave factor `(h+1)(6m-h)` is minimized at an
endpoint. Its smaller endpoint is 6m, which is at least 12. Equality
requires exactly `(m,h)=(2,11)`. Hence a state-minimal counterexample
with a uniform congruence must have `h>=6m`; using `n=mh`, the stated
square-root equivalents follow. A quotient-square hypothesis suffices
for this uniform lift; the argument does not claim an unrestricted
n-only bound.

At `(2,11)`, the complete cost is literally
`1+1+1+2(220-1)=441`. Equality is sufficient to exclude a counterexample,
defined by reset threshold strictly greater than 441. It is not necessary
to prove strictness or assume two letter-merged pairs. If two distinct
letter-merged within-class pairs do exist, their wedges have total rank
at least two at each tail rank: within one class, proportional wedges
would put at least three general-position vectors in one plane, which
is impossible when `d>=3`; across classes ranks add. This validates the
optional 432 bound, without using it in the exclusion.

<a id="direct-attack-terminal-kernel-independent-audit--5-historical-class-floor-and-the-n22-inference"></a>
## 5. Historical class floor and the n<=22 inference

The inference starts with a hypothetical counterexample minimal in
number of states among all synchronizing finite-alphabet DFAs. Its proper
terminal strongly connected component would give a smaller reset problem;
the outside-state routing argument yields the square, so it must be
strongly connected. Its quotient is synchronizing and strongly connected,
and every smaller synchronizing return automaton satisfies the square by
state minimality. Thus both smaller-state assumptions used in the inherited
short-return lift are available. No induction on alphabet size is needed.

I checked the short-return orbit-span and stationary-distribution proof
used by that lift. Restricted excursions span by outside dimension d,
and the congruence ensures nonzero restricted products are actual first
returns. Invariance under short returns implies invariance under all
returns. The base's reset words ending at each member of C force every
stochastic row's return-orbit span to be all of `R^h`. A stationary row
must have positive support; otherwise its zero coordinates remain zero
under every macro word. Averaging the orbit rows then provides a strict
preimage mass increase for every proper subset, and finitely many subsets
force a reset. The resulting short-return alphabet is an actual smaller
synchronizing DFA, making its square use noncircular.

For `h=1`, quotient reset and routing to a singleton suffice. For
`h=2,3,4`, the inherited return-lift square gaps at `n=hm` are positive
for every `m>=2` and increase with n. For `h=5,m>=3` the same is true;
for `m=2,n>=14` it is strict, and the four profiles `(5,5)` through
`(5,8)` have explicit Frankl bounds 42,56,74,96 against squares
81,100,121,144.

For `h=6,m>=4`, the minimum-n gap is
`35m^2-161m+126`, positive at m=4 and increasing thereafter. Its n
increment is `2n-26>0` in that range. For m=3, the return lift is strict
from n=22 onward; for m=2 it is strict from n=22 onward. Only n=18..21
and n=12..21 respectively remain. The integer-convex Frankl sum is
maximized by concentrating all excess size in one class, so the finite
extreme profiles cover every profile in these ranges. The independent
arithmetic below verifies these cases using the old Frankl/return bounds
and the new first-drop bound; the two repaired old gaps are strict.
Consequently every class of every nontrivial congruence of a state-minimal
counterexample has size at least seven.

For n<=22 this leaves only two-class profiles with each size at least
seven, plus `(7,7,7)` at n=21 and `(7,7,8)` at n=22. There cannot be
four classes. Independent integer-profile enumeration covers every one
of these profiles. The new nonuniform n=22 bounds are 423,435,436,439
for `(7,15),(8,14),(9,13),(10,12)`; the triple bound is 202. The
uniform `(11,11)` profile has bound 441. Hence the precise conclusion
is that a state-minimal counterexample at n<=22 cannot have a nontrivial
congruence. It does not prove the square for all n<=22 DFAs and does not
touch simple automata.
