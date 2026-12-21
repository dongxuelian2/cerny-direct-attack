---
id: L-CYCLIC-ENTROPY
status: proved
statement: "For every integer p≥3 and every law (I,V) on ℤ/p×{0,1}, H(I,V)≤(1+log_p 2)Σ_{r=0}^{p−1} H(I+rV)/p. The constant is sharp."
requires: []
---

# Exact cyclic-core entropy theorem and sharp polynomial packing

[Route](main-rv26.md)

<a id="direct-attack-rv26-cyclic-entropy-packing"></a>

The results of this subsection resolve cyclic-prime cores `G_e = C_p` for ALL
primes `p >= 3` at polynomial scale with sharp constants.

<a id="direct-attack-rv26-cyclic-entropy-packing--entropy-theorem"></a>
### 3.1 Exact discrete entropy contraction on Z/p x {0,1}

**Theorem (Sharp `K_{p,p}` edge contraction).** Fix an integer `p >= 3`, put
`lambda = log(p)/log(2p)`, `alpha = 1/lambda = 1 + log_p(2)`, and
`c = p(1 - lambda)`. For any probability law `(I, V)` on `(Z/p) x {0,1}` with
`u_i = P(I=i, V=0)` and `v_j = P(I=j, V=1)`,
```text
(1/p) sum_{i,j=1}^p -(u_i+v_j) log(u_i+v_j) >= lambda H(I,V),      (ENT1)
```
equivalently
```text
H(I,V) <= ((1 + log_p 2)/p) sum_{r=0}^{p-1} H(I + rV).              (ENT2)
```
Equality holds precisely at point distributions and at the uniform law on `2p`
atoms.

*Proof.* Set `f(x,y) = (x+y)log(x+y) - x log x - y log y` and
`F(u,v) = sum_{i,j} f(u_i,v_j) - c H(u,v)`. By compactness a nonnegative
maximum occurs on some face of positive support. With one side zero, `F = -cH <= 0`.
On an interior face (`a = sum u_i > 0`, `b = sum v_j = 1-a > 0`), Lagrange
stationarity with multiplier `F+c` gives, for every positive `x=u_i`,
`(prod_j (x+v_j))^{1/p} = e^{F/p} x^lambda`, and symmetrically for `v_j`.
When `F >= 0`, AM--GM yields `h(x) := x^lambda - x <= b/p` (strict when
`F > 0` or the opposite list is nonconstant). Swapping sides to ensure `a >= 1/2`
and taking `x = max u_i` gives `x >= 1/(2p)`, `b <= 1/2`, and `b <= 1-x`.

*Case `p >= 4`.* Here `h(1/(2p)) = 1/(2p)`, `h(1) = 0`, and `h(1/2) > 1/(2p)`
(equivalently `2^{1-lambda} > 1+1/p`, verified by `2 > (5/4)^3` at `p=4` and
`p(log 2)^2 > log(2p)` for `p >= 5`, checked at `p=5` via `log 2 > 56/81`,
`log 10 < 7/3` with positive derivative thereafter). Concavity of `h` on
`[1/(2p), 1/2]` and `[1/2, 1]` yields `h(x) >= min(1/(2p), (1-x)/p) >= b/p`,
strictly on `(1/(2p), 1)` by strict concavity, forcing `F < 0` except at the
uniform (`x=1/(2p)`) and point (`x=1`) equality cases.

*Case `p = 3`.* Here `1/2 < lambda < 8/13` (since `3^5 < 2^8`). Comparing
`x^{8/13} - x` at `0.415` and `0.650` restricts any interior maximizer with
`F >= 0` to `x in (0.415, 0.650)`. Letting `y = max_j v_j in [b/3, b]` and
averaging the two remaining `u`-coordinates bounds the first-order geometric
mean on `y` above by `R(x,b,y)^{1/3} y^{8/13}` where
`R(x,b,y) = (x+y)(y+(1-b-x)/2)^2 / y^{24/13}`. Since `d(log R)/d(log y)` is
nondecreasing in `y`, `max_{[b/3,b]} R` occurs at `t*b` (`t in {1/3, 1}`).
On the six strips `(x_0, x_1, b_0)` partitioned over `[0.415, 0.650]`
(`b_0 = 0.482, 0.461, 0.436, 0.409, 0.379, 0.351`), monotonicity of `h` yields
`b >= 3h(x_1) > b_0` (`x_1^8 > (x_1+b_0/3)^13`), and exact integer-power
comparisons confirm `[(x_0+t*b_0)(t*b_0+(1-b_0-x_0)/2)^2]^{13} < (t*b_0)^{24}`
for both `t=1/3` and `t=1`. Monotonicity in `b` and `x` proves `R < 1`,
excluding `F >= 0` everywhere inside `(1/6, 1)`. Finally, `(ENT1)` equals
`(ENT2)` because the `p` shifts `I + rV` (`0<=r<p`) enumerate every `(i,j)`
once.
