# Proof Atlas · 数学研究库

**[分类浏览](browse/README.md) · [搜索总表](browse/catalog.csv) · [证明依赖图](browse/claims.md) · [共同维护](CONTRIBUTING.md) · [English](README.md)**

这里收录 AI 辅助的数学与理论计算机研究，也提供开源工具，把 Lean 声明的变化追溯到需要复查的结论。由 [Yuanhongde Wang](https://orcid.org/0009-0002-0915-1481) 与贡献者维护。[个人网站](https://wangyuanhongde.com) · [合集 DOI](https://doi.org/10.5281/zenodo.24940197)

首批整理 **177 个独立项目 + 1 个研究笔记合集**，分为 11 个方向。条目含 181 个 DOI（含不同版本），另有合集 DOI 1 个。项目数不等于已解决猜想数。[原始中文索引](ARCHIVE.zh-CN.md) 保留历史表述，核验范围以[说明](docs/method.md)和原始证据为准。

## 从哪里开始？

| 要做的事 | 入口 |
|:---|:---|
| 扫描论文中的研究线索 | [运行论文扫描](https://github.com/zianyan233/proof-atlas/actions/workflows/scout.yml) · [使用方法](docs/scout.md) |
| 选题与查重 | [共同文献](browse/sources.md) · [正在研究的题](https://github.com/zianyan233/proof-atlas/issues) · [新建任务](https://github.com/zianyan233/proof-atlas/issues/new/choose) |
| 核对定理究竟证到了哪一步 | [三人九件 Chores EFX](browse/claims.md#chores-efx-3agent) · [Erdős #23 的局部平衡情形](browse/claims.md#erdos23-local-balance) |
| 检查 Lean 声明改动影响哪些结果 | [审计工具接入](docs/audit.md) · [Robbins 实例](browse/claims.md#robbins-rank-dyadic-decision-series) |
| 提交成果或纠错 | [研究与贡献指南](CONTRIBUTING.md) · [逐项目数据](data/records) |

## 研究方向

[公平分配](browse/division.md) · [社会选择与匹配](browse/choice.md) · [博弈与市场](browse/markets.md) · [在线算法](browse/online.md) · [学习理论](browse/learning.md) · [图论](browse/graphs.md) · [逻辑与可计算性](browse/logic.md) · [代数与几何](browse/structure.md) · [分析与概率](browse/analysis.md) · [数论](browse/arithmetic.md) · [合集](browse/notes.md)

[阶段研究与开放问题](docs/notes.md) 单列，不作为新增已解问题。索引汇总作者报告，不代表经过同行评议、首发认定或逐篇重新验证。

## 本地使用

Python 3.10 及以上。检索、建表和依赖追踪仅用标准库，比较 Lean 快照才需要额外工具。

```sh
python3 atlas.py search 公平分配
python3 atlas.py search --topic graphs --json
python3 atlas.py needs efx.nine
python3 atlas.py impact rank.geom-exact
python3 atlas.py check --views
```

## 最新预印本

[Robbins 最小排名](https://github.com/zianyan233/robbins-rank-dyadic-decision-series/releases/tag/v1.0.0) · [Condorcet 投票](https://github.com/zianyan233/exact-rat-degrees-condorcet-voting/releases/tag/v1.0.0) · [在线匹配](https://github.com/zianyan233/greedy-online-matching-with-sublinear-excess/releases/tag/v1.0.0) · [历史条目](ARCHIVE.zh-CN.md#最新预印本)

## 许可

本库新增工具、目录和配套文档采用 [MIT](LICENSE)。各篇论文、外部仓库与历史材料沿用原有许可。[适用范围](docs/method.md#licensing)
