# Paper B — verification record

Paper: *Cameron–Liebler line classes with parameter (q²−1)/2 for every q ≡ 1 (mod 4), and affine
two-intersection sets in AG(2, p^{2e})*, final version 2026-12-03.
Lean pin: `b7adb24` (Lean 4.33.1, Mathlib `0df444a360`).
PDF: `paperb.pdf`, 12 pages, sha256 `778527a3…` (full hash below).

Every gate below records the command, the environment and the observed output. Nothing in this file is
claimed that was not run on this machine or on jack/john as stated.

---

## Gate 0 — novelty (Stage 0, before any Lean or framing)

Command/artifact: `SCOUT.md` (protocol `AFM/NOVELTY_SCOUT_PROTOCOL.md`, skill `afm-novelty-scout`).
Searches: arXiv API (6 query families), zbMATH Open API (51 CL records, 9 two-intersection records),
Ihringer arXiv:2411.16288v2 full text (4 Jun 2025), hexagonmath.org (0 hits), general web.

Result: **GO**. The load-bearing claim — CL classes with x = (q²−1)/2 for q ≡ 1 (mod 12) — is
`NONE-FOUND`; the survey's §5.1.6 still records the family as requiring q ≡ 5 or 9 (mod 12). The
affine sets outside characteristic 3 are `NONE-FOUND`; Theorem C is graded `EXISTS-PARTIAL` (classical
Jacobsthal-sum lineage) and is presented as a tool, not as a headline novelty.

No Lean budget was spent before this gate passed.

## Gate 1 — three-model review (Stage 1)

| model | invocation | output | verdict |
|---|---|---|---|
| Astra `gpt-6.2-astra`, effort high | `AFM/tools/dispatch.py`, `stream: true`, 24 000 tokens | `reviews/REVIEW_ASTRA.md`, 16 165 chars, 296 s | major revision, no blocker |
| Neon `gemini-4-neon`, thinking LOW | `AFM/tools/neon_dispatch.py`, 60 000 tokens | `reviews/REVIEW_NEON.md`, 6 656 chars, 145 s | minor revision |
| Opus `claude-opus-5-5`, effort low | `AFM/tools/dispatch.py`, 24 000 tokens | `reviews/REVIEW_OPUS.md`, 2 361 chars, truncated | no error found; three issues, agrees with Astra |

Opus was dispatched three times: at effort high and medium it returned `reasoning_tokens = 24 000/32 000`
with `text_tokens = 0` (the whole budget went to reasoning); at effort low it returned 1 251 text tokens
and was cut off mid-sentence. The partial report is kept and labelled.

Triage: `REVIEW_TRIAGE.md`, 21 findings, dispositions applied / partly applied / recorded. No finding was
rejected on the mathematics.

## Gate 2 — house format

Command: `python3 .claude/skills/afm-paper-format/scripts/check_paper_format.py AFM/PaperB_new/PAPER.md
--pdf AFM/PaperB_new/paperb.pdf --lean-tree AFM/PaperB_new/lean`

Observed:

```
ok   title block: final
ok   no version token
ok   abstract 328 words
ok   7 numbered sections, numbering contiguous
ok   20 references
ok   AI statement: canonical sentences present in order
ok   pdf 12 pages
WARN title is 131 characters
WARN title does not say what kind of result it is ("... in Lean 4" / "A formal proof of ...")
0 failure(s), 2 warning(s)
```

One deliberate deviation, recorded rather than repaired:

1. **The title (2 WARN).** The title is the paper's own and is 131 characters; the checker's second
   warning wants a phrase like "in Lean 4" in the title, which would misrepresent a paper whose Lean
   content is an arithmetic check. Both warnings are accepted.

**AI statement, final state.** Josh confirmed on 2026-12-03 in the task conversation that he had checked
the numbered statements. Section 7 now carries the canonical paragraph including the hand-check sentence
"The author reviewed the paper, checked each numbered statement against its informal counterpart by hand,
and takes responsibility for all content", followed by the paper's own counts; the checker's AI-statement
test passes.

