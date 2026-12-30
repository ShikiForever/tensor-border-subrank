# TR-30 rectangular codimension as a Schur-diagram width deficit

This gives an exact criterion reducing **all rectangular computations
to equivariant classes of square-axis charts**. It is not a closed
description of the square charts' Schur supports, which is the remaining
computational problem. Fields are algebraically closed and arbitrary.

## 1. Square data and the exact formula

Fix \(r,m\), \(m\ge r\), and write \(U=K^r\otimes K^r\otimes K^m\).
Let \(Y\) run through the finitely many irreducible chart image closures
whose union is \(X_r^{(r,r,m)}\), or through its irreducible components.
Here a square-axis chart may start with a weighted \(r^3\) core and free
third slices. Every \(Y\) is a cone invariant under \(\mathrm{GL}_r\)
on its second factor. Take its equivariant fundamental class in
the representation \(U\) for that \(\mathrm{GL}_r\), writing
\[
 f_Y(x_1,\ldots,x_r)=\sum_\lambda c_{Y,\lambda}s_\lambda(x)
\]
in Chern roots and ordinary Schur polynomials. The coefficients are
nonnegative integers, as justified below. Each nonzero coefficient
has \(|\lambda|=\operatorname{codim}_U Y\).

Then
\[
\boxed{\quad
\operatorname{codim} X_r^{(r,r+s,m)}
 =\min_{Y,\lambda:\ c_{Y,\lambda}>0}\ 
       \sum_{i=1}^r(\lambda_i-s)_+ .
\quad} \tag{*}
\]
Equivalently, at least one square chart has a Schur diagram fitting inside
the \(r\)-by-\(s\) rectangle exactly when the rectangular locus is full.
The same formula gives its dimension at the two sizes before the
threshold, by subtracting the displayed codimension from
\(r(r+s)m\). For \(m<r\) the locus is empty as before.
In particular the minimal extra second-axis width for this \(m\) is
the minimum of the first row lengths of the Schur supports. The
criterion is genuinely stronger than comparing codimension with
\(rs\): shapes with the same total degree can have different widths.

## 2. Projective incidence proof

Let \(W=K^r\otimes K^{r+s}\otimes K^m\) and let
\(G=\operatorname{Gr}(r,K^{r+s})\) in the quotient convention, with
tautological quotient \(Q\). The fixed-compression theorem identifies
the rectangular locus with the union of the projections of the
incidences imposing \(\pi_Q(T)\in Y_Q\), where \(Y_Q\) is the copy of
\(Y\) associated to the frame bundle of \(Q\). The incidence is closed:
locally trivialize \(Q\) and impose the closed equations of \(Y\);
invariance makes them compatible on overlaps. Projection is proper
because \(G\) is projective.

