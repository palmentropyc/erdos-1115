# Erdős problem 1115: the length of the shortest asymptotic paths

## 0. What was known and what is added

The problem (Hayman's Problem 2.41, attributed to Erdős): `f` is an entire
function of finite order; find a path on which `f → ∞` whose length `ℓ(r)` in
`|z| < r` grows as slowly as possible, estimate `ℓ(r)` in terms of the maximum
modulus `M(r)`, and decide whether `ℓ(r) = O(r)` is always possible. The last,
precise question was answered, **no**, by **A. A. Gol'dberg and A. E. Eremenko**
(Mat. Sb. 109 (1979); Math. USSR Sb. 37 (1980) 509–533), with examples of every
finite order, and independently, with examples of order zero, by **S. Toppila**
(Ann. Acad. Sci. Fenn. 5 (1980) 13–15). Both papers have examples with
`log M(r) = O(φ(r) log² r)` for any given `φ → ∞`. For `log M(r) = O(log² r)`
Hayman (1960) had proved that `γ` can be chosen as a ray (as reported in Hayman and
Lingham, arXiv 1809.07200; the paper of 1960 was not opened).

Upper bounds known to us, for one path and all large `r`:

* order `ρ < ∞`: `O(r^{1+ρ/2+ε})` for the length up to the first point on
  `|z| = r` (Zhang Guanghou, printed as Chang Kuan-heo, Sci. Sinica 20 (1977)
  720–739, quoted in Hayman and Lingham, arXiv 1809.07200, Update 2.7);
* order zero: `O(r^{1+ε})` (Toppila 1984, Theorem 4, who notes that it is
  essentially contained in the 1977 paper);
* any transcendental `f`: `O(M(r)^ε)` for all `ε > 0` (Lewis, Rossi and
  Weitsman 1984 and Wu 1985; stated for this problem in 2026 notes by Chojecki,
  Oriike, Kielhorn and Benson);
* any transcendental `f`: `O(r √(log M(16r)))`, together with (1) below
  (A. Henriksson, Zenodo 24968927, December 2026, record titled "514"), and
  `o(r √(log r · log M(r)) (log log r)^{1/2+ε})` (S. Benson, research note in
  the repository Svyable/erdos-1115).

**Not obtained.** A later paper of the same Zhang Guanghou, *The length of an
asymptotic path of an entire function*, Sci. Sinica 22 (1979) 991–999, and a
section on this length in a book by the same author (*Theory of entire and
meromorphic functions: deficient and asymptotic values and singular directions*,
Transl. Math. Monographs 122, 1993) could not be obtained. We do not know the
estimate proved there, and it may overlap with Theorem 1.

What is added here: `ℓ(r)` can always be made `O(r √(log log M(2r)))`, and for
each finite positive order there are functions for which, along a sequence of
radii, this cannot be improved by more than a constant factor. The scheme of the
upper bound is that of Lewis, Rossi and Weitsman (see Section 2). The lower bound
uses the spirals and the products of Gol'dberg–Eremenko and Toppila. Their
polynomials come from Runge's theorem in the first paper, and from the Taylor
series of an entire function that is small on an infinite spiral in the second;
what is added is the control of the degree.

Notation. `f` is entire, `M(r) = max_{|z|=r} |f(z)|`. A *path to infinity* is a
continuous locally rectifiable `γ : [0,∞) → C` with `|γ(s)| → ∞`. Its length in
the disc is `ℓ_γ(r) = ∫ 1_{|γ(s)|<r} |dγ(s)|`; every visit to the disc counts.
`D(a,r)` is the open disc, `𝔻 = D(0,1)`, `|·|` is also Lebesgue measure on the
circle and `Area` is plane measure. `C, c, C_1, …` are positive absolute
constants; a constant that depends on a parameter shows it as an index.

## Results

**Theorem 1.** There is an absolute constant `C` such that every transcendental
entire function `f` has a path to infinity `γ` with

    log|f(z)| / log|z| → ∞   as z → ∞ on γ,                               (1)
    ℓ_γ(r) ≤ C r √(log log M(2r))   for all r ≥ r_0(f).                    (2)

In particular `ℓ_γ(r) = O(r √(log r))` when `f` has finite order. The path does
not depend on `r`. (For a non-constant polynomial `f → ∞` on every ray from 0 and
`ℓ(r) = r`; (1) fails.)

**Theorem 2.** There is an absolute constant `C` such that the following holds.
Let `D ⊂ C` be a simply connected domain of finite area, `u ≤ 1` subharmonic in
`D` and `u(a) = ε > 0` for a point `a ∈ D`. Then there is a path from `a` to a
point of `∂D`, inside `D` except for its last point, with `u ≥ ε/2` on it (last
point excluded) and with length at most `C √((1 + log(1/ε)) Area(D))`.

**Theorem 3.** There is an absolute constant `c > 0` with the following
properties.

(a) For every `ρ ∈ (0,∞)` there are an entire function `f` of order `ρ` and
radii `r_k → ∞` such that every path to infinity `γ` on which `f → ∞` satisfies,
for every fixed `K ≥ 1` and all `k ≥ k_0(γ,K)`,

    ℓ_γ(r_k) ≥ c r_k √(ρ log r_k)   and   ℓ_γ(r_k) ≥ c r_k √(log log M(K r_k)).

(b) For every `δ ∈ (0,1]` there is a transcendental entire `f` with
`log M(r) = O((log r)^{2+δ})` and radii `r_k → ∞` such that every such path
satisfies `ℓ_γ(r_k) ≥ c √δ r_k √(log log M(K r_k))` for every fixed `K ≥ 1` and
`k ≥ k_0(γ,K)`.

So among bounds in terms of `r` and `M`, `r √(log log M)` has the correct order
for functions of each finite positive order, and it is still correct, up to the
factor `√δ`, for functions of order zero with `log M = O((log r)^{2+δ})`. (When
`log M(r) = O((log r)^2)`, Hayman proved that a ray can be chosen.)

---

## 1. A lemma of Hall type

`G(w,ζ) = log|(1 − ζ̄w)/(w − ζ)|` is the Green function of `𝔻`; also
`G(w,ζ) = ½ log(1 + (1−|w|²)(1−|ζ|²)/|w−ζ|²)`.

**Lemma 1.** There is an absolute constant `C_0` such that for every measurable
`r : E → (0,1)`, `E ⊂ [0,2π)`, and every `w ∈ 𝔻`

    ∫_E G(w, r(θ)e^{iθ}) / log(1/r(θ)) dθ ≤ C_0.

*Proof.* Rotate so that `w = x ∈ [0,1)` and take `θ ∈ (−π,π]`. We bound the
integrand at `θ`, with `r = r(θ)`, by one of five integrable functions of `θ`.
We use `|x − re^{iθ}| ≥ r|sin θ|` (distance to the real axis),
`G ≤ log(2/|x − re^{iθ}|)` and `∫_{−π}^{π} log(1/|sin θ|) dθ = 2π log 2`.

(A) `r ≤ 1/2`. The integrand is at most
`(log 2 + log(1/r) + log(1/|sin θ|))/log(1/r) ≤ 2 + log(1/|sin θ|)/log 2`,
with integral at most `6π`.

Now let `r > 1/2`, `s = 1 − r`, `δ = 1 − x`. Then `log(1/r) ≥ s`,
`1−r² ≤ 2s`, `1−x² ≤ 2δ`.

(B) `x < 1/2`, `r ≥ 3/4`. Here `|x − re^{iθ}| ≥ 1/4`, so
`G ≤ ½·4δs·16 ≤ 32 s` and the integrand is at most `32`; integral `64π`.

(C) `x < 1/2`, `1/2 < r < 3/4`. Here `log(1/r) > 1/4` and
`G ≤ log 4 + log(1/|sin θ|)`, so the integrand is at most
`4 log 4 + 4 log(1/|sin θ|)`; integral `24π log 2`.

For `x ≥ 1/2` we have
`|x − re^{iθ}|² = (δ−s)² + 4xr sin²(θ/2) ≥ (δ−s)² + θ²/π²`.

(D) `x ≥ 1/2`, `s ∉ [δ/2, 2δ]`. Then `|δ − s| ≥ δ/2`, and `log(1+y) ≤ y` gives
the bound `2δ/(δ²/4 + θ²/π²)` for the integrand; its integral over the line is
`4π²`.

(E) `x ≥ 1/2`, `s ∈ [δ/2, 2δ]`. The integrand is at most
`(2/δ)·½ log(1 + 8π²δ²/θ²)`. Since `∫_R log(1 + b²/θ²) dθ = 2πb`, the integral
is at most `4√2 π²`.

The sum of the five integrals is an admissible `C_0`. ∎

Fix `η = 1/(2C_0)`; so `η < 1`.

**Lemma 2.** Let `t > 0`, let `v` be subharmonic in `𝔻`, `v < (1+η)t`,
`v(0) = t`. Let `E` be the set of `θ` such that `v(ρe^{iθ}) < t/2` for some
`ρ ∈ [0,1)`. Then `|E| ≤ 1`.

*Proof.* `Z = {v < t/2}` is open because `v` is upper semicontinuous, and
`0 ∉ Z`. Hence `E` is open. Let `E' ⊂ E` be compact. By compactness there are
finitely many arcs with disjoint interiors that cover `E'` and, for each of
them, a radius `ρ_j ∈ (0,1)` such that `ρ_j e^{iθ} ∈ Z` for all `θ` in the
closed arc. This defines a piecewise constant `r(θ)` on `E'`, and the points
`r(θ)e^{iθ}` lie in a compact set `K ⊂ Z`. Let `μ` be the image of
`dθ/log(1/r(θ))` on `E'` under `θ ↦ r(θ)e^{iθ}`, and `p(w) = ∫ G(w,ζ) dμ(ζ)`.
Then `p` is harmonic in `𝔻∖K`, tends to `0` at `∂𝔻`, `p ≤ C_0` by Lemma 1, and
`p(0) = |E'|`. The function `v + (½+η)t p/C_0` is subharmonic in `𝔻∖K`. Its
upper limits at `∂𝔻` are at most `(1+η)t`; at a point `ζ ∈ K` they are at most
`v(ζ) + (½+η)t < (1+η)t`. By the maximum principle at `0 ∉ K`,
`t + (½+η)t|E'|/C_0 ≤ (1+η)t`, so `|E'| ≤ 2C_0η = 1`. ∎

This is a form of Hall's lemma (T. Hall, 1937); we proved it to have the exact
statement that is needed.

## 2. One step

The scheme of Sections 2–4 (components of `{u < (1+η)t}`, a lemma of Hall type, a
conformal radius of length `O(d)`, induction over the levels, and the proof of
(1)) is that of J. Lewis, J. Rossi and A. Weitsman, Ark. Mat. 22 (1984) 109–119;
their Lemma A and Lemma 1 correspond to Lemmas 2 and 3 here, and their Theorem C
is the analogue of Theorem 2 with `u > 0` and the bound `cε^{−c} dist(a,∂D)`. New here are
Lemma 4 and the choice of the radii in Section 3.

**Setting (S).** `D` is a simply connected domain in `C` (possibly `C`), `u` is
subharmonic in `D`, `a ∈ D`, `t = u(a) > 0`, and `G` is the component of
`{z ∈ D : u(z) < (1+η)t}` that contains `a`. We assume `G ≠ C`.

`G` is open. It is simply connected: a simple closed polygon in `G` has its
interior in `D`, and there `u` is at most its maximum on the polygon, which is
less than `(1+η)t`; so the interior belongs to `G`. Let `φ : 𝔻 → G` be
conformal and onto, `φ(0) = a`; let `β_θ(ρ) = φ(ρe^{iθ})`, `0 ≤ ρ < 1`, and
`d = dist(a,∂G)`. By Koebe's theorem `|φ'(0)| ≤ 4d`.

**Lemma 3.** There are an absolute constant `C_1` and a measurable set
`Θ ⊂ [0,2π)`, `|Θ| ≥ 4`, such that for `θ ∈ Θ`: `t/2 ≤ u < (1+η)t` on `β_θ`;
the length of `β_θ` is at most `C_1 d`; `β_θ(ρ)` tends to a finite point
`b ∈ ∂G` as `ρ → 1`; and either `b ∈ ∂D`, or `b ∈ D` and `u(b) ≥ (1+η)t`, with
equality if `u` is continuous.

*Proof.* The first property holds outside a set of measure 1 by Lemma 2 applied
to `v = u∘φ`.

For the length let `J ≥ 1` be an integer, `D_J = D(a, 2^J d)`,
`w(z) = 1/(d + |z−a|)` and `T(θ) = ∫_{β_θ ∩ D_J} w |dz|`. The part of `β_θ` with
`ρ < 1/2` contributes at most `½·12|φ'(0)|·(1/d) ≤ 24` by the distortion
theorem. For the part with `ρ ≥ 1/2` Cauchy–Schwarz gives

    ∫∫ w(φ) 1_{D_J}(φ) |φ'| dρ dθ ≤ 2 ∫∫ w(φ) 1_{D_J}(φ) |φ'| ρ dρ dθ
        ≤ 2√π (∫_{D_J} w² dArea)^{1/2} ≤ 2√π (2π(J+1))^{1/2}.

So `∫ T dθ ≤ C√(J+1)`. If `β_θ` leaves `D_J`, then
`T(θ) ≥ ∫_0^{2^J d} dx/(d+x) ≥ J log 2`. Hence `β_θ` leaves `D_J` for a set of
`θ` of measure at most `C√(J+1)/(J log 2)`, and this is at most `1/2` for a
suitable absolute `J`. For that `J`, `T(θ) ≤ 2C√(J+1)` outside a set of measure
`1/2`. If both hold, `w ≥ 1/(2^{J+1}d)` on `β_θ`, and the length of `β_θ` is at
most `2^{J+2}C√(J+1) d =: C_1 d`.

The three exceptional sets have total measure at most 2, so what is left has
measure at least `2π − 2 > 4`. A curve of finite length has a limit `b`, and
`b ∈ ∂G` because `φ` is a homeomorphism onto `G`. If `b ∈ D` and
`u(b) < (1+η)t`, then `u < (1+η)t` in a disc about `b`; this disc meets `G`, so
`b ∈ G`, a contradiction. If `u` is continuous, then `u(b) ≤ (1+η)t` as a
limit. ∎

**Lemma 4.** In the setting (S) let `S = {z ∈ G : u(z) > t/4}`. Let
`0 < R ≤ ∞`, `A = Area(S ∩ D(0,2R))`, and for `θ ∈ Θ` let `X(θ)` be the length
of `β_θ` inside `D(0,R)`. Assume `A < ∞`. Then for all `s ≥ 0`

    |{θ ∈ Θ : X(θ) > s√A}| ≤ C_2 e^{−c_2 s²}.

If `A = 0`, then `X = 0` on `Θ`.

*Proof.* For `m ≥ 0` and `0 ≤ j < 2^m` let

    Q_{m,j} = {ρe^{iθ} : 1−2^{−m} ≤ ρ < 1−2^{−m−1}, θ ∈ I_{m,j}},
    I_{m,j} = [2πj2^{−m}, 2π(j+1)2^{−m}).

The boxes are disjoint, cover `𝔻` and have bounded hyperbolic diameter. So there
is an absolute `κ` with `|φ'(w)| ≤ κ|φ'(w')|` for `w, w'` in one box. Let `N(Q)`
be the set of points at pseudohyperbolic distance less than `1/2` from `Q`; a
point of `𝔻` lies in at most `N_0` sets `N(Q)`, `N_0` absolute.

Let `X_Q(θ)` be the length of the part of `β_θ` in `φ(Q) ∩ D(0,R)`, and let
`Y_Q` be the supremum of `X_Q(θ)` over `θ ∈ Θ ∩ I_Q` (zero if this set is
empty). We claim

    Y_Q² ≤ C · Area(S ∩ D(0,2R) ∩ φ(N(Q))).                               (3)

Assume `Y_Q > 0`. Then there is `w ∈ Q` on a radius of `Θ` with
`z = φ(w) ∈ D(0,R)`, and `u(z) ≥ t/2`. Let `q = |φ'(w)|(1−|w|²)`.

*Upper bound for `Y_Q`.* First, `X_Q(θ) ≤ κ|φ'(w)|2^{−m−1} ≤ κq`. Second, let
`w_1, w_2 ∈ Q`. Then `|1 − w̄_1w_2| ≤ (1−|w_1|²) + |w_1−w_2| ≤ 9·2^{−m}`, so
their pseudohyperbolic distance is at least `2^m|w_1−w_2|/9`. The growth
theorem for univalent functions (`|F(ζ)| ≥ |ζ|/(1+|ζ|)² ≥ |ζ|/4`), applied to
`φ` composed with a disc automorphism that sends `0` to `w_1`, gives

    |φ(w_1) − φ(w_2)| ≥ ¼ · |φ'(w_1)|2^{−m−1} · 2^m|w_1−w_2|/9 = |φ'(w_1)||w_1−w_2|/72.

So the `ρ` with `ρe^{iθ} ∈ Q` and `φ(ρe^{iθ}) ∈ D(0,R)` lie in an interval of
length at most `144R/min_Q|φ'|`, and `X_Q(θ) ≤ 144κR`. Together
`Y_Q ≤ 144κ min(q,R)`.

*Lower bound for the area.* Let `σ = min(2q/9, R)`. By the growth theorem the
image of the pseudohyperbolic disc of radius `1/2` about `w` contains
`D(z, q·½/(3/2)²) = D(z,2q/9)`. So
`D(z,σ) ⊂ φ(N(Q)) ∩ D(0,2R) ⊂ G`. If `p` is the proportion of `D(z,σ)` on which
`u > t/4`, the mean value inequality gives

    t/2 ≤ u(z) ≤ (1+η)t p + (t/4)(1−p),   so   p ≥ (1/4)/(3/4+η) ≥ 1/7.

Hence `Area(S ∩ D(z,σ)) ≥ πσ²/7`, and `Y_Q ≤ 144κ·4.5σ`. This proves (3).

Since `φ` is injective, (3) and the bounded overlap give

    Σ_Q Y_Q² ≤ C_3 A.                                                      (4)

If `A = 0` all `Y_Q` vanish and so does `X` on `Θ`. For `θ ∈ Θ` let `Y_m(θ)` be
`Y_Q` for the box `Q = Q_{m,j}` with `θ ∈ I_{m,j}`; then `X ≤ Σ_m Y_m`. Let
`p ≥ 0` be an integer. By (4) and Cauchy–Schwarz,
`Σ_{m≤p} Y_m(θ) ≤ √(p+1) √(C_3A)` for every `θ ∈ Θ`. Let
`W(θ) = Σ_m 2^m Y_m(θ)²`. Then `Σ_{m>p} Y_m ≤ (Σ_{m>p}2^{−m})^{1/2} W^{1/2} =
2^{−p/2}W^{1/2}`, and

    ∫_0^{2π} W dθ = Σ_m 2^m Σ_j 2π2^{−m} Y_{Q_{m,j}}² = 2π Σ_Q Y_Q² ≤ 2πC_3A.

So `W ≤ 2^pC_3A` outside a set of measure `2π2^{−p}`, and off this set
`X ≤ (√(p+1)+1)√(C_3A)`. As `p` is arbitrary, the lemma follows. ∎

**Corollary 5.** Let `E_Θ` denote the mean over `Θ`. In Lemma 4,
`E_Θ X ≤ C_4√A` and

    E_Θ e^{λX} ≤ exp(C_4(λ√A + λ²A))   for all λ ≥ 0.                      (5)

*Proof.* Let `A > 0` and `μ = λ√A`. The normalised measure of `{X > s√A}` is at
most `C_2e^{−c_2s²}`, so the first claim is clear and

    E_Θ e^{λX} ≤ 1 + ∫_0^∞ μe^{μs} C_2e^{−c_2s²} ds ≤ 1 + C_2√(π/c_2) μ e^{μ²/(4c_2)}.

Finally `1 + xe^y ≤ e^y(1+x) ≤ e^{x+y}` for `x, y ≥ 0`. ∎

## 3. Proof of Theorem 1

Let `u = log|f|`, continuous with values in `[−∞,∞)` and subharmonic, and
`U(r) = max_{|z|=r}u = log M(r)`. As `f` is transcendental,
`U(r)/log r → ∞`. We use the setting (S) with `D = C`; `G ≠ C` always, because
`u` is unbounded above.

**Choice of the path.** Choose `a_0` with `t_0 = u(a_0) > 0` and let
`t_i = (1+η)^i t_0`. If `a_i` with `u(a_i) = t_i` has been found, let `G_i`,
`φ_i`, `d_i`, `Θ_i`, `S_i` be the objects of Section 2 for `a = a_i`. For
`θ ∈ Θ_i` and an integer `k ≥ 0` let `X_{i,k}(θ)` be the length of the
corresponding curve inside `D(0,2^k)`, and
`A_{i,k} = Area(S_i ∩ D(0,2^{k+1}))`. We shall choose `θ_i ∈ Θ_i`; the `i`-th
piece `γ_i` of the path is the curve `β_{θ_i}` for `φ_i` with its end point,
and `a_{i+1}` is this end point. By Lemma 3, `u(a_{i+1}) = (1+η)t_i = t_{i+1}`.

Two facts hold for every choice.

(i) `S_i ⊂ {t_i/4 < u < (1+η)t_i}`. A given point lies in at most `m_0` of these
sets, `m_0` absolute. So `Σ_i A_{i,k} ≤ 4πm_0 4^k`.

(ii) `u ≥ t_i/2` on `γ_i`. So `X_{i,k} = 0` on `Θ_i` unless `t_i/2 ≤ U(2^k)`.
Let `J_k` be the set of `i` with `t_i ≤ 2U(2^k)` and `n_k` its cardinality:
`n_k ≤ 1 + log⁺(2U(2^k)/t_0)/log(1+η)`.

Let `w_k = 1/((k+1)(k+2))`, so `Σ_{k≥0} w_k = 1`, and
`λ_k = 2^{−k}√(log(k+2))`. Let

    Ψ_n = Σ_{k≥0} w_k Π_{i<n, i∈J_k} exp(λ_kX_{i,k}(θ_i) − C_4(λ_k√A_{i,k} + λ_k²A_{i,k})),   Ψ_0 = 1.

Suppose `θ_0,…,θ_{n−1}` are chosen. Then `Θ_n` and the `A_{n,k}` are determined,
and by (5) and Tonelli's theorem the mean of `Ψ_{n+1}` over `θ_n ∈ Θ_n` is at
most `Ψ_n`. So there is `θ_n ∈ Θ_n` with `Ψ_{n+1} ≤ Ψ_n`. We choose such a
`θ_n`. In this way `Ψ_n ≤ 1` for all `n`. Each term of the sum is then at most
1, and taking logarithms

    λ_k Σ_{i<n} X_{i,k}(θ_i) ≤ log(1/w_k) + C_4(λ_k Σ_{i∈J_k} √A_{i,k} + λ_k² Σ_i A_{i,k})

for all `n` and `k`. By (i) and Cauchy–Schwarz
`Σ_{i∈J_k}√A_{i,k} ≤ √(4πm_0 n_k) 2^k`. Dividing by `λ_k` and letting
`n → ∞`,

    L_k := Σ_i X_{i,k}(θ_i) ≤ C_5 2^k (√n_k + √(log(k+2))).                 (6)

**The path tends to infinity.** Every piece has finite length. On `γ_i` we have
`u ≥ t_i/2 → ∞`. So `f → ∞` along the concatenation `γ`, hence `|z| → ∞`, and
`γ` is locally rectifiable.

**Length.** Let `2^{k−1} ≤ r < 2^k`. Then `ℓ_γ(r) ≤ L_k`, `2^k ≤ 2r` and
`U(2^k) ≤ U(2r)`. As `U(r)/log r → ∞`, for large `k` we have
`log(k+2) ≤ log U(2^k)` and `n_k ≤ C log U(2^k)`. So (6) gives
`ℓ_γ(r) ≤ C r√(log U(2r))` for `r ≥ r_0(f)`, which is (2).

**Growth.** Let `ρ_i ≥ 1` be the least number with `U(ρ_i) ≥ t_{i+1}`. A point
with `|z| = ρ_i`, `u(z) ≥ t_{i+1}` is not in `G_i`; the segment from `a_i` to it
meets `∂G_i`, so `d_i ≤ |a_i| + ρ_i`. Since `U(r)/log r → ∞`,
`log ρ_i = o(t_i)`. Let `H_i = 1 + |a_0| +` the sum of the lengths of
`γ_0,…,γ_{i−1}`. Then `|a_i| ≤ H_i`, and by Lemma 3
`H_{i+1} ≤ H_i + C_1(H_i+ρ_i) ≤ (1+C_1)(H_i+ρ_i)`. The `ρ_i` do not decrease, so

    H_{i+1} ≤ (1+C_1)^{i+1}(H_0 + (i+1)ρ_i),   log H_{i+1} = O(i+1) + log ρ_i + O(1) = o(t_i).

On `γ_i` we have `|z| ≤ H_{i+1}` and `u ≥ t_i/2`. This proves (1).

If `f` has finite order, `log log M(2r) = O(log r)`. ∎

## 4. Proof of Theorem 2

Start with `a_0 = a`, `t_0 = ε`. Given `a_i ∈ D` with `t_i = u(a_i)`, apply
Section 2 (here `G_i ≠ C` since `D` has finite area). By Corollary 5 with
`R = ∞` there is `θ_i ∈ Θ_i` such that the piece `γ_i` has length at most
`C_4√(Area(S_i))`. Its end point `b` is in `∂D`, and then we stop, or it is in
`D` and `t_{i+1} := u(b) ≥ (1+η)t_i`, and we continue with `a_{i+1} = b`. Since
`t_i ≥ (1+η)^iε` and `u ≤ 1`, there are at most `n ≤ 1 + log(1/ε)/log(1+η)`
steps. As in (i) above, a point of `D` lies in at most `m_0` of the sets `S_i`.
So the total length is at most

    C_4 Σ_i √(Area(S_i)) ≤ C_4 (n Σ_i Area(S_i))^{1/2} ≤ C_4 (n m_0 Area(D))^{1/2},

and `u ≥ t_i/2 ≥ ε/2` on the path. ∎

## 5. Polynomials that are small on a spiral

For an integer `N ≥ 1` let

    S_N = {(2 + τ/N) e^{2πiτ} : 0 ≤ τ ≤ N},

an arc in `{2 ≤ |z| ≤ 3}`. Let `g` be the Green function of `Ĉ∖S_N` with pole at
infinity, `κ` the capacity of `S_N` and `γ_N = g(0)`.

`S_N` contains `2` and `−(2 + 1/(2N))`, so its diameter is at least 4 and
`1 ≤ κ ≤ 3`. As `g(z) = ∫ log|z−ζ| dμ(ζ) − log κ` with `μ` the equilibrium
measure,

    g(z) ≤ log(|z|+3) for all z,   g(z) ≥ log((|z|−3)/3) for |z| > 3.      (7)

In particular `γ_N ≤ log 3`.

**Lemma 6.** `log(1/γ_N) ≤ C N²`.

*Proof.* Let `σ` consist of the segment from `0` to `−2`, the curve
`σ(τ) = (2 + (τ+½)/N)e^{2πiτ}`, `−½ ≤ τ ≤ N`, and the real segment from
`3 + 1/(2N)` to `10`. We show that `σ` has distance at least `1/(4N)` from
`S_N`. For `z = σ(τ)` and `z' = (2+τ'/N)e^{2πiτ'} ∈ S_N` write
`τ − τ' = m + x`, `m` an integer, `|x| ≤ ½`. The moduli differ by `|m+½+x|/N`,
which is at least `1/(4N)` if `|x| ≤ ¼`. If `|x| ≥ ¼`, then
`|z − z'| ≥ 4|sin(πx)| ≥ 2`, since `|z−z'|² = (|z|−|z'|)² + 4|zz'| sin²(πx)` and
both moduli are at least 2. For a point `−x`,
`0 ≤ x ≤ 2`, a point `z' ∈ S_N` closer than `1/(4N)` has `|z'| < 2 + 1/(4N)`, so
`τ' < ¼` and `Re z' > 0`, and then `|z'+x|² ≥ |z'|² ≥ 4`, a contradiction. The
real segment is outside `D(0, 3 + 1/(2N))`.

The length of `σ` is at most `2 + 7 + (N+½)(1/N + 2π·3.5) ≤ 44N`. In a disc of
radius `1/(4N)` about a point of `σ` the function `g` is positive and harmonic,
and Harnack's inequality compares its values at the centre and at distance
`1/(8N)` with the factor 3. At most `353N²` steps lead from `10` to `0`. So
`γ_N ≥ 3^{−353N²} g(10) ≥ 3^{−353N²} log(7/3)`. ∎

**Lemma 7.** There is an absolute `C_6` such that for all integers `N, m ≥ 1`
there are a polynomial `Q` of degree `D` and a number `B ≥ 1` with
`B ≤ C_6(1+log m)N²`, `m ≤ D ≤ C_6 m(1+log m)e^{C_6N²}` and

    (a) Q(0) = 1 and |Q| ≤ 1/e on S_N;
    (b) |log|Q(z)|| ≤ 2(B|z|)^m   for |z| ≤ 1/(2B);
    (c) log|Q(z)| ≤ 3D log(|z|+3) for all z;
    (d) log|Q(z)| ≥ D log 2       for |z| ≥ 150.

*Proof.* Write `γ` for `γ_N`. Let `Φ : Ĉ∖S_N → {|w|>1}` be conformal,
`Φ(∞) = ∞`, with positive derivative at infinity; `|Φ| = e^g`. Let `Ψ` be the
inverse, `Ψ(w) = κw + O(1)`. For `d ≥ 1` let `F` be the polynomial part of the
Laurent expansion of `Φ^d` at infinity (the Faber polynomial of degree `d`). Let
`R = e^{γ/4}`, and let `Γ` be the analytic Jordan curve `{g = γ/4}`. As
`Φ^d − F` is holomorphic outside `Γ` and vanishes at infinity, Cauchy's formula
gives

    F(z) = (1/2πi)∫_Γ Φ(ζ)^d/(ζ−z) dζ              for z inside Γ,
    F(z) = Φ(z)^d + (1/2πi)∫_Γ Φ(ζ)^d/(ζ−z) dζ     for z outside Γ.

*Geometry of `Γ`.* Fix `z_0 ∈ S_N`. The function `k(ζ) = κ/(Ψ(1/ζ) − z_0)` is
univalent in `𝔻`, `k(0) = 0`, `k'(0) = 1`. Let `x = 1/R`. The growth and
distortion theorems give for `|ζ| = x`

    |Ψ(1/ζ) − z_0| = κ/|k| ≥ κ(1−x)²/x,
    |dΨ(1/ζ)/dζ| = κ|k'|/|k|² ≤ κ (1+x)^5/((1−x)³x²).

Since `γ ≤ log 3`, `R < 1.32` and `1−x ≥ γ/5`. As `z_0 ∈ S_N` was arbitrary,
`dist(Γ,S_N) ≥ cγ²`, and the length of `Γ` is at most `Cγ^{−3}`. By Harnack's
inequality in `D(0,2)`, `g(z) ≥ γ(2−|z|)/(2+|z|)`; so `g ≥ γ/3` for `|z| ≤ 1`
and `Γ` does not meet `D(0,6/5)`. By (7), `Γ ⊂ D(0,7)`. So with an absolute
`C_7`

    |F| ≤ C_7γ^{−5}e^{dγ/4} on S_N,
    |F − Φ^d| ≤ C_7γ^{−5}e^{dγ/4} for |z| ≤ 1 and for |z| ≥ 10.

Let `d` be the least integer with `d ≥ (C_8/γ) log(e/γ)`. If the absolute
constant `C_8` is large, the right side is at most `¼e^{dγ/3}` and
`|F| ≤ e^{−1}·¾e^{dγ}` on `S_N`. For `|z| ≤ 1` and for `|z| ≥ 10` we have
`g(z) ≥ γ/3` (by (7), `g ≥ log(7/3) > (log 3)/3` when `|z| ≥ 10`), so there

    F = Φ^d(1+e),   |e| ≤ ¼.                                               (8)

*The polynomial `P = F/F(0)`.* By (8), `|F(0)| ≥ ¾e^{dγ}`, so `|P| ≤ 1/e` on
`S_N`. In `D(0,1)` `P` has no zeros; let `L = log P`, `L(0) = 0`. By Harnack
`g ≤ 3γ` in `D(0,1)`, so `Re L ≤ 2dγ + log(5/3) ≤ 2dγ + 1 =: B_0`, and the
Borel–Carathéodory inequality gives `|L(z)| ≤ 4B_0|z|` for `|z| ≤ ½`. By
Lemma 6, `B_0 ≤ C(1 + log(e/γ)) ≤ CN²` and `d ≤ e^{CN²}`.

By the Bernstein–Walsh inequality and (7), `|P(z)| ≤ e^{dg(z)} ≤ (|z|+3)^d`. For
`|z| ≥ 150`, (7) and (8) give `|F(z)| ≥ ¾((|z|−3)/3)^d ≥ ¾·49^d`, and
`|F(0)| ≤ (5/4)3^d`, so `|P(z)| ≥ (3/5)(49/3)^d ≥ 8^d`.

*The polynomial `Q`.* Let `j = ⌈log(8m)⌉`, `P_1 = P^j` and
`Q = 1 − (1−P_1)^m`. Its degree is `D = mjd`. Clearly `Q(0) = 1`. On `S_N`,
`|P_1| ≤ 1/(8m)` and `|Q| ≤ (1 + 1/(8m))^m − 1 ≤ e^{1/8} − 1 < 1/e`; this is
(a). Let `B = 8jB_0`. For `|z| ≤ 1/(2B)` we have `|jL(z)| ≤ B|z|/2 ≤ ¼` and
`|1−P_1(z)| = |1−e^{jL(z)}| ≤ 2|jL(z)| ≤ B|z|`. So
`|1−Q(z)| ≤ (B|z|)^m ≤ ½`, and `|log|Q|| ≤ 2|1−Q|`; this is (b). Next
`|Q| ≤ 1 + (1+|P_1|)^m ≤ 1 + (2(|z|+3)^{jd})^m ≤ (|z|+3)^{D+m+1}`, and
`D+m+1 ≤ 3D`; this is (c). For `|z| ≥ 150` let `y = |P_1| ≥ 8^{jd} ≥ 8`. Then
`|Q| ≥ (y−1)^m − 1 ≥ (7y/8)^m − 1 ≥ (y/2)^m ≥ (8^{jd}/2)^m ≥ 4^{D}`, because
`(7y/8)^m − (y/2)^m ≥ (y/2)^m((7/4)^m − 1) ≥ 4·¾ > 1`. This implies (d). ∎

## 6. Paths that avoid the spiral

**Lemma 8.** Let `T > 0` and let `β` be a curve in `{2T ≤ |z| ≤ 3T}` from the
inner to the outer circle that does not meet `T S_N`. Then the length of `β` is
at least `4πT(N−1)`.

*Proof.* Write `β = ϱe^{iϑ}` with continuous `ϱ`, `ϑ`, and let
`J = ϑ/(2π) − N(ϱ/T − 2)`. If `J = j` is an integer at some point, let
`τ = N(ϱ/T−2) ∈ [0,N]`; then `ϑ = 2π(τ+j)` and the point is
`T(2+τ/N)e^{2πiτ} ∈ T S_N`. So `J` takes no integer value on `β`, and its total
change is less than 1. The change of `N(ϱ/T−2)` is `N`. So `ϑ` changes by more
than `2π(N−1)`, and the length is at least `2T` times this. ∎

## 7. Proof of Theorem 3

Let `Q_k` be the polynomial of Lemma 7 for `N = N_k` and `m`, with degree `D_k`
and constant `B_k`, and let

    f(z) = Π_{k≥1} Q_k(z/T_k)^{q_k},   E_k = Σ_{j≤k} 3q_jD_j,   E_0 = 0.

**(a)** Let `m = ⌊ρ⌋+1`,

    N_k = ⌊(ρ log T_k/(4C_6))^{1/2}⌋,   q_k = ⌈T_k^ρ/D_k⌉.

The `T_k ≥ 1` are chosen one after another, each sufficiently large in terms of
`ρ`, `k` and the previous ones. `C_ρ` denotes constants that depend on `ρ`.
Then

    D_k ≤ C_ρT_k^{ρ/4},  B_k ≤ C_ρ log T_k,  T_k^ρ ≤ q_kD_k ≤ 2T_k^ρ,  E_{k−1} ≤ log T_k,   (9)

and by Lemma 7(b), for `|z| ≤ T_k/(2B_k)`,

    q_k|log|Q_k(z/T_k)|| ≤ 4T_k^{ρ−m}(C_ρ log T_k)^m|z|^m.                 (10)

Since `m > ρ`, we can also have that the right side of (10) is at most `2^{−k}`
for `|z| ≤ T_{k−1}²` (`k ≥ 2`), and that this disc is in the range of (10). Then
the product converges locally uniformly (the bound of (b) comes from the same
bound for `|1−Q_k|`), `f` is entire, `f(0) = 1`, and

    Σ_{j>k} q_j|log|Q_j(z/T_j)|| ≤ 1   for |z| ≤ T_k².                     (11)

*`f` is small on the spirals.* On `T_kS_{N_k}`, by (11), Lemma 7(c),(a) and (9),

    log|f| ≤ E_{k−1} log(3T_k+3) − q_k + 1 ≤ (log T_k)log(3T_k+3) − T_k^{3ρ/4}/C_ρ + 1 < 0

for all large `k`.

*Growth.* Let `K ≥ 1`. For large `k`, by (11), Lemma 7(c) and (9),

    log M(KT_k) ≤ E_{k−1}log(KT_k+3) + 6T_k^ρ log(K+3) + 1 ≤ C_{ρ,K}T_k^ρ.   (12)

By Lemma 7(d) and (11), `log|f| ≥ q_kD_k log 2 − 1 ≥ T_k^ρ log 2 − 1` on
`|z| = 150T_k` (the factors with `j < k` have modulus at least 1 there); so the
order of `f` is at least `ρ`. For the upper bound let `T_k ≤ r ≤ T_{k+1}`,
`k ≥ 1`. The factors `j ≤ k` contribute at most
`E_k log(r+3) ≤ (log T_k + 6T_k^ρ)log(r+3)`, and those with `j > k+1` at most 1.
The factor `k+1` contributes, by (10), at most

    4r^ρ (r/T_{k+1})^{m−ρ}(C_ρ log T_{k+1})^m   if r ≤ T_{k+1}/(2B_{k+1}),

which is at most `C_ρr^ρ` when `r ≤ √T_{k+1}` and at most `C_ρr^ρ(log r)^m` when
`r ≥ √T_{k+1}`; and if `r > T_{k+1}/(2B_{k+1})`, it contributes at most
`6T_{k+1}^ρ log 4 ≤ C_ρr^ρ(log r)^ρ`. So `f` has order `ρ`.

*Paths.* Let `γ` be a path to infinity with `f → ∞` on it. There is `s_0` with
`|f(γ(s))| > 1` for `s ≥ s_0`. Let `k` be so large that `|f| < 1` on
`T_kS_{N_k}` and `|γ(s_0)| < 2T_k`. After `s_0` the path contains a curve in
`{2T_k ≤ |z| ≤ 3T_k}` from the inner to the outer circle (take the first time on
`|z| = 3T_k` and the last time before it on `|z| = 2T_k`). It does not meet
`T_kS_{N_k}`. By Lemma 8, with `r_k = 3T_k`,

    ℓ_γ(r_k) ≥ 4πT_k(N_k−1) ≥ c r_k√(ρ log r_k)

for large `k`, where `c` is absolute because `C_6` is. By (12),
`log log M(Kr_k) ≤ ρ log r_k + C_{ρ,K} ≤ 2ρ log r_k` for large `k`, which gives
the second inequality with `c/√2`.

**(b)** Let `m = 1`,

    N_k = ⌊(δ log log T_k/(4C_6))^{1/2}⌋,   q_k = ⌈(log T_k)^{1+δ/2}⌉.

Then `D_k ≤ C(log T_k)^{δ/4}`, `B_k ≤ C(1 + log log T_k)`, and we choose `T_k` so
large that `E_{k−1} ≤ (log T_k)^{δ/4}` and that (11) holds; this is possible,
because `q_kB_kT_{k−1}²/T_k → 0` as `T_k → ∞`. On `T_kS_{N_k}`

    log|f| ≤ (log T_k)^{δ/4}log(3T_k+3) − (log T_k)^{1+δ/2} + 1 < 0

for large `k`. Let `T_k ≤ r ≤ T_{k+1}`. Here
`E_k ≤ (log T_k)^{δ/4} + C(log T_k)^{1+3δ/4}`, so the factors `j ≤ k` contribute
at most `C(log r)^{2+3δ/4}`. The factor `k+1` contributes at most 1 if
`r ≤ √T_{k+1}` (by Lemma 7(b), when `T_{k+1}` is large) and at most
`3q_{k+1}D_{k+1}log 4 ≤ C(log T_{k+1})^{1+3δ/4} ≤ C(log r)^{1+3δ/4}` otherwise.
So `log M(r) = O((log r)^{2+δ})`. `f` is not a polynomial, since it has infinitely
many zeros. As in (a), with `r_k = 3T_k`,
`ℓ_γ(r_k) ≥ 4πT_k(N_k−1) ≥ c r_k√(δ log log r_k)`, and
`log log M(Kr_k) ≤ 4 log log r_k` for large `k`. ∎

## 8. Theorem 2 and Remark 2 in Wu's paper

J.-M. Wu (J. London Math. Soc. (2) 32 (1985) 497–505, Theorem 1) proved for
simply connected `D`, `0 ≤ u ≤ 1`, `u(a) = ε`, that there is a path from `a` to
`∂D` with `u > ε/4` and

    length ≤ c_1 (1 + log(1/ε)) diam D.                                    (1.1)

As `Area(D) ≤ (π/4)(diam D)²`, Theorem 2 replaces the factor `1 + log(1/ε)` by
its square root (for bounded `D`). We have not seen the paper itself. A
library card on it (plasma-ai/erdos on GitHub) reports Remark 2 as saying that in
(1.1) the factor "cannot be replaced by `(1+log(1/ε))^{1/2}` or anything smaller,
by an example in the unit square with a family of segments removed". Read word
for word this contradicts Theorem 2. The two propositions below settle what such
examples can show: slit squares do show that nothing of smaller order than the
square root is possible, and they cannot show that the square root itself fails.
The second proposition is independent of Sections 1–4.

**Proposition 9 (slit squares).** There are simply connected domains `D_N`, unit
squares with `N−1` segments removed, harmonic `u` in `D_N`, `0 < u < 1`, and
`a ∈ D_N` such that with `ε = u(a)` we have `log(1/ε) ≤ 12N²`, while every path in
`D_N` from `a` to `∂D_N` on which `u` is bounded below by a positive constant has
length at least `(N−2)²/N`. So the exponent `½` in Theorem 2 cannot be lowered.

*Proof.* Remove from `(0,1)²` the segments `x = j/N`, `1 ≤ j ≤ N−1`, with
`0 < y ≤ 1−1/N` for odd `j` and `1/N ≤ y < 1` for even `j`. Let `u` be the
harmonic measure of the right side of the square and `a = (1/(2N), 1/2)`. The
middle line of the corridor that joins `a` to `a' = (1−1/(2N), 1/2)` has length at
most `N+1` and distance `1/(2N)` from the boundary. By symmetry `u(a') ≥ 1/4`
(compare with the square of side `1/N` about `a'`). Harnack's inequality with
steps `1/(4N)` and the factor 3 gives `ε ≥ ¼·3^{−4N(N+1)−1}`, so
`log(1/ε) ≤ 12N²` for `N ≥ 3`. Every boundary point off the closed right side is
regular and `u` tends to 0 there; so a path as described ends on the right side.
It meets the lines `x = j/N`, `j = 1, …, N−1`, in this order of first passage, and
only at height `> 1−1/N` for odd and `< 1/N` for even `j`. This gives `N−2` pieces
of length at least `1−2/N`. ∎

**Proposition 10 (harmonic measure of an arc; essentially known).** Let `D` be simply connected with
finite area, `φ : 𝔻 → D` conformal, `I ⊂ ∂𝔻` an arc, and let `u` be the harmonic
measure of `I` carried to `D`. Let `u(a) = ε < ½`. Then there is a path in `D`
from `a` to a point where `u = ½`, with `u ≥ ε` on it and with length at most
`(log(1/ε) · Area(D)/π)^{1/2}`.

*Proof.* In the upper half plane with `I = (−1,1)` we can move `a` to a point `iy`,
`y > 1`, by an automorphism that fixes `±1`. There `u(iy) = (2/π) arctan(1/y)`,
and `{u = ½}` is the unit half circle. Go from `iy` down to `i`. On this
hyperbolic geodesic `u` increases, and its hyperbolic length (curvature −1) is
`h = log y = log cot(πε/2) ≤ log(1/ε)`. By A. F. Beardon and T. K. Carne (arXiv
0711.0219, Theorem 3.1, after F. R. Keogh, J. London Math. Soc. 29 (1954)
379–382) a hyperbolic geodesic segment of hyperbolic length `h` in `D` has
Euclidean length at most `(h·Area(D)/π)^{1/2}`. ∎

So this proposition is a direct consequence of a published theorem.

From the end point of this path, (1.1) with `½` in place of `ε` leads to `∂D` at a
cost of at most `c_1(1+log 2) diam D`, with `u > 1/8`. So already (1.1) and
Proposition 10 give (1.1) with the factor `(1+log(1/ε))^{1/2}` whenever `u` is the
harmonic measure of an arc, as in the slit squares of Proposition 9. The sentence
quoted above can therefore only be right in the sense "by nothing of smaller order
than the square root", which is what Proposition 9 shows; the example described
in the card seems to be of the kind of Proposition 9, for which we claim no
novelty. Whether the printed remark says this, or the card changed its meaning,
we do not know.

*Rectangles.* For `D = (0,L)×(0,1)`, `u` the harmonic measure of the right side and
`a = (½,½)`, `log(1/ε) = πL + O(1)`; the path has length about `L`, `Area(D) = L`,
and `√(Area(D) log(1/ε)) = √π L + O(1)`. So Theorem 2 has the right order for every
`L ≥ 1` here, while the bound with the diameter, `√(πL)·L`, does not.

## 9. Remarks

1. Theorem 1 gives one path for all radii. For a single radius the mean of the
   length over the good radii would suffice; the exponential estimate (5) and the
   choice of all `θ_i` against the one sum `Ψ_n` are what allow one path without
   loss, also when `M` grows slowly.
2. Open here: the exact order between `log M = O(log² r)`, where rays suffice, and
   `log M = (log r)^{2+o(1)}`, where Theorem 1 gives `r√(log log r)`. Theorem 3
   does not treat functions of infinite order. The constants are not computed.
3. Everything above is proved by hand. `check.py` only tests single steps with
   numbers (Lemma 1, the counting argument in Lemma 4 but not (3), Lemma 6,
   Lemma 8, parts (a), (b), (d) of Lemma 7 for a segment in place of the spiral,
   the slit squares and rectangles); see `README.md`.
