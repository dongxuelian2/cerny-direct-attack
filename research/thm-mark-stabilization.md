---
id: T-MARK-STABILIZATION
status: proved
statement: "For m≥4,q≥3m the arbitrary-alphabet F(q+r,q−m+r,r) equals its maximum over all positive mark counts whenever r≥q−2m."
requires: [L-NEUTRAL-LIFT, T-TWO-BLOCK]
---

# Stabilization at large protected sets over any finite alphabet

[Route](main-protection.md) · Uses [L-NEUTRAL-LIFT](lem-neutral-lift.md), [T-TWO-BLOCK](thm-two-block.md)

<a id="problem4-protected-size-stabilization"></a>

**Analytic proof.** The existing unified two-piece construction provides a lower bound B=3m−1 for each r≥1 in the cases of m≥4 and q≥3m, while the original approach either avoids or compresses the upper bound to q. Let’s denote this as…

$$
H(m,q)=\max_{r\ge1}F(q+r,q-m+r,r),\qquad R=q-2m.
$$

All these extreme values lie within the finite integer interval [B,q]; therefore, H is obtained on some finite set r.
It can be obtained from the uniformly expanded version of (PSC10a).

$$
\boxed{F(q+r,q-m+r,r)=H(m,q)\quad\text{ for all }r\ge R.}
\tag{PSC12}
$$

The proof is divided into two cases. If H=B, then the unified lower bound already provides an equality for each r.
If H≥B+1=3m, then take the instance of the original problem that reaches H, and in the contraction theorem, take L=H and k=q−H.
Its maximum number of safe exits satisfies J≤q−H+1; therefore

$$
m+J-1\le m+q-H\le q-2m=R.
$$

For any r≥R, the uniformly expanded versions always maintain strongly connectedness, synchronization, S reachability, and exact ac=H, hence F(q+r,q−m+r,r)≥H; the reverse direction follows directly from the definition of H.
This not only reduces the existence of a certain threshold to a single point but also proves that the entire tail of r takes the same value.
It does not determine this common value, nor is it applicable to the tail of F_bin, because the construction process may involve the addition of additional letters.
The monotonicity of the small r interval is established through the following independent proof by expansion, rather than being derived from the property of tail stability.

For example, the general threshold for m=4 and q=13 is R=5; by using (S1.2), which has been completed later in this section, the twelve-step candidates can be further restricted to J=1, thereby achieving further improvements.

$$
F(r+13,r+9,r)=F(17,13,4)\in\{11,12\}\qquad(r\ge4).
\tag{PSC13}
$$

If there exists a twelve-step instance for any r, then all r≥4 should take the value twelve; if not, all r should take the value eleven. For r=1, 2, and 3, separate judgments are still required in the former case.
Therefore, it should not be mistakenly written here as “each r takes the value twelve” instead of “there are twelve elements in the set r as a whole”.
