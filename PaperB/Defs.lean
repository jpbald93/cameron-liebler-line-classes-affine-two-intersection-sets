import Mathlib

/-!
# Paper B — the parameter `(q^2-1)/2` and the fourth-root-of-unity bookkeeping

This file formalises the arithmetic skeleton of Theorem A of Paper B: the Cameron–Liebler
parameter, the four values of the quartic character, and the identity

  `1_A(u) = 1/2 + 2 * Re (c * u)`,  `c = (1 - i) * i^{-j} / 4`,

for `A = {i^j, i^{j+1}}` a pair of cyclically adjacent fourth roots of unity.  That identity is
what turns the Fourier transform `D̂(v) = (q^3-q^2+1)/2 + 2 q^3 Re(c u_v)` into
`-x + q^3 [v ∈ D]` with `x = (q^2-1)/2`.

Gaussian rationals are represented as pairs `(a, b)` meaning `a + b i`; only `Re` and products of
the four units are ever needed, so a pair representation keeps the proofs elementary.
-/

namespace PaperB

/-- The Cameron–Liebler parameter `x = (q^2 - 1)/2`, over `ℚ`. -/
def xParam (q : ℕ) : ℚ := ((q : ℚ) ^ 2 - 1) / 2

/-- A Gaussian rational `a + b i`, as a pair. -/
abbrev Gauss := ℚ × ℚ

/-- Multiplication of Gaussian rationals. -/
def gmul (z w : Gauss) : Gauss := (z.1 * w.1 - z.2 * w.2, z.1 * w.2 + z.2 * w.1)

/-- Real part. -/
def gre (z : Gauss) : ℚ := z.1

/-- Complex conjugation. -/
def gconj (z : Gauss) : Gauss := (z.1, -z.2)

/-- The four fourth roots of unity, indexed by `Fin 4`. -/
def u4 (k : Fin 4) : Gauss :=
  match (k : ℕ) with
  | 0 => (1, 0)
  | 1 => (0, 1)
  | 2 => (-1, 0)
  | _ => (0, -1)

/-- `c_j = (1 - i) i^{-j} / 4`, as a Gaussian rational (fourth-root factors are units). -/
def c4 (j : Fin 4) : Gauss :=
  let v := gmul (1, -1) (gconj (u4 j))
  (v.1 / 4, v.2 / 4)

/-- The indicator of the adjacent pair `A = {i^j, i^{j+1}}`, written out so that it computes. -/
def ind4 (j k : Fin 4) : ℚ :=
  if (k : ℕ) = (j : ℕ) ∨ (k : ℕ) = ((j : ℕ) + 1) % 4 then 1 else 0

/-- **The indicator identity of Theorem A.**  For every adjacent pair of fourth roots of unity,
`1_A(u) = 1/2 + 2 Re(c u)`.  A finite check over the sixteen pairs. -/
theorem ind4_eq (j k : Fin 4) :
    ind4 j k = 1 / 2 + 2 * gre (gmul (c4 j) (u4 k)) := by
  fin_cases j <;> fin_cases k <;> norm_num [ind4, c4, u4, gmul, gre, gconj]

/-- **The assembly identity of Theorem A.**  For a non-zero singular vector `v` with
`u_v = χ_E(Y/X) ε(⟨XY⟩)`, the transform produced by the proof,
`(q^3 - q^2 + 1)/2 + 2 q^3 Re(c u_v)`, equals `-x + q^3 [v ∈ D]`.

The analytic input — that the transform *is* `(q^3-q^2+1)/2 + 2q^3 Re(c u_v)` — is the expansion
of Theorem A and is not formalised here. -/
theorem assembly (q : ℕ) (j k : Fin 4) :
    ((q : ℚ) ^ 3 - (q : ℚ) ^ 2 + 1) / 2 + 2 * (q : ℚ) ^ 3 * gre (gmul (c4 j) (u4 k))
      = -xParam q + (q : ℚ) ^ 3 * ind4 j k := by
  rw [ind4_eq j k]
  unfold xParam
  ring

/-- The parameter is half of `q^2 - 1`: `2x = q^2 - 1`. -/
theorem two_x (q : ℕ) : 2 * xParam q = (q : ℚ) ^ 2 - 1 := by
  unfold xParam; ring

/-- The size count: `|D| = (q^3-1)(q^2-1)/2` divided by `q-1` is `x(q^2+q+1)`, i.e.
`|M_A| = x(q^2+q+1)`. -/
theorem size_div (q : ℕ) (hq : 1 < q) :
    ((q : ℚ) ^ 3 - 1) * ((q : ℚ) ^ 2 - 1) / 2 / ((q : ℚ) - 1)
      = xParam q * ((q : ℚ) ^ 2 + q + 1) := by
  have h : (q : ℚ) - 1 ≠ 0 := by
    have : (1 : ℚ) < q := by exact_mod_cast hq
    linarith
  have h2 : ((q : ℚ) ^ 3 - 1) = ((q : ℚ) - 1) * ((q : ℚ) ^ 2 + q + 1) := by ring
  unfold xParam
  rw [h2]
  field_simp

/-- The tangent section of `Q^+(5,q)` has `1 + q(q+1)^2` points, and the two tightness values
average to it under the density `x/(q^2+1)`: this is the arithmetic statement that `x` is the
density forced by the geometry, `(q^2+1)(q+1) + q^2 = 1 + q(q+1)^2`. -/
theorem mean_consistency (q : ℕ) :
    ((q : ℚ) ^ 2 + 1) * ((q : ℚ) + 1) + (q : ℚ) ^ 2 = 1 + (q : ℚ) * ((q : ℚ) + 1) ^ 2 := by
  ring

end PaperB
