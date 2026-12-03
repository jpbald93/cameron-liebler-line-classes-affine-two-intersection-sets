# Blind re-derivation of the two analytic steps of Paper B — 2026-12-03

Question behind it (Josh, 2026-12-03): the three referee reports are one instrument (three LLMs), and the
proof audit was written by the system that wrote the proofs. What can be checked independently?

Two prompts were written (`prompt_blind_sign.txt`, `prompt_blind_sum.txt`) containing **only** the
definitions and the claims to be established — no part of the draft, no proof sketch, no citation to
the paper's route. Instruments: models that had not seen the draft (§4.2 of the paper says "a model of a
family different von the three reviewers").

## Outcome table

| instrument | sign prompt | sum prompt | usable? |
|---|---|---|---|
| `claude-sonnet-5-5`, effort medium, 32k | **complete derivation, all four parts** | **complete**: Part 1 by Mellin, Part 2 C2/C3; C1 flagged (spuriously) | yes |
| `grok-4.7`, effort high | Parts 1, 2(a), 2(d) correct; a correct reduction of 2(c) to a square condition, then a **declared gap** in 2(c) | — (sign prompt only) | partly: the gap claim is wrong |
| `kimi-k3`, effort low | "refutation" resting on t^(q²−1) = 1 — false | "refutation" of H(λ) with F_q-valued characters | no (negative control) |
| `deep-seek-v4-pro` (24k / 30k / 60k) | no text: the whole budget went to reasoning | same | no |
| `grok-4.7`, effort high | (took 1 305 s, 112 667 reasoning tokens) — see below | no answer | — |
| `gemini-4-argon`, thinking HIGH | no answer in the window | no answer | no |

Note on the failures: `deep-seek-v4-pro` behaves like Opus 5.5 at high effort — it spends every token on
reasoning and returns `text_tokens = 0`; `grok-4.7` needed 21 minutes and then produced a partial with
a declared gap (`gemini-4-argon` had returned nothing by the end of the window). None of the four says
anything against the paper.

## 1. The sign function (Sonnet 5.5)

Its argument, compressed:

1. For t ∈ T₀: ρ(st) = ρ(t) for s ∈ F_q*, so ε is defined on the point. And (1+ιρ)(1−ιρ) = 1+ρ²
   = 1 + t^{q²−1}/t^{q²}… written out: ρ² = t^{q²−1} = t₂/t₀, and t₀+t₁+t₂ = 0 gives 1+ρ² = −t^{q−1},
   a square in E; hence φ_E(1+ιρ) = φ_E(1−ιρ) and ε does not depend on the choice of ι.
2. Square representatives: every point of PG(T₀) has a representative Z = z² (multiply by a non-square
   of F_q if needed), with Tr(z²) = 0.
