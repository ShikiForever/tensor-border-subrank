# The omitted first-axis roots in a two-prefix cut

Let the weights on the three core axes be \(A_i,B_j,C_h\), normalized
by \(A_i+B_i+C_i=0\). The weights are generic off the core diagonal.
In a chart, its fixed core is \(I_r\) plus arbitrary strictly positive
entries. After the free coordinates are eliminated, the Jacobian rows
are exactly the nonpositive core weights. Fix the cut consisting of
rows with a second index in the top \(k\) labels or a third index in
the top \(l\) labels. Denote its row count by \(R\) and the old
second/third-axis confined-column count by \(E\) (top-prefix-bound.md).

## Refined upper bound on the dimension of each chart

Let \(a\) count ordered distinct first-axis roots \((x,y)\) with
\(A_x<A_y\) satisfying the following simple support test. For all pairs
\((j,h)\) outside the cut with \(A_x+B_j+C_h\le0\), require both
\(A_y+B_j+C_h\le0\) and \((j,h)\ne (y,y)\).
This is an exact test for the root column changing target \(x\) from
source \(y\) to be identically zero outside the cut: its entry in row
\((x,j,h)\) is the source tensor entry \((y,j,h)\), and its only possible
nonzero entries are the strictly positive entries and the diagonals
of \(I_r\). In particular this test counts genuinely confined columns,
not cancellations at a witness. These are off-diagonal columns on
the first axis, disjoint from the \(E\) columns counted before; all
are included in the total parameter-column count for the core.
Thus at least \((E+a-R)_+\) directions are dependent among the
selected columns and the chart codimension is at least
\[
2\binom r3-r(s+t)+\ell+(E+a-R)_+.
\]
Maximize over cuts. The argument is valid for the generic Jacobian in
characteristic zero. The established integral flag criterion gives
the same image dimension chartwise in positive characteristic,
so the geometric bound has the same domain as the old prefix bound.
This is **chartwise**, not yet a uniform closed-form bound on the
union of all sign charts.

## A bound from shared labels alone

Every shared label \(y\in B_k\cap C_l\) has both \(B_j<B_y\) and
\(C_h<C_y\) outside the cut. Hence \(A_y+B_j+C_h<0\).
All roots with that source and \(A_x<A_y\) are confined, and
\[
 a\ \ge\ \sum_{y\in B_k\cap C_l}\#\{x:A_x<A_y\}
 \ \ge\ \binom{|B_k\cap C_l|}{2}.
\]
The final inequality just counts the distinct pairs of shared labels.
Thus whenever the two top-two sets are identical, the previously
proved bound \(R+2-\ell\le6r-5\) sharpens to
\(R+2-\ell-a\le6r-6\) for the **adjusted** statistic. In particular,
for the \(r=13\) shapes with \((s,t)=(22,22),(22,23)\), these entire
classes of charts have codimension at least 22 and 11, respectively.
They attain these lower bounds by the canonical certificates below.
Any smaller global codimension must come from unequal top-two sets.
This eliminates an entire family of signs, not just perturbations
of the canonical weights.

## Closed count in the canonical chamber

In the canonical chamber the nonpositive rows are
\(i\ge\max(j,h)\) (indices \(1,\dots,r\)). Here
\(A_i=-2\cdot 3^{i-1}\) and \(B_i=C_i=3^{i-1}\) produce the desired
signs. For the cut with both top sets equal to \(\{n+1,\dots,r\}\),
the added roots are exactly \(x>y>n\).
If \(y>n\), every outside \(j,h\le n\) gives a negative source
weight and that source is not on the diagonal. If \(y\le n\),
the source diagonal at \(j=h=y\) is visible outside the cut and its
target row is nonpositive, proving the converse.
In particular the number of recovered **constraints** is
\(\binom{r-n}{2}\) extra confined columns, not extra tangent directions.

Equivalently count the complementary rows directly. Their number is
\(\sum_{i=1}^n i^2+(r-n)n^2\). Each root/diagonal family (one for each
axis) has \(c=n(r+1)-n(n+1)/2\) columns visible in these complementary
rows, counting the surviving diagonal in each family for the moment.
For the first axis, count \(y<x\) with \(y\le n\) and the
\(n\) diagonals. For the second and third axes, count \(y>x\) with
target \(x\le n\) and the \(n\) diagonals. The same \(n\) diagonals
were counted three times, so subtract \(2n\). The two donor families
contribute \(n(s+t)\). The canonical chart therefore has codimension
at least
\[
\max_{1\le n\le r}\left(
\sum_{i=1}^n i^2+(r-n)n^2-3c+2n-n(s+t)
\right)_+ .
\]

## r=13 verification and what remains open

At \(n=11\), the cut for \((s,t)=(22,22)\) has 71 rows and initially
92 confined columns. The newly counted column is the first-axis root
with target 13 and source 12. The complementary 748 rows see only
726 candidate columns after deleting duplicate diagonals. Moving from \(t=22\) to \(23\)
adds just 11 columns on that complement. Explicit integer minors
nonzero modulo 1009 give equality **in the canonical chamber**:
codimensions 22 and 11 for these two shapes. A smaller codimension cannot be obtained by changing coefficients within this chamber. This does not settle global codimension: weights in other
chambers still require an upper bound on their image dimensions.

The same verifier certifies full-rank at \((23,23),(22,24),(21,25)\).
The previously proved universal combination of the single-axis,
one-plus-one and one-plus-two bounds is strictly positive at the
respective immediate predecessors. By monotonicity the thresholds
are \(M_{13}(23)=36\), \(M_{13}(22)=37\), and \(M_{13}(21)=38\).
The conclusion applies over every algebraically closed field via the
integral flag transfer of chart dimension. At the predecessor
shapes, a gap in global dimension remains. No search failure is used
as a dimension upper bound.

Replay with Python 3, SymPy and NumPy: `python refined-prefix.py`.
The companion `delete-common-prefix-label.md` is an independent
overlap reduction for the original cut.

A second chamber, with color word (1,0,2,2,1,2,1,0,2,0,2,1,0),
closes all three requested sizes at \(s=20\). The universal
codimension bounds at \(t=24,25,26\) are 22, 11, 0; the exact integer
minors reconstructed from seed 24 attain all three. Hence
\(M_{13}(20)=39\), and the two preceding dimensions (in decreasing
size order) are \(16291,15851\).