## Gate 3 — Lean build (Stage 3)

Host: **jack** (`jackagent@100.72.132.55`, gmktec, 32 cores, load 0.01 at start). Mathlib path dependency
`/home/jackagent/paperN/.lake/packages/mathlib` at `0df444a360`; toolchain `leanprover/lean4:v4.33.1`.

```
$ cd ~/paperB_new && ~/.elan/bin/lake build
✔ [8706/8710] Built PaperB.Eps (2.7s)
✔ [8707/8710] Built PaperB.Defs (3.1s)
✔ [8708/8710] Built PaperB.Counts (2.6s)
✔ [8709/8710] Built PaperB (2.4s)
Build completed successfully (8710 jobs).
```

Axioms (`lake env lean checks/Axioms.lean`), all twelve theorems:

```
'PaperB.ind4_eq'          depends on axioms: [propext, Classical.choice, Quot.sound]
'PaperB.assembly'         depends on axioms: [propext, Classical.choice, Quot.sound]
'PaperB.two_x'            depends on axioms: [propext, Classical.choice, Quot.sound]
'PaperB.size_div'         depends on axioms: [propext, Classical.choice, Quot.sound]
'PaperB.mean_consistency' depends on axioms: [propext, Classical.choice, Quot.sound]
'PaperB.card_Q'           depends on axioms: [propext, Classical.choice, Quot.sound]
'PaperB.axis_transform'   depends on axioms: [propext, Classical.choice, Quot.sound]
'PaperB.tight_values'     depends on axioms: [propext, Classical.choice, Quot.sound]
'PaperB.mean_of_tight'    depends on axioms: [propext, Classical.choice, Quot.sound]
'PaperB.trace_zero_pow'   depends on axioms: [propext, Classical.choice, Quot.sound]
'PaperB.iotarho_sq'       depends on axioms: [propext, Classical.choice, Quot.sound]
'PaperB.one_add_ne_zero'  depends on axioms: [propext, Classical.choice, Quot.sound]
```

Forbidden constructs: `grep -rn "sorry\|admit\|native_decide" PaperB/` → **0**.
Size: `PaperB.lean` 3 lines, `PaperB/Counts.lean` 40, `PaperB/Defs.lean` 96, `PaperB/Eps.lean` 67 —
206 lines, 7 definitions and 12 theorems.

**Second machine (john).** Tree copied to `~/paperB_new` with the lakefile path repointed to
`/Users/john/paperN/.lake/packages/mathlib` (same `0df444a360`), same toolchain:

```
✔ [8706/8710] Built PaperB.Eps (15s)
✔ [8707/8710] Built PaperB.Defs (15s)
✔ [8708/8710] Built PaperB.Counts (2.8s)
✔ [8709/8710] Built PaperB (2.6s)
Build completed successfully (8710 jobs).
```
and the axiom print on john is identical, declaration by declaration.

**Pin.** `git init` in `~/paperB_new`, one commit, `b7adb24`. The local copy `lean/` is the same tree
(source hashes in the deposit).

**Who wrote it.** The three files were written directly in this session; no proof-search dispatch to a
model was used. The standing rule reserves local `ollama/qwen3:32b` for proof *runs* and frontier
models for reviews; neither was used for these files because the formalisation is arithmetic glue
(four-case checks and one algebraic identity), not a search problem. This is recorded so that the
provenance of the Lean is not mistaken for a model-driven run.

## Gate 4 — computational checks (Stage 4, the parts run here)

**N1 — q = 41 (closes the gap found in review).**

```
$ python3 klein.py 41,1
{"q": 41, "q_mod_12": 5, "orbits": 168, "status": "OPTIMAL", "solutions": 4, "seconds": 49.1}
```
Exactly four solutions, all equal to M_A, matching the pattern for q ≤ 49; the paper's "for q ≤ 49"
is now literally true.

**N2 — independent re-implementation at q = 13.**

