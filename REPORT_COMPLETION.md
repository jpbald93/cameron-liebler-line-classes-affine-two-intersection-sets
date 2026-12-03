# PaperB Lean development — completion receipt (2026-12-03)

Machine: jack `jackagent@100.72.132.55`, tree `~/paperB_new` (package `PaperB`, Lean 4.33.1,
Mathlib `0df444a360` at `~/paperN/.lake/packages/mathlib`).

Result: the arithmetic skeleton listed in §4.3 of the paper, in Lean 4 with Mathlib, with no
`sorry`/`admit`/`native_decide` under `PaperB/`.

- `lake build`: `Build completed successfully (8710 jobs).`
- `lake env lean checks/Axioms.lean`: all twelve theorems on `[propext, Classical.choice, Quot.sound]`.
- modules: three files under `PaperB/` plus the root `PaperB.lean`, 206 lines, 7 definitions and
  12 theorems.

## sha256 of the tree at the pin `b7adb24`

```
8235c348af7db1ec0eb1e6c07ea89cd557371c97ef8e3d4a015f91f14238840d  .gitignore
8f23d95c49a93d22ce7359a86294051d33ba5e496c819d9947f6bae19bd86701  PaperB.lean
1c1a82c78e8b58bb7c315e8817b9badc8cc4d4159f97b80b52762ea4c6ef124c  PaperB/Counts.lean
532852dc60e7549ccbc7b2bb497f08e23738d901d880fcce403b7301dcbe1259  PaperB/Defs.lean
27665b7485f697e3b2fc9fb4a4ff18fa1b212cb745ab9225a10bebb81a0624f3  PaperB/Eps.lean
cc6b543dc11b9c7f4f746ae511cdd2fb0d157e394f286802971371a3b499aa34  checks/Axioms.lean
a2b06f56cb0cad38d7be7630f2d0a430a161858a5e8ed89bc1f55691672544a0  lake-manifest.json
813b3875fb25f1661d570b6e9bd0028966840f119b61298da3218b81da013e0f  lakefile.toml
3aac669c7a910ec2389f4e4f921b605adf6ebf2d1e0c9b9cd0be4d33f3f5db71  lean-toolchain
```

The later commits of this repository add the paper, the verification record, the computational
instruments and the review reports; they do not change any file above. `git ls-files -s b7adb24`
reproduces these bytes.

## Axiom print

```
'PaperB.ind4_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'PaperB.assembly' depends on axioms: [propext, Classical.choice, Quot.sound]
'PaperB.two_x' depends on axioms: [propext, Classical.choice, Quot.sound]
'PaperB.size_div' depends on axioms: [propext, Classical.choice, Quot.sound]
'PaperB.mean_consistency' depends on axioms: [propext, Classical.choice, Quot.sound]
'PaperB.card_Q' depends on axioms: [propext, Classical.choice, Quot.sound]
'PaperB.axis_transform' depends on axioms: [propext, Classical.choice, Quot.sound]
'PaperB.tight_values' depends on axioms: [propext, Classical.choice, Quot.sound]
'PaperB.mean_of_tight' depends on axioms: [propext, Classical.choice, Quot.sound]
'PaperB.trace_zero_pow' depends on axioms: [propext, Classical.choice, Quot.sound]
'PaperB.iotarho_sq' depends on axioms: [propext, Classical.choice, Quot.sound]
'PaperB.one_add_ne_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
```
