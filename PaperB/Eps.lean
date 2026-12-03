import Mathlib

/-!
# Paper B — Lemma 3.4: the algebra of the sign function

`E = F_{q^3}`, `q` odd, `T₀ = ker Tr`, `t ∈ T₀ \ {0}`, `ρ = t^{(q^2-1)/2}` and `ι² = -1`.
The paper proves

* `1 + t^{q-1} + t^{q^2-1} = 0`,
* `(ι ρ)^2 = -t^{q^2-1} = 1 + t^{q-1}`,
* `1 ± ι ρ ≠ 0`.

Nothing here uses that `E` is a cubic extension: the proof only uses `t + t^q + t^{q^2} = 0` and
`t ≠ 0`.  So the lemma is stated for an arbitrary field of odd characteristic, with `q` the
cardinality of the base field (the exponent), exactly as the paper's proof reads.
-/

namespace PaperB

variable {K : Type*} [Field K]

/-- **Lemma 3.4, first identity.**  If `t ≠ 0` and `t + t^q + t^{q^2} = 0`, then
`1 + t^{q-1} + t^{q^2-1} = 0`. -/
theorem trace_zero_pow (q : ℕ) (hq : 1 ≤ q) {t : K} (ht : t ≠ 0)
    (h : t + t ^ q + t ^ (q * q) = 0) :
    1 + t ^ (q - 1) + t ^ (q * q - 1) = 0 := by
  have hq' : q - 1 + 1 = q := Nat.succ_pred_eq_of_pos hq
  have hqq : q * q - 1 + 1 = q * q := Nat.succ_pred_eq_of_pos (Nat.mul_pos (by omega) (by omega))
  have key : t * (1 + t ^ (q - 1) + t ^ (q * q - 1)) = 0 := by
    rw [mul_add, mul_add, mul_one, ← pow_succ', ← pow_succ', hq', hqq]
    exact h
  exact (mul_eq_zero.mp key).resolve_left ht

/-- **Lemma 3.4, the square.**  With `ι² = -1` and `ρ² = t^{q^2-1}`,
`(ι ρ)^2 = 1 + t^{q-1}`. -/
theorem iotarho_sq (q : ℕ) (hq : 1 ≤ q) {t ι ρ : K} (ht : t ≠ 0)
    (h : t + t ^ q + t ^ (q * q) = 0) (hi : ι ^ 2 = -1) (hrho : ρ ^ 2 = t ^ (q * q - 1)) :
    (ι * ρ) ^ 2 = 1 + t ^ (q - 1) := by
  have hsum := trace_zero_pow q hq ht h
  calc (ι * ρ) ^ 2 = ι ^ 2 * ρ ^ 2 := by ring
    _ = - t ^ (q * q - 1) := by rw [hi, hrho]; ring
    _ = 1 + t ^ (q - 1) := by linear_combination -hsum

/-- **Lemma 3.4, non-vanishing.**  `1 + ι ρ ≠ 0` and `1 - ι ρ ≠ 0`. -/
theorem one_add_ne_zero (q : ℕ) (hq : 1 < q) {t ι ρ : K} (ht : t ≠ 0)
    (h : t + t ^ q + t ^ (q * q) = 0) (hi : ι ^ 2 = -1) (hrho : ρ ^ 2 = t ^ (q * q - 1)) :
    1 + ι * ρ ≠ 0 ∧ 1 - ι * ρ ≠ 0 := by
  have hs := iotarho_sq (q := q) (Nat.le_of_lt hq) ht h hi hrho
  have hq1 : 0 < q - 1 := Nat.sub_pos_of_lt hq
  have htq : t ^ (q - 1) ≠ 0 := pow_ne_zero _ ht
  constructor
  · intro h0
    have h1 : ι * ρ = -1 := by linear_combination h0
    have h2 : (ι * ρ) ^ 2 = 1 := by rw [h1]; ring
    rw [hs] at h2
    have h3 : (1 : K) + t ^ (q - 1) = 1 + 0 := by simpa using h2
    have : t ^ (q - 1) = 0 := add_left_cancel h3
    exact htq this
  · intro h0
    have h1 : ι * ρ = 1 := by linear_combination -h0
    have h2 : (ι * ρ) ^ 2 = 1 := by rw [h1]; ring
    rw [hs] at h2
    have h3 : (1 : K) + t ^ (q - 1) = 1 + 0 := by simpa using h2
    have : t ^ (q - 1) = 0 := add_left_cancel h3
    exact htq this

end PaperB
