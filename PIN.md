# Pin

| item | value |
|---|---|
| Lean | `leanprover/lean4:v4.33.1` (elan) |
| Mathlib | `0df444a360eaa60ab8c11dca51a86af692955474` |
| package | `PaperB`, default target `PaperB` |
| `lake build` | `Build completed successfully (8710 jobs).` |
| `#print axioms` on all 12 theorems | `[propext, Classical.choice, Quot.sound]` only |
| modules | 3 files under `PaperB/` plus the root `PaperB.lean`, 206 lines |
| definitions / theorems | 7 / 12 |
| forbidden constructs | none (`sorry`, `admit`, `native_decide`) |
| Lean tree pin | commit `b7adb24` of this repository |

The first commit of this repository is the Lean tree; the later commits add the paper, the verification
record, the computational instruments and the review reports only. `git ls-files -s b7adb24` pins the
sources the axiom print was taken on, and `REPORT_COMPLETION.md` lists their SHA-256.

`lakefile.toml` as committed carries a local `path` dependency for Mathlib, the checkout the
development ran on. On another machine, replace the `[[require]]` block with the git pin:

    [[require]]
    name = "mathlib"
    git = "https://github.com/leanprover-community/mathlib4"
    rev = "0df444a360eaa60ab8c11dca51a86af692955474"

The paper's §4.3 cites this pin as `b7adb24`; the tree at that commit is the one the paper describes.
