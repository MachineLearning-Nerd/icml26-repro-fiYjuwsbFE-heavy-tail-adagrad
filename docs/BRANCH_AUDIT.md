# Branch audit

The repository was normalized from automation-oriented branch names to names that describe their contents.

| Original branch | Original tip before normalization | Final branch | Purpose |
|---|---|---|---|
| `main` | `7e5a2fe65dce3fb75718f53fe755998fcf328f3e` | `main` | README, source pin, canonical outputs, and release gate |
| `orx/baseline-environment-and-existing-audit` | `ec1fff7ac57c9b9f8004b3d783119df4164d2fc6` | `baseline/environment-audit` | baseline environment and existing finite audit |
| `orx/rigorous-symbolic-proof-and-empirical` | `eb57d83f3068ccdd1c6fa59d6e0efeb0e3c7a0f1` | `audit/symbolic-proof-empirical` | symbolic proof reconstruction and retained empirical report |
| `orx/rigorous-proof-empirical-v2` | `963c62951b0a8805238947edaf20937f3ade7690` | `audit/rigorous-proof-empirical` | rigorous proof/empirical audit history |

The final public branch set is exactly the four final names above. The old `orx/*` names are deleted after the normalized branches are pushed.

## Branch responsibilities

- `main` is the publication surface. Its README points to the gate and the claim ledger rather than presenting a blanket verification label.
- `baseline/environment-audit` preserves the finite baseline and environment checks.
- `audit/symbolic-proof-empirical` contains the proof reconstruction and the retained empirical report context.
- `audit/rigorous-proof-empirical` preserves the direct hard-instance and rigorous audit history.

All reachable commits on the selected final branches are rewritten to the maintainer identity `MachineLearning-Nerd <MachineLearning-Nerd@users.noreply.github.com>`. This records repository-maintainer attribution; it does not attribute the paper to the maintainer.
