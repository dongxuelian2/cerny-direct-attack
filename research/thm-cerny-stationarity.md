---
id: T-CERNY-STATIONARITY
status: proved
statement: "For C_n the minimum maximum support length of a nonnegative full-row stationary probability mixture giving some singular word positive weight is n."
requires: [D-ACTIONS]
---

# A short stationary mixture cannot use singular words in Cerny automata

[Route](main-stationarity.md) · Uses [D-ACTIONS](def-actions.md)

<a id="direct-attack-singular-stationary-word-cost"></a>
<a id="direct-attack-singular-stationary-word-cost--a-short-stationary-mixture-cannot-use-singular-words-in-cerny-automata"></a>

Date: 2026-10-02. **PROVED (paper), EVERY n>=2.** A method obstruction,
not a general reset theorem. Publication priority **OPEN**; novelty is
not claimed. General Cerny **OPEN**. No ** FORMALLY VERIFIED** claim.

Later continuation [A fast-reset family needing longer weak stationary support](thm-weak-support.md#direct-attack-weak-stationary-linear-cost-counterfamily) shows
that maximum support n is NOT universal: an SC sync fast-reset family
has exact maximum singular stationary-support cost ceil(3n/2)-1 for
EVERY n>=4. The Cerny-family statement below remains valid. No general
cost-n theorem should be inferred from this particular family's optimum.

Use Q={0,...,n-1}, a(q)=q+1 mod n, and b(n-1)=0 with b fixing all
other states. Words act on row vectors on the right. Let h be the column

    h(q)=n-2-q for 0<=q<=n-2,    h(n-1)=n-1.

For EVERY literal original word w with |w|<=n-1, let r_b(w) be its
number of maximal nonempty consecutive b-runs. Then

    ([Q] M_w-[Q]) h = -r_b(w).                           (1)

Thus a nonnegative probability mixture of words of length at most n-1
satisfying ONLY

    [Q] sum_w p_w M_w = [Q]                              (2)

has zero weight on every word containing b. Its positive-weight support
therefore consists entirely of permutations, so cannot itself generate
a synchronizing semigroup. This includes singular words in the allowed
search: their weights are forced to zero by an exact separating functional.
The condition in (2) is much weaker than asking for matrix average J/n.

<a id="direct-attack-singular-stationary-word-cost--all-word-proof-including-redundant-words"></a>
## All-word proof, including redundant words

For ANY word w=a_1...a_L, deterministic row matrices give the exact
telescoping identity

    `Q` = sum_i `Q`-I) M_(a_(i+1)...a_L).

An a term is zero; a b term is (e_0-e_(n-1)) M_v for its literal suffix v.
When L<=n-1, this suffix has length<=n-2. Until the first a in v,
an initial b merges the pair0,n-1 and its term becomes zero. If the suffix
is empty, the two outputs are0,n-1 and their h difference is -1.
Otherwise if its first letter is a, let k>=1 be its number of a's.
There are at most n-2 such letters. Its two trajectories are k,k-1:
no later b acts on either, since neither has reached n-1. Their h
difference is again -1. Hence a b occurrence contributes -1 exactly
when it is the last letter or is immediately followed by a; it contributes
zero when immediately followed by b. These are precisely the final
letters of the b-runs. Summing proves (1). Redundant b's and arbitrary
initial a's are allowed; no shortestness assumption enters the proof.

Applying h to (2) gives sum_w p_w r_b(w)=0. Every term is nonnegative,
so no word containing b has positive weight. Such a word is always
singular, and a word without b is a permutation, because rank cannot
increase after the first b. This proves the stated support obstruction.

<a id="direct-attack-singular-stationary-word-cost--exact-optimum-for-maximum-support-word-length"></a>
## Exact optimum for maximum support word length

Consider all nonnegative probability mixtures on actual words which
satisfy (2) and assign POSITIVE mass to at least one singular word.
Their minimum possible maximum support length is exactly

    n.                                                  (3)

The lower bound is (1). For the upper bound use the n words

    w_k=b a^k, k=0,...,n-1,     p_(w_k)=1/n.

For every starting state q, the n outputs (b(q)+k) mod n run through Q
once. In fact the entire matrix average is J/n, implying (2). All support
words are singular and their largest cost is n. The support semigroup
is strongly connected and synchronizing. Strong connectivity follows
already from b and b a: repeatedly applying b a follows0,1,...,n-1,
and b sends n-1 back to0. The literal word

    (b a^(n-1))^(n-2) b

is reset and belongs to the support-generated semigroup; it costs
n(n-2)+1=(n-1)^2. After j copies of b a^(n-1), j>=1, the whole-Q
image is {0,...,n-j-2} union {n-1}; the final b completes the collapse.
At n=2 the repeated factor is empty and b already resets.

The optimum in (3) is a MAXIMUM support-cost statement. There is no
positive lower bound on EXPECTED cost under these weak assumptions:
mix an arbitrarily small positive amount of the displayed distribution
with the empty word. It stays stationary, and still has synchronizing
support. The cost is never silently charged as an expectation instead
of a worst-case original word.

<a id="direct-attack-singular-stationary-word-cost--relation-to-the-existing-route"></a>
## Relation to the existing route

The earlier [Independent audit: exact uniform averaging pays quadratic word cost](thm-averaging-cost.md#direct-attack-permutation-averaging-word-cost-audit) excludes cheap
simultaneous J/n averages using permutation-only words in a different
adjacent-transposition family, with an exact quadratic expected cost.
It explicitly left singular support and weak stationarity outside scope.
The present theorem attacks that weaker alternative on Cerny's binary
family, allowing ALL original words; it has the distinct sharp lower
bound n for maximum support cost. It is not a claim of quadratic cost
for weak stationarity or a refutation of every averaging argument.

The general method is attributed to
[Steinberg, The averaging trick and the Cerny conjecture, Lemma2](https://arxiv.org/pdf/0910.0410).
His two-factor distributions and their support costs must remain intact.
This obstruction does NOT contradict that lemma: its hypotheses and
total support bounds are different. Nor does it refute an average on a
proper invariant subspace or a subset-specific construction. For the
present a-cycle, however, a letter-invariant column space containing
any singleton already contains every singleton under powers of a and
is the full space. Such a space cannot bypass (1) by projection.

Finite controls check all literal words at n2..16, pair suffixes, exact
stationary attainment at retained larger sizes, and literal common reset
words with actual intermediate images. They are separate from the
all-n proof and do not formally verify it. Any new global square approach
must still account for compatibility, singular support, and actual costs;
one must not substitute this obstruction for a positive general theorem.

## Stationarity literature

[A short stationary mixture cannot use singular words in Cerny automata](#direct-attack-singular-stationary-word-cost) extends the cost audit to ALL actual
words and the weaker full-Q row stationarity condition. Its Cerny-family
separation gives exact maximum support cost n if any singular word has
positive weight; it does not claim a quadratic or positive EXPECTED
cost lower bound. The conditional projected-space bound is a dimension-
refined reconstruction of
[Steinberg2010, Averaging Lemma2 and orbit-chain Lemma6](https://arxiv.org/pdf/0910.0410),
not a new general theorem. That source's two-factor distributions and
total support costs are retained; its lemma is not refuted by the new
separation. Actual-history invariance and universal availability of
stationary probabilities remain unsupported, and no novelty is claimed.