Projectivize the nonzero tensors and let \(h=c_1(\mathcal O_{\mathbb P(W)}(1))\).
On \(G\times\mathbb P(W)\), the evaluation of the tautological line
in the second-axis quotient is a section of
\(K^r\otimes Q\otimes K^m\otimes\mathcal O(1)\). Its incidence with
the associated cone has class
\[
 [Z_Y]=f_Y(x_1+h,\ldots,x_r+h).
\]
One can see this directly before projectivizing: the pullback from
\(K^r\otimes Q\otimes K^m\) to \(G\times(W\setminus\{0\})\) is the
restriction of the smooth surjective linear bundle evaluation map, hence
has the expected fundamental cycle. Descending along the scalar torsor
changes \(Q\) to \(Q\otimes\mathcal O(1)\), introducing the indicated
shift. This uses the equivariant Chow class of the cone, identified
with a characteristic polynomial by vector-bundle homotopy invariance.
See [Edidin–Graham, Equivariant intersection theory](https://arxiv.org/abs/alg-geom/9609018)
for the equivariant Chow construction.

The codimension of the projection of \(Z_Y\) to \(\mathbb P(W)\) is
the **least nonzero power of \(h\)** in the displayed class after
reduction in \(A^*(G)[h]/(h^{\dim W})\).
Indeed, intersecting with a general projective \(q\)-plane kills all
terms of \(h\)-degree \(>q\). If \(q\) is smaller than the projection's
codimension, the intersection is empty. When \(q\) equals the
codimension, a general \(q\)-plane meets the image at finitely many
points in its dense open where the fiber dimension is constant.
The resulting pullback intersection is proper and its effective
cycle is nonzero (intersect with an ample class to obtain positive
degree). Thus its Chow class cannot vanish. This argument requires
no characteristic-zero generic smoothness.

## 3. Positivity and Schur translation

On the quotient Grassmannian the Schur polynomials in \(Q\) for
\(\lambda_1\le s\), \(\ell(\lambda)\le r\) are a Schubert basis; the
others vanish. The coefficients in \(f_Y\) are nonnegative:
take the same incidence with arbitrarily large auxiliary width
\(S\ge\deg f_Y\), and restrict to a general point of the tensor
projective space (set \(h=0\)). The resulting class \(f_Y(Q)\) is
effective or zero: the universal evaluation linear system generates
each fiber, so generic incidence has the expected dimension whenever
nonempty. Intersect with the dual Schubert cycles, moved generally
using the transitive linear group action on the Grassmannian.
The resulting intersection degrees are nonnegative, and recover
the coefficients of \(f_Y\) since no diagram of its degree is
truncated at width \(S\).

For completeness, translation of a Schur polynomial is positive:
\[
 \left(\sum_i\partial_{x_i}\right)s_\lambda(x)
 =\sum_{u\text{ removable corner of }\lambda}
        (r+\operatorname{content}(u))\,s_{\lambda-u}(x).
\]
In the alternant ratio for \(s_\lambda\), the Vandermonde
denominator is translation-invariant. Lowering one exponent in
the numerator either merges two exponents and gives zero,
or removes a corner and has exactly the displayed coefficient.
All valid coefficients are positive. Iterating in the Taylor
expansion shows that every \(\mu\subseteq\lambda\) of length at
most \(r\) occurs in \(s_\lambda(x+h)\) with positive coefficient
at degree \(|\lambda|-|\mu|\) in \(h\). The largest subdiagram
of width at most \(s\) has rows \(\min(\lambda_i,s)\). Therefore
the least surviving power of \(h\) is \(\sum_i(\lambda_i-s)_+\).
No cancellation between Schur terms occurs by positivity,
proving (*) after taking the union over \(Y\).

## 4. Computing the square input and two checks

The elimination ideals in proof.md can be used in the square-axis
shape only. They are multihomogeneous for the diagonal torus of the
second axis. A monomial Gröbner degeneration preserves the
equivariant cycle class. Each top-dimensional coordinate component
contributes its multiplicity times the product of the second-axis
weights of its omitted coordinates. For a coordinate prime the
multiplicity is the length after inverting the complementary
coordinates, computed by counting standard monomials in the
remaining variables. Thus the polynomial input is itself exact
and computable, though not yet efficiently described for general
\(r,m\). schur_width.py implements the alternant extraction and
formula (*) once the input classes are known.

- As a consistency check, \(Y=\{0\}\) has class
  \((x_1\cdots x_r)^{rm}=s_{((rm)^r)}\). Formula (*) gives
  \(r(rm-s)_+\), precisely the codimension of the flattening
  rank-\(\le s\) locus. When that locus is the affine origin, its
  projectivization is empty and the affine codimension is \(\dim W\).
- For the standard-weight square-axis \(4\times4\times5\) chart,
  its class has degree 4: the rank-60 square core witness attains
  the known square upper bound. The same chart enlarged to
  \(4\times5\times5\) has codimension 1, by the shared-minor
  calculation and the global upper bound. Hence its degree-four
  Schur support **contains \((2,1,1)\)** and **does not contain
  \((1,1,1,1)\)**. The expected degree alone would have missed
  the defect. In every characteristic the rank-60 claim for
  this particular chart can instead be checked using integer
  gcds and small prime witnesses, as in the companion scripts;
  without that additional check this example is asserted in
  characteristic zero only. The global r=4 dimension computation
  remains characteristic independent.
