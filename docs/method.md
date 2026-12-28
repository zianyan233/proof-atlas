# Reading the evidence · 核验口径

[Browse](../browse/README.md) · [Workflow](../CONTRIBUTING.md) · [Dependency examples](../browse/claims.md)

## Provenance

The bilingual catalogue was migrated from [70978f4](https://github.com/zianyan233/research-papers/tree/70978f47561fc0c39b36e6f8e2eaa542cb641d49). [English](../ARCHIVE.md) and [Chinese](../ARCHIVE.zh-CN.md) snapshots preserve the original text, including historical section counts and examples that should not be treated as a fresh audit. The original headline DOI refers to the archive and is not assigned to a project. Repeated release and table entries were merged by repository; three records carry two version DOIs each. Separate progress links are indexed under [notes](notes.md).

Initial census: 178 public repositories; 171 primary PDF paths, 176 trees containing Lean source (excluding lakefile.lean), and 125 verification descriptions from paper.json. These are inventories, **not** 176 complete formalizations. The PDF points to the observed repository revision; a DOI might refer to an earlier version. Project scopes are reported claims, not peer review, guarantees of correctness, or guarantees of originality. Original sources identify questions, not acceptance of the follow-up work at those venues.

## Evidence labels

| Label | Meaning |
|---|---|
| module | Substantial formal module reported for the specified result. May be a restricted result or an obstruction, not the entire source question. |
| scoped | Bounded, partial or otherwise scope-specific Lean evidence; check exact statements. |
| conditional | The named Lean conclusion explicitly takes outside premises. Inspect the witness or certificate separately. |
| python | Exact program checks reported without Lean in this record. |
| note / collection | Research notes or a collection, not a single completed solution. |

论文验证的范围与原题是否解决是两个问题。模块级证明可能只证明受限情形。比如三人九件的声明使用八件基础情形和外部叶节点条件；局部平衡三色图的定理不覆盖一般 Erdős #23。即使所有自动检查通过，也不代表论文已经同行评审。

## Record format

One UTF-8 JSON object per file in [data/records](../data/records). Filename stem equals the stable lowercase id. Use an existing primary topic from [topics](../data/topics.json). Supply title, authors in agreed order, evidence, scope, repository (HTTPS GitHub root), revision (full commit SHA), pdf (relative path or null), lean_files (nonnegative count), doi (array of bare DOIs), sources (array of label/HTTPS url pairs), claims (array). Optional: zh, scope_zh, verification, archive_line (one-based original English index line). No inference of novelty or attribution from a repository name. No external lookup is performed by check.

A claim has a globally unique key, status, statement, path, lines and requires (direct input keys). For Lean comparison add both module and declaration, matching the trusted baseline exactly. Use source for a located declaration, premise for an external input, candidate for a proposal, withdrawn for a retraction. A source link is not a proof-check receipt. The first maps are hand-selected slices, **not** full Lean dependency trees. No arrow is inferred from a common source URL, author or topic.

`needs` follows prerequisites. `impact` follows reverse edges, including between records. Mark an erroneous input withdrawn and rebuild; mapped downstream claims are displayed as needs-review, not silently deleted or declared false. Changes to statement, scope, revision or dependency lists require a new review. A maintainer must check unmapped uses separately.

## Licensing

The MIT license covers Proof Atlas software, its new catalogue and supporting documentation. The archived indexes, notes/ and updates/ preserve pre-existing material under its original terms; see e.g. the [separate update license](../updates/2026-12-22-hmw-ds-q6/LICENSE). No permission to reuse linked manuscripts, embedded third-party material or other repositories is granted by this index. LeanProofAudit is an optional separate Apache-2.0 project. No upstream source is vendored.
