---
id: L-PROFILE-SAVINGS
status: proved
statement: "For a synchronizing DFA with strongly connected quotient and minimum class size h≥2, terminal wedge rank summed over classes is at least max(1,s_max−h) for every 2≤k≤h."
requires: [L-KERNEL-WEDGES]
---

# Profile bound with savings at every remaining rank

[Route](main-quotients.md) · Uses [L-KERNEL-WEDGES](lem-kernel-wedges.md)

<a id="direct-attack-terminal-kernel-frankl--3-profile-bound-with-savings-at-every-remaining-rank"></a>

Let A be synchronizing, its quotient SC, and its minimum class size
h>=2. Choose a simple quotient path from a largest class to a
smallest. On every decreasing-size edge D->E select (2) with
t=|E|>=h. For every k<=h the wedges give at least |D|-|E|
dimensions. Distinct source classes on the path are distinct.
Their total is at least s_max-h. If all classes are equal,
synchronization requires a letter singular within some class, giving
at least one terminal wedge. Consequently put

    K_*=max{1,s_max-h}.

For exactly two classes (h,t), strong connectivity supplies a direct
letter t->h and one may instead use

    K_*=max{1,K_0(t,h)}.

Using b=1 in (1) proves, for EVERY k-subset inside a class,
2<=k<=h,

    c(S)<=sum_D binom(|D|-k+2,2)-(K_*-1).                  (3)

This strengthens the old final-pair subtraction to EVERY rank.
Write N=n-m(h-1), rho=max_D dist_quotient(D,C) for a minimum class
C, and J_(h-1)(s)=sum_(k=2)^(h-1) binom(s-k+2,2).
First compress C using [Sharp profile-sensitive compression of a minimum congruence class](thm-minimum-class.md#direct-attack-profile-class-compression), then apply (3)
at the at most h-2 remaining ranks. For h>=3 this yields

    reset_A(C)<=N+rho+sum_D J_(h-1)(|D|)
                         -(h-2)(K_*-1).                 (4)

Skipped ranks only improve the result: each displayed rank budget
is at least one, as follows also from the annihilator proof. After
a square quotient reset and routing, use rho<=m-1 to get

    rt(A)<=m(m-1)+N+(m-1)+sum_D J_(h-1)(|D|)
                         -(h-2)(K_*-1).                 (5)

For a FIXED class in a uniform profile, first compression costs at
most m: follow a shortest path of bijective class edges to a source
of a singular restriction and apply that letter. Such a path exists
because the class is compressible. For a whole-DFA reset we can do
better: CHOOSE a class having a singular restriction. All classes
are minimum classes, so route the quotient reset there and compress
it in ONE letter. Provided the quotient satisfies
rt(quotient)<=(m-1)^2, even without terminal savings this proves

    rt(A)<=(m-1)^2+m binom(h+1,3).                        (6)

Indeed the quotient, route, first drop, and tail cost at most
(m-1)^2+(m-1)+1+m[binom(h+1,3)-1]. The square gap is

    (mh-1)^2-[(m-1)^2+m binom(h+1,3)]
      =m(h-1)[(h+1)(6m-h)-12]/6.                         (7)

It is nonnegative whenever 2<=h<=6m-1, m>=2: the concave product
(h+1)(6m-h) is minimized at an endpoint of that integer interval,
and its smaller endpoint value is 6m>=12. Equality occurs only
at m2,h11. Thus every uniform congruence in a STATE-MINIMAL Cerny
counterexample has h>=6m. Equivalently h>=sqrt(6n) and
m<=sqrt(n/6). This is stronger than the earlier uniform growing-size
restriction. It does not apply to nonuniform profiles. It also
combines with the necessary non-SC bijective-edge graph from the
return-monoid theorem. Formula (6) is a conditional quotient lift,
not an unrestricted n-only estimate.
