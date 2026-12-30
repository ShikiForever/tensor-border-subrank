# TR-30: quantify the exact construction for every r ≥ 87

This refines improvement.md, leaving the analytic r≥10000 proof
in explicit-threshold.md unchanged. The full theorem continues to
use a single minor and works over every algebraically closed field.
The checked range 87≤r≤9999 is a finite integer proof of sufficient
conditions for the same construction, not a random Jacobian test.

## More precise mixed Hall verification

Pair compulsory/full odd colors by sorting their lengths (the
number of rows after the two compulsory unit pivots, or n for
a full-life color) and matching the smallest half with the largest
half. The top singleton odd flag is removed first if applicable.
There are at most K full-life colors, all in the larger half.
Distinct supports for each pair follow as in the existing proof.
For a pair whose smaller raw length is a, at most a−1 upper labels
can occur in both bags; the old label count includes a cut profile.
Thus its forward degree using the full reserved stars is at least
    full * (r−n−a).
Choose the partial star's reserved upper labels to be the largest
ones (which does not change any other capacity). If the partial
lower label occurs in at most K bags, we may ensure no pair repeats
that label in both bags while retaining the short/long split:
match the occupied bags on either side to unoccupied bags on the
other; the combined occupancy count ≤K is exactly what these two
choices require. The ordinary incidence of that partial lower label
is at most r−n−partial. Each partial edge is compatible if its
lower label is absent on at least one side and its upper label is
absent wherever that lower label is present. If the lower label
is absent on both sides, it suffices that the upper label is absent
from at least one. In the one-sided case the unique suitable
determinant product is nonzero. This gives an extra uniform
forward contribution at least max(0,partial−(n−1)) whenever the
occupancy check holds. The partial star contains no upper label n.

For reverse degrees, the upper label p has ordinary degree at
most p−2+max(0,r−p−2)−full−1_{p is in the partial star}+2:
count its lower and higher neighbors, subtract the reserved
edges and allow two extra ordinary boundary incidences. The
full lower label has ordinary degree zero in odd bags, and the
partial lower label has degree at most r−n−partial. A pair is
incompatible under the at-most-one incidence rule only if it
consumes at least two incidences. Divide the sum of the two
endpoint bounds by two and round down, adding b_odd only when the
upper label is n. This bounds the number of incompatible pairs
for that particular reserved edge.

For a set of k pairs, its neighbor set is at least the k-th
smallest pointwise forward lower bound. Independently it
contains every edge whose reverse incompatibility bound is
strictly smaller than k. Check that the greater of these two
integer bounds is at least k for each 1≤k≤K. That is sufficient
for Hall, with no assumptions about the remaining ordinary
label placements.

## Exact capacities for the early source fills

If the prior uniform size check does not apply, count actual
sizes of all initial modular classes of real edges, removing the
reserved stars and the specifically forced ordinary edges.
Likewise identify the classes containing no cut label.
A cut flag needs exactly floor((n−4)/2) ordinary edges.
In a class of size M one can fill floor((M−H)/need)
such bags before leaving that class, with remainder at least H.
Use largest eligible classes first; the check verifies all
cut bags fit and saves their specific source-class set.

Use the shortest available distinct hook flags of odd row i≥5,
with i≤2s+1 and i<n−3, ignoring the restoration color; their
ordinary capacities after the hook reservation are (i−3)/2.
Put the forced edges in distinct bags of positive capacity.
For each bag, find a source class not used in the cut prefix,
and take as many edges as the unfilled capacity requires.
This only consumes the integer capacity size−H of each class.
Avoiding the at most two labels of one forced edge does not
reduce this capacity because H≥2: at least the requisite number
of admissible edges remain whenever filling the bag leaves H
edges. The checker actually plans on these integer capacities by
going through the source classes in size order.

Every still-active source remainder has at least H edges, so the
same ordinary balancing lemma is applicable after the early fills.
If C classes were touched in the early hook step, sources are
forbidden in at most 2(C+2) hook bags. For a bag of ordinary
capacity a there are at least W−4a hook sources, W=r−n−2.
For each k up to 2(C+2) the k-th smallest of these lower degrees
must be at least k; larger subsets see all sources. The check
counts the other flags, verifies the endpoint inventory and
capacity formula, and imposes all remaining row/slice constraints.

## Current outputs

Run python3 check_v6.py. It scans every integer r below 10000
in the bridge and verifies all three critical cases by one
of the sufficient tests. The last failing row is 86. Together
with the analytic proof, the three critical sizes are therefore
settled for all r≥87. A failing finite check is not a counterexample.
