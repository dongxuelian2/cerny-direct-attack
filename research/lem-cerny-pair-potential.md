---
id: L-CERNY-PAIR-POTENTIAL
status: proved
statement: "For C_n with fold n−1→0, P_{r,j}={r−1−j,n−1−j} modulo n, 1≤r≤⌊n/2⌋ and 0≤j<orbit period, has exact merge distance (r−1)n+1+j."
requires: [D-ACTIONS]
---

# Independent attack on the subsequent Cerny-family barrier

[Route](main-compression.md) · Uses [D-ACTIONS](def-actions.md)

<a id="direct-attack-terminal-kernel-independent-audit--8-independent-attack-on-the-subsequent-cerny-family-barrier"></a>

After the preceding audit, the root agent proposed a separate all-n
obstruction to window optimization and rankwise worst-case summation.
I derived its potential and token arguments independently, and found
both sound under the following precise scope. These are **PROVED (paper
audit)** barriers for the standard Cerny family and the specified bounding
methods; they are not new unrestricted DFA upper bounds.

Write `a(q)=q+1 mod n` and let b fix every state except `b(n-1)=0`.
For `1<=r<=floor(n/2)`, define

    P_(r,j)={r-1-j mod n, n-1-j mod n}.

Its a-orbit period is n, except that the even half-distance orbit has
period n/2. Taking `0<=j<period`, the potential is

    D(P_(r,j))=(r-1)n+1+j.

The pair at `j>0` goes under a to phase j-1, decreasing D by one.
At `j=0,r>1`, b sends the pair to orbit r-1, phase n-1, also decreasing
D by one; at r=1 it merges immediately. These give literal shortest-word
witnesses recursively. The a-transition at phase zero wraps to the last
phase and cannot improve the potential lower bound. Apart from phase
zero, the only b-active phase in a full orbit is j=r. When a further
distance orbit exists, b sends it to orbit r+1, phase r, increasing D
by n. In the final odd orbit it stays in the same orbit at phase n-1,
increasing D by r. In the even half orbit there is no second active
phase among its distinct representatives. All other b-transitions fix
the pair. Thus every letter satisfies `D(P)<=1+D(P letter)`, taking
merged pairs to have potential zero, and the recursive witnesses achieve
equality. The potential is exactly the pair distance.

The intervals of values of D partition `1,...,binom(n,2)`. Therefore
`|F_b|=min(b,binom(n,2))`. For every k and every valid vector choice,
`tau_b<=|F_b|<=b`, so

    b+binom(n-k+2,2)-tau_b >= binom(n-k+2,2).

At b=1 the single terminal pair has a nonzero wedge, giving equality.
Consequently optimizing b, even with the maximal generic wedge rank,
does not improve the ordinary Frankl rank budget anywhere in this family.
This conclusion includes the full rank k=n and the even half orbit;
neither is an omitted edge case.

For the stronger rankwise barrier, choose a k-set whose successive
circular gaps are all at least `g=floor(n/k)`, for instance
`S={floor(i*n/k):0<=i<k}`. Follow its labeled tokens until the first
collision. An effective unmerged b moves exactly one token forward by
one, while a moves all tokens equally. Cyclic order is preserved until
collision. The trailing token of the colliding initially adjacent pair
must therefore have at least g effective b-advances: its excess advances
over the leading token equal their initial gap. Between consecutive
effective b applications to that same token, at least n-1 a letters
are required, since b has just moved it from n-1 to zero and all other
b applications leave it fixed. Hence every compressing word has length
at least

    (g-1)(n-1)+g=n(g-1)+1.

All nonempty subsets are actual images: positive-word conjugates of b
give each cyclic adjacent unit `i->i+1`, and applying those units along
each gap outside a desired subset deletes the unwanted states into the
next desired state while fixing every desired state. Thus the spaced
sets above are included even if the budget is restricted to actual
images. Any bound that independently maximizes the compression cost at
every rank and then sums these maxima must be at least

    n sum_(k=2)^n [floor(n/k)-1]+(n-1)
      >=n^2 H_n-3n^2+3n-1
      =Omega(n^2 log n).

This is a method barrier. It does not say that a single reset trajectory
visits all the worst spaced sets, and it does not contradict the square
reset length of the Cerny family. Replacing the wedge rank by an exact
terminal-graph sequence capacity still cannot make such a universal
per-rank budget smaller than an actual subset's compression cost.

The independent script was extended and replayed after this derivation.
It verifies all 20,825 pair distances for n=2..50 against a separate
reverse pair BFS, all 2,035 actual images at n=2..10 by forward image
BFS, and 91 spaced-set lower bounds at n=2..14 by literal compression
BFS. These scopes and counts are recorded in the same audit JSON.
The all-n statements rely on the explicit potential and token proofs,
not on extrapolating those finite checks.
