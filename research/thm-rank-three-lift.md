---
id: T-RANK-THREE-LIFT
status: proved
statement: "For a synchronizing DFA with a strongly connected square-bounded nontrivial quotient, any letter of restriction rank ≤3 on any class implies rt≤(n−1)², without uniform sizes."
requires: [L-LOCAL-PROFILE]
---

# All nonuniform profiles: local rank at most three lifts the square

[Route](main-quotients.md) · Uses [L-LOCAL-PROFILE](lem-local-profile.md)

<a id="direct-attack-return-monoid-independent-audit--5-all-nonuniform-profiles-local-rank-at-most-three-lifts-the-square"></a>

**PROVED (paper).** Let A synchronize, let its quotient be strongly
connected, and let theta be ANY nontrivial congruence, with m classes
of positive sizes s_1,...,s_m and `2<=m<n`. Assume the quotient satisfies
the square. If a word v of original length L has rank at most three on
ANY class, then

    rt(A) <= m(m-1)+L+Phi_3
          = sum_i s_i^2-2n+m^2+L.                         (E)

In particular a LETTER of class-restriction rank at most three gives
`rt(A)<=(n-1)^2`. The displayed budget is strictly below the square
except possibly for the profile (1,2), where equality suffices to
exclude a counterexample. Neither uniform class sizes nor bijective
connectivity is assumed.

Proof. The identity

    Phi_3(s_1,...,s_m)=sum_i(s_i-1)^2

holds also for singleton classes: s=1 contributes zero, s=2 contributes
`binom(2,2)=1`, and s>=3 contributes
`binom(s,2)+binom(s-1,2)=(s-1)^2`. Formula (E) follows from (B) and
`Phi_r<=Phi_3` for r<=3. Its gap below the square is

    K+1-L, where K=n^2-sum_i s_i^2-m^2.                  (F)

If all s_i>=2, then

    K=2 sum_(i<j) s_i s_j-m^2
       >=4m(m-1)-m^2=m(3m-4)>0.

For arbitrary positive class sizes, put s_i=1+x_i, with x_i>=0 and
sum_i x_i=t=n-m>=1. Since `sum_i x_i^2<=t^2`,

    sum_i s_i^2=m+2t+sum_i x_i^2 <= m+2t+t^2,
    K >= 2t(m-1)-m >= m-2 >= 0.

Thus L=1 always gives a nonnegative square gap. It can vanish only
when m=2,t=1, hence for the profile (1,2). All other nontrivial profiles
give a positive gap. This proves the letter conclusion without relying
on a separately established singleton-class exclusion. The routing
hypothesis remains necessary; quotient square alone does not provide
a path to an arbitrary source class.

For a state-minimal counterexample, base strong connectivity supplies
the routing, and state minimality supplies the square for its smaller
quotient. Consequently EVERY letter restriction on EVERY class of
EVERY nontrivial congruence has rank at least four. This includes
nonsingular restrictions on small classes: no class of size at most
three can occur. More strongly, EVERY actual word of local rank at
most three must satisfy

    L > n^2-sum_i s_i^2-m^2+1 = K+1.                    (G)

These ranks concern one class, not the full DFA. The rank-two/rank-one
specializations of (C) may give still stronger length constraints.
The identity congruence m=n and the universal congruence m=1 are excluded
from this theorem; their substitution would invalidate the profile-gap
argument or the smaller-quotient interpretation.

<a id="direct-attack-return-monoid-independent-audit--a-family-separating-local-rank-three-from-whole-letter-rank-three"></a>
### A family separating local rank three from whole-letter rank three

For h>=4 and j>=1 put t=jh+1. Use classes C={0,...,h-1} and O indexed
0,...,t-1. Let a send local states 0 and 1 of C to indices 0 and 1 of O,
and all other states of C to index h of O; let a cycle O. Let b fix C
and map index q of O to q mod h in C. Both letters have full-DFA ranks
t and h, respectively, while a has rank THREE on C. The base DFA is
SC: O cycles, b reaches every C-state, and every C-state exits under a.
The graph J has two isolated one-class SCCs.

The literal word `b a^t b a b` resets Q. The initial b sends Q onto C.
After a^t the three O-indices are `{t-1,0,h-1}`; b maps them to
`{0,h-1}`, a maps those to O-indices `{0,h}`, and b merges them at zero.
Its length is t+4; no exact reset threshold is claimed.

This family makes the scope difference explicit: neither full-DFA
letter has rank at most three. For h=13,t=27, n=40, full letter ranks
are 27 and 13, while (E) with L=1 gives 823<1521. The twelve saved
controls use h in {4,7,13,21} and j in {1,2,3}; their full transitions,
literal resets, local ranks, SC properties, and disconnected J are
checked separately. The family illustrates the theorem; it is not
claimed to attain its reset bound.

<a id="direct-attack-return-monoid-independent-audit--6-proof-limitations-and-attribution"></a>
## 6. Proof limitations and attribution

The new consequences use the existing class-sensitive Frankl mechanism
and the elementary finite-semigroup coordinate argument. Exact priority
is not established. The current primary-source records checked for
context are [Rodaro--Venturi, arXiv:2509.17992v2](https://arxiv.org/abs/2509.17992)
and [Berlinkov--Szykula, arXiv:1412.8363v3](https://arxiv.org/abs/1412.8363).
The former describes the general hereditary lifting problem as open;
the latter explicitly studies low-rank-word reset bounds. These facts
support the context, not a novelty claim for (A)--(G).

There is no general theorem that every synchronizing uniform congruence
has a synchronizing bijective SCC. There is no claim that every singular
letter has small LOCAL rank. In particular, near-permutation restrictions
can obey the new rank barrier. Neither the SCC nor local-rank mechanisms
reach simple automata. For nonuniform local ranks above three, the exact
profile bound (A) remains available without an alleged clean all-profile
rank threshold.
