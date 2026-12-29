# Proof Atlas

**[Browse by topic](browse/README.md) · [Searchable CSV](browse/catalog.csv) · [Proof dependencies](browse/claims.md) · [Contribute](CONTRIBUTING.md) · [简体中文](README.zh-CN.md)**

A bilingual catalogue of AI-assisted mathematics and theoretical computer science, with open-source tools for tracing how a changed Lean declaration affects other claims. Maintained by [Yuanhongde Wang](https://orcid.org/0009-0002-0915-1481) and contributors. [Personal site](https://wangyuanhongde.com) · [Archive DOI](https://doi.org/10.5281/zenodo.24940197)

**Founding snapshot:** 177 project repositories and one notes collection, organised into 11 topics. There are 181 record-level DOI links including versions, plus one archive DOI. These are **not** 178 solved conjectures. The [original index](ARCHIVE.md) preserves historical wording; use the [scope guide](docs/method.md) when interpreting evidence.

## Start with a question

| I want to… | Where to look |
|:---|:---|
| Scan papers for research leads | [Run Paper Scout](https://github.com/zianyan233/proof-atlas/actions/workflows/scout.yml) · [Guide](docs/scout.md) |
| Find related work | [Shared sources](browse/sources.md) · [Open research tasks](https://github.com/zianyan233/proof-atlas/issues) |
| Check exactly what a theorem assumes | [Three agents and nine chores](browse/claims.md#chores-efx-3agent) · [Local balance in Erdős #23](browse/claims.md#erdos23-local-balance) |
| Review a Lean refactor | [LeanProofAudit integration](docs/audit.md) · [Robbins example](browse/claims.md#robbins-rank-dyadic-decision-series) |
| Propose a new direction or report an error | [New issue](https://github.com/zianyan233/proof-atlas/issues/new/choose) · [Contribution guide](CONTRIBUTING.md) |

## Explore

[Fair division](browse/division.md) · [Social choice](browse/choice.md) · [Games and markets](browse/markets.md) · [Online algorithms](browse/online.md) · [Learning](browse/learning.md) · [Graphs](browse/graphs.md) · [Logic](browse/logic.md) · [Algebra and geometry](browse/structure.md) · [Analysis](browse/analysis.md) · [Number theory](browse/arithmetic.md) · [Collections](browse/notes.md)

[Partial studies](docs/notes.md) are separate from the preprint count. Research claims are author-reported. This catalogue is not peer review, a priority determination or an independent replay of all proofs.

## Use locally

Python 3.10+, standard library. Only the optional snapshot comparison needs [LeanProofAudit](https://github.com/zianyan233/lean-proof-audit).

```sh
python3 atlas.py search EFX
python3 atlas.py search --topic learning --json
python3 atlas.py needs efx.nine
python3 atlas.py impact rank.geom-exact
python3 atlas.py check --views
```

[Data model](docs/method.md) · [Test and contribute](CONTRIBUTING.md) · [Machine-readable records](data/records)

## Latest preprints

[Euclidean tree covers](https://github.com/zianyan233/soda-euclidean-tree-cover-d/releases/tag/v1.0.0) · [Infinite initial sums (citation correction)](https://github.com/zianyan233/jams-infinite-initial-sumsets/releases/tag/v1.0.1) · [Prefix averages](https://github.com/zianyan233/tocl-one-variable-prefix-averages/releases/tag/v1.0.0) · [Earlier entries](ARCHIVE.md#latest-preprints)

## License

[MIT](LICENSE) for the Atlas software, catalogue and accompanying documentation. [Scope and exceptions](docs/method.md#licensing): linked papers, separate repositories and archived material retain their own terms.
