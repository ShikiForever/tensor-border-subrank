# Complete r=12 rectangular thresholds and adjacent dimensions

For \(X_{12}^{(12,12+s,12+t)}\), over any algebraically closed
field, every threshold \(M_{12}(s)\) and the affine dimensions at
the two preceding sizes are in r12-rect-final.csv. The formula
for \(s\ge43\) is \(M_{12}(s)=12\); a third dimension below
12 gives the empty locus.

The upper bound on dimension is the already proved combination
of the single-axis Hall bounds and the one-plus-one and one-plus-two
joint top-slice bounds. With \(D_0=440-12(s+t)\), the exact
codimension at the critical three sizes in this rank equals
\[
\max\!\left\{0,H_{12}(t)-12s,H_{12}(s)-12t,\,
 D_0+s+t-22,\,D_0+s+2t-42,\,D_0+2s+t-42\right\}.
\]
The first zero gives the threshold. We do **not** claim this formula
for other ranks or for sizes outside the specified critical range.
See r11-rectangular-final.md and the preceding r=11 proof package
for the proofs of the universal upper bounds.

For the dimension lower bounds, the replay constructs 72 integer
Jacobian subminors at the indicated ranks and checks them modulo
1009. This gives the characteristic-zero chart lower bounds,
then the integral flag theorem transfers chart dimensions to all
characteristics. The two cases initially missed by the restricted
scan are \((s,t)=(18,20)\) and \((9,30)\), both full. The first
certificate's tiny numerical perturbation did not change the sign
chamber of its underlying three-color word; direct comparison
checked that both have the same support and give the same rank
with that seed. The repair was choosing a different word, not
crossing a hyperplane by a tiny perturbation.

Replay with Python, SymPy and NumPy:
  python3 verify-r12-rect-final.py

## Bonus: wider top prefixes

Separate from the finite table, the following sign lemmas hold for
all \(r\) and may be useful for larger ranks:
- equal-prefix-sign.md proves a sharp row bound for identical
  top \(k\)-label sets on two axes, and extends the two-plus-two
  bound to every case with nonempty overlap;
- one-plus-top-prefix-inclusion.md proves a sharp bound for
  a highest B label contained in an arbitrary C prefix.

These wider bounds are chartwise as stated. The disjoint cases
are not proved. check-overlap-prefixes.py verifies the canonical
sharp examples and spot checks the overlap inequalities.
- dominant-wider-prefixes.md proves both the two-plus-two and
  one-plus-three bounds for every chart with a sign-dominant
  label, in particular every three-color word. Thus the remaining
  wider-cut sign problem concerns genuinely nondominant weights
  with disjoint top sets.
