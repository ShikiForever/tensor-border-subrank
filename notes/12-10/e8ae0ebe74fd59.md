# TR-30: recover adjacent roots in reserved even flag colors

Use the hypotheses and notation of boundary-singletons.md, including
the same reserved rectangle K, previous added column count S, and
guaranteed mixed count M. Let U be the number of compulsory flag colors
E_ij with odd row index 3≤i≤n−2. Their remaining row count i−1 is
even and at least two. Let
  q=min(U,floor((r−2n)/2)).
We certify an additional 2q adjacent columns in the same minor, without
enlarging the reserved cross rectangle or weakening M.

## Reserve the even flags before balancing

In q distinct such colors reserve one extra pair of row slots, reducing
the ordinary pair capacity of each by one. (The actual slice indices can
be chosen when selecting its square block.) The total previous ordinary
capacity has at least floor((r−2n)/2) unused slots:
  T−(|F|−K+S/2)
    = [D−J−S−O]/2+K
    ≥ [D−J−S−(O−N)]/2
    ≥ (r−2n+2)/2.
Here K≥N/2 and the last inequality is the arithmetic in
boundary-singletons.md. Thus the same alternating-path balancing lemma
assigns all ordinary pairs to the reduced capacities. The set of odd
compulsory flags, and all bounds for the mixed pairs, are unchanged.

After balancing, each reserved even color excludes at most 2(n−1)
integers l for which one of l,l+1 occurs among ordinary labels in
that color. In the candidate interval n+1≤l≤r−2, there are at least
r−n−2−2(n−1)=r−3n permissible choices per color. This is at least q
because r≥4n. Greedily assign distinct l to the q colors.

## Realizing the labels by actual hook coefficients

If reserved color c is the flag coordinate E_ij, insert the core hook
T_(i,j,l)=1 for its assigned l. It has positive weight because i<l
implies 3^l>2·3^i. Its core slice l is outside the bottom range.
At a bottom slice k, the third-axis lowering column from source l
has diagonal pivot E_ll and the added term E_ij if k≤i.
The ordinary adjacent upper terms in that source slice are zero here
(the adjacent core is supported on bottom slices). Thus eliminating the
diagonal sends E_ll to −e_c when c lives on k, and to zero otherwise.
All other diagonal pivots are unchanged except for their own assigned
hooks. The formula also holds after flag projection since e_c is exactly
G(E_ij).

Now take A_(l,l−1) and B_(l,l+1). Their adjacent upper contributions
in slice k are x u_(l,k) E_ll and x u_(l+1,k) E_ll, respectively.
The unit tensor terms live in slices l−1 and l+1, outside the bottom
range since l≥n+1. After dividing by x, the resulting columns on c
have profiles −u_l and −u_(l+1). The hook has no direct A/B derivative
in the bottom range. Previous nonadjacent columns produce no diagonal
entries; previous low adjacent columns produce diagonals only at low
sources, none of which was hooked. Hence all previously used leading
columns are unchanged after the hook insertion.

Choose two additional rows in the reserved color and include the new
labels in its ordinary color determinant. All labels within this color
are distinct. The color determinant is nonzero, with a diagonal monomial
of coefficient ±1. Even reserved colors are disjoint from the two-color
odd pairs, so the product of the local determinants is still nonzero
in every characteristic with the same shared coefficients.

The joint rank bound is now J+S−2K+2M+2q. At the three critical sizes
and sufficiently large r, U≥floor((r−2n)/2): the critical relations
D≥(r−1)^2 and D≤n binom(n,2) give n²=Omega(r^(4/3)); U is of order
n². Thus 2q=r−O(n) added adjacent directions, without counting any
isolated rank claims toward the sum. The remaining adjacent columns,
cut columns, and the residual rectangle loss are not certified here.
The general conjecture remains open.

Replay: python3 check.py. The code verifies the exact slot inequality,
greedy label budget and the reduced diagonal identity in small examples.
