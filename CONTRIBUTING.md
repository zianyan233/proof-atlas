# Research and contributions · 研究与贡献指南

[Paper Scout](docs/scout.md) · [Open an issue](https://github.com/zianyan233/proof-atlas/issues/new/choose) · [Data and evidence](docs/method.md) · [Lean checks](docs/audit.md)

**从感兴趣的问题开始。** 按自己的节奏选题、研究、核验和发布。有需要时，欢迎邀请感兴趣的人参与。

1. **找题。** 扫描论文或直接从原文出发，记下版本、题号、量词、已知结果和后续文献。查看同源条目及现有 Issue，区分同一篇论文的不同问题。
2. **研究。** 可在自己的分支上独立推进。想共享进度、避免撞题或征求建议时再开 Issue，简述问题、当前缺口和下一步。不要公开未获授权的草稿或私人通信。
3. **核验。** 对照原题自查证明、反例的穷尽性、Lean 声明和外部证书。写清哪些步骤实际运行过、哪些仍是纸面论证。需要时再邀请复核。自动测试不代替数学判断。
4. **入库。** 在 `data/records/<id>.json` 新增或更新一条记录。不同版本的 DOI 放进同一数组。保留原文许可，署名据实际贡献与作者同意确定；维护权限本身不代表论文署名。
5. **更新。** 重建目录并运行检查。有写权限的维护者可独立更新，外部贡献请提交 PR。若生成文件冲突，先解决 JSON 再生成目录。撤回命题时将状态改为 withdrawn，用 impact 查下游并记录更正。

## First contribution

Work independently or collaborate as needed. Issues are useful for sharing leads, not a prerequisite. Self-check the exact claim and evidence before publishing; a second opinion is optional. Maintainers can publish directly. External contributors can open a PR. Authorship follows actual contributions and consent, not repository access. Keep private drafts out of public branches.

Use [a simple record](data/records/robbins-rank-dyadic-decision-series.json) as a field reference, **not** as proof evidence for another project. Start with empty claims if no dependencies have been checked. For an existing project, edit its record rather than creating a reprint. The repository field must refer to a public GitHub project you have permission to index.

```sh
git switch -c research/your-topic
python3 atlas.py search "your keyword"
# Edit data/records/<id>.json; do not modify the frozen ARCHIVE files.
python3 atlas.py build
python3 atlas.py check --views
python3 -B -m unittest discover -s tests -v
git diff --check
```

Stage the specific record and regenerated views. Rebuild after resolving any record conflicts. See [optional integration](docs/audit.md) for full tests. Reviewers should inspect source, not execute untrusted Lean, Lake or shell scripts. The read-only CI job validates records and uses synthetic snapshots, not arbitrary paper code.

## Release policy

Changing a record does not publish a paper, mint a DOI, update another repository or trigger a research worker. Commit the original paper only after the named authors agree. A legacy release bot can still append to the two Latest sections; such entries need a record PR before they appear in search. Use the issue list rather than editing a global queue.
