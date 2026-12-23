# Van Berkel and Bosma's preperiod conjecture for greedy 2-sumfree sequences: a short proof of the FlareZ123 classification for one residue class

**Authors:** Haobo Ma, Wenlin Zhang

We give an alternative proof of the FlareZ123 classification (12 December 2026) for g=2kf+1, refuting the preperiod formula in van Berkel and Bosma’s Conjecture 9 (arXiv:2609.18522v1, §3, p. 10) by a finite comparison of interval endpoints. For integers f ≥ 5 and k ≥ 1, the least gap period is k(f+2). The least preperiod is f+1 for k=1, 2f+5 for k=2 and (2f+3)k+4 thereafter. Thus the formula fails exactly at the first two values of k in this residue class.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25561040](https://doi.org/10.5281/zenodo.25561040)
- Concept DOI: [https://doi.org/10.5281/zenodo.25561039](https://doi.org/10.5281/zenodo.25561039)
- License: CC-BY-4.0
- Version: 3
- Mathesis record: [van-berkel-bosma-2026-conjecture-9](https://mathesis-omega-research.apps.chrono-ai.fun/papers/van-berkel-bosma-2026-conjecture-9?version=3)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Van Berkel and Bosma's preperiod conjecture for greedy 2-sumfree sequences: a short proof of the FlareZ123 classification for one residue class. Mathesis, version 3. https://doi.org/10.5281/zenodo.25561040

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/af3c3411b68ec4abe923a3913412b6c384056103/D5/S1/Words/Sumfree/StrictTwoSumfreePreperiodRefutation.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/af3c3411b68ec4abe923a3913412b6c384056103/D5/S1/Words/Sumfree/StrictTwoSumfreePreperiodRefutation.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
