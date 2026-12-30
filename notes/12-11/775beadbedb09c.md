# Three variable ambient axes: one cube support and a dimension drop rule

Fix \(r\), and let the ambient dimensions be \(r+w_1,r+w_2,r+w_3\),
with each \(w_d\ge0\). There is a finite set \(\mathcal T_r\) of
Schur triples, computed entirely from \(r\times r\times r\), such that
\[
 \Delta(w)=\operatorname{codim} X_r^{(r+w_1,r+w_2,r+w_3)}
   =\min_{\boldsymbol\lambda\in\mathcal T_r}
     \sum_{d=1}^3\sum_{i=1}^r(\lambda^{(d)}_i-w_d)_+.
\]
If an ambient dimension is less than \(r\), the locus is empty.
The full-dimensional shapes are precisely the upward closure of
the vectors \((\lambda^{(1)}_1,\lambda^{(2)}_1,\lambda^{(3)}_1)\)
from this support. For a frontier conditioned on two fixed sides
one may keep only the minimal third coordinate among triples
fitting those two side widths; the same formula computes the
preceding dimensions. Time and storage bounds carry over from
core-complexity.md: the number of symbolic root variables is now
\(3r\) rather than \(2r+1\), so preprocessing is still
\(\exp(O(r\log r))\) in the worst case.

## Proof: three quotient flags and one scalar twist

For each feasible generic core support \(P\), let \(Y_P\) denote
the associated irreducible orbit closure of the affine core chart.
By fixed compression (proof.md, equation (1)), its expanded chart
is the image of the incidence over
\(\prod_{d=1}^3\operatorname{Gr}(r,r+w_d)\) imposing membership in
the associated \(Y_P\) after the three tautological quotients.
Indeed the fixed chart has no restrictions outside the retained
core, so imposing its core condition on three fixed quotients is
a smooth linear pullback. The image after varying the three
kernels is closed by properness and is the asserted chart closure.

Now keep all three root alphabets in the equivariant class of
\(Y_P\) and expand in the product Schur basis. The coefficients
are nonnegative: on the product of three quotient Grassmannians
of sufficiently large width the class is represented by a general
tensor incidence, and product Schubert duality with general
translations reads off nonnegative degrees. This is the
three-factor version of the proof in core-bischur.md; universal
bundle evaluation is smooth before fixing the tensor, so the
generically occupied fiber has the expected dimension and gives
the class. Use all triples with positive coefficient on at least
one chart.

On the projective incidence the line twist may be placed on any
one factor. More generally it may be split formally among factors
in rational Chow theory: the product tensor representation
depends only on the sum of its three scalar twists. Thus
replace each alphabet by its translation by \(h/3\), where
\(h=c_1(\mathcal O_{\mathbb P}(1))\). This is a formal polynomial
identity over \(\mathbb Q\), not division by three in the base
field. Positive Schur translation and width truncation on each
Grassmannian yield the sum of width deficits as the least
surviving \(h\)-power. Because no coefficient cancels, this
least power detects the image codimension by intersection
with general projective linear spaces, as in the paired proof.

The three-alphabet numerator for each coefficient is the same
flag alternant, now without specializing any alphabet. The
first nonzero ample push-forward in the cube gives a positive
multiple of the fundamental class. To read each coefficient,
take the product monomial with exponents \(\lambda^{(d)}+\delta\)
on the respective alphabets, where \(\delta=(r-1,\ldots,0)\).
Thus the support and the resulting dimensions are independent
of the algebraically closed base field.

## A consequence: a one-axis increase strictly reduces positive codimension

Keep the entire line twist on one selected axis \(d\) in the
same proof. A term survives at all only if the other two diagrams
fit their width bounds. Thus \(\Delta(w)\) also equals the minimum
of \(\sum_i(\lambda^{(d)}_i-w_d)_+\) over **only** those supported
triples for which the other two diagrams fit. The minimization
set is the same for \(w+e_d\). Any partition with a positive
deficit loses at least one and at most \(r\) surplus cells when
the width increases by one. Therefore
\[
 \max(0,\Delta(w)-r)
 \ \le\ \Delta(w+e_d)\
 \le\ \max(0,\Delta(w)-1).
\]
In particular positive codimension \(d_0\) puts the number of
extra coordinates needed on any single axis to attain full
dimension between \(\lceil d_0/r\rceil\) and \(d_0\).
These conclusions apply chart by chart as well as to the union.

As a concrete consequence, \(X_4^{(5,5,5)}\) is full-dimensional:
the earlier \(4\times5\times5\) codimension is exactly one.
The sorted minimal full shapes for \(r=4\) are therefore
\((4,4,6)\) and \((5,5,5)\). Indeed \(4\times4\times5\) and
\(4\times5\times5\) are not full, and enlargements of full
shapes stay full. In dimensions below 4 the locus is empty.
This completely decides fullness for \(r=4\) when all three
ambient dimensions may vary.

## Replay

With Python 3, SymPy and NumPy:
- python3 core_trischur.py 3 --check verifies the exact core Schur triple
  coefficients in the canonical chart against the previous paired
  class upon restriction. It also checks both codimension formulas
  and the one-step inequality for small widths of that chart.
- python3 check_cube5.py independently exhibits a full-rank minor
  modulo 1009 for the canonical \(X_4^{(5,5,5)}\) chart. The integral
  flag argument extends the witness's dimension to any characteristic.

## r=5: two small checks with all axes enlarged

For any \(r\) the same fixed-core dimension count gives
\[
 \Delta(w)\ge\max\{0,\,2\binom r3-r(w_1+w_2+w_3)\}.
\]
A generic sign chart has \(3\binom r2\) repeated-index negatives,
and at least two negatives per three-label support (one from
each cyclic triple). The three descending flag dimensions contribute
\(3\binom r2\) and the three Grassmannians of compression kernels
contribute \(r\sum w_d\). Subtract these allowances from the
negative coordinate count. Equivalently apply the incidence
dimension bound to the unrestricted square-core coordinates and
then vary the three compression kernels.

For \(r=5\), at \(6\times6\times6\) this gives codimension at least
five. The mixed support of check_three_axes.py gives codimension
at most five, so the **exact affine dimension is 211**. At
\(6\times6\times7\) the same script gives dimension at least 251,
i.e. either 251 or 252. By the one-step rule this already proves
all one-coordinate increases of \(6\times6\times7\) are full.
There is no other unresolved sorted shape with all axes greater
than five: a shape with its second and third sorted dimensions
at least seven dominates the previously certified \(5\times7\times7\),
and the other shapes are those just listed or dominate
\(6\times6\times8\). Thus this adds a new exact dimension, reduces the
three-variable \(r=5\) fullness decision to one shape, and does not
claim that last decision. Both modular witnesses transfer to all
characteristics by integral flag integration.
