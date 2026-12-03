# Paper B — review triage (Stage 1)

Three referee reports on the draft of 2026-12-03, dispatched through the proxy with `stream: true`:
Astra (`gpt-6.2-astra`, effort high), Neon (`gemini-4-neon`, thinking LOW), Opus (`claude-opus-5-5`).
Reports: `reviews/REVIEW_ASTRA.md`, `reviews/REVIEW_NEON.md`, `reviews/REVIEW_OPUS.md`.

**Verdicts.** Astra: *major revision*, no blocker — "I find no blocker in the construction for
q ≡ 1 (mod 12), the cubic-sum evaluation, the two directions of B, or the Rodgers correspondence on the
intended affine domain." Neon: *minor revision*, all seventeen numbered statements "complete and
correct". Opus: see `REVIEW_OPUS.md` (dispatched three times; the model spent its whole output budget
on reasoning and returned no text on the first two attempts).

**Adjudication.** The two reports agree on the mathematics: every numbered statement is correct as
written. They disagree on severity, and the disagreement is about *claims around* the statements, not
the statements. Astra's four MAJOR findings are all checkable and all check out:
(i) the abstract's "the points fall into exactly two classes" is false at the plane π and at P —
a point of π lies on x = (q²−1)/2 lines of L_A, and P on none; (ii) the affine background theorem as
quoted omits "both intersection numbers proper", without which a singleton is a counterexample;
(iii) the enumeration list omits q = 41 while the text says "q ≤ 49"; (iv) the priority and
identification sentences rest on comparisons the paper only makes for q ≤ 29. Astra's verdict stands
for the submitted draft; Neon's "minor" reflects that it read the proofs and not the quantifiers around
them.

| # | source | severity | finding | disposition |
|---|---|---|---|---|
| A1 | Astra | NIT | Lemma 2.1 (Salié) correct, including b = 0 and the sign from G(φ)² = φ(−1)Q | recorded, no change |
| A2 | Astra | NIT | Lemmas 3.1–3.5 correct; 3.3 uses oddness of [E:F], not coprimality — the point the paper now makes in §1.2 | recorded; §1.2 cites it |
| A3 | Astra | MINOR | The "Equivalently" after Prop. 3.6 is false at y ∈ F*Z₀ (right side 0) | **applied** — §3.2 restricts it to ⟨y⟩ ≠ ⟨Z₀⟩ and says the ray F*W is handled separately |
| A4 | Astra | NIT | Theorem A proof complete, parameter correct | recorded |
| A5 | Astra | MINOR | Lemma 4.2: "unless λ and 1−λ are both squares" is ambiguous at λ = 1, where H(1) = φ(2)J ≠ 0 | **applied** — §3.4 gives H(1) explicitly and restricts the vanishing to λ ≠ 1 |
| A6 | Astra | MINOR | Prop. 4.4: Riemann–Hurwitz does not give geometric irreducibility; Eisenstein does | **applied** — §3.4 rewritten in that order |
| A7 | Astra | NIT | Theorem C correct including the phase | recorded |
| A8 | Astra | NIT | Thm 5.1, Thm B, Cor 5.2 correct in both directions; the "if and only if" is about adjacent unions, not a classification | recorded; §6 says so |
| A9 | Astra | NIT | Lemma 6.1 and Theorem D correct; D's counts are lines through affine points, not points on a plane — no discrepancy with B | recorded; §2.2 states the count per point |
| A10 | Astra | NIT | The removal of gcd(q−1, q²+q+1)=1 is genuine; squaring mod F* is the right index, not cube decomposition | **applied as exposition** — §1.2 rewritten around the three facts |
| A11 | Astra | **MAJOR** | "The points fall into exactly two classes" is false: at each point of π the count is x, at P it is 0 | **applied** — abstract and §2.2 restrict the two-class statement to PG(3,q) \ (π ∪ {P}), with the values at π and P stated |
| A12 | Astra | **MAJOR** | "In AG(2,q) with q odd such sets force q a square" is false without "both values proper" | **applied** — the claim is not repeated; §1.1 and §6 use the proper hypothesis |
| A13 | Astra | **MAJOR** | "For q ≤ 49" while the enumeration covered {5,9,13,17,25,29,37,49} — q = 41 missing | **applied with new computation** — CP-SAT run at q = 41 (§4.1, N1): exactly four solutions, all M_A, OPTIMAL in 49.1 s |
| A14 | Astra | **MAJOR** | Priority and identification claims need evidence; "to our knowledge" needs a cutoff; existence ≠ identification | **applied** — §5 rewritten with the checked cutoff, per-claim verdicts and the q ≤ 29 limit; §6 disclaims inequivalence |
| A15 | Astra | MINOR | "Two statements rest on computation alone" understates what is computational | **applied** — §4.4 and §6 rewritten; computed statements are labelled one by one |
| N1 | Neon | MINOR | Theorem C should state 1 + u ≠ 0 and that φ_E(1+u) does not depend on the choice of u | **applied** — Theorem C restated with both |
| N2 | Neon | MINOR | (G2) is used with η = ε₀ or φ; readers expect it only for nontrivial characters | **applied** — §2.1 adds the parenthetical and J(ε₀, η) = −1 |
| N3 | Neon | MINOR | Prop. 3.6 applies Lemma 3.5 to C₀ without noting it is non-degenerate | **partly applied** — the conic is introduced as non-degenerate by Lemma 3.2 in §3.2; the half-sentence is not repeated |
| N4 | Neon | MINOR | L_j(T) notation in Prop. 4.4 is loose (L(ψ^j, χ^j(−1)T)) | **applied** — §3.4 states the Euler-factor comparison with χ(−1)T and says "the zeta numerator is L₁L₂L₃" |
| N5 | Neon | MINOR | For p ≡ 1 (mod 4) the four values of Theorem D are distinct and all occur | **applied** — added to Theorem D |
| N6 | Neon | NIT | Draft metadata and a verbose §7 | **applied** — the final-version block replaces the draft line; the numerical-checks section is now §4.1 |

**Not applied, with reasons.** A3's alternative phrasing (delete the bijection) was rejected: the
bijection is true and used; only the sign identity needed scoping. N3 is left at one mention because
repeating non-degeneracy in §3.2 would duplicate Lemma 3.2(a). No finding was rejected on the
mathematics.

**What the review changed, in one line.** It did not change any theorem or proof step; it corrected one
false claim about point classes, one false background sentence, a missing case in a computational range
(q = 41, now run), and the framing of priority — and it added four precision points in the proofs'
presentation.
