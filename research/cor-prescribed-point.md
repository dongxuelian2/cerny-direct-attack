---
id: R-PRESCRIBED-POINT
status: proved
statement: "On the cubic subsequence of Theorem XLIX for fixed h≥1 let η=ξ/(4h+4), N=⌊n^(2−η)⌋. In any set of ≤h+1 points independent through N, a selected point can reach any q while each other point avoids its own forbidden set of ≤n^η states, in one word of length ≤N for large n."
requires: [T-POLYNOMIAL-RELATION, T-UNIVERSAL-RECORDS, T-SELECT-ONE]
---

# A prescribed output with simultaneous exclusions in arbitrary diameter

[Route](main-pair-orbits.md) · Uses [T-POLYNOMIAL-RELATION](thm-polynomial-relation.md), [T-UNIVERSAL-RECORDS](thm-universal-records.md), [T-SELECT-ONE](thm-select-one.md)

<a id="global-prescribed-point"></a>

**Corollary LXXII.** On every strongly connected cubic sequence
pass to the subsequence of [Theorem XLIX](thm-polynomial-relation.md) with parameter
$0<\xi\le1$. For each fixed $h\ge1$ put $\eta=\xi/(4h+4)$.
For all sufficiently large $n$ let $Z$ be any set of at most
$h+1$ points independent through $N=\lfloor n^{2-\eta}\rfloor$.
For every $a\in Z$, $q\in Q$ and $F\subseteq Q$ of size
at most $n^\eta$ there is a word $w$ with
$$
              |w|\le N,\qquad aw=q,\qquad
                     (Z\setminus\{a\})w\cap F=\varnothing.         \tag{AG11}
$$
One may give each of the other inputs its own forbidden set
of size at most $n^\eta$.

*Proof.* Use the atom bound in [(K1)](lem-quantitative-fibre.md), as in [(AA4)](thm-universal-records.md). Take the
union of the forbidden sets, adjoining one arbitrary point
if empty. In [Theorem XLIV](thm-universal-records.md) use singleton targets and
$T=\lfloor n^{1-3\eta/2}\rfloor$. This gives $Y=Qd$
with $|d|=o(N)$ and all inverse tests of the union through
$N$ have size at most $k=n^{5\eta/2+o(1)}$ on $Y$, using
the sum of the singleton bounds. For fixed $h$,
$D(k,h)=O_h(k^h)$ and
$$
          D(k,h)(2n+|v|)
                  \le n^{2-\xi+(5h/2)\eta+o(1)}=o(N).
$$
Thus [(AG5)](thm-select-one.md) holds with $H=N$, using $N\le B$ for large $n$.
Take $A=\{q\}$ in [(AG6)](thm-select-one.md). $\square$
