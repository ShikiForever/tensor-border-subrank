# Disjoint one-plus-three: a deletion obstruction and a slack case

Let \(v\) be the B-top label, \(H\) the three C-top labels, and
assume \(v\notin H\). Let \(S=R_{1,3}-\ell\), and let \(S_{\mathrm{old}}\)
be the one-axis top-three statistic after deleting \(v\).
All weights are generic off the diagonal. Put \(L=[r]\setminus(H\cup\{v\})\)
and \(n=r-4\). Normalize \(A_v=B_v=C_v=0\) by independent shifts
whose sum is zero, and write
\[
x_i=-B_i>0,\qquad y_i=C_i,\qquad d_i=A_i=x_i-y_i.
\]

## Exact deletion formula

In a three-distinct-label orbit containing \(v,i,j\), the net
contribution to \(S-S_{\mathrm{old}}\) is two minus the number
of unselected negative entries. The unselected entries are exactly
the two with C label \(v\), of weights \(d_i-x_j,d_j-x_i\),
and the first-\(v\) entries of weights \(y_j-x_i,y_i-x_j\)
whose C label is outside \(H\).
Among the six repeated-label rows for \(\{v,i\}\), the selected
nonpositive count is computed separately for each \(i\). If \(i\in H\),
the weights \(d_i,-d_i\) occur on two selected entries and the
other selected weights \(x_i,y_i\) are positive. If \(i\notin H\),
the three selected weights are \(x_i,d_i,y_i\); \(x_i>0\) and
exactly one of \(d_i,y_i\) can be negative when \(y_i<0\).
For an ordinary label with \(y_i>0\), one or zero can be negative.
In general the repeated count is **at most** one for each \(i\),
and is exactly one for all labels when \(v\) is fourth on C.
The new diagonal contributes one.

## Counterexample to bounding the increment by \(r+4\)

First take the following nongeneric centers, then make a generic
perturbation small enough to preserve strict comparisons below:

| group | \(x\) | \(y\) | \(d\) |
|---|---:|---:|---:|
| H | 10 | 1 | 9 |
| L | 1 | -20 | 21 |

For two labels in \(H\), both unselected C-\(v\) entries are
negative. For two labels in \(L\), exactly the two unselected
first-\(v\) entries are negative. For one label of each type,
exactly the first-\(v\) entry on the low C slice is negative.
Every assertion concerns strictly nonzero center values.
Each of the \(3n\) cross pairs contributes one; like pairs
contribute zero. Repeated and diagonal rows add \(r\). Thus
\[
 S-S_{\mathrm{old}}=3n+r=4r-12.
\]
For \(r\ge6\) this exceeds \(r+4\), the uniform increment that
would have sufficed by adding the known upper bound on \(S_{\mathrm{old}}\).
It does not violate the global \(1+3\) conjecture.

For explicit integer weights multiply the centers by \(100\cdot3^r\)
and add the canonical values \(A_i=-2\cdot3^i\), \(B_i=C_i=3^i\).
The center comparisons are preserved, and any previously zero
off-diagonal position gets a nonzero perturbation. The check uses
this perturbation and verifies the exact increment for \(4\le r\le30\).

## Why the large marginal is harmless in the cross-dominating case

For a wider class assume only that \(v\) is fourth on C and every
low label \(l\in L\) dominates every \(h\in H\) on the other two axes:
\(A_l>A_h\) and \(B_l>B_h\). Then \(S_{\mathrm{old}}\le14\):
- a distinct triple with just one high label has no selected
  negative row (placing both low labels on the other axes gives
  positive weight);
- for two high labels and one low, the two unselected entries on
  the low C slice are both negative, by \(A_l>A_h,B_l>B_h\);
- the all-high triple contributes two and all-low triples are
  nonpositive in the signed statistic;
- repeated rows on a high C slice from a mixed pair are all
  positive. The three high pairs contribute three each, and
  the high diagonals contribute three.

In the new orbits, an \(L,L\) pair has both unselected first-\(v\)
rows negative, and an \(H,L\) pair has at least the unselected
first-\(v\) row on its low C slice negative. An \(H,H\) pair
has at least one negative among its two C-\(v\) entries, since
their sum is \(-y_i-y_j<0\). Therefore the increment is at most
\(3n+3+r\). In this entire class,
\[
S\le 14+3n+3+r=4r+5\le7r-6\qquad (r\ge4).
\]
For the explicit family above, triples with one high and two low
labels have exactly four negatives, so each costs two units of excess.
All-low triples have zero excess under the canonical perturbation.
Consequently \(S_{\mathrm{old}}=14-6\binom{n}{2}\) and
\(S=4r+2-6\binom{n}{2}\) exactly. These
identities exhibit why maximizing the old score and the increment
separately throws away essential information. No conclusion is
asserted for the remaining disjoint charts.

Replay: python verify-one-three-deletion.py
