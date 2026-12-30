# Border Subrank of Order-Three Tensors and Dimension Bounds

[简体中文](README.md) · **English**

Which tensors can degenerate to the unit tensor of size $r$? How large is the family of such tensors? If we fix the first two dimensions, how large must the third be for this family to be Zariski dense?

This repository collects research notes, proofs, and computational certificates from the TR-30 project (8–18 December 2026). We used AI to assist with derivations and computations. The arguments are open to independent review. An exact criterion for full dimension in arbitrary finite rectangular formats remains open in this project.

## The problem

Let $K$ be an algebraically closed field, let $V=K^a\otimes K^b\otimes K^c$, and let $G=\mathrm{GL}_a(K)\times\mathrm{GL}_b(K)\times\mathrm{GL}_c(K)$ act by changes of basis in the three factors. For $1\le r\le\min(a,b,c)$, set

```math
I_r=\sum_{i=1}^r e_i\otimes e_i\otimes e_i,
\qquad
X_r^{(a,b,c)}=\overline{\lbrace T\in V:I_r\in\overline{G\cdot T}\rbrace}.
```

Both closures are Zariski closures. The inner closure tests whether a fixed tensor $T$ has border subrank at least $r$. The outer closure lets $T$ vary. We seek the dimension of this closed set and, in particular, the formats for which it equals all of $V$.

## A necessary condition for full dimension

The [consolidated proof](proof.md) gives a lower bound on codimension using fractional matchings, a count of lattice points in a down-set, and a dimension estimate for flag varieties. Write $D=a+b+c-3r$ and set

```math
M_r=\max\left\lbrace 
\left\lceil\frac{r(r+1)(5r+7)}{24}\right\rceil,
\left\lceil\frac{241r^3}{1152}\right\rceil
\right\rbrace.
```

The revised argument gives

```math
\operatorname{codim}_V X_r^{(a,b,c)}
\ge \max\left\lbrace 0, M_r-rD-\frac{3r(r-1)}{2}-r(3r-2)\right\rbrace.
```

A positive right-hand side rules out full dimension. A zero right-hand side leaves the question open for that format. The closing note in the proof discusses a stronger estimate obtained by integrating over two disjoint regions.

**Correction to v17.** The proposed joint bound based on truncating one axis remains conjectural. Truncation can destroy the uniform marginals of the fractional matching. The missing step is to relate that loss to the dimension of the projected image while accounting for the flag parameters. For the current status, see the [revision history](index/12-18.md) and the [consolidated proof](proof.md). Labels such as `exact` and `final` in archived filenames reflect the assessment at the time.

## Guide to the archive

The proof and most historical notes are in Chinese. The daily indexes use Beijing time (UTC+8).

| Topic | December 2026 |
| --- | --- |
| Constructions and obstructions for $r=4,5,6$, and the $7\times7\times17$ case | [8](index/12-08.md) · [9](index/12-09.md) |
| The first full-dimensional format $r\times r\times m$, top slices, and Hall conditions | [10](index/12-10.md) · [11](index/12-11.md) |
| Rectangles $r\times(r+s)\times m$, especially $s=1,2$, and joint slice bounds | [12](index/12-12.md) |
| Asymptotic curves for rectangles, optimal transport, and multiple cuts | [13](index/12-13.md) · [14](index/12-14.md) |
| Integer counts at the endpoint, the symmetric constant, and finite-size estimates | [15](index/12-15.md) · [16](index/12-16.md) |
| Donor slices along three axes, orbit closures for fixed tensors, and elimination | [17](index/12-17.md) |
| Counterexamples to packing criteria, flag dimensions, fractional matchings, and corrections | [18](index/12-18.md) |

The indexes link to 549 original ZIP archives and one standalone Python file. They also link to 665 distinct Markdown documents extracted for browsing. Identical documents share a copy. To follow relative paths inside a historical note, extract its original archive. Nested archives remain inside their parent ZIP files.

## Reproduce the checks

Run these commands from the repository root with Python 3.9 or later. Both scripts use only the standard library.

```bash
python verify.py
python restore.py
```

- [verify.py](verify.py) checks selected moment estimates, truncation losses, flag dimensions, and a numerical comparison using exact arithmetic. The comparison involving the conjectural bound checks only the arithmetic. Its geometric justification remains open.
- [restore.py](restore.py) checks all 550 original files against the SHA-256 digests in [manifest.json](manifest.json).

To reconstruct the largest certificate archive for $s=2$ from its nine parts, run once:

```bash
python restore.py --restore
```

The script writes the ZIP to `restored/` and refuses to overwrite an existing file. All other ZIP files can be extracted directly. Consult each archive for its own dependencies and arguments. The historical scripts have not all been rerun individually.

## Reference

[Biaggi, Chang, Draisma, and Rupniewski, arXiv:2402.10674](https://arxiv.org/abs/2402.10674). Proposition 6 gives the generalized Hilbert–Mumford criterion used in [Section 1 of the proof](proof.md).
