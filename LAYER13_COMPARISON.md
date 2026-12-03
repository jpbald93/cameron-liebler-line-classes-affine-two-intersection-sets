# Layer 13 — blind re-statement, and the comparison (Layer 14 in the same pass)

Scope: the two prose statements of Paper B that have Lean counterparts — Lemma 3.3 and the final
identity of Theorem A. The other fifteen numbered results have no formalisation, so there is nothing to
compare against; `STATEMENT_SHEET.md` records that.

**Blind instrument.** Astra (`gpt-6.2-astra`, effort high) was given only the two prose passages, with
every trace of the development removed: no file names, no declaration names, no Lean, no pin. It was
asked to write a Lean 4 statement for each, `sorry` allowed. Prompt: `reviews/prompt_layer13.txt`.
Output: `reviews/LAYER13_BLIND.md`.

**Development.** `PaperB/Eps.lean` (`trace_zero_pow`, `iotarho_sq`, `one_add_ne_zero`) and
`PaperB/Defs.lean` (`ind4_eq`, `assembly`), pin `b7adb24`.

| row | prose claim | blind statement | development | verdict |
|---|---|---|---|---|
| 1 | Lemma 3.3, first identity: `1 + t^{q−1} + t^{q²−1} = 0` for `t ∈ ker Tr \ {0}` | `lemma_3_4` assumes `E/K` a finite field extension with `finrank = 3`, `Fintype.card K = q`, `Odd q`, `Algebra.trace K E t = 0`, `t ≠ 0`, and concludes `1 + t^(q-1) + t^(q^2-1) = 0` | `trace_zero_pow : t + t^q + t^(q*q) = 0 → 1 + t^(q-1) + t^(q*q-1) = 0` in an arbitrary field, `q ≥ 1` | **equivalent modulo the trace hypothesis.** The blind version takes `Tr(t) = 0` as a hypothesis in the algebra/trace language; the development takes its explicit form `t + t^q + t^{q²} = 0`. For `q = |K|` and `E/K` of degree 3 these are the same hypothesis; the development is the more general statement, the blind one is the closer transcription. |
| 2 | Lemma 3.3, the square: `(ιρ)² = −t^{q²−1} = 1 + t^{q−1}` for `ι² = −1` | same `lemma_3_4`, second conjunct: `∀ ι : K, ι^2 = -1 → (algebraMap K E ι * ρ)^2 = -(t^(q^2-1)) ∧ -(t^(q^2-1)) = 1 + t^(q-1)` | `iotarho_sq : ι^2 = -1 → ρ^2 = t^(q*q-1) → (ι*ρ)^2 = 1 + t^(q-1)` | **equivalent.** The blind statement carries `ρ` as a `let`-definition `t^((q^2-1)/2)`; the development takes `ρ^2 = t^(q²−1)` as a hypothesis, which is weaker (it does not require `ρ` to be that specific power) — a deliberate narrowing, since only the square is used. |
| 3 | Lemma 3.3, non-vanishing `1 ± ιρ ≠ 0` | same conjunct, third and fourth | `one_add_ne_zero` | **identical.** |
| 4 | Lemma 3.3, `F*`-invariance `(st)^{(q²−1)/2} = t^{(q²−1)/2}` | same conjunct, last: `∀ s : K, s ≠ 0 → (algebraMap K E s * t)^((q^2-1)/2) = ρ` | **not formalised** | **difference, recorded.** The blind statement contains the invariance; the development does not. This is one of the two gaps `STATEMENT_SHEET.md` names for Lemma 3.3. |
| 5 | End of Theorem A: `(q³−q²+1)/2 + 2q³Re(cu) = −x + q³·1_A(u)` for every fourth root of unity `u` | `theorem_A_fourth_root_identity` over `ℂ`, with `A = {I^j, I^{j+1}}`, `c = (1−I)I^{−j}/4`, `∀ u, u^4 = 1` | `assembly` over `ℚ × ℚ` with `u4 : Fin 4 → Gauss` and `ind4 : Fin 4 → Fin 4 → ℚ` | **equivalent, different encoding.** The blind version states it over `ℂ` with a `Set.indicator` and an integer `j`; the development states it over Gaussian rationals with the four units indexed by `Fin 4`. `u^4 = 1` in `ℂ` has exactly the four values `u4` enumerates, so the two statements say the same thing; neither is stronger. |

**Outcome.** Four of the five rows are the same statement or a deliberate narrowing; one row (the
`F*`-invariance) is a genuine difference, and it is already recorded in the statement sheet and in §4.3
of the paper ("Not formalised: … the F*-invariance"). No row shows the development proving something the
prose does not say.

**What this layer does not cover.** The seventeen numbered results of the paper as a whole. Layer 13's
premise is a formalisation to compare with; fifteen of the results have none. A full layer 13 needs the
analytic core formalised, which this paper does not attempt.
