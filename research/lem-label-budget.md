---
id: L-LABEL-BUDGET
status: proved
statement: "With cover incidence rank ρ and ρ+j=n in the common-label setting, for 0≤i≤j the differences χ_{Bw}−χ_B through length i span the annihilator of inverse columns through length j−i and have rank i."
requires: [L-COMMON-LABELS]
---

# An exact budget across times

[Route](main-budgets.md) · Uses [L-COMMON-LABELS](lem-common-labels.md)

Suppose $\rho+j=n$. For $0\le i\le j$ let $V_i$ be the span
of $\chi_{Bw}-\chi_B$ for $|w|\le i$, and let $K_l$ be the
annihilator of the inverse columns through length $l$. Then
$$
            V_i=K_{j-i},\qquad \dim V_i=i.                       \tag{LB4}
$$
Indeed the concatenation rule gives inclusion. The actual row
dimensions grow at least once per step until the full mass
hyperplane, and $n-r_{j-i}\le i$ by (LB1). Even the differences
from **all** compatible $D$-sets at time $t+i$ belong to $V_i$.
Every inverse column of the constraint system at any length
through $j$ is supported in a single full label component (include
unused labels as singleton components). Hence $V_i$ splits as a
direct sum over these fixed components. Exactly one summand grows
at each step. If a component has $u$ outside points, it gets
exactly $u$ steps in total when the starting cover is a partition:
at $i=j$ the equations prescribe one unit per block and every
block has one label. For general covers its allocation is its
size minus the rank of the original columns on it.

Write $a_B(v)$ for the distance of $v$ from $B$. For **every**
compatible $s$-set $Y$ at $t+i$ form its incidence graph using
$L_{j-i}$ on $A=Y\setminus B$. Each balanced component with
outside points $U$ and labels $W$ gives
$\chi_U-\chi_W\in K_{j-i}=V_i$. Thus every point of $U$ has
$a_B(v)\le i$ and every point of $W$ can be omitted from $B$
by time $i$. All other components cost at least one vacancy each
by the counting proof of (LB1) at the new cut. Consequently
$$
 \boxed{\#\{\text{full components containing some }v\in Y
                            \text{ with }a_B(v)>i\}\le g.}      \tag{LB5}
$$
For $g=1$ two outside vertices $v,v'$ in distinct components
therefore satisfy
$$
                p(v,v')\ge t+\min(a_B(v),a_B(v'),j+1).          \tag{LB6}
$$
Here $p$ is first simultaneous appearance. Apply (LB5) to an
actual row at each forbidden depth, using the cumulative family.
This lower bound on individual pair times uses the same rank
budget that governs the larger set at smaller defect.

There is also a converse test for single vertices. At $t+i$
look at the label incidences for **compatible $D$-sets** in
place of $Y$. Each such set has as many missing labels as
outside points, so every component is balanced. A point outside
$B$ occurs in such a set exactly when $a_B(v)\le i$: the forward
implication follows from (LB4), and an actual $Bw$ gives the
reverse. The same equivalence holds for omission of a label.
Thus the larger compatible family and the actual trajectory
of $B$ have identical first occurrence and omission times
through this interval.
