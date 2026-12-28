# Notes on problem 1115

## Route
1. Prior work first (list below). The printed yes/no question has the answer no since 1979/1980. The problem also asks
   for a path with `ℓ(r)` as small as possible and for an estimate in terms of `M(r)`; no bound of the order found here,
   and no lower bound better than "not O(r)", was found in any source.
2. Upper bound. First version: one step per level of `log|f|`, length of a radius of the component against its area
   (Cauchy–Schwarz). With all levels this gives `r√(log log M)` for one radius `r`. To have one path for all radii the
   mean is not enough; the box estimate (Lemma 4) gives a Gaussian tail, and all choices are made against one sum
   over dyadic discs.
3. Lower bound. The published examples (Gol'dberg–Eremenko: Runge's theorem; Toppila: Taylor polynomials of an entire
   function small on an infinite spiral) give no degree. Faber polynomials and a Harnack chain for
   the Green function of the spiral give degree `e^{O(N²)}`, which matches the upper bound.
4. A remark in Wu (1985), as reported in a library card, contradicts Theorem 2 when read word for word. Section 8 of
   `PROOF.md` settles what slit squares can show, with a second proof for harmonic measures that does not use
   Sections 1–4.
5. Sections 1–7 of the proof were reread line by line twice after writing, Sections 0 and 8 once. Found and corrected: a garbled inequality in Lemma 6, and a
   miscount in the wording of Lemma 3 ("two" exceptional sets, there are three; the number 2 for the total measure was right).

## Sources and how they were read
- Gol'dberg, Eremenko, Math. USSR Sb. 37 (1980) 509–533: §1 with the proof of Theorem 1 (spirals
  `2 ≤ r ≤ 3, θ = 2πk(r−2)`, Runge's theorem, products), from the page of the second author.
- Toppila, Ann. Acad. Sci. Fenn. 5 (1980) 13–15: read whole. Toppila, same journal 9 (1984) 79–87: introduction and
  end. Its Theorem 3 (`liminf ℓ(r)/r = 1` when `log M` is at most a power of `log r`) does not conflict with ours: our
  lower bound is for a sequence of radii.
- Hayman, Lingham, arXiv 1809.07200: Problems and Updates 2.7 and 2.41. The 1977 bound (Zhang
  Guanghou, printed there and in Toppila 1984 as Chang Kuan-heo; same title, volume and pages as reference 12 of Lewis,
  Rossi and Weitsman) is quoted from there; the paper itself was **not seen**.
- Wu, J. London Math. Soc. (2) 32 (1985) 497–505: **not seen**. Theorem 1 and Remark 2 are taken from the library card in
  plasma-ai/erdos (statement and remarks read there from page images, proof not checked there).
- Lewis, Rossi, Weitsman, Ark. Mat. 22 (1984) 109–119: read whole (after the review). Lemma A, Lemma 1, the induction, the
  proof of (1.2) and Theorem C there are the scheme of Sections 2–4 here.
- Beardon, Carne, arXiv 0711.0219: introduction and Section 3 read. Theorem 3.1 contains Proposition 10.
- Rossi 1984; Rossi, Weitsman 1985: reviews and quotations only.
- Zhang Guanghou, Sci. Sinica 22 (1979) 991–999: **not seen**, no review or abstract found, only title and the
  keywords "proximate order", "entire function of order ρ".
- Book of the same author, Transl. Math. Monographs 122 (1993): **not seen**. According to the review of this text its
  table of contents has a section "An estimate on the length of the asymptotic path of an entire function", probably in
  Chapter 4, "The asymptotic value theory" (chapter title confirmed in Crossref).
- A. Henriksson, Zenodo record titled "514" (10.5281/zenodo.24968927): opened and read. `ℓ(r) = O(r√(log M(16r)))` with
  growth faster than every power on the path. Weaker by a logarithm inside the root; no lower bound.
- Repositories Svyable/erdos-1115 and Svyable/erdos-514 (S. Benson): all research notes on length read, state of 24 and
  23 December 2026. Best bound there: `o(r√(log r·log M)(log log r)^{1/2+ε})`; the notes say that the optimal order is
  not determined. `ShortAscentAnnularArea.md` uses area and Cauchy–Schwarz for one step, `HolomorphicHall.md` has a lemma
  of Hall type.
- R. Kielhorn, Zenodo 10.5281/zenodo.21951879 (problem 514): abstract only; `O(M^δ)` from Wu's theorem.
- P. Chojecki (2026), from its library card; Y. Oriike (2026), only as mentioned in Kielhorn's abstract: same bound.
- Zenodo "Paper 514" (10.5281/zenodo.15329932): course paper, not related.

