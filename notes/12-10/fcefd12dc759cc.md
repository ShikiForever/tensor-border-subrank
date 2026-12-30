# TR-30: explicit start of the exact critical theorem

The construction in eventual-exact-critical.md can be quantified with
elementary integer inequalities. All fields in that theorem are allowed
here. The accompanying checker does not form a large Jacobian: each check
verifies the hypotheses of an explicit matching/minor construction.

## Analytic range r ≥ 10000

Put A=r(r−1), and D=nB−binom(n,3) at any of the three critical sizes,
using the smallest maximizing n. The cutoff estimate proved earlier
is A−n≤D≤A+2r. The choice of n gives
  n(n−1)(n−2)/3 ≤ D ≤ n³/2.
For r≥10000 these imply
  (5/4) r^(2/3) ≤ n ≤ (3/2) r^(2/3), and n/r≤1/14.
For the lower bound use D≥r²−2r and 2(1−2/r)>125/64.
For the upper bound, if n>(3/2)r^(2/3), then n≥100 and
n(n−1)(n−2)≥0.97 n³>3r(r+1), a contradiction.
The ratio follows from r^(1/3)>21.

Keep the notation O,K,ell,eta,c,s,H,q,Q of the exact proof. From the
flag count one has n²/8−n≤K≤n²/8+n. In particular K>0,
ell≤n/104+2, and K/r≥(25/128)*21−1/14>4.02.
The worst forward mixed-Hall degree is at least
  K−(r−n)−(2n+1)ell
  ≥ [1−(2n+1)/(r−n)] K−(r−n)−(2n+1)
  ≥ 0.84 K−r−(2n+1)>2r+2n.
The reverse degree bound from the exact proof is no greater than 2r+2n.
There are enough compulsory odd flags to pair full-life flags and
remove the top singleton color: even after reserving c cuts their
number is at least n²/4−2n, greater than n+1 here.
Also K fits inside the real edge family, as K≤n²/8+n and that
family contains at least binom(r−n,2)−(r−n) high/high edges.

Every real modular class before early fills has size at least
  m0=floor((r−2)/2)−floor((n−1)/2)−4−ell ≥ r/3.
The four accounts for at most two adjacent-edge deletions and
at most two forced real edges at their initial modular colors.
Both H+floor((n−4)/2) and H+s+2 are bounded by r/12:
the first is ≤n, the second uses s=ceil sqrt(r)≤0.0101r at r≥10000.
Thus each abandoned source class supplies at least r/4 edges.
At most 1+2n²/r ≤1+n/7 classes are used first for the cut,
fewer than n−1, and at most 1+4s to fill short hook bags.
Their sum is less than r−1. With the at most two forced incidences
per high label, each high hook source is forbidden in at most
2(3+4s) early bags; each bag excludes at most 4s−4 sources.
The high source interval has length r−n−2, so
  r−n−2−4s+4 ≥ 2(3+4s).
This proves both Hall allocations. Leftover initial classes have
≥H edges after the early fills; fictitious boundary matchings also
have ≥H after their at most one forced-edge deletion because r≥4n.

Finally, s²+2s−4 short even flags suffice after excluding the row-3
and restoration colors, and 2s+1<n−3. The restoration row is ≤ell+5,
also <n−3. The precise capacity formula gives
Q≥r−3n/2−1 and q≥n+2. Thus all forced choices and the two special
endpoint hooks fit. This proves exactness at all critical sizes and
in all characteristics for r≥10000.

## Checking below 10000 without large matrices

The program finds B(L) by binary search for the largest B with
maximum ≤A, evaluates the three sizes at B,B+1,B+2, and checks sharper
integer sufficient inequalities:
- Modular classes and all flags are counted directly. In a cut fill,
  class abandonment supplies at least m0−2H edges. In a hook fill
  it supplies at least m0−H−(s−1)−2. These positive bounds limit the
  number of source classes touched.
- In the forward mixed-Hall bound, discard only the actual partial
  star. On the full stars an odd pair has at most 2(n−1) high labels
  in its old bags (including any cut profile); one extra high label n
  may be excluded for a full-life color. In the reverse bound the cut
  profile label n−1 is not an endpoint of any reserved edge, so
  only the ordinary incidences and at most b_odd full-life restrictions
  need be counted.
- The remaining checks are the precise sufficient hook-Hall bound,
  flag capacities, row separation, and exact rank count.

These checks are sufficient, not necessary. Failure just means this
version of the proof does not apply at that r. Run python3 check.py
for the exact last failure and the resulting gap-free start.