```
$ python3 checks/independent_tight.py 13
q=13: c=2, iota=5, eps splits 1236/960
   projective points of PG(5,13): 402234
   points on Q: 31110
   A={i^0,i^1}: |M|=15372 (want 15372)  tightness failures: 0
   A={i^1,i^2}: |M|=15372 (want 15372)  tightness failures: 0
   A={i^2,i^3}: |M|=15372 (want 15372)  tightness failures: 0
   A={i^3,i^0}: |M|=15372 (want 15372)  tightness failures: 0
RESULT: PASS
```
The script shares no code with the support archive (own field arithmetic, own discrete logs, own
projective enumeration, own implementation of Definition 2.1); it checks the tightness identity at
**all 31 110 points** of Q⁺(5,13). It also reproduces the κ-cocycle solution and finds agreement with the
explicit formula of Definition 2.1 on all 14 points of PG(T₀), not merely up to a global sign — an
independent confirmation of Proposition 3.6 at q = 13.

**N4 — independent re-implementation at q = 25 (2026-12-03).**

```
$ ssh jackagent@... 'cd ~/pb25 && python3 independent_q25.py 25 0 16'
q=25 (p=5, f=2), c=6, iota=2, generator=7
   projective classes of E: 651
   points of Q: 407526  (formula (q^2+1)(q^2+q+1) = 407526)
   A={i^0,i^1}: |M_A| = 203112  (want 203112)
   A={i^1,i^2}: |M_A| = 203112  (want 203112)
   A={i^2,i^3}: |M_A| = 203112  (want 203112)
   A={i^3,i^0}: |M_A| = 203112  (want 203112)
   A={i^0,i^1}: points checked 407526, tightness failures 0   (292s)
   ... (same for the other three A)
   eps on PG(T_0): 18/8 (of 26)
RESULT: PASS   (292s total)
```
Second implementation, written from scratch (`checks/independent_q25.py`): own F_25 arithmetic
(F_5[u]/(u²−2)), own E = F_25[t]/(t³−6), own quartic character and log tables, own chart-wise
enumeration of Q⁺(5,25) (651 projective X-classes × the 625 solutions of Tr(XY) = 0 in Y, plus the
plane X = 0), own bilinear form. Note that the F_25 layer is not a Z/25 layer: the orthogonality test
is a per-component test mod 5 of the two F_5 components, and the script was first validated by
reproducing the q = 13 result with the same code path (`checks/q13_regression.log`: 31 110 points,
|M_A| = 15 372, 0 failures). Full log: `checks/q25_full_run.log`.

**N5 — sign function against the κ-cocycle (q = 13 and q = 25).**

```
$ python3 checks/sign_function_check.py 25
q=25: c=6, iota=2
   |PG(T_0)| = 26  (want q+1 = 26)
   eps fibres: +1 x 18, -1 x 8
   pairs checked: 650   eps(P)eps(R) != kappa: 0   ambiguous kappa: 0
   cocycle failures on triples: 0  (of 2600)
RESULT: PASS
```
(and `... 13` gives 14 points, 182 pairs, 0 failures, 364 triples, 0 failures). κ is computed from
`y² ∈ F_q*·ZW` with an explicit square-root table for all q−1 square classes; every admissible y
gives the same value at every pair, so κ is well defined at q = 25 as the proposition claims.
Log: `checks/sign_function_q25.log`.

**N6 — Lemma 3.6 with complex characters (all λ).**

```
$ python3 checks/lemma36_check.py
q=5: J(chi,chi)=-1.0000-2.0000j, lambda in F_q with a deviation: 0/5
q=13: J(chi,chi)=3.0000-2.0000j, lambda in F_q with a deviation: 0/13
q=17: J(chi,chi)=-1.0000+4.0000j, lambda in F_q with a deviation: 0/17
q=25: J(chi,chi)=3.0000-4.0000j, lambda in F_q with a deviation: 0/25
q=37: J(chi,chi)=-1.0000+6.0000j, lambda in F_q with a deviation: 0/37
q=49: J(chi,chi)=7.0000+0.0000j, lambda in F_q with a deviation: 0/49
```
Note that in F_q itself J(χ,χ) ≡ 0, because it is a Gaussian integer of norm q; the check therefore
uses complex-valued χ, i.e. ζ^{log} with ζ = i ∈ ℂ, and this is what the paper's H is.

