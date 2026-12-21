---
id: L-HALF-COVER-COST
status: proved
statement: "For integer N≥1 there is a potential Φ on half-integral rows valued in {0,1/2,1}, between their mass and 3/2 times their mass. Given two such rows of mass ≤3N/2 with identical counts of each positive entry, differing at m points, one of the two complementary roundings of their mean covers every set of size ≤2 covered to weight ≥1 by both, and decreases Φ by at least m/(2000 N^(2/3)) relative to either row."
requires: []
---

# Paying for differences between two half-integral covers

[Route](main-pair-orbits.md)

We give a potential depending only on the mass $M$ and the
number $K$ of entries equal to one. Its slope in $K$ avoids
a finite list of rationals. This controls small changes,
while concavity controls large changes.

## The two roundings

In the mean of the rows the possible entries are
$0,1/4,1/2,3/4,1$. Keep the values $0,1/2,1$. The first
rounding sends both quarters $1/4,3/4$ to $1/2$.
The second sends them to $0,1$ respectively. Both functions
are nondecreasing and send complementary values to
complementary values. Therefore each preserves the lower
bound one on any singleton or pair where the mean has
weight at least one.

Let $a,b,c$ count the unordered types of discrepancies in
the two input rows, respectively
$$
             \{0,1\},\qquad\{1/2,1\},\qquad\{0,1/2\}.
$$
Both rows have the same $M,K$. The changes in $(M,K)$ in
the two roundings are
$$
       \left(\pm(c-b)/4,\; -a/2\mp b/2\right),\qquad m=a+b+c.       \tag{2}
$$

## A choice of slopes

From $[1/4,1/2]$ remove open intervals of radius
$\eta=N^{-2/3}/128$ about all numbers
$$
              \frac{l-j}{2j},\qquad
        1\le j\le\lfloor N^{1/3}\rfloor,\quad 0\le l\le3j,
$$
with $j,l$ integral. There are at most $4N^{2/3}$ such
intervals. The remaining closed set has length at least
$3/16$. Traverse it in decreasing order of slope, using
constant speed in the retained length and skipping gaps,
with the time parameter running from $0$ to $3N$. Denote
the slope at time $x$ by $D(x)$, choosing either retained
endpoint at a jump. Then for $0\le x<y\le3N$,
$$
                    D(x)-D(y)\ge (y-x)/(16N).
$$
Put $f(x)=\int_0^x D(y)\,dy$, extending $f$ constantly
beyond $3N$. On $[0,3N]$ we have
$$
             f(y)\le f(x)+D(x)(y-x)-(y-x)^2/(32N)                 \tag{3}
$$
in both orders of $x,y$, by integration. The potential
$\Phi=M+f(K)$ lies between $M$ and $3M/2$, since $K\le M$.
When $M\le3N/2$, each new $K$ is at most $2K\le3N$, so
(3) applies to both roundings.

## The gain

With $D=D(K)$, substitution in (3) shows that the larger
decrease is at least both
$$
 \frac{aD}2+\left|\frac{c-b}4-\frac{bD}2\right|,
        \qquad
 \frac{aD}2+\frac{a^2+b^2}{128N}.
$$
Use the better linear term for the first bound and the mean
of the two estimates for the second. We always gain at least
$a/8$. For $c\ge3b$, the absolute value is at least $c/12$.
Otherwise $b>0$ and $b+c\le4b$. If $b\le N^{1/3}$,
the removed intervals give an absolute value at least
$b\eta/2$. For $b>N^{1/3}$ use $b^2/(128N)\ge b/(128N^{2/3})$.
Combining with $a/8$ in each case gives at least
$m/(2000 N^{2/3})$, as claimed. $\square$

The reason to measure the gain per difference is the
[alignment cost](lem-align-tests.md). The bound permits
both increases and decreases in the mass.
