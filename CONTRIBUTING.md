# Two-maintainer workflow · 两人协作

[Start an issue](https://github.com/zianyan233/research-papers/issues/new/choose) · [Current work](https://github.com/zianyan233/research-papers/issues) · [Data and evidence](docs/method.md) · [Lean review](docs/audit.md)

**认领一题，复核另一题。** 两人都可提题、证明、写程序和撰稿。每一题指定一名负责人，另一名是第二读者；换题可互换。仓库维护、技术复现、数学贡献和论文署名分别记录，不以权限、提交数或审查次数决定署名。

1. **查重、认领。** 搜索题号、作者、关键词、同一来源及现有 Issue。以原文版本、问题编号和量词为准。一个题一个 Issue，指定负责人及复核人，明确第一个能证伪的判断。协作库是公开的，只放允许公开的信息。
2. **平行研究。** 各自用分支 `research/<id>`，不在主分支上交换草稿。交接写在对应 Issue：确认了什么、证据在哪里、缺哪一步、下一步谁做。未获同意的稿件、个人信息、带下载者信息的文献不放到公开分支或 Issue。
3. **一篇一档。** 在 `data/records/<id>.json` 新增或更新一条记录。外部论文库保留自己的版本和许可。论文标题、作者顺序及贡献说明先由双方确认。不要从维护者名单自动推断作者。不同版本的 DOI 放进同一数组。
4. **交叉复核。** 建 PR，关联 Issue，请另一人独立对照原题，检查假设、删去前提的后果、反例的穷尽性、Lean 声明和外部证书。能复现的命令列明版本与结果；未复现的写明。若涉及撤回，将状态改为 withdrawn，用 impact 查下游。自动测试不代替数学判断。
5. **合并。** 建议另一人批准、检查通过后再合并。这是团队约定，并未强制开启分支保护。若两人同时改动生成文件，先合并各自 JSON，重新生成 browse/，不要手工拼接 CSV。合并后确认线上入口、证据链接和贡献说明。发现问题优先公开更正，保留历史记录。

## First contribution

Claim one precise question in Issues; have the other maintainer review the PR. Credit authorship by actual contribution and consent. Issue titles, review notes and code contributions are not automatic authorship. Put no confidential work on a public branch.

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
