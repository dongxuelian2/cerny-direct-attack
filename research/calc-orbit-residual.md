---
id: C-ORBIT-RESIDUAL
status: computer-assisted
statement: "With a 64-point orbit and three outside points, the 16464 ordered systems specified below all pass the stationary denominator and perturbation tests, including 13111 fractional cases. A chain on 16r+1 orbit points and r outside points has initial surplus 2⁻ʳ and doubles it r times along literal preimages for 1≤r≤30. A one-point complement gives outside mass 159/64 after the proposed direct reversal, above its starting value 2."
requires: [D-ACTIONS, L-ORBIT-WEIGHTS, L-ORBIT-GAIN, L-ORBIT-AMPLIFICATION]
---

# Stationary denominators and actual preimages

[Map](main-deletion.md) · Uses [D-ACTIONS](def-actions.md),
[L-ORBIT-WEIGHTS](lem-orbit-weights.md),
[L-ORBIT-GAIN](lem-orbit-gain.md) and
[L-ORBIT-AMPLIFICATION](lem-orbit-amplification.md)

Run the [exact rational control](../scripts/direct_attack/check_orbit_residual.py)
with assertions enabled.

~~~text
python run.py script scripts/direct_attack/check_orbit_residual.py
~~~

Use $P=\mathbb Z/m$ with a rotation, and independent cycles on
the listed outside orbits. Averaging the rotations gives the
projection $J$ exactly. Unmentioned points are fixed. In each
example include the unit $1\mapsto0$ on $P$, fixing the outside,
and the map sending all outside points to $1$ and fixing $P$.
Once all states enter $P$ the rotation and this unit synchronize
by folding consecutive points.

## Three outside points

Take $m=64$. Use the three consecutive partitions of the ordered
outside points with size lists $(1,1,1),(1,2),(3)$. For each of
two ordered maps $u,v$ decide independently to fix $0$ or send it
to one of the three outside points. Both fold $5$ into $6$.
For each outside point either both maps send it to $2$, or one
of the two sends it to any outside point while the other sends
it to $2$. This gives $3\cdot4^2\cdot7^3=16464$ cases, including
repeated maps. This is exhaustive within the specified domain.

Solve the stationary equations on the three individual outside
points by rational Gaussian elimination. Independently evaluate
the smaller determinant on the active orbits by its permutation
expansion. Check that $D$ clears the solution and satisfies the
bound. For the positive change test take $S=\{0\}$ and $f$
sending $0,1,2,3$ to the first outside point and all outside
points to $1$. Check the perturbation estimate, stationarity
and both signs after averaging. A map sending the outside to $1$
and folding $1$ into $0$ on $P$ supplies the negative test
whenever the initial outside mass is positive. The unit fixing
the outside with target set $\{1\}$ and a subsequent rotation
checks the zero change case.

## A gain of exponentially small size

Take $m=16r+1$ with outside points $o_0,\ldots,o_{r-1}$ fixed
by the rotation. Let $u$ send $0$ to $o_0$, advance along this
list, and send $o_{r-1}$ to $2$. Let $v$ send all outside
points to $2$. For $W=(M_u+M_v)/2$ the weight of $o_i$ is
$2^{-i-1}$ by the incoming equations. Thus every common
denominator is a multiple of $2^r$. The unit $o_{r-1}\mapsto1$
gives preimage $\{1,o_{r-1}\}$ at target $\{1\}$. Prepending
$u$ exactly $j<r$ times gives $\{1,o_{r-1-j}\}$, and the next
step after $j=r-1$ gives $\{0,1\}$. The surplus doubles at each
step. This calculation is valid at all $r\ge1$. The program
checks $1\le r\le30$. It makes no shortest-word assertion.

## Where a direct reversal fails

With $m=64$ and one outside point $o$, both $u,v$ send $0$ to
$o$. Let $u$ keep $o$ and $v$ send it to $2$. Both may also
fold $5$ into $6$ to keep them singular. The stationary weight
at $o$ is $2$, since $1+2/2=2$. Let $f$ send $0,1,2$ to $o$
and $o$ to $3$. The outside mass increases to $3$. The product
$M_f J W$ then leaves outside mass
$$
 (64-1)/64+3/2=159/64>2.
$$
Thus the [direct sign reversal](lem-permutation-clearing.md)
for a single clearing word need not hold for an average with
residual transitions. This refutes just that step. The
[perturbation](lem-orbit-gain.md) changes the stationary row.

Expected counts and values are

~~~text
systems=16464 positive=16464 negative=15435 fractional=13111
chains=30 smallest=1/1073741824 final_P=2
outside=2 after_f=3 after_fJW=159/64
~~~

The [large orbit bound](thm-orbit-residual.md) uses analytic
proofs throughout.