## Submissions of others
The generated list of counted submissions has no entry for 1115, nor for the related 514, 515, 225, 227 (looked up on
28 December 2026, before the work and again before the end); the register says "open for partials, 0 counted"; there is no
working report for 1115. So there is no submission that could contain the result.

## Searches
- GitHub, short names: eremenko goldberg; eremenko asymptotic; goldberg asymptotic curve; goldberg eremenko; toppila
  entire; rossi weitsman; lewis rossi; wu subharmonic; chang asymptotic; zhang asymptotic path; hayman lingham; hayman
  asymptotic path; hayman problem 2.41; asymptotic path length; asymptotic curve entire; path length entire function;
  subharmonic path; halls lemma harmonic measure; path length question; erdos 1115; erdos 514.
- GitHub, code and trees for 1115: Lean copies of the counterexample or of statements (zifanersuotang, lean4human,
  formal-conjectures, plby/lean-proofs, rjwalters/lean-genius, lefttosolve2, oneski, ryantuck), an editorial page
  (grandchallenge). None has an estimate of the length beyond `O(M^ε)`. Index of xiao-qiu-qiu/lean4-open-problems: nothing.
- DataCite and Zenodo: asymptotic curve/path with entire, length, subharmonic; Hall's lemma; Iversen; rectifiable path;
  maximum modulus and path length; "log log" and maximum modulus; Erdős 514; all records with 1115 in the title (36); records
  whose title is only a number for 1115, 514, 515. Found: the records listed above.
- zbMATH (open interface) and Crossref: the papers of Wu, Rossi, Weitsman, Toppila, Zhang; "asymptotic path" with length;
  Hall's lemma with length. OpenAlex did not answer (429).
- Web: ten searches on the bound with `log log M`, Hall's lemma with a square root, Wu's remark, Rossi 1984, the 1979
  paper of Zhang. Nothing of this kind.

## Doubts
1. The 1979 paper of Zhang and the section of the 1993 book. They may overlap with Theorem 1 and should be looked at in a
   library before anyone relies on the novelty of the upper bound. The keywords suggest a bound with a proximate order, of the type `r^{1+ρ(r)/2}`, that is,
   without the second logarithm; this is a guess.
2. Wu's Remark 2, see Section 8 of `PROOF.md`; the printed page should be looked at.
3. Steps where an error would do most harm: (3) in Lemma 4 (length in a box against area, uniform up to the boundary),
   the induction with `Ψ_n` in Section 3, and the estimate of the Faber polynomials near `Γ` in Lemma 7.
4. The numerical tests cover single steps only. No test runs the whole construction for a given `f`.

## Review before publication (28 December 2026)
The files were refereed by another AI agent, which worked from the text only. No human was involved.
- Checked: every numbered statement rederived by hand; Theorems 1, 2, 3 and Propositions 9 and 10 found correct, no gap.
  Theorem 2 tested on about 80,000 random simply connected grid domains (largest quotient 0.495), the length estimate of
  Lemma 4 on 1040 discs over 80 conformal maps, the Faber estimate (8) for arcs with a gap. The programs were broken in six
  ways and each time the expected test failed.
- Corrected: the credits. The scheme of Sections 2–4 is that of Lewis, Rossi and Weitsman; the spirals and products are those
  of Gol'dberg–Eremenko and Toppila; Chang Kuan-heo and Zhang Guanghou are one person; Proposition 10 follows from a theorem
  of Beardon and Carne (after Keogh), which replaces our proof and improves the constant from 51 to `π^{−1/2}`. The text now
  says that the 1979 paper and the 1993 book section were not obtained and may overlap with Theorem 1, that the sharpness is
  along a sequence of radii, and that functions of infinite order are not treated by Theorem 3.
- One proposed sentence was changed: the review said that both papers find the polynomials by Runge's theorem. This is so in
  Gol'dberg–Eremenko; Toppila takes Taylor polynomials of an entire function that is small on an infinite spiral.
- Programs: the slit domains are now tested with `u ≥ ε/2`, as stated in Theorem 2 (before: `ε/4`); controls added for
  Proposition 9, Lemma 6 and Lemma 7 (a), (d); the header no longer says that every test has a control.
- Not tested by any program: Lemmas 2 and 3, (3) and (4), the choice against `Ψ_n`, Lemma 7 (c), the Faber estimates near a
  real spiral, Proposition 10, Theorem 3 as a whole.
