# Localizing the remaining two-unit gap for disjoint 1+3

Keep the individual savings from the arbitrary constant-gap proof.
For each high color \(h\), let \(m_h\) be the number of exposed
simultaneous-domination gains at \(h\), and \(T_h\) its set of short
sources (size \(t_h\)). Let \(u\) be the number of nonempty \(T_h\),
and \(b=\#\{h:d_h<0\}\). Write \(N(T)\) for the number of unordered
pairs in the union of the cliques on \(T_h\).

The same proof, but subtracting distinct paid pairs rather than
rounding their number, gives
\[
 S-U_3\le
 \sum_h\left(m_h-\binom{m_h}{2}\right)+
 \sum_h t_h-N(T)-\binom b2.
\]
A color with \(m_h>0\) has \(d_h>0\), while one with \(t_h>0\)
has \(d_h<0\). The exposed terms are each at most one.
If \(u>0\), the union count is at least
\(u^{-1}\sum_h\binom{t_h}{2}\) and \(b\ge u\).
If \(u=0\), the short terms are zero.

The target \(7r-6\) equals \(U_3+1\). Thus any hypothetical
violation has the following necessary properties:

1. At least two colors are active between the exposed and short
   families. Indeed, a nonempty exposed color nets at most one;
   the short family together nets at most \(u\).
2. At each exposed color, \(m_h\le3\). A value at least four
   contributes at most \(-2\); the remaining at most two colors
   can add at most two.
3. The short sizes satisfy \(t_h\le3,4,6\) for \(u=1,2,3\),
   respectively. For any one tested short size \(t\), maximize the
   other \(u-1\) short scores independently (each at most
   \((u+1)/2\)), at most \(3-u\) exposed scores (each at most one),
   and subtract \(\binom u2\). The resulting upper bound is
   \[
   (5-u)/2+t-\binom t2/u.
   \]
   It is strictly below two for \(t\ge4,5,7\), respectively.
   Scores and \(S-U_3\) are integers, so this rules out violation.
   In particular at most 18 ordinary labels belong to an unpaid
   gain set in a hypothetical violation. This bounds the
   exceptional sources, not the total number of other labels
   needed to establish all old edge penalties.
4. In the all-short case (\(u=3\)), the largest remaining
   coarse residual is three. If it is exactly three in the
   union bound, all three short sets are identical and of common
   size three or four. Equality first requires each size to
   attain the maximum of \(t-\binom t2/3\), which occurs only
   at sizes three and four. It also requires every counted pair
   to occur in all three sets. Since each of those sets has at
   least three elements, this forces equality of the sets.

This reduction does not eliminate the remaining configurations;
it isolates where a saving that is uniform in \(r\) must now be
found. It also explains why improving the shape of the overlap
between short sets is potentially more useful than improving
estimates for all ordinary labels simultaneously.