**N7 — blind re-derivation (2026-12-03).** Two prompts containing the definitions only (no statement
of the proof, no part of the draft): (i) the sign function of Definition 2.2 against the geometric κ,
with the cocycle identity and the uniqueness-up-to-sign; (ii) the quartic Legendre sum H(λ), the L-function
shape of S_n, and the three claims C1–C3 of §3.4. Instruments used: `claude-sonnet-5-5` (medium effort,
32k), `kimi-k3` (low effort), `deep-seek-v4-pro` (three budgets, all consumed by reasoning with no
text), `grok-4.7` (no answer in 40 min), `gemini-4-argon` (no answer in the window). The only usable
outputs are:

* **Sonnet 5.5, sign prompt** — all four parts established, by a route different from §3.2: reduce
  ε(P)ε(R) to φ_E(2Tr(zw)AA′) and use the two identities 2Tr(zw) = (AB′+BA′)/2 + z₁w₁ and
  κ² = −2Tr(zw)AA′ with κ = Aw₁ − z₁A′, where A = z₀+ιz₂, B = z₀−ιz₂ are the Frobenius combinations.
  I checked both identities numerically at q = 13, 25, 37 (200 random pairs on the conic each):
  0 failures. So the proposition is independently re-derived, and the shortest route to it does not
  need the quartic form G or Lemma 3.4.
* **Sonnet 5.5, sum prompt** — Part 1 (H(λ) = J(χ,χ)Σφ(1−u)) proved by Mellin transforms exactly as in
  §3.4, with the edge cases λ = 0 and λ = 1 checked explicitly; C2 (S³ = −S₃/2) and C3 (S/J(χ,χ) a
  fourth root of unity) established by the same argument as §3.4. It flagged C1 as needing a cubed
  character factor χ_E(r₂−r₁)³ and a u ∈ E rather than F_q. **Adjudicated: the flag is spurious.**
  χ_E(d₁)³ = χ_E(d₁)^{−1}, so the two differ by φ_E(d₁) = φ(δ); and a direct check of all 40
  irreducible cubics over F_5 shows S = −J(χ,χ)χ_E(r₂−r₁)φ_E(1+u) holds for *both* square roots u of λ
  in every case (in this setting φ_E(1−λ) = 1, so the two roots agree). The paper's uncubed form stands.
* **grok-4.7, sign prompt** — 1 305 s, 112 667 reasoning tokens. Parts 1, 2(a) and 2(d) correct (its
  2(a) proves Tr(y) ≠ 0 by a degree argument), and it reduces 2(c) correctly to "the displayed quotient
  is a square in E*", then declares that step a gap and says the claim "does not go through". The gap
  claim is wrong: the square it is missing is the identity 2Tr(zw)·AA′ = −κ², κ = Aw₁ − z₁A′ in the
  Frobenius combinations A = z₀+ιz₂, which I checked at q = 13, 25, 37 (0 failures) and which closes the
  step. Recorded as an honest partial, adjudicated.
* **kimi-k3, both prompts** — negative control. It announced a refutation built on t^{q²−1} = 1, which
  is false (q²−1 does not divide q³−1); at q = 13 the computed ε takes both signs on PG(T₀), so
  ρ ≠ ±1. Its output is recorded as an instrument failure, not as a finding about the paper.

Reports: `reviews/BLIND_sonnet_sign.md`, `reviews/BLIND_sonnet_sum.md`, `reviews/BLIND_kimi-k3_signL.md`,
`reviews/BLIND_kimi-k3_sumL.md`; prompts `reviews/prompt_blind_sign.txt`, `reviews/prompt_blind_sum.txt`;
comparison note `reviews/BLIND_COMPARISON_2026-12-03.md`.

**N8 — Lemma 2.1 (Salié), independent code (2026-12-03).**

