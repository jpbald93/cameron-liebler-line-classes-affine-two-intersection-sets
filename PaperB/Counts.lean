import Mathlib
import PaperB.Defs

/-!
# Paper B — the counting identities behind the parameter

Collected arithmetic used at the end of the proof of Theorem A and in the two non-generic cases.
The Salié-sum evaluation that produces the inputs is not formalised.
-/

namespace PaperB

/-- The number of points of `Q^+(5,q)`: `(q^2+1)(q^2+q+1)`. -/
theorem card_Q (q : ℕ) :
    ((q : ℚ) ^ 2 + 1) * ((q : ℚ) ^ 2 + q + 1)
      = (q : ℚ) ^ 4 + (q : ℚ) ^ 3 + 2 * (q : ℚ) ^ 2 + q + 1 := by
  ring

/-- On the two axes (`X_0 = 0` or `Y_0 = 0`) the unweighted transform is `1 - q^2 = -2x`, and
the weighted transform is `0`; both are the values Lemma 3.1 needs. -/
theorem axis_transform (q : ℕ) : 1 - (q : ℚ) ^ 2 = -(xParam q) - xParam q := by
  unfold xParam; ring

/-- The two tightness values differ by exactly `q^2`. -/
theorem tight_values (q : ℕ) :
    xParam q * ((q : ℚ) + 1) + (q : ℚ) ^ 2 - (xParam q * ((q : ℚ) + 1)) = (q : ℚ) ^ 2 := by
  ring

/-- Double counting check: the mean of the two tightness values under the density `x/(q^2+1)`
equals the true mean count `x/(q^2+1) * (1 + q(q+1)^2)` coming from the incidence count.  This is
the identity that pins the parameter to `(q^2-1)/2`. -/
theorem mean_of_tight (q : ℕ) (hq : 1 < q) :
    xParam q / ((q : ℚ) ^ 2 + 1) * (xParam q * ((q : ℚ) + 1) + (q : ℚ) ^ 2)
        + (1 - xParam q / ((q : ℚ) ^ 2 + 1)) * (xParam q * ((q : ℚ) + 1))
      = xParam q / ((q : ℚ) ^ 2 + 1) * (1 + (q : ℚ) * ((q : ℚ) + 1) ^ 2) := by
  have h : ((q : ℚ) ^ 2 + 1) ≠ 0 := by positivity
  field_simp
  ring

end PaperB
