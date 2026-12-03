# Paper B — change log

From Josh's draft of 2026-12-03 (`incoming/paperB_draft.pdf`, 15 pp, "Draft prepared for Josh (Cybeats
Innovation)") to the final version of the same date (`paperb.pdf`, 10 pp).

Nothing is pushed or published: this is the state handed back for his word.

## 1. Structure

| draft | final |
|---|---|
| amsart, 15 pp, draft title block and `\thanks` | house format (Latin Modern, `build_paperb.py`), 10 pp, "*Final version, 2026-12-03*" with the Lean pin |
| §1 Introduction, §2 Characters, §3 CL classes, §4 Cubic sums, §5 Plane sections, §6 Rodgers, §7 Numerical checks, "Computation, verification and AI-use statement" | §1 Introduction (1.1 the result, 1.2 why q ≡ 1 mod 3 was the obstruction, 1.3 what is new and what is a tool), §2 Setup and statements, §3 How the proof goes, §4 Verification, §5 Prior art, §6 What is not claimed, §7 Acknowledgements and use of AI, References |
| no prior-art section; novelty asserted in the abstract | §5 is the prior-art record with the search log, the competitors' exact sentences and per-claim verdicts (`SCOUT.md` is the full table) |
| §7 "Numerical checks" listing scripts | §4.1 the same runs as a table with ranges, §4.2 the independent re-implementation, §4.3 the Lean development, §4.4 what the verification does not support |
| no statement of limits | §6 |
| draft AI paragraph ("Prepared with substantial assistance from Claude (Anthropic)…") | §7 the AFM standard paragraph (2026-12-03) verbatim, hand-check sentence included, with the paper's own counts — see `VERIFICATION.md` Gate 2 |

## 2. Mathematics — what the review changed

No theorem, lemma or proof step was altered. The changes below are claims *around* the statements, and
all come from the triage (`REVIEW_TRIAGE.md`).

1. **Point classes (abstract, §2.2).** The draft's "the points fall into exactly two classes" is false:
   at each point of the plane π the count is x = (q²−1)/2 and at P it is 0. The final text restricts the
   two-class statement to PG(3, q) \ (π ∪ {P}) and states both exceptional values.
2. **Affine background.** The draft's "in AG(2, q) with q odd such sets force q to be a square and
   {m, n} = {(q ∓ √q)/2}" is false without "both intersection numbers proper" (a singleton has type
   (0, 1)). The claim is not repeated in that form; §1.1 and §6 use the proper hypothesis.
3. **Computational range.** The draft said "for q ≤ 49" while its enumeration covered
   {5, 9, 13, 17, 25, 29, 37, 49} — q = 41 was missing. A CP-SAT run at q = 41 was made for this version
   (four solutions, all M_A, OPTIMAL in 49.1 s), so the sentence is now true as written and §4.1 records
   the run as N1.
4. **Priority and identification.** The draft's "the affine sets are new" and the identification with
   the [FMX] classes for q ≤ 29 are now scoped: §5 gives the search, its cutoff, the exact sentences of
   the competitors, and grades Theorem C as a tool with a classical lineage; §6 disclaims inequivalence
   outside q ≤ 29.
5. **Presentation precision.** The "Equivalently" after Proposition 3.6 is now restricted to
   ⟨y⟩ ≠ ⟨Z₀⟩; Lemma 4.2's H(1) = φ(2)J(χ,χ) ≠ 0 is stated and the vanishing is asserted for λ ≠ 1;
   Proposition 4.4 now derives geometric irreducibility from Eisenstein before Riemann–Hurwitz;
   Theorem C states that 1 − λ is a non-zero square so that φ_E(1+u) is well defined; (G2) is noted to
   hold with one trivial character; Theorem D notes that for p ≡ 1 (mod 4) the four values are distinct
   and all occur.

## 3. New material

* **§1.2** — the explanation of why q ≢ 1 (mod 3) was the obstruction and the three facts that replace
  the multiplicative decomposition. This is exposition of the draft's own Remark 3.9, made explicit
  because it is the paper's advance.
* **§4.2** — an independent re-implementation of Definition 2.1 and of the tightness identity at q = 13,
  written from scratch (`checks/independent_tight.py`), passing at all 31 110 points of Q⁺(5,13).
* **§4.3** — the Lean 4 development (`PaperB/`, 206 lines, 12 theorems, pin `b7adb24`), built on jack
  and rebuilt on john, all on the three standard axioms.
* **§5** — the prior-art record.
* **§6** — what is not claimed, in the form Paper A uses.

## 4. What is still open for Josh

* **The hand check — done 2026-12-03.** Josh confirmed that he had checked the numbered statements; the
  clause is now in §7 and the format checker's one FAIL is cleared.
* **Berndt–Evans–Williams.** Theorem C's evaluation should be checked against the book's Jacobsthal-sum
  chapter before submission; if it is an instance of a printed formula, the paper's framing of C as a
  tool already allows for it, but the citation should then be explicit.
* **The equivalence question.** Whether the classes coincide with [FMX] for q ≡ 5, 9 (mod 12) in general
  is open; the paper says so.