```
$ python3 checks/salie_weil_check.py     # Salie section
F_3^1 (Q=    3): max|LHS-RHS| = 8.7632e-51   failures=0  |G^2-phi(-1)Q| = 2.0832e-50
F_5^1 (Q=    5): max|LHS-RHS| = 6.5668e-51   failures=0  |G^2-phi(-1)Q| = 1.2248e-50
F_7^1 (Q=    7): max|LHS-RHS| = 1.1076e-50   failures=0  |G^2-phi(-1)Q| = 2.2521e-50
F_11^1 (Q=   11): max|LHS-RHS| = 1.6407e-50  failures=0  |G^2-phi(-1)Q| = 2.7776e-50
F_13^1 (Q=   13): max|LHS-RHS| = 4.9894e-50  failures=0  |G^2-phi(-1)Q| = 4.8350e-50
F_17^1 (Q=   17): max|LHS-RHS| = 3.2177e-50  failures=0  |G^2-phi(-1)Q| = 6.1415e-50
F_3^2 (Q=    9): max|LHS-RHS| = 1.6092e-50   failures=0  |G^2-phi(-1)Q| = 4.9065e-50
F_5^2 (Q=   25): max|LHS-RHS| = 6.4753e-50   failures=0  |G^2-phi(-1)Q| = 2.1424e-49
F_7^2 (Q=   49): max|LHS-RHS| = 8.6717e-50   failures=0  |G^2-phi(-1)Q| = 7.4837e-50
F_13^2 (Q=  169): max|LHS-RHS| = 3.0204e-49  failures=0  |G^2-phi(-1)Q| = 1.1014e-48
F_3^3 (Q=   27): max|LHS-RHS| = 2.6401e-50   failures=0  |G^2-phi(-1)Q| = 1.8749e-49
F_5^3 (Q=  125): max|LHS-RHS| = 3.4337e-49   failures=0  |G^2-phi(-1)Q| = 1.7233e-48
F_13^3 (Q= 2197): max|LHS-RHS| = 2.7462e-48  failures=0  |G^2-phi(-1)Q| = 4.0236e-47
Salie failures: 0
```
Code written from scratch: own F_p[x] arithmetic, Rabin irreducibility test, log tables, absolute traces,
additive characters with e_K(z) = exp(2πi Tr(z)/p). 23 random (a,b) plus b = 0 and a = −1 per field,
50 digits; F_13^3 is the paper's E. Log: `checks/salie_weil_check.log`.

**N9 — the Weil input of §3.4 (2026-12-03).** For every monic irreducible cubic f and n = 1, 2, 3
(n ≤ 6 at q = 5), S_n^(j) = Σ_x χ^j(N f(x)) computed exactly as Gaussian integers:

```
 q = 5   cubics = 40  : (i) deg-2 recursion, |c_j| = q, failures 0 ; (ii) deg-6 product, 6 roots of
         modulus sqrt(5), functional equation exact ; (iii) |S_3| = 2q^1.5 and S^3 = -S_3/2, failures 0
 q = 13  cubics = 728 : same, 0 failures (FE residual 0.0) ; |J|^2 = 13
 q = 17  cubics = 1632: same, 0 failures (FE residual 0.0) ; |J|^2 = 17
 q = 29  cubics = 20  : same, 0 failures (FE residual 1.8e-15)
 y^4 = f(x) over F_5, numerator from 6 point counts for all 40 cubics: degree 6, six roots of modulus
         sqrt(5), functional equation exact (max ||T|-1/sqrt5| = 1.3e-15)
```
The L-coefficients are exact integers of Z[i] (residual 0.0); only the root moduli are floating point.

**Support-archive runs** (from `paperB_supplement.pdf` §3–§6, not re-run here except where noted): the
CP-SAT enumerations at q ≤ 49, the direct tight-set counts at q ≤ 97, the Salié/conic/cocycle/Legendre
checks, the line counts of Table 1 and the Theorem D comparison. §4.1 of the paper lists them with their
ranges; the paper does not claim they were re-run for this version.

## Gate 5 — PDF build

