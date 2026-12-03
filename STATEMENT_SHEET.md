# Paper B — statement sheet

Per numbered statement: whether it is formalised **in full**, in a **narrower** form, or **not at all**
in the Lean development at pin `b7adb24` (Lean 4.33.1, Mathlib `0df444a360`). "In full" means the
paper's statement itself, with its hypotheses, as a theorem in `PaperB/`; "narrower" means a fragment of
it, named below. Model: `AFM/PaperA/STATEMENT_SHEET.md`.

The development is 206 lines: 7 definitions and 12 theorems, all on
`[propext, Classical.choice, Quot.sound]`, no `sorry`.

| # | statement (paper) | Lean | level | note |
|---|---|---|---|---|
| 2.1 | Lemma: Salié sum over K | — | **not at all** | needs additive characters and Gauss sums of a finite field |
| 2.3 | Lemma: Fourier/tight-set criterion | — | **not at all** | the criterion itself is not formalised; `tight_values` and `mean_of_tight` formalise only arithmetic it produces |
| 2.4 | **Theorem A** — M_A is (q²−1)/2-tight for all q ≡ 1 (mod 4) | `assembly`, `ind4_eq`, `size_div`, `two_x`, `mean_consistency` | **narrower** | the final arithmetic of the proof: (q³−q²+1)/2 + 2q³Re(cu) = −x + q³[v∈D], the indicator identity 1_A(u) = 1/2 + 2Re(cu), the size \|M_A\| = x(q²+q+1), and the identity fixing x. The tightness itself and every analytic input are **not** formalised |
| 2.5 | **Theorem B** — affine two-intersection sets, p ≡ 3 (mod 4); none for p ≡ 1 (mod 4) | — | **not at all** | depends on Theorem C and an incidence count |
| 2.6 | **Theorem C** — exact value of Σ_t χ(f(t)) | — | **not at all** | L-functions of y⁴ = f(x), Riemann–Hurwitz, Riemann hypothesis for curves |
| 2.7 | **Theorem D** — line counts through affine points, Rodgers construction | — | **not at all** | needs the Klein correspondence in coordinates and Theorem C |
| 2.8 | Proposition: Rodgers gives exactly the sets of Theorem B | — | **not at all** | depends on Theorem D |
| 3.1 | Lemma: the conic C_{Z₀} | — | **not at all** | Gram determinants of the trace form |
| 3.2 | Lemma: κ is a well-defined cocycle | — | **not at all** | needs 3.1 |
| 3.3 | Lemma: ε is well defined; (ιρ)² = 1 + t^{q−1}; 1 ± ιρ ≠ 0; F*-invariance | `trace_zero_pow`, `iotarho_sq`, `one_add_ne_zero` | **narrower** | the algebraic identities are proved in an arbitrary field from t + t^q + t^{q²} = 0. Not formalised: that the hypothesis holds for t ∈ ker Tr in E = F_{q³}, and the F*-invariance (st)^{(q²−1)/2} = t^{(q²−1)/2} |
| 3.4 | Lemma: tangent lines | — | **not at all** | binary forms, Chevalley–Warning |
| 3.5 | Proposition: ε(P)ε(R) = κ(P,R) | — | **not at all** | the deepest step; needs 3.4 and the quartic form G |
| 3.6 | Lemma: quartic Legendre sums H(λ) | — | **not at all** | Mellin transforms over a finite field |
| 3.7 | Proposition: Weil's theorem for S_n | — | **not at all** | L-functions of curves |
| 3.8 | Lemma: S₃ = 2φ_E(1+u)χ_E(r₂−r₁)J(χ,χ)³ | — | **not at all** | as 2.6 |
| 3.9 | Theorem: every line of Π meets K_S in (q+s)/2 points | — | **not at all** | depends on Theorem C |
| 3.10 | Corollary: no K_S of the type for p ≡ 1 (mod 4) | — | **not at all** | Gaussian factorisation |
| 3.11 | Lemma: the Klein map is a bijection, lines meet ⇔ orthogonal | — | **not at all** | needs ∧²(E ⊕ F) and the Plücker map |

## The twelve Lean theorems, and what each is


| declaration | statement | paper link |
|---|---|---|
| `ind4_eq` | 1_A(u) = 1/2 + 2Re(cu) for the four fourth roots of unity and every adjacent pair A | the expansion step of Theorem A (§3.3) |
| `assembly` | (q³−q²+1)/2 + 2q³Re(cu) = −x + q³[v∈D] | the last line of Theorem A's proof |
| `two_x` | 2x = q² − 1 | definition of the parameter |
| `size_div` | \|D\|/(q−1) = x(q²+q+1), i.e. \|M_A\| = x(q²+q+1) | the "Size" paragraph of Theorem A |
| `mean_consistency` | (q²+1)(q+1) + q² = 1 + q(q+1)² | §2.3: the identity that fixes the parameter |
| `card_Q` | \|Q⁺(5,q)\| = (q²+1)(q²+q+1) | ambient count |
| `axis_transform` | 1 − q² = −2x | the X₀Y₀ = 0 case of Theorem A |
| `tight_values` | the two tightness targets differ by q² | definition of tightness |
| `mean_of_tight` | the two values average to the incidence mean at density x/(q²+1) | §2.3 |
| `trace_zero_pow` | t + t^q + t^{q²} = 0, t ≠ 0 ⟹ 1 + t^{q−1} + t^{q²−1} = 0 | Lemma 3.3 |
| `iotarho_sq` | (ιρ)² = 1 + t^{q−1} for ι² = −1, ρ² = t^{q²−1} | Lemma 3.3 |
| `one_add_ne_zero` | 1 ± ιρ ≠ 0 | Lemma 3.3 |

**Summary count.** Numbered statements in the paper: 18 (four theorems, three propositions, one corollary, ten
lemmas). Formalised in full: **0**. Formalised in a narrower form: **2** (Theorem A = 2.4, Lemma 3.3).
Not formalised: **16**. The twelve Lean theorems are the arithmetic that these two narrower entries
consume, plus the parameter bookkeeping of §2.3.

This is the honest shape of the development, and §4.3, §4.4 and §6 of the paper say the same thing: what
the kernel checked is the arithmetic skeleton, not the analytic core.
