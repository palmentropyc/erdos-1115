**Who answered the question.** The printed question, whether every entire `f` of finite order has a path with `f → ∞` and length `ℓ(r) = O(r)` in `|z| < r`, was answered (no) by Gol'dberg and Eremenko (1979) and independently by Toppila (1980). This note adds the estimate of `ℓ(r)` in terms of `M(r) = max_{|z|=r}|f|` that the problem also asks for: `ℓ(r) = O(r√(log log M(2r)))` is always possible, and for each finite positive order there are functions for which this is sharp along a sequence of radii.

## Statement

`C, c > 0` are absolute constants; `ℓ_γ(r)` is the length of the part of `γ` in `|z| < r`, all visits counted.

**Theorem 1.** Every transcendental entire `f` has one path `γ` to infinity with `log|f(z)|/log|z| → ∞` on `γ` and

`ℓ_γ(r) ≤ C r √(log log M(2r))` for all `r ≥ r_0(f)`.

For finite order this is `O(r√(log r))`.

**Theorem 2.** If `D` is simply connected of finite area, `u ≤ 1` is subharmonic in `D` and `u(a) = ε > 0`, there is a path from `a` to `∂D` with `u ≥ ε/2` and length at most `C√((1+log(1/ε)) Area(D))`.

**Theorem 3.** For every `ρ ∈ (0,∞)` there are an entire `f` of order `ρ` and `r_k → ∞` such that every path to infinity with `f → ∞` satisfies, for each fixed `K` and all large `k`, `ℓ_γ(r_k) ≥ c r_k √(log log M(K r_k))` and `ℓ_γ(r_k) ≥ c r_k √(ρ log r_k)`. The first bound also holds, with `c√δ`, for some transcendental `f` with `log M(r) = O((log r)^{2+δ})`, for each `δ ∈ (0,1]`.

## Known

- `log M = O(log² r)`: almost every ray works (Hayman 1960).
- Order `ρ`: `O(r^{1+ρ/2+ε})` to the first point on `|z| = r` (Zhang Guanghou, also written Chang Kuan-heo, 1977); order zero: `O(r^{1+ε})` (Toppila 1984).
- All `f`: `O(M(r)^ε)` (Lewis, Rossi and Weitsman 1984; Wu 1985).
- All `f`: `O(r√(log M(16r)))` (A. Henriksson, Zenodo 24968927, 2026) and `o(r√(log r · log M)(log log r)^{1/2+ε})` (S. Benson, repository Svyable/erdos-1115, 2026).
- Theorem 2 with `(1+log(1/ε)) diam D` as bound and `u > ε/4` (Wu 1985).

## Method

Upper bound: go from level `t` of `log|f|` to level `(1+η)t` along a random hyperbolic radius of the component of `{log|f| < (1+η)t}`. A lemma of Hall type gives `log|f| ≥ t/2` on most radii. A count over dyadic boxes shows that the length in a disc is at most `√Area` with a Gaussian tail, where only the area of `{t/4 < log|f| < (1+η)t}` counts. These sets overlap boundedly and there are `O(log log M)` levels, so Cauchy–Schwarz gives the bound; the Gaussian tail lets one choice of radii serve all discs at once.

Lower bound: a polynomial that is 1 at 0 and small on a spiral with `N` turns can have degree `e^{O(N²)}` (Faber polynomials; the Green function of the spiral at 0 is at least `e^{−O(N²)}`). So degree about `r^ρ` allows `N ≈ √(ρ log r)` turns, and a path that avoids the spiral has length at least about `Nr`.

## How to check

The proofs of Theorems 1–3 in `PROOF.md` are complete up to standard theorems (Riemann mapping, Koebe distortion, Harnack, Borel–Carathéodory, Bernstein–Walsh). `sh run_all.sh` takes a few seconds and tests single steps with numbers, most of them with a control that must fail: the integral in the Hall lemma, the counting argument, Theorem 2 on slit squares and rectangles, the Green function and the crossing length of spirals, the algebra of the polynomials. It does not replace the proof.

## What is not ours

The counterexample to `O(r)`; the spirals and the products of polynomials small on them (Gol'dberg–Eremenko, Toppila); Hall's lemma; the scheme with level components, conformal radii and induction (Lewis, Rossi and Weitsman 1984); area with Cauchy–Schwarz for one step (also in the 2026 notes above); the bound of a hyperbolic geodesic by the root of area times hyperbolic length (Keogh; Beardon and Carne).

Two reservations. (1) A later paper of the same Zhang Guanghou, *The length of an asymptotic path of an entire function*, Sci. Sinica 22 (1979) 991–999, and a section on this length in a book by the same author (Transl. Math. Monographs 122, 1993) could not be obtained. We do not know the estimate proved there, and it may overlap with Theorem 1. (2) A summary of Wu's paper says that the factor in Wu's bound cannot be replaced by its square root. Section 8 of `PROOF.md` shows why slit squares, the example mentioned there, only exclude smaller orders; the paper itself was not seen.

## Status

Proof by hand, written with AI, not checked by a human mathematician and not formalised. Open here: the exact order when `log M` lies between `log² r` and `(log r)^{2+o(1)}`, and the constants.
