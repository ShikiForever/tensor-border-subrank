# No remaining high-only obstruction for the one-plus-two cut

Suppose neither C color can have low exceptions, i.e.
\(x_h<y_h\) for both C tops. We use the previous credit rules.
All exceptions are high. Inactive high labels can owe at most
one unit, and only when they are doubly exceptional and fail the
old two-high credit. Such labels satisfy \(x_i>y_-=\min(y_u,y_w)\),
as in top12-high-no-good-source.md.

For high active colors use the separated good B targets of
top12-exception-credit-extensions.md when possible. For an
unseparated exceptional color \(h\) at \(i\), every good B
target \(j\) satisfies
\[
 x_j+y_h-y_i<x_h.
\]
Equality is excluded by genericity. Therefore
\(x_i>y_i+x_h>y_h+x_j>y_-\). Each of these active labels
owes at most two units. All residual labels have positive C
weight and \(x_i>y_-\), so every pair pays one unit in its
signed new triangle, exactly as for inactive high labels.

If the top triple costs one, only one C color can admit a high
exception: the positive unselected row forces one C top \(h\)
to have \(x_h>x_g+y_h>y_h\), ruling out its high exceptions.
(In the present both-high regime the top triple therefore
cannot cost one.) More generally, if there are \(d\) residual
labels, \(t\) of them still owing two, the debt is at most
\(d+t-\binom d2\). To exceed two requires \((d,t)=(2,2)\)
or \((3,3)\). In those cases all residual labels are active
and unseparated in both colors. We will find one extra credit.

## One credit at a doubly unseparated source

Choose a residual label \(i\) of maximum \(x_i\), and take
any good B target \(j\). For both C colors \(h\) we have
\(x_j+y_h-y_i<x_h\), hence \(x_j<x_h\).
The B-top negative cannot be \((j,v,i)\): then
\(a_j<-y_i\), and \((j,i,v)\) is another negative. The
row \((v,i,j)\) must be positive by goodness, so that
\(y_j>x_i>y_h+x_j>y_h\), contradicting that \(j\) is
outside the old C tops.

Thus \((i,v,j)\) is negative, and \(y_j<-a_i<0\).
Then \((v,i,j)\) is a second negative; goodness implies
\((j,i,v)\) positive and \(a_j>x_i\). The label \(j\) beats
both C tops in old A and B, hence \(J_j=2\).
If the old slack \(\delta_j\) is positive, take one unit;
there are no low exceptions using it. Otherwise \(q_j\in
\{2,3\}\) and both colors have precisely the same good C targets.

Take one such old target \(z\) of color \(h\).
If \(y_z<x_j\), lowering the negative from C color \(h\)
to \(v\) makes the triple \(\{v,j,z\}\) have three
negative unselected rows: the lowered one, and its two
first-\(v\) rows, since \(y_j<0\). This credit is not
among high pairs, as \(j\) has negative C weight.

Otherwise \(y_z>x_j>0\). Its old top-C negative cannot
be \((z,j,h)\), since then \(a_z<x_j-y_h<0\) and the
unselected \((z,h,j),(h,z,j)\) would both be negative.
For the latter note \(y_j<-a_i<-x_h\), so
\(x_h-y_h-x_z+y_j<0\). This would contradict goodness.
Thus \((j,z,h)\) is negative and \(x_z>a_j+y_h>x_i+y_h\).
Both first-\(v\) rows of \(\{v,i,z\}\) are negative
because \(x_z,x_i>y_-\) and \(y_z,y_i<y_-\).
One C-\(v\) row is negative as well, since their sum is
\(-y_i-y_z<0\). As \(x_z>x_i\) it is not a pair within
the residual set used earlier. The separated active
credits use old triangles, not these new triangles.
So this gives the extra unit.

This completes the bound in the both-high regime. Combined with
top12-both-low-closed.md, the only remaining sign regime has
one low-capable and one high-capable C color.
