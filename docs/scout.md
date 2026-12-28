# Paper Scout · 论文选题

[Run on GitHub](https://github.com/zianyan233/proof-atlas/actions/workflows/scout.yml) · [Catalogue](../browse/README.md) · [Contribute](../CONTRIBUTING.md)

在 **Actions → Paper Scout → Run workflow** 输入 1–5 个数字格式的 arXiv 编号，以空格分隔，如 `2510.09128v2 2206.05080v3`。在运行摘要里查看原文位置、同源条目和可能重复的 Issue。示例用于测试查重，不是推荐重做的题目。操作在公开仓库中进行，请只输入允许公开的编号。

可以直接独立研究。想分享某条线索时，点击填写链接打开草稿；只有自己提交后才会创建 Issue。

**边界**：只处理有 HTML 全文的现代编号 arXiv 论文。按关键词及章节结构返回最多 15 个位置，优先列出开放问题章节；不上传论文全文。忽略版本号比对已记录的 arXiv 链接和最近 300 条 Issue，未覆盖所有别名和外部工作。相同来源不代表相同问题。命中可能是引用、已解决猜想或背景介绍；未命中也不代表没有问题。动手前请核对最新版本、后续研究和原题量词。

## Local use

Run independently with Python 3.10+ and curl. Only public arXiv HTML is fetched. No key is needed. No issue is created, assigned or changed by the scanner.

```sh
python3 scout.py 2510.09128v2 2206.05080v3
# Optional offline mode: provide <id>.html and a saved issue list.
mkdir -p .local
gh issue list --state all --limit 300 --json number,title,body > .local/issues.json
python3 scout.py --cache .local --issues .local/issues.json 2510.09128v2
```

A partial fetch returns exit 2; inspect any available matches and open missing papers manually. A hit is **not** evidence that a question remains unsolved. No automatic publication, autonomous research or mathematical verification is triggered.
