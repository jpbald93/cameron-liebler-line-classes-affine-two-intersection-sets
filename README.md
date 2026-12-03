# Cameron–Liebler line classes at x = (q² − 1)/2 for every q ≡ 1 (mod 4)

Lean 4 / Mathlib development, computational checks and verification record accompanying the paper
`paperb.pdf` (LaTeX source `paperb.tex`, markdown source `PAPER.md`).

The paper gives an explicit Cameron–Liebler line class with parameter x = (q² − 1)/2 in PG(3, q) for
every prime power q ≡ 1 (mod 4) — the case q ≡ 1 (mod 12), which the earlier families of
Feng–Momihara–Xiang and De Beule–Demeyer–Metsch–Rodgers do not reach — and, from a quartic character
of GF(q) and an irreducible cubic f, affine two-intersection sets of type ((q − √q)/2, (q + √q)/2) in
AG(2, q) for q = p^{2e} with p ≡ 3 (mod 4).

What is formalised in Lean is the arithmetic skeleton only: the definition of the parameter and the set
indicator, the assembly identity at the end of Theorem A's proof, the parameter and size counts, the
counting identities behind the two non-generic cases and the two tightness values, and the algebra of
Lemma 3.3. There is no `sorry`, `admit` or `native_decide` under `PaperB/`, and all twelve theorems
depend only on the three standard axioms `[propext, Classical.choice, Quot.sound]`. The analytic core —
the Salié evaluation of Lemma 2.1, the conic and tangent-line lemmas, the Weil input of Theorem C, the
Klein correspondence and Theorem D's count — is not formalised; §4.3 and §4.4 of the paper say so, and
§6 says it again. The paper's cross-reference to "§4.3 of `VERIFICATION.md`" is Gate 3 of that file,
which is organised by gate.

## Layout

| path | what it is |
|---|---|
| `PaperB/` | the development: three modules (`Defs`, `Eps`, `Counts`), 203 lines, 7 definitions and 12 theorems |
| `PaperB.lean` | the default build target |
| `checks/Axioms.lean` | the axiom print for all twelve theorems |
| `check.sh` | builds, prints the axioms, requires the three standard ones, and rejects `sorry`/`admit`/`native_decide` |
| `checks/independent_tight.py` | from-scratch implementation of Definition 1.1 at q = 13: 402 234 points of PG(5, 13) enumerated, the tightness identity checked at all 31 110 points of Q⁺, all four A |
| `checks/independent_q25.py` | the same instrument at q = 25: 407 526 points, 203 112 per class, 0 failures (reproduced at q = 13 in `checks/q13_regression.log`) |
| `checks/sign_function_check.py` | ε(P)ε(R) = κ(P, R) at all 650 ordered pairs of PG(T₀) at q = 25 and 182 at q = 13, the cocycle on all 2 600 triples, ε-fibres {18, 8} |
| `checks/lemma36_check.py` | H(λ) = J(χ, χ)Σ_{u²=λ}φ(1 − u) with complex-valued characters for every λ at q = 5, 13, 17, 25, 37, 49, 0 deviations (the instrument behind row N6, rewritten for publication; it reproduces the recorded log, plus one closing `RESULT` line) |
| `checks/salie_weil_check.py` | Lemma 2.1 to 50 digits on 13 fields up to F₁₃³ (max discrepancy 2.8·10⁻⁴⁸), and the Weil input: degree-2 L-factors with \|c_j\| = q, the degree-6 product with all six roots √q and its functional equation, \|S₃\| = 2q^{3/2}, S³ = −S₃/2, for every monic irreducible cubic at q = 5, 13, 17 and 20 at q = 29 |
| `checks/klein41.log` | the CP-SAT run behind the uniqueness remark of §3.3 at q = 41: exactly 4 solutions, OPTIMAL, 49.1 s |
| `reviews/` | the three-model referee reports of 2026-12-03, the blind re-derivation of the sign identity and Lemma 3.6 (`BLIND_COMPARISON_2026-12-03.md`), and the raw logs |
| `PIN.md` | toolchain, Mathlib revision, job count, axiom line, pin |
| `REPORT_COMPLETION.md` | completion receipt with the SHA-256 of every Lean source file at the pin |
| `SCOUT.md` | the prior-art record of 2026-12-03, run before any Lean work |
| `STATEMENT_SHEET.md` | a formalisability verdict per numbered statement |
| `LAYER13_COMPARISON.md` | the blind re-formalisation at the Lean scope, with the one genuine difference recorded |
| `REVIEW_TRIAGE.md` | the 21 review findings and their dispositions |
| `CHANGE_LOG.md` | what changed between the draft and the final text |
| `VERIFICATION.md` | the full verification record: every gate, its command and its observed output |
| `paperb.pdf`, `paperb.tex` | the paper |

## Build and check

Requires [elan](https://github.com/leanprover/elan) with `leanprover/lean4:v4.33.1`, and a Mathlib
checkout at `0df444a360` (see `PIN.md` for the git pin to use in `lakefile.toml`).

```
lake build      # -> Build completed successfully (8710 jobs).
bash check.sh   # -> CHECK PASS (12 theorems, standard axioms only)
```

The job count is from the machine the development ran on, with Mathlib at the pin above. `check.sh`
prints the axiom line for every theorem and refuses anything that is not
`[propext, Classical.choice, Quot.sound]`.

## Checks

The five Python instruments reproduce the computational evidence of §4: `python3 checks/independent_tight.py`
and `python3 checks/independent_q25.py` (the q = 25 run took 292 s), `python3 checks/sign_function_check.py`,
`python3 checks/lemma36_check.py` and `python3 checks/salie_weil_check.py`. They need only the standard
library, numpy and (for the 50-digit arithmetic) mpmath; each log beside the script is the run recorded
in `VERIFICATION.md`. They are
independent of the support archive the paper cites, written from scratch, and `independent_q25.py`
reproduces the q = 13 case as its own regression.

## What is not here

No tamper or mutation battery was run on the Lean tree: it is 206 lines of definitions, counting and
arithmetic, and a tamper test would test Lean rather than the mathematics. The tree was rebuilt on a
second machine (john, same toolchain and Mathlib pin, same 8710 jobs and the same axiom print
declaration by declaration: `VERIFICATION.md` Gate 3). No classification is claimed, and none is
machine-checked; the CP-SAT results behind the uniqueness remark and the comparison with the 2015
family are computations for the listed q only, and `VERIFICATION.md` Gate 4 states which statement each
one does and does not support.

The paper is licensed CC BY 4.0; the Lean code is Apache 2.0, as stated in the paper's title footnote.