3. y′/y squares in F_q* force y′/y ∈ F_q* (the paper's (2.2)), so κ does not depend on y; and
   Tr(zw) ≠ 0 because a totally isotropic plane cannot exist in a 3-dimensional form (Witt index 1).
4. The reduction: with A = z₀+ιz₂, B = z₀−ιz₂ (Frobenius conjugates), ε(P)ε(R)·κ(P,R)
   = φ_E(2Tr(zw)·AA′), and the identity 2Tr(zw)AA′ = −κ² with κ = Aw₁ − z₁A′ makes that φ_E of a
   square, hence 1 — **pointwise, with no residual global sign**.
5. Uniqueness up to sign follows in three lines.

Verified here: the two algebraic identities at the centre of step 4, at q = 13, 25, 37 (200 random
pairs on the conic each, 0 failures), and the trace identity Tr(zw) = (AB′+BA′)/2 + z₁w₁ (0 failures).

Comparison with the paper (§3.2). The paper proves the same thing through the quartic form
G(z) = N(z+ισ²(z))Tr(τz) on the conic Tr(z²) = 0, whose four factors are tangent lines, so that φ(G) is
constant by Lemma 3.4 (Chevalley–Warning for the rational point, perfectness for the descent). That is a
correct but heavier route: the blind route needs only the two algebraic identities above. **No gap in
either; the blind route is shorter for this statement.** That is worth knowing before the paper is
frozen — the difference is presentation, not mathematics.

## 2. The quartic Legendre sum and Theorem C's sign (Sonnet 5.5)

Part 1 (H(λ) = J(χ,χ)Σ_{u²=λ}φ(1−u)): proved by comparing Mellin transforms Σ_λ ψ(λ)H(λ) with
Σ_λ ψ(λ)R(λ) for every multiplicative character ψ, via Hasse–Davenport in the generic case and
J(ε,θ) = −1, J(θ,θ̄) = −θ(−1) in the four exceptional cases; the edge cases λ = 0 and λ = 1 are checked
separately and the q = 5 table is written out. This is the same method as §3.4, executed independently.
My own check of the formula with complex characters at q = 5, 13, 17, 25, 37, 49 over **all** λ gives
0 deviations, including λ = 0 and λ = 1 (where the F_q-valued computation degenerates: in F_q the
Jacobi sum vanishes identically, since J(χ,χ) is a Gaussian integer of norm q — the paper's H is
complex-valued, and that is what "J(χ,χ)" means there).

Part 2: S_n = −(α₁ⁿ+α₂ⁿ), deg L = 2, |α_j| = √q from Riemann–Hurwitz (g = 3) and purity; S₃ by Part 1
over E with Hasse–Davenport J_E = J³; then C2 by |S₃| = 2q^{3/2} forcing α₂ = ζα₁ with ζ³ = 1, excluding
ζ = 1 because S ∉ 2ℤ[i] (a+b ≡ q ≡ 1 mod 2), so S³ = −S₃/2; and C3 because (α/J)³ is a root of unity
of modulus 1, hence S/J ∈ {±1, ±i}. **Same argument as §3.4, independently reproduced.**

C1: Sonnet claims the factor should be χ_E(r₂−r₁)³ and that "the natural u lies in E, not F_q".
Adjudicated: spurious. χ_E(d₁)³ = χ_E(d₁)^{−1}, so the two forms differ by χ_E(d₁)² = φ_E(d₁) = φ(δ);
and a direct check of all 40 irreducible cubics over F₅ gives S = −J(χ,χ)χ_E(r₂−r₁)φ_E(1+u) for **both**
square roots u of λ in every case (here φ_E(1−λ) = 1, so the two roots give the same value). The
paper's uncubed form is right.

## 3. The declared gap (grok-4.7)

grok-4.7 spent 21 minutes and 112 667 reasoning tokens on the sign prompt. It established Part 1, Part
2(a) — including that Tr(y) ≠ 0, by a nice degree argument: if y ∈ T₀ ∩ F*ZW then r = Z/W satisfies a
quadratic over F_q and lies in E, so [F_q(r):F_q] divides both 2 and 3 — and Part 2(d), and it reduced
2(c) correctly to the statement that

  (ρ(Z) − ι)(ρ(W) − ι) / (2(1 + π + π^{−q})),  π = ρ(Z)ρ(W),

is a square in E*. It then declared that this "does not go through from the given definitions and the
standard identities", with the obstruction being "the absence of a relation for ρ(Z)+ρ(W)", and said the
gap is "already present for the smallest admissible field F_{5³}".

**Adjudicated: there is no gap.** The missing relation is an identity in the two Frobenius combinations
A = z₀+ιz₂ and B = z₀−ιz₂ of a square representative Z = z² (and A′, B′ for W): with κ = Aw₁ − z₁A′,

  2Tr(zw)·A·A′ = −κ²,

which is exactly the square that grok could not find (and it is what Sonnet's step 4 uses). I checked the
identity numerically at q = 13, 25, 37 — 200 random pairs on the conic each, 0 failures — and the
conclusion ε(P)ε(R) = κ(P,R) holds at every pair of PG(T₀) at q = 13 (182 pairs) and q = 25 (650 pairs),
computed independently of both derivations (`checks/sign_function_check.py`). grok's own note that the
identity "has been checked directly for several pairs" is consistent with that; its claim that no proof
is available is a failure of its search, not a property of the statement.

## 4. The negative control (kimi-k3)

kimi-k3 "refuted" Part 1 with the assertion ρ(t)² = t^{q²−1} = 1, i.e. that q²−1 divides q³−1. It does
not (q²−1 = (q−1)(q+1), q³−1 = (q−1)(q²+q+1)). At q = 13 the computed ε takes both signs on PG(T₀)
(7/7), so ρ ≠ ±1 — the assertion is false in the very first line. Its sum-prompt "refutation" is of the
same kind: it computes J(χ,χ) in F_q, where it is 0 by construction, and compares it with a different
Jacobi sum. Recorded as an instrument failure, not as a finding about the paper.

## 5. What this adds, and what it does not

* It is a second, independent derivation of the step the paper calls its deepest (the identification of
  ε with κ), and of the quartic Legendre sum — by a model that never saw the draft.
* It does **not** touch the Salié evaluation, the conic/tangent-line lemmas as used for Theorem B, the
  Weil input, the Klein correspondence or Theorem D; and it is not a referee.
* It suggests one presentational simplification for §3.2 (the G-form route can be replaced by the
  two-line identity 2Tr(zw)AA′ = −κ²), which is Josh's call, not a defect.
