---
id: L-LATEST-SCHEDULE
status: proved
statement: "For K≥1 relaxed split clocks with s₁≥0, spacing ≥2 and s_{2i}≥s_i+r, r≥1, minimum deadline is 2K+max_{0≤d≤⌊log₂K⌋}(dr−2^(d+1)). Every feasible deadline admits a unique greatest schedule."
requires: [L-GENEALOGY-BOUND]
---

# Canonical latest schedules and rigidity of every optimum

[Route](main-anchors.md) · Uses [L-GENEALOGY-BOUND](lem-genealogy-bound.md)

<a id="anchors-genealogy-normal-form"></a>
<a id="anchors-genealogy-normal-form--canonical-latest-schedules-and-rigidity-of-every-optimum"></a>

Status: **PROVED**, paper structural theorem. The finite tail-rigidity
arithmetic is additionally kernel-checked; the genealogy bridge is not.

<a id="anchors-genealogy-normal-form--exact-extremal-scheduling-theorem-all-rk"></a>
## Exact extremal scheduling theorem (all r,K)

Let r>=1,K>=1. Consider integer split clocks s_1,...,s_K with s_1>=0,

    s_(i+1)>=s_i+2,     s_(2i)>=s_i+r whenever 2i<=K.

The odd release constraint s_(2i+1)>=s_i+r+1 is redundant here: the even
release plus spacing gives the stronger bound r+2.

Define

    T(r,K)=2K+max_{0<=d<=floor(log2 K)}(d*r-2^(d+1)),
    G_(r,K)(i)=min_{d>=0:2^d*i<=K}(2^(d+1)*i-d*r).

Then T(r,K) is the minimum possible final clock, and for every deadline
A>=T(r,K) the **unique componentwise greatest** admissible clock vector
with s_K<=A is

    g_i=A-2K+G_(r,K)(i),   1<=i<=K.

This is an extremal theorem for a relaxed timing system, not automatically
a feasible automaton path for every r,K or hidden capacity.

<a id="anchors-genealogy-normal-form--proof"></a>
### Proof

Repeated even releases and final spacing give, for every 2^d*i<=K,

    s_i+d*r <= s_(2^d*i) <= A-2*(K-2^d*i).

Hence s_i<=g_i for every feasible vector: g is a componentwise upper bound.

It is itself feasible. The domain of the minimum at i+1 is contained in
the domain at i, and each affine term increases by at least2; therefore
G(i+1)>=G(i)+2. For 2i<=K, reindexing the even child's minimum gives

    G(2i)=r+min_{e>=1:2^e*i<=K}(2^(e+1)*i-e*r)>=r+G(i).

Also G(K)=2K, so g_K=A. At the root,

    g_1=A-T(r,K)>=0.

All subsequent g_i are nonnegative by spacing. These facts prove
admissibility and componentwise maximality. At A=T(r,K), g_1=0 and the
vector proves attainment of the minimal deadline. A smaller deadline would
force g_1<0, contradicting s_1>=0. Uniqueness of a greatest vector is
automatic. This proves the theorem without search.

<a id="anchors-genealogy-normal-form--canonical-optimal-automaton-genealogy"></a>
## Canonical optimal automaton genealogy

For r>=2,K>=r, let L=floor(log2(r-1)), C=Lr-2^(L+1). Then

    T(r,K)=2K+C,      g_i=C+F(i),
    F(i)=min_{d>=0}(2^(d+1)*i-d*r).

The maximizing d for T is L, with a tie at L+1 when r is a power of two.
The unrestricted minimum F(i) has a minimizing index with 2^d*i<=K:
choose d=0 if 2i>=r; otherwise choose the sign-change index, whose
2^d*i<=r-1<=K. Thus the truncation disappears.

For a shortest quotient path of length B_r(n), n>=r+2, K=n-1, the number
of other letters is T(r,K)=2K+C. Every reverse genealogy clock satisfies

    s_i<=C+F(i).

The uniform capacity-two construction attains equality simultaneously for
every i when K=r+1. Padding by forward baa adds reverse splits spaced2 in
the F(i)=2i regime, so it attains equality simultaneously for every i for
all K=n-1>=r+1. This yields an explicit **componentwise latest optimal
genealogy normal form** for every parameter. It does not say that every
optimal path has the same state sequence or clock vector.

<a id="anchors-genealogy-normal-form--rigidity-shared-by-all-optimal-paths"></a>
## Rigidity shared by all optimal paths

Put p=2^L. The lower bound used

    s_p>=Lr,    s_K>=s_p+2(K-p).

At the optimum s_K=2K+C=Lr+2(K-p), so equality is forced throughout:

    s_(2^d)=d*r  for 0<=d<=L;
    s_i=C+2i     for p<=i<=K.

The first follows because every even-release step on the dyadic spine
must be tight. The second follows because every spacing step from p to K
must be exactly2. In particular the last effective forward merge is the
last letter of every shortest path (s_1=0), and the indicated reversed
terminal event interval is completely rigid in the clock counting all
a and ineffective b letters.
