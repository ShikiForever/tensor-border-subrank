# TR-30 thin-tail projection v2

- PROVED: successive generic column deletion for separately affine-linear blocks; all thin rows of the projected secant may now be counted, even when two modes' thin rows overlap.
- VERIFIED: two coupled examples over GF(2), GF(3), GF(5), GF(7) and 9999 arithmetic identities. Equality of the image closure is a theorem, not a finite-field extrapolation.
- GAP: finding stronger rank restrictions in the critical range of long cross-sections and obtaining the exact three-axis border-subrank threshold.
- Dependency: Python 3 standard library. Run python3 verify.py. Success is labelled PASS.
