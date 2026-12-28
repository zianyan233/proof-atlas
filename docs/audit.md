# LeanProofAudit × Proof Atlas

[Dependency map](../browse/claims.md) · [LeanProofAudit upstream](https://github.com/zianyan233/lean-proof-audit/tree/5f7c160473c45a174825ea314987c847a60410b6) · [Scope](method.md)

**What changed?** LeanProofAudit reports structural differences between two exported snapshots. The Atlas bridge ties a changed module and declaration to a claim, follows its downstream uses, and emits a review list. It keeps unmapped observations in the report. It does not approve or edit papers. No external service is required.

**用途**：判断改动影响哪些已登记命题。完整对照工具版本、构建参数和输入哈希；严格检查私有声明及公理。只比较你信任并已构建的模块。快照不是源码真实性证明；证明项、未登记依赖和原题语义仍须另查。

## Reproduce locally

Python 3.10+; the catalogue never downloads or runs Lean projects. Review upstream before using it. From the Atlas root on a POSIX host:

```sh
git clone https://github.com/zianyan233/lean-proof-audit.git .local/audit
git -C .local/audit checkout --detach 5f7c160473c45a174825ea314987c847a60410b6
export PYTHONPATH="$PWD/.local/audit/src"
python3 -B -m unittest discover -s tests -v
```

Use the [upstream instructions](https://github.com/zianyan233/lean-proof-audit/blob/5f7c160473c45a174825ea314987c847a60410b6/docs/usage.md) for two isolated trusted builds. For the [Robbins file](https://github.com/zianyan233/robbins-rank-dyadic-decision-series/blob/562538ed3f6c4659069415dfbe5ae6939f0bca1c/lean/Key.lean), use module Key. Set LEAN to the real compiler binary and OLD and NEW to directories containing their respective built Key.olean. Use new paths for snapshot files.

```sh
mkdir -p .local
python3 -B -m leanproofaudit snapshot --lean "$LEAN" --cwd "$OLD" --lean-path "$OLD" --module Key -o .local/base.json
python3 -B -m leanproofaudit snapshot --lean "$LEAN" --cwd "$NEW" --lean-path "$NEW" --module Key -o .local/new.json
python3 -B atlas.py audit robbins-rank-dyadic-decision-series .local/base.json .local/new.json
```

Exit **0** = structural policy passed, **1** = violation, **2** = invalid or indeterminate. A missing mapped declaration in the baseline cannot produce a pass. Verify that the two snapshots actually belong to the intended builds: record pins are reference metadata, not authentication. The graph maps only selected declarations. Unmapped changes still warrant review. The CI fixtures are synthetic and require no Lean compiler.

## Real local smoke test · 2026-12-28

Lean 4.37.0 (8ace68f13a4e75a6379035dc8cb6366221ca8c1d), separate temporary copies of the pinned Key.lean, 47 observed declarations, five mapped. No changes to the source repository.

| Temporary change | Observed result |
|---|---|
| Comment whitespace only | 0, identical snapshots |
| Name two local proof hypotheses | 1, two generated helper types changed under strict policy; no direct mapped claim |
| Append + 0 to the right-hand side in geom_exact | 1, type representation changed; rank.geom-exact flagged; review rank.rms-step, rank.work-step and rank.all-depths |

The final edit is deliberately mathematically harmless. A representation difference is **not** a theorem refutation. [Compact receipts](audit-receipts.json) include hashes, not the proof snapshots themselves.
