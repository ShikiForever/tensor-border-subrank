# r=11 rectangular thresholds: rigorous partial table

Take \((11,11+s,11+t)\) over any algebraically closed field.
Here "dimension" is affine dimension of the border-subrank-at-least-11
locus. If \(t<0\) it is empty. The attached CSV records every
currently proved threshold or the two remaining possibilities,
and the corresponding dimensions or rigorous dimension intervals.

Among \(0\le s\le35\), 32 thresholds are exact and 30 rows have both
the threshold and both preceding dimensions determined. All rows
\(s\ge35\) have threshold 11 and both preceding formats empty,
by the full \(s=35,t=0\) witness and monotonicity. The only unknown
thresholds are
\[
 M_{11}(11)\in\{31,32\},\quad M_{11}(12)\in\{30,31\},\quad
 M_{11}(19)\in\{23,24\},\quad M_{11}(20)\in\{22,23\}.
\]
They pair up by swapping the two long axes: it suffices to determine
fullness at excess pairs \((12,19)\) and \((11,20)\).
There are precisely six unresolved excess pairs among all listed sizes:
\[
\begin{array}{c|rrrrrr}
(s,t)&(12,19)&(11,19)&(11,20)&(10,19)&(10,20)&(10,21)\\
\text{codimension lower bound}&0&10&0&20&11&2\\
\text{codimension upper bound}&1&11&2&21&12&3
\end{array}
\]

## Upper bound on dimension

The independent known necessary bounds are
\(C=\max(0,H_{11}(t)-11s,H_{11}(s)-11t)\)
and \(310-10(s+t)\) from the joint top-slice sign lemma;
take their maximum. In particular the lower endpoint of each
threshold interval is forced, not an inference from an unsuccessful
search. See square-top-Hall-background.md and joint-top-all-loss.md.

## Lower bound on dimension

The verifier reconstructs 60 integer Jacobians, selecting and
testing a minor modulo 1009 at each claimed target rank. Integral
flag intermediate pushforwards transfer the individual chart's
dimension to all characteristics; this is essential because a
single prime does not prove that the same minor is nonzero
in other positive characteristics. See flag-formula.md.
At \(t=0\) the four edge cases are separately certified, including
\(s=32\), which is one size beyond the square critical-three theorem.
All values in the table follow by comparison with the proved upper
bounds; none of them uses the candidate inequality below.

## Why the six pairs are concentrated here

The exact chartwise union bound for one B slice and two C slices
gives an additional codimension lower bound if
\(R_{1,2}+|B_1\cap C_2|-\ell\le4r-2\).
This inequality is now proved for all ranks for charts with one
dominant label of negative sign on just one axis, which includes the
entire three-color dominance construction. It predicts exactly the
upper row of codimensions in the table above, but is not established
for charts without a dominant label. Both possible full cases are
impossible inside the three-color construction, even before choosing
any coefficients for a minor. Thus rerunning that search cannot
decide the missing thresholds. This is a restriction on the
construction, not on the whole locus.

Replay with Python, SymPy and NumPy: python3 verify-r11-rect.py.
The optional integer audit of dominance words can be compiled with
g++ -O3 audit-top12-dominance.cpp -o audit-top12-dominance and run
with any one integer rank from 2 through 13. That finite audit is
not used in the all-rank proof for dominant weights.

## A second proved case of the candidate

The same bound holds for arbitrary (not necessarily dominant) weights
whenever the highest B label is one of the two highest C labels.
The proof removes that shared label, charges distinct triples by
their unselected negative permutations, and counts all repeated
rows exactly; see top12-overlap-proof.md. The uniform missing case
is now restricted to nondominant charts with three distinct
selected top labels.