* **Publishing.** Nothing has been pushed. The deposit pack is ready; the repo, tag and any DOI are his
  steps.

## 5. Revision of 2026-12-03, after the hand check

One textual change, no mathematics: §7's sentence "The author reviewed the paper and takes responsibility
for all content" became the standard's full sentence "The author reviewed the paper, checked each numbered
statement against its informal counterpart by hand, and takes responsibility for all content." `paperb.tex`
and `paperb.pdf` were rebuilt (10 pp, unchanged layout); `VERIFICATION.md` Gate 2 now records 0 failures and
the two accepted title warnings, and the deposit pack was rebuilt with the new hashes. The title, the
statements, the proofs and the Lean tree at `b7adb24` are unchanged.

## 6. Second revision of 2026-12-03, after the extra checks (Josh's option "Run both extra checks")

No statement, proof or Lean file changed. Three new checks were run and §4.2 was extended to record them;
the four rows N4–N7 were added to the §4.1 table.

* **N4.** The theorem was checked at the next new field, q = 25, by a second from-scratch implementation
  (`checks/independent_q25.py`): own arithmetic in F₂₅ and E = F₂₅[t]/(t³−6), own quartic character, own
  chart-wise enumeration of Q⁺(5,25) (407 526 points), own bilinear form. The identity holds at **all**
  points for each of the four A; |M_A| = 203 112 = 312·651; 0 failures; 292 s on 16 cores of jack. The
  same code path reproduces the q = 13 result (31 110 points, 15 372, 0 failures).
* **N5.** At q = 25 the sign function of Definition 2.2 satisfies ε(P)ε(R) = κ(P,R) at all 650 ordered
  pairs of distinct points of PG(T₀) — pointwise, not up to a global sign — with κ well defined for every
  admissible y (all q−1 square classes) and the cocycle identity on all 2 600 triples. q = 13 passes the
  same script.
* **N6.** Lemma 3.6 was recomputed with complex-valued characters for every λ at q = 5, 13, 17, 25, 37, 49:
  0 deviations, including λ = 0 and λ = 1.
* **N7.** Both steps were re-derived blind by a model that had not seen the draft (definitions only). It
  established the sign identity and Lemma 3.6 independently, by routes that differ from §3.2 in the first
  case; its one "correction" (a cubed character factor in Theorem C) was checked and does not hold — all
  40 irreducible cubics over F₅ satisfy the paper's uncubed form for both square roots u. Reports,
  prompts and the adjudication: `reviews/BLIND_COMPARISON_2026-12-03.md`; command logs in
  `VERIFICATION.md` Gate 4.

Effect on the text: §4.1 gains four rows, §4.2 gains the q = 25 paragraph and two short paragraphs on the
sign-function check and the blind re-derivation, and §4.2's heading became "Independent
re-implementations at q = 13 and q = 25". §7's AI paragraph is unchanged (no new AI-written claim).

## 7. Third revision of 2026-12-03, after the analytic-core check (Josh: "Could you do check Salie Weil")

No statement, proof or Lean file changed. A new check was written from scratch and §4.5 added to record
it, with rows N8 and N9 in the §4.1 table; one missing reference was supplied.

* **N8 — Lemma 2.1 (Salié).** `checks/salie_weil_check.py` re-derives the identity with its own polynomial
  arithmetic, irreducible polynomials, discrete logs, absolute traces and additive characters. Both sides
  were evaluated in 50-digit arithmetic over F_p (p = 3, 5, 7, 11, 13, 17) and over F_{p²}, F_{p³}
  (p = 3, 5, 7, 13), the last being E = F₁₃³ of §3, at 23 arbitrary (a,b) plus b = 0 and a = −1. Largest
  discrepancy 2.8·10⁻⁴⁸; zero failures. It is the convention e(2y), not e(−2y), that holds. G(φ)² = φ(−1)Q
  checked in the same run. Note: row S5 of §4.1 already recorded a check of Lemma 2.1 by the support
  code; N8 is a second, independent instrument.
* **N9 — the Weil input of §3.4**, which had not been checked anywhere before. For every monic
  irreducible cubic f over F₅, F₁₃, F₁₇ (40, 728, 1 632 polynomials) and 20 cubics over F₂₉: each
  S_n^(j) obeys a degree-2 L-recursion with |c_j| = q exactly; the product L₁L₂L₃ has degree 6, all six
  roots of modulus √q, and satisfies a_k = q^{k−3}a_{6−k} exactly; |S₃| = 2q^{3/2} and S³ = −S₃/2 hold
  exactly. Convention-free cross-check: the numerator rebuilt from the point counts of y⁴ = f(x) over
  F_{5^n}, n ≤ 6, for all 40 cubics has degree 6, all roots of modulus √5 and the same functional equation.
* **Reference.** The text called Lemma 2.1 "the Salié sum" but the bibliography had no Salié entry; the
  reference was added (Math. Z. 36 (1933) 263–278, details verified against EuDML/Zentralblatt).

Effect on the text: §4.1 gains two rows, a new §4.5 records the checks and their limits, §4.2's closing
sentence points to §4.5, and the bibliography gains the Salié entry (21 items). PDF 12 pp.
