# A possible disjoint 2+2 violation has at most ten reserve labels

Use the strict-short ledger with \(u_b\) active opposite colors at \(b\),
and largest active reserve size \(p_b\), taking \(p_b=0\) when \(u_b=0\).
All strict short sources lie in the union of these largest reserves.
If \(S>6r-6\), that union contains at most ten ordinary labels,
uniformly in \(r\).

Indeed set
\[
 f_u(p)=up-\binom p2-\binom u2,\qquad f_0(0)=0 .
\]
The strict-short ledger implies \(\sum_b f_{u_b}(p_b)>0\), as we
only relax it by disregarding missing incidences and extra pure-high
debits. The active oriented edge graph has four high vertices and
is a subgraph of \(K_{2,2}\). Its edges are oriented from larger to
smaller A weights, so it is acyclic, has at most four edges, and
has at least one vertex of outdegree zero. Thus the nonzero \(u_b\)'s,
in decreasing order, can only be
\[
 (1),(2),(1,1),(2,1),(1,1,1),(2,2),(2,1,1).
\]
The excluded pattern \((1,1,1,1)\) would force a directed cycle.

Since \(f_u(p)\le u\), any individual summand in a positive sum
must exceed \(-4+u\). For \(u=1\), \(f_1(4)=-2\) and \(f_1(5)=-5\),
so \(p\le4\). For \(u=2\), \(f_2(5)=-1,\ f_2(6)=-4\), so
\(p\le5\). The differences \(f_u(p+1)-f_u(p)=u-p\)
ensure that no larger \(p\) can re-enter. It suffices to
maximize \(\sum_b p_b\) in these bounded integer ranges.
\[
\begin{array}{c|rrrrrrr}
\text{nonzero degrees}&(1)&(2)&(1,1)&(2,1)&(1,1,1)&(2,2)&(2,1,1)\\
\text{maximum sum of reserves}&2&4&5&7&8&8&10
\end{array}
\]
Consequently there are at most ten distinct ordinary reserve labels.
The calculation bounds reserve labels, not all ordinary labels:
targets of good edges from these labels need not be in the reserves.
So it is a localization, not a finite exhaustive proof of the
dimension bound.

Replay: Python 3 verify-disjoint-top22-reserve-localization.py.
