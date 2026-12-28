[Proof Atlas](../README.md) · [中文](../README.zh-CN.md)

# Selected proof dependencies · 证明依赖

Hand-mapped excerpts, not exhaustive proof terms or fresh Lean runs. An arrow goes from a prerequisite to its use. [Status guide](../docs/method.md)

## arboreal-unique-path-factorization

| Claim | Effective state | Direct inputs | Statement & source |
|---|---|---|---|
| `bunkbed.unique-path-factorization` | source | — | [For a connected finite simple base graph with a unique simple terminal path, the arboreal-gas bunkbed difference factors as (lambda(1+lambda))^d times the product of the separating-forest polynomials of the lifted path blocks, so every coefficient is nonnegative.](https://github.com/hyj212121/arboreal-unique-path-factorization/blob/369921d7bdad4ea7b2c41c2164c262f188681b43/paper.tex#L130-L138) |

## chores-efx-3agent

```mermaid
flowchart TD
  efx_leaves["efx.leaves"] --> efx_tree["efx.tree"]
  efx_eight["efx.eight"] --> efx_nine["efx.nine"]
  efx_tree["efx.tree"] --> efx_nine["efx.nine"]
  efx_reduce["efx.reduce"] --> efx_nine["efx.nine"]
```

| Claim | Effective state | Direct inputs | Statement & source |
|---|---|---|---|
| `efx.eight` | premise | — | [AllEFX 8 is an input, not proved by this declaration.](https://github.com/zianyan233/chores-efx-3agent/blob/002d4b815d67694e421d211cd4503da9b6e6d097/lean4/EFX/MainTheorem.lean#L27) |
| `efx.leaves` | premise | — | [TreeLeavesUnsat for the supplied nine-chore split tree is an input; external checks are separate.](https://github.com/zianyan233/chores-efx-3agent/blob/002d4b815d67694e421d211cd4503da9b6e6d097/lean4/EFX/MainTheorem.lean#L28-L29) |
| `efx.tree` | conditional | efx.leaves | [tree_sound at m = 9: the leaf hypothesis yields EFX for canonical rational instances.](https://github.com/zianyan233/chores-efx-3agent/blob/002d4b815d67694e421d211cd4503da9b6e6d097/lean4/EFX/Soundness.lean#L238-L245) |
| `efx.reduce` | source | — | [efx_of_canonical_alt at k = 8 reduces the nine-chore goal to the previous case and canonical instances.](https://github.com/zianyan233/chores-efx-3agent/blob/002d4b815d67694e421d211cd4503da9b6e6d097/lean4/EFX/Reductions.lean#L1300-L1302) |
| `efx.nine` | conditional | efx.eight, efx.tree, efx.reduce | [efx_3_9_from_verified_tree: conditional composition for three agents, nine chores. Not arbitrary m.](https://github.com/zianyan233/chores-efx-3agent/blob/002d4b815d67694e421d211cd4503da9b6e6d097/lean4/EFX/MainTheorem.lean#L25-L32) |

## erdos23-local-balance

```mermaid
flowchart TD
  e23_mask["e23.mask"] --> e23_mix["e23.mix"]
  e23_low["e23.low"] --> e23_bound["e23.bound"]
  e23_large["e23.large"] --> e23_bound["e23.bound"]
  e23_avg["e23.avg"] --> e23_bound["e23.bound"]
  e23_mix["e23.mix"] --> e23_bound["e23.bound"]
  e23_tangent["e23.tangent"] --> e23_bound["e23.bound"]
  e23_finish["e23.finish"] --> e23_bound["e23.bound"]
```

| Claim | Effective state | Direct inputs | Statement & source |
|---|---|---|---|
| `e23.low` | source | — | [low: the case edge / 3 at most 1/25.](https://github.com/zianyan233/erdos23-local-balance/blob/058ba2952e71fc619c6fc35410097762b4ae1d19/lean/Tripartite.lean#L288) |
| `e23.large` | source | — | [large: some vertex has m at least 3/10.](https://github.com/zianyan233/erdos23-local-balance/blob/058ba2952e71fc619c6fc35410097762b4ae1d19/lean/Tripartite.lean#L216) |
| `e23.avg` | source | — | [avg_bound: upper estimate on average cut cost.](https://github.com/zianyan233/erdos23-local-balance/blob/058ba2952e71fc619c6fc35410097762b4ae1d19/lean/Tripartite.lean#L449-L455) |
| `e23.mask` | source | — | [mask_cauchy: masked quadratic estimate.](https://github.com/zianyan233/erdos23-local-balance/blob/058ba2952e71fc619c6fc35410097762b4ae1d19/lean/Tripartite.lean#L525-L533) |
| `e23.mix` | source | e23.mask | [mix_lower: integrate the masked bound to lower-bound mix.](https://github.com/zianyan233/erdos23-local-balance/blob/058ba2952e71fc619c6fc35410097762b4ae1d19/lean/Tripartite.lean#L580-L585) |
| `e23.tangent` | source | — | [tangent_sum: summed tangent estimate under the pointwise bound.](https://github.com/zianyan233/erdos23-local-balance/blob/058ba2952e71fc619c6fc35410097762b4ae1d19/lean/Tripartite.lean#L587-L595) |
| `e23.finish` | source | — | [finish23: scalar implication yielding cost at most 1/25.](https://github.com/zianyan233/erdos23-local-balance/blob/058ba2952e71fc619c6fc35410097762b4ae1d19/lean/Tripartite.lean#L98-L103) |
| `e23.bound` | source | e23.low, e23.large, e23.avg, e23.mix, e23.tangent, e23.finish | [exact_bound: weighted 1/25 for a locally balanced proper three-colouring. Not unrestricted Erdos 23.](https://github.com/zianyan233/erdos23-local-balance/blob/058ba2952e71fc619c6fc35410097762b4ae1d19/lean/Tripartite.lean#L597-L611) |

## robbins-rank-dyadic-decision-series

```mermaid
flowchart TD
  rank_geom-exact["rank.geom-exact"] --> rank_rms-step["rank.rms-step"]
  rank_geom-exact["rank.geom-exact"] --> rank_work-step["rank.work-step"]
  rank_group-bound["rank.group-bound"] --> rank_all-depths["rank.all-depths"]
  rank_rms-step["rank.rms-step"] --> rank_all-depths["rank.all-depths"]
```

| Claim | Effective state | Direct inputs | Statement & source |
|---|---|---|---|
| `rank.geom-exact` | source | — | [Closed dyadic sum.](https://github.com/zianyan233/robbins-rank-dyadic-decision-series/blob/562538ed3f6c4659069415dfbe5ae6939f0bca1c/lean/Key.lean#L32-L35) |
| `rank.rms-step` | source | rank.geom-exact | [Rescaled RMS majorant for one step.](https://github.com/zianyan233/robbins-rank-dyadic-decision-series/blob/562538ed3f6c4659069415dfbe5ae6939f0bca1c/lean/Key.lean#L37-L41) |
| `rank.work-step` | source | rank.geom-exact | [Work majorant for one step.](https://github.com/zianyan233/robbins-rank-dyadic-decision-series/blob/562538ed3f6c4659069415dfbe5ae6939f0bca1c/lean/Key.lean#L43-L47) |
| `rank.group-bound` | source | — | [Grouped multilevel differences.](https://github.com/zianyan233/robbins-rank-dyadic-decision-series/blob/562538ed3f6c4659069415dfbe5ae6939f0bca1c/lean/Key.lean#L66-L76) |
| `rank.all-depths` | source | rank.group-bound, rank.rms-step | [Natural-number majorant at all depths, not the full approximation theorem.](https://github.com/zianyan233/robbins-rank-dyadic-decision-series/blob/562538ed3f6c4659069415dfbe5ae6939f0bca1c/lean/Key.lean#L78-L93) |
