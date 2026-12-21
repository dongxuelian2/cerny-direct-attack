---
id: T-WEAK-SUPPORT
status: proved
statement: "For n≥4 let a fix 0 and cycle 1,…,n−1, and let b map 0 and n−1 to 1 and all other states to 0. Then rt=n and the minimum maximum support cost for full-row stationarity with positive singular-word weight is ⌈3n/2⌉−1."
requires: [D-ACTIONS]
---

# A fast-reset family needing longer weak stationary support

[Route](main-stationarity.md) · Uses [D-ACTIONS](def-actions.md)

<a id="direct-attack-weak-stationary-linear-cost-counterfamily"></a>
<a id="direct-attack-weak-stationary-linear-cost-counterfamily--a-fast-reset-family-needing-longer-weak-stationary-support"></a>

Date: 2026-10-02. **PROVED (paper, EVERY n>=4).** General Cerny ** OPEN**;
no novelty or formal-verification claim. This directly attacks the proposed
universal maximum-support-cost n bridge after [A short stationary mixture cannot use singular words in Cerny automata](thm-cerny-stationarity.md#direct-attack-singular-stationary-word-cost)
established cost n for the Cerny family. The same universal claim is
**REFUTED** here. This is not a lower bound on expected cost or reset cost.

On Q={0,...,n-1}, let a fix0 and cycle1,...,n-1, and let

    b(0)=1, b(n-1)=1, b(q)=0 for1<=q<=n-2.

The state graph is SC. The ORIGINAL letter b has a unique two-cycle0/1
and level1, so this is already within the proved one-cluster subclass.
Write N=n-2 and M=n-1. The ordinary reset threshold is EXACTLY n,
attained by b a^(n-2) b. Nevertheless the EXACT minimum maximum ORIGINAL
support cost for a nonnegative full-Q stationary average with positive
singular mass is

    K*=ceil(3n/2)-1.

The attaining mixture uses only singular words, and its macro-word support
itself is SC and synchronizing. Thus even a fast-reset SC one-cluster DFA
can require maximum stationary-support cost larger than n.

<a id="direct-attack-weak-stationary-linear-cost-counterfamily--exhaustive-all-word-row-classification-and-original-minimum-costs"></a>
## Exhaustive all-word row classification and original minimum costs

Leading a's preserve [Q], so the first b gives N e0+2 e1. After a b has
occurred, a nonreset word has only two particle positions:0 and a core
point j. A subsequent b either swaps their two masses and returns their
positions to0/1, or merges them at1. The latter occurs exactly when the
intervening a-run has length n-2 modulo M. This exhausts ALL literal
words, including redundant words and leading/trailing powers.

The possible singular full-Q rows and their minimum ORIGINAL costs are:

    A_j=N e0+2 e_j,       b a^(j-1),                cost j;
    B_j=2 e0+N e_j,       b b a^(j-1),              cost j+1;
    R_j=n e_j,           b a^(n-2) b a^(j-1),      cost n+j-1;
    R_0=n e0,            b a^(n-2) b b,             cost n+1.

Here1<=j<=M. At n4 the A/B rows coincide, so their minimum cost is j;
the displayed B witness still has its charged cost j+1. No false claim
of distinct row types is made at this degeneracy. At n>4, the two mass
orientations distinguish A/B. The shortest final core phase j needs
at least j-1 trailing a's; orientation B needs at least two b's. Before
the first merge every completed b block returns the pair to0/1, so a
merge needs a FULL contiguous a-run of n-2 between two b's. Its earliest
cost is n and its endpoint is1. Getting to core j afterwards costs at
least j-1; reaching0 costs at least one more b. This proves the costs,
the ordinary threshold n, and the completeness of the row classification.

<a id="direct-attack-weak-stationary-linear-cost-counterfamily--a-strict-all-short-word-separator"></a>
## A strict all-short-word separator

Let L=K*-1 and k=L-n+1. Reset rows attainable by cost L can only have
core endpoints j<=k, together with0 if there is enough budget. Define
H={k+1,...,M}; equivalently H={ceil(n/2),...,n-1}. Give the functional
phi the values

    phi(0)=N, phi(j)=-2 for j in H, phi(j)=0 otherwise.

Its full-Q value is N-2|H|, equal to-2 at even n and-1 at odd n. Every
singular row of ORIGINAL cost<=L has NONNEGATIVE phi value. For A_j
it is N^2 minus4 if j in H, otherwise N^2; for B_j it is0 on H and2N
off H. Available R_j off H have value0, and R_0 has value nN. Therefore

    ([Q]M_w-[Q])phi >= 2|H|-N >0

for EVERY singular word |w|<=L. Pure a words are permutations and have
deviation0. A nonnegative average with positive singular mass therefore
cannot be full-Q row stationary within L. This includes ALL redundant
short words, not just the minimum-cost representatives. It disproves the
proposed universal maximum-support bound n for every n>=4.

<a id="direct-attack-weak-stationary-linear-cost-counterfamily--exact-positive-attainment-including-its-support-lifecycle"></a>
## Exact positive attainment, including its support lifecycle

Put k*=ceil(n/2), H*={k*+1,...,M}. All B_j in H* cost at most n, and
all R_j with1<=j<=k* cost at most n+k*-1=K*.

For even n, give each high B_j weight1/N and each low R_j weight1/n.
The high rows give mass1 to every high coordinate and mass1 to0; the
low rows give mass1 to each low coordinate. Total weight is1/2+1/2=1.

For odd n, give each high B_j weight1/N, add B_1 with weight1/(2N),
give R_1 weight1/(2n), and each R_j,2<=j<=k*, weight1/n. The additional
B_1 fills the missing1/N at0 and gives1/2 at1; R_1 supplies its other
half. The remaining coordinates are exactly1. The two weight groups
again each sum to1/2. These are exact positive rational weights.

The longest low reset R_(k*) has positive weight and cost exactly K*.
Every supported word is singular; R_1 is constant, so the support
synchronizes. From every state the low constants reach all low core
states. From1, each high B_j reaches j, including n-1. From n-1 any
high B_j reaches0. Thus the support state graph is SC as well. All
actions and costs are literal ORIGINAL words, with no free macro letters.

This boundary does NOT refute general linear bounds with a larger
constant, the two-factor averaging framework, or a general square reset
bound. Expected support cost still has infimum0 when a small positive
amount of the attaining mixture is combined with the empty word. Weak
stationarity does not by itself make its maximum support budget<=n.

The independent finite checker verifies the proposed row classification,
separator, rational weights, support SC and literal original reset
certificates. Finite checks are COMPUTATIONALLY VERIFIED; the every-n
argument above is PROVED paper and receives no FORMALLY VERIFIED label.
General Cerny and universal paid compatibility remain OPEN.

Completed independent finite scope:63 parameters n4..64,127,257;
7308 closed row vertices /14616 original-letter closure edges,6031
short singular row classes,2427 exact supported words and23497012
literal particle/letter controls. Complete closure covers ALL words
on each fixed retained family input, not all DFA inputs or all n.
Eight corruptions are rejected.  Native builds8.

## Weak stationarity

[A fast-reset family needing longer weak stationary support](#direct-attack-weak-stationary-linear-cost-counterfamily) refutes extrapolation of
the earlier Cerny-family cost n to all SC sync DFAs. Its all-n fast-reset
family needs maximum singular stationary-support cost ceil(3n/2)-1,
with exact rational attainment and SC sync support. This is PROVED paper
by an exhaustive row-type/cost argument; no novelty or formal claim.
It does not refute larger-constant linear bounds or Steinberg's two-factor
averaging framework. Separate exact-cycle-entry pressure n4..6 remains
EXPLORATORY; compressing a macro cycle need not stay within that cycle,
so it cannot be treated as a smaller invariant circular DFA.

## Stationary support

<a id="direct-attack-research-continuation-130"></a>
<a id="direct-attack-research-continuation-130--another-general-averaging-bridge-fails-exact-cycle-entry-remains-open"></a>
## Another general averaging bridge fails; exact cycle entry remains open

Date: 2026-10-02. Starting commiteb96683d8bc7fbc9600125255d794e31a1587b26.
Goal ACTIVE; general Cerny OPEN; frozen168ffff unchanged. All edits
direct_attack.  Registered native builds8.

[A fast-reset family needing longer weak stationary support](#direct-attack-weak-stationary-linear-cost-counterfamily) is PROVED paper for EVERY
n>=4, with no novelty or formal-verification claim. The SC sync family
has a fixing0/cycling1..n-1 and b mapping0/n-1 to1, all others to0.
Its original b is already one-cluster, cycle size2/level1. EXACT ordinary
reset threshold is n, but EXACT minimum maximum full-Q weak-stationary
singular-support cost is ceil(3n/2)-1. All singular word rows are exhausted
by two nonreset mass orientations and reset rows, with their minimum
original costs proved. A two-level separating functional excludes ALL
short words. Explicit rational mixtures attain the bound and have SC sync
support. Thus universal maximum support n is REFUTED; the earlier result
of cost n in the Cerny family remains valid. Larger-constant linear bounds,
expected-cost lower bounds and the general Cerny square are not refuted.

Independent checker:63 parameters n4..64,127,257;7308 completely closed
integer row vertices,14616 original-letter closure edges and exact BFS
costs;6031 short singular row classes,2427 rational supported words,
23497012 literal particle/letter controls; support SC and exact rt n;
eight corruptions rejected. The complete row closure covers ALL words
in each retained family input. This finite scope is COMPUTATIONALLY
VERIFIED, not all-parameter computational coverage or a formal proof.
Numeric phaseI was only a discovery aid; the theorem/checker use integer
actions, exact Fraction weights and the explicit strict functional.

Separately, a fresh exact-cycle-entry question was tested: can a slow SC
sync DFA with multicycle EVERY original letter find a NONCONSTANT
positive-level one-cluster word v whose s*ell plus exact original reset
cost of C is within the square? This corrects the previous worst-formula
failure. New binary n4/n5/n6 overlapping covers found certificates in396,
3391,146554 relevant inputs; tested6441,41985,1981241 designated pairs.
No independent implementation/cover audit was completed; these negative
scans remain EXPLORATORY, not a finite universal proof. Circular or
constant choices were excluded as tautological; rt<=n-1 was skipped.
Retained n5/n6 near-extremal multicycle examples also supplied certificates,
including the n6/rt25 macro ab: cycle size5/level1/cost2 plus original
cycle reset cost23. This is not a smaller invariant five-state DFA:
original controls can carry the cycle outside itself. No subclass square
theorem from that two-letter macro observation has been proved.

Raw discovery code and verbatim tool-output transcriptions are saved in
data/research_pressure_130, labeled EXPLORATORY. They are not registered
negative completeness checks. The new deterministic family generator and
independent checker have literal subprocess captures, replay equality,
historical prefix preservation and native/hash/Git coverage sealed.

Continue the ACTIVE general proof work after this intermediate commit.
The next meaningful task is a universal actual-cycle compression budget
or another compatible original-word structure; simply declaring stationary
support cost n, promoting a long macro to cost1, or restricting arbitrary
cycle controls to its cycle has now been explicitly excluded. No full
Cerny proof or full-proof audit artifact exists.

Post-checkpoint mathematical continuation: [An actual return model for a two-letter almost-circular product](lem-almost-circular-returns.md#direct-attack-two-letter-almost-circular-route)
isolates an elementary PROVED paper normal form when a is rank n-1/level1,
b is a permutation and ab is one-cluster with cycle n-1/level1. With r
omitted by a, ker a={r,s}, synchronization forces b(r)=s and b(s) outside
the kernel pair. Completion abar fixing r gives abar b a full n-cycle,
but it is not an available original word. ACTUAL returns on Q minus{r}
are a,ba,bba, with respective costs1/2/3; ba is a full cycle, bba has
defect one ON THE ENTERED IMAGE; the whole-Q bba still has rank n-1.
No synchronization statement or counterexample for the chosen c/f
subalphabet has been proved; full original returns do synchronize.
The general paid square bound for this class remains OPEN. This note
introduces no new computational or formal verification or registry check.

Superseded in continuation131: the c/f synchronization question was then
proved by quotient lifting and independently controlled on ALL872 small
normal forms. The actual paid c/f-only square shortcut is REFUTED at n6,
while the full-return cost theorem remains OPEN. See the updated route
note and [Actual almost-circular returns synchronize, but their paid square fails](lem-almost-circular-returns.md#direct-attack-research-continuation-131); do not retain the historical open
qualitative question as the current status.