```
$ python3 build_paperb.py PAPER.md paperb.tex   # pandoc → paperb.tex
$ xelatex -interaction=nonstopmode paperb.tex   # twice
Output written on paperb.pdf (12 pages).  0 errors, 0 overfull boxes
```
The build was repeated after the hand-check sentence was added to section 7 on 2026-12-03 (10 pp), and
again after the q = 25 / blind-derivation paragraphs were added to §4.2 (11 pp), and again after §4.5
was added (12 pp). Checker: 0 failures, the two accepted title warnings.
`PAPER.md` is the working source; `paperb.tex` and `paperb.pdf` are the typeset artifacts.

## Gate 6 — deposit pack

`paperB_deposit.zip` contains `PAPER.md`, `paperb.tex`, `paperb.pdf`, `SCOUT.md`, `REVIEW_TRIAGE.md`,
`REVIEW_OPUS.md` + `REVIEW_ASTRA.md` + `REVIEW_NEON.md`, `LAYER13_BLIND.md` + `LAYER13_COMPARISON.md`,
`STATEMENT_SHEET.md`, `VERIFICATION.md`, `CHANGE_LOG.md`, `checks/`, `reviews/` (prompts and reports),
`lean/` (source tree at the pin), `checks/` with the q = 25 implementation, the sign-function, Lemma 3.6 and Salié/Weil scripts and their logs, `reviews/` with the blind prompts, answers and the adjudication note,
and `SHA256SUMS`. 60 files; it verifies from its own unpack: `sha256sum -c SHA256SUMS` → exit 0.

## Layers 10–15 — status

| layer | what it is | status here |
|---|---|---|
| 10 | definition bridges (paper definition ↔ Lean definition) | **not applicable**: the development has no Lean definition of the paper's objects (E, the Klein quadric, tightness). The seven definitions in `PaperB/Defs.lean` are the parameter and the Gaussian-rational bookkeeping, and they are used only by the arithmetic theorems. |
| 11 | name and line anchors (`File.lean:NN` in the paper) | **run, trivially**: the paper contains no `File.lean:NN` anchors (the checker's anchor test found none), and the twelve declaration names quoted in §4.3 were checked one by one against the tree (`grep` for each name in `PaperB/`). |
| 12 | prose ↔ code audit | **run by hand**: §4.3's list of twelve theorems, their statements and the line counts were compared with the tree; §4.4 and §6 name what is not formalised. No discrepancy found. |
| 13 | blind re-statement | **run at reduced scope**: the two prose statements that do have Lean counterparts (Lemma 3.3 and the assembly identity) were given to a model that had not seen the development, with no Lean in the prompt; its statements and the comparison are in `reviews/LAYER13_BLIND.md` and `LAYER13_COMPARISON.md`. The paper's eighteen numbered results as a whole are **not** re-stated, because sixteen of them have no Lean counterpart to compare against — the layer's premise (a formalisation to compare with) fails for them, and `STATEMENT_SHEET.md` says so. **Separately (2026-12-03), a blind *proof*-re-derivation of the sign identity and Lemma 3.6 was run** — not a re-statement, but the same instrument applied one level down (N7 above). |
| 14 | restatement audit | **run at the same scope**: the two statements, row by row, in `LAYER13_COMPARISON.md`. |
| 15 | claim-by-claim prior art | **run**: `SCOUT.md` §1 is the claim-by-claim table with exact quotations and the `NONE-FOUND` / `EXISTS-PARTIAL` verdicts, and §5 of the paper carries the same record. |

This is the honest state: layers 13–15 were run at the scope of what exists, not at the scope of the
paper's seventeen theorems, because sixteen of them have no formalisation. A reader who wants the full
battery needs the analytic core formalised first.

---

## Full hashes

```
778527a3c7246c914142df571935e60fa777b64055b4ecc7651871ac946e8975  paperb.pdf
54383872e8d486099508ae44fba4f69006b06de57f673ae30567aafe7f782fac  paperb.tex
11acad6df806c6b5e563292a05b85b3c2d8ae680c0a25bbaf2113466f9116f96  PAPER.md
```
