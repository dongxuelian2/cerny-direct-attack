---
id: T-BINARY-BALANCE
status: proved
statement: "For original alphabet {f,b}, rank(f)=n−1 and b a permutation, a positive weight on D(f) balanced by nonnegative weights on D(ff),D(fb) exists iff b interchanges the omitted and doubled outputs of f, with D(w)=[Q]P_w−[Q]."
requires: [D-ACTIONS]
---

# Exact binary boundary of original one-step positive balancing

[Route](main-stationarity.md) · Uses [D-ACTIONS](def-actions.md)

<a id="direct-attack-binary-balancing-characterization"></a>
<a id="direct-attack-binary-balancing-characterization--exact-binary-boundary-of-original-one-step-positive-balancing"></a>

Date:2026-10-02. **PROVED (paper), EVERY n>=2.** No novelty or
FORMALLY VERIFIED claim. General Cerny remains **OPEN**. This is
an exact scope audit of [Positive original-letter defect balance gives a compatible square reset](thm-positive-defects.md#direct-attack-original-letter-defect-reversal), not an
ordinary reset-threshold search or a refutation of its square theorem.

Let the ORIGINAL binary alphabet be{f,b}, rank(f)=n-1, with b a
permutation. Write e for f's unique omitted image and d for its unique
doubled image; they are distinct. There is NO assumption on f's kernel
inputs, level, fixed points, SC or synchronization. Put D(w)=[Q]P_w-[Q].

Then positive one-step balancing

    alpha D(f)+beta_f D(f f)+beta_b D(f b)=0,
    alpha>0, beta_f>=0, beta_b>=0,

is feasible IFF

    b(e)=d and b(d)=e.

Weights may be real/rational/integer; the equivalence holds in each
case, and the sufficient certificate has alpha=beta_b=1,beta_f=0.
Thus positive weights enlarge the preceding criterion for richer or
higher-corank alphabets, but NOT for this binary rank-one/permutation
class. The permutation must literally exchange the two OUTPUT defects;
having them on the same longer cycle does not satisfy this criterion.

<a id="direct-attack-binary-balancing-characterization--necessity-by-two-single-state-coordinates"></a>
## Necessity by two single-state coordinates

Here c_f=[Q]+e_d-e_e, so

    D(f)(e)=-1, D(f)(d)=1.

Because f never outputs e, f f never outputs e either:

    D(f f)(e)=-1.

Let p!=q be the TWO original preimages of d under f. The column at d
of f f has mass c_f(p)+c_f(q). Only e has c_f(e)=0, while every other
state has mass at leastONE. Two distinct states cannot both be e.
Therefore

    c_(f f)(d)>=1, D(f f)(d)>=0.

Finally b is a permutation, giving

    D(f b)=e_(b(d))-e_(b(e)).

If b(d)!=e, this last vector is nonpositive at e. ALL three balanced
terms are then nonpositive at e, with the alpha D(f) term strictly
negative. No nonnegative beta weights can make the sumZERO.

If b(e)!=d, D(f b) is nonnegative at d. ALL three terms are then
nonnegative at d, with alpha D(f) strictly positive. Again their sum
cannot vanish. These are explicit single-state dual obstructions;
no linear-program numerical infeasibility claim is used.

Feasibility hence requires BOTH b(d)=e and b(e)=d. Conversely these
equalities give D(f b)=-D(f), so alpha=beta_b=1,beta_f=0 works.
This proves the equivalence for EVERY n.

The positive coefficient on the leading singular f is essential.
Permutation-only stationary distributions cannot replace it in the
negative-change repair argument. The criterion's failure still gives
NO lower bound beyond the Cerny square, and does not refute a different
compatible extension or reset policy.

<a id="direct-attack-binary-balancing-characterization--complete-finite-matrix-cover-independent-of-the-generator"></a>
## Complete finite matrix cover, independent of the generator

Relabel e=0,d=1. Every allowed f is an arbitrary map with column
counts(0,2,1,...,1), so there are n!/2 distinct f rows. There are n!
possible original permutation rows b. The independent checker validates
all rows, uniqueness and these exact combinatorial counts, then ALL
matrix pairs and their state-coordinate duals.

The complete labeled canonical scope n2..5 has7508 inputs:
2,18,288,7200 respectively. Exactly388 satisfy the criterion:
1,3,24,360 respectively. Those are precisely the earlier positive
canonical binary cover, now characterized as the ENTIRE eligible binary
class. The additional7120 have certified infeasibility, not an alleged
synchronization or threshold failure:5989 use coordinate e,1131 use d.

74420 literal composition controls check f f and f b, and eight corruptions
are rejected. The checker imports NO generator, LP routine or graph
solver. Exact finite coverage is **COMPUTATIONALLY VERIFIED**; the
arbitrary-n equivalence follows from the paper coordinate proof.
No full/general proof, new automaton counterexample, external reviewer
or FORMALLY VERIFIED all-n characterization is claimed.

## One-step balance

[Exact binary boundary of original one-step positive balancing](#direct-attack-binary-balancing-characterization) proves the exact EVERY-n binary
boundary: for one rank-one-defect original f and one permutation b,
positive one-step weighted balancing holds IFF b transposes f's omitted
and doubled OUTPUT states. Single-coordinate signs supply the necessity;
the sufficient coefficient certificate is integer1/1. No root/kernel/
level/SC/sync assumptions, no novelty or formal claim. Thus the preceding
weighted criterion does not secretly cover arbitrary binary almost-group
inputs. The new7508-pair finite row cover certifies388 feasible/7120
dual-infeasible cases, not reset-threshold counterexamples. Cerny OPEN.

[Positive original-letter defect balance gives a compatible square reset](thm-positive-defects.md#direct-attack-original-letter-defect-reversal) gives a conditional arbitrary-n
square criterion: EACH original singular f has positive alpha and
nonnegative beta_g balancing alpha D(f)+sum_g beta_g D(fg)=0,
using ORIGINAL letters g. The standard short orbit-chain escape
is attributed to [Steinberg2010 Lemma6](https://arxiv.org/pdf/0910.0410).
Its sign may be negative; insertion of a positive-support g repairs it
at paid costONE, giving n-extension and one compatible sizeM-seeded
reset<=1+n(n-M)<=square. Exact row reversal is a corollary, while
weighted balancing allows high indegrees; five literal n4..64 controls
pass despite exact reversal being impossible at ANY cost. No
fixed-root, rank-one, transitive-group or SC assumption, no novelty
or formal claim. Actual WORD correctors remain paid: the old n5 b^2
needs stage6, and a new omitted/doubled-gap proof gives ordinary Cerny
minimum correcting suffix2n-3 at EVERY n. No new ordinary threshold
or universal availability is claimed. In-degree>=3 forbids EXACT
row-defect reversal entirely, not weighted balancing. Ordinary Cerny
fails the one-step weighted criterion too. General Cerny is OPEN.

## Binary obstruction

<a id="direct-attack-research-continuation-138"></a>
<a id="direct-attack-research-continuation-138--weighted-square-subclass-exact-binary-obstruction-after-commit"></a>
## Weighted square subclass: exact binary obstruction after commit

Date:2026-10-02. Start HEADd4ee6d1. General Cerny OPEN.
Research continued after the positive arbitrary-n subclass was saved,
validated and committed. The next self-attack asks whether the weighted
relaxation actually broadens the difficult binary rank-one/permutation
case, rather than only the retained richer/high-indegree examples.

It does NOT. [Exact binary boundary of original one-step positive balancing](#direct-attack-binary-balancing-characterization) proves at EVERY n
that alpha D(f)+beta_f D(ff)+beta_b D(fb)=0 with alpha>0/betas>=0
holds IFF original b exchanges f's omitted e and doubled d. The e
coordinate rules out b(d)!=e; the d coordinate rules out b(e)!=d.
The only nontrivial sign fact D(ff)(d)>=0 follows from the two distinct
kernel preimages and only one zero column of f. No root, kernel-input,
level, SC or sync condition is hidden. No LP feasibility assumption or
floating point is used. This is PROVED paper, not formal; no novelty claim.

The earlier complete388 positive canonical binary inputs are now exactly
ALL eligible pairs within the full7508 canonical matrix cover n2..5.
The other7120 have literal single-state dual certificates, not ordinary
reset failures. Independent74420 composition controls reject eight
corruptions. No completed ordinary synchronization search is repeated.

 Deterministic generation, unchanged earlier Lean/compiler hashes
and exact Git/manifest coverage are sealed. Frozen168ffff remains unchanged.

Strongest positive result remains the conditional arbitrary-n/alphabet
weighted original one-step balance square, with max-indegree seed bound.
The general compatible cost problem remains OPEN: this exact binary
restriction blocks treating that condition as a universal reduction.
The literal Kari cost25/last-shrink foundations remain FORMALLY VERIFIED,
and the ALL-d product loss/cost tradeoff remains PROVED paper.
