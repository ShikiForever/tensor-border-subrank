# TR-30 thin-tail projection package

- PROVED: characteristic-independent improvement of the dimensional cost of the rank-r secant projection onto the truncated simplex of coordinates; explicit r^(3/2) savings in the full-sided case.
- VERIFIED: verify.py checks support non-overlap and exact-savings arithmetic. It is not a tensor dimension solver.
- GAP: transfer to any proposed global necessary condition still depends on the independent center/flag theorem. This does not close the critical short-truncation or exact three-axis threshold.
- Dependencies: Python 3 standard library.
- Reproduce: unzip, then run python3 verify.py. Expect PASS; any arithmetic failure raises an error.
