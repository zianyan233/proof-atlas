[Proof Atlas](../README.md) · [中文](../README.zh-CN.md) · [CSV](catalog.csv) · [Map](claims.md) · [Topics](README.md)

# Graph theory & networks · 图论与网络

33 records · [Evidence labels / 核验口径](../docs/method.md) · DOI links follow the original entries.

## A clique-maximizing model with a negative eigenvalue

具有负特征值的团极值模型

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/non-ferromagnetic-clique-maximizing-model) · [Record](../data/records/non-ferromagnetic-clique-maximizing-model.json) · [PDF](https://github.com/zianyan233/non-ferromagnetic-clique-maximizing-model/blob/3b43d8cb013e8afa4e406f70db1e50a0a142f86f/paper/main.pdf) · [Tree · 6 Lean](https://github.com/zianyan233/non-ferromagnetic-clique-maximizing-model/tree/3b43d8cb013e8afa4e406f70db1e50a0a142f86f) · [10.5281/zenodo.25265344](https://doi.org/10.5281/zenodo.25265344)

Yuanhongde Wang

[Inventiones mathematicae 2020 · Sah–Sawhney–Stoner–Zhao, §1.4, converse after Theorem 1.14](https://arxiv.org/pdf/1809.09462v3#page=6). Refutes the converse for a fixed three-spin model, not arbitrary vertex fugacities. Lean checks the negative quadratic form and clique bound; equality and minimality are proved on paper.

[Inventiones mathematicae 2020 · Sah–Sawhney–Stoner–Zhao, §1.4, converse after Theorem 1.14](https://arxiv.org/pdf/1809.09462v3#page=6). 以固定三自旋模型反驳逆命题，不涉及任意顶点逸度。Lean 核验负二次型与团界，取等条件和最小性见正文。

**Reported checks** · Lean 4.33.1 checks the negative quadratic form and the clique inequality with roots defined by their unique nonnegative values. Equality and spin minimality are proved on paper. Exact Python checks cover 1,100 small graphs and five larger examples. All 3 axiom queries report only standard axioms.

[Source · Inventiones mathematicae 2020 · Sah–Sawhney–Stoner–Zhao, §1.4, converse after Theorem 1.14](https://arxiv.org/pdf/1809.09462v3#page=6)

## A Coefficientwise Factorization for Unique-Path Pairs in the Arboreal-Gas Bunkbed

**Python · 计算** · [Repository](https://github.com/hyj212121/arboreal-unique-path-factorization) · [Record](../data/records/arboreal-unique-path-factorization.json) · [PDF](https://github.com/hyj212121/arboreal-unique-path-factorization/blob/369921d7bdad4ea7b2c41c2164c262f188681b43/paper.pdf) · [10.5281/zenodo.25722277](https://doi.org/10.5281/zenodo.25722277) · [Dependencies](claims.md#arboreal-unique-path-factorization)

Huang Yongjian

Complete paper proof of the coefficientwise factorization for every connected finite simple base graph whose terminals have a unique simple path. The theorem allows arbitrary cyclic subgraphs attached to the path. It proves the arboreal-gas bunkbed inequality in this class and does not settle graphs with multiple terminal paths.

完整纸面证明任意连通有限简单基图中端点存在唯一简单路径时的系数级因子分解。定理允许路径上附着任意含环子图，解决该类的 arboreal-gas bunkbed 不等式，但不覆盖端点间存在多条路径的图。

**Reported checks** · The paper proof is complete for the stated theorem. Independent exact Python enumeration checks the factorization on all connected simple graphs through four vertices, two targeted six-vertex graphs with cyclic attachments, and 24 seeded connected five-vertex graphs, covering 387 unique-path terminal pairs with no discrepancy. No Lean formalization is claimed.

[Source · Arvind Ayyer, Svante Linusson and Mohan Ravichandran, The bunkbed problem and the random cluster model, arXiv:2509.18788v1. The paper formulates the arboreal-gas bunkbed inequality and records special cases and open directions.](https://arxiv.org/abs/2509.18788v1)

## A Constant Additive Gap for Distinguishing Graphs by Colour Refinement

颜色细化区分图的固定加性差距

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/colour-refinement-constant-gap) · [Record](../data/records/colour-refinement-constant-gap.json) · [PDF](https://github.com/zianyan233/colour-refinement-constant-gap/blob/92baafb17491e50474fe4e4d0338764a4413f071/paper/main.pdf) · [Tree · 15 Lean](https://github.com/zianyan233/colour-refinement-constant-gap/tree/92baafb17491e50474fe4e4d0338764a4413f071) · [10.5281/zenodo.25161099](https://doi.org/10.5281/zenodo.25161099)

Yuanhongde Wang

Answers the fixed-gap question in [Kiefer–de Mel, SODA 2026, §8](https://arxiv.org/pdf/2510.20802v1#page=39): for every n≥81, two simple n-vertex graphs are first distinguished in round n−66. Lean 4.33.1 checks the construction and first-distinction theorem; 66 is not claimed optimal.

解答 [Kiefer–de Mel，SODA 2026，§8](https://arxiv.org/pdf/2510.20802v1#page=39) 的固定差距问题：对每个 n≥81，构造两张 n 顶点简单图，恰在第 n−66 轮首次被区分。Lean 4.33.1 核验构造与首次区分定理，不声称 66 最优。

**Reported checks** · Lean 4.33.1: all 11 modules compiled from fresh project output, 37 standard-only core axiom reports and three axiom-free Mathlib equivalences. Two exact Python checks for n = 81 to 200; 20 base schedules.

[Source · SODA 2026 · Kiefer and de Mel](https://doi.org/10.1137/1.9781611978971.18)

[Source · Authors’ full version · arXiv:2510.20802v1, §8, pp. 39–40](https://arxiv.org/pdf/2510.20802v1#page=39)

## A gap below two for the standard SDP for correlation clustering

相关聚类标准 SDP 的积分间隙严格小于二

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/standard-sdp-correlation-clustering-below-two) · [Record](../data/records/standard-sdp-correlation-clustering-below-two.json) · [PDF](https://github.com/zianyan233/standard-sdp-correlation-clustering-below-two/blob/ff8dc7569ac0b5fec913072c98608cd2d05a602a/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/standard-sdp-correlation-clustering-below-two/tree/ff8dc7569ac0b5fec913072c98608cd2d05a602a) · [10.5281/zenodo.25738265](https://doi.org/10.5281/zenodo.25738265)

Yuanhongde Wang

[Cao et al., STOC 2024, unnumbered question between Theorems 1 and 2](https://arxiv.org/pdf/2404.17509#page=4). The manuscript proves OPT ≤ (399/200) SDP for minimum disagreements on every unweighted complete signed graph. The SDP uses nonnegative unit-vector inner products and triangle inequalities. Lean checks the local-to-global reduction, not the whole theorem.

[Cao 等 STOC 2024，定理 1 与 2 间无编号问题](https://arxiv.org/pdf/2404.17509#page=4)。对任意无权完全有符号图，论文证明最少分歧数不超过带非负内积、单位向量及三角约束的标准 SDP 值的 399/200 倍。Lean 核验局部到全局归约，并非全定理。

**Reported checks** · Lean 4.36.0 with local Mathlib: Key.lean, 16 standard-axiom checks. Pivot.standardReduction takes amplitude bounds, endpoint inequalities and finite subset moment laws as inputs. The paper constructs the Gaussian law. Two integer Bernstein implementations verify the scalar lemma over closed boxes, not sampled lengths. Run sh verify.sh in the supplied environment.

[Source · Cao, Cohen-Addad, Lee, Li, Newman and Vogl, STOC 2024, pp. 1605–1616, unnumbered question between Theorems 1 and 2](https://doi.org/10.1145/3618260.3649749)

[Source · Author full version, p. 4 and Appendix A, pp. 44–45](https://arxiv.org/pdf/2404.17509#page=44)

## A Hereditary Factorial Class Without Sparse Signed Tree Models

没有稀疏带符号树模型的遗传阶乘图类

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/factorial-graphs-without-sparse-signed-tree-models) · [Record](../data/records/factorial-graphs-without-sparse-signed-tree-models.json) · [PDF](https://github.com/zianyan233/factorial-graphs-without-sparse-signed-tree-models/blob/88d005c3befcb483cb652515b9339694f538c123/paper/main.pdf) · [Tree · 11 Lean](https://github.com/zianyan233/factorial-graphs-without-sparse-signed-tree-models/tree/88d005c3befcb483cb652515b9339694f538c123) · [10.5281/zenodo.25136678](https://doi.org/10.5281/zenodo.25136678)

Yuanhongde Wang

A hereditary factorial class of bipartite incidence graphs does not admit sparse signed tree models. Every four-cycle-free graph with n vertices and m edges needs at least m−n signed transversal pairs. This answers ICALP 2026 article 40, Question 6.

回答 ICALP 2026 第 40 篇问题 6：无四边形的图至少需要 m−n 个带符号横对；因此存在计数为阶乘级但不具有稀疏模型的遗传图类。

**Reported checks** · 11 Lean 4.33.1 modules and 57 standard-only reports verify the signed-pair obstruction, labeled count and finite-field examples. Four exact scripts and an independent cold replay passed; the tree-to-support translation appears in the paper.

## Adding One to Mim-Width

让 mim-width 恰好增加一的图变换

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/mim-width-add-one) · [Record](../data/records/mim-width-add-one.json) · [PDF](https://github.com/zianyan233/mim-width-add-one/blob/fb0178d39a0c9a400bac765a66732bb76d351a57/paper/main.pdf) · [Tree · 18 Lean](https://github.com/zianyan233/mim-width-add-one/tree/fb0178d39a0c9a400bac765a66732bb76d351a57) · [10.5281/zenodo.25136458](https://doi.org/10.5281/zenodo.25136458)

Yuanhongde Wang

An explicit polynomial graph operation adds exactly one to ordinary mim-width, with a separate exact increment for linear mim-width. This answers ICALP 2026 article 83 §5's additive question and gives recognition hardness for every fixed threshold c≥2. A separate quartet construction gives a fixed gap c versus 2c.

回答 ICALP 2026 第 83 篇 §5 的加一问题：普通与线性 mim-width 分别有精确加一变换；所有固定阈值 c≥2 的识别为 NP 完全，另给固定 c 对 2c 的间隙。

**Reported checks** · 17 Lean 4.33.1 theorem modules and 142 standard-only probes verify the graph operators, decomposition projection and fixed-threshold reduction core. Two exact test suites and independent clean replay passed. External hardness and ETH transfers are given in the paper.

## Arbitrary-root chordal arborescence pivot Gray codes

弦图任意根树形图的枢轴 Gray 码

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/chordal-arborescence-pivot-gray-code) · [Record](../data/records/chordal-arborescence-pivot-gray-code.json) · [PDF](https://github.com/zianyan233/chordal-arborescence-pivot-gray-code/blob/eb19b0df42ea92fa038f6e89fe2c678c4285a6fd/paper/main.pdf) · [Tree · 2 Lean](https://github.com/zianyan233/chordal-arborescence-pivot-gray-code/tree/eb19b0df42ea92fa038f6e89fe2c678c4285a6fd) · [10.5281/zenodo.25143283](https://doi.org/10.5281/zenodo.25143283)

Yuanhongde Wang

Answers Liu–Wong’s 2026 preprint, §5: arbitrary prescribed root; initial tree plus one parent update per step on a chordal graph in O(n + m + output count) total time. No cyclic claim.

回答 Liu–Wong 2026 预印本 §5：任意指定根，首棵树后逐条输出枢轴改动，弦图总时间 O(n + m + 树数)。不声称循环顺序。

**Reported checks** · Lean 4.33.1 + Mathlib checks unique coverage, parent transitions and the exchange and cost lemmas; 77 standard-only axiom probes. Full RAM complexity is proved on paper. Independent integer determinant and exact generation checks included.

[Source · Liu–Wong 2026 preprint · §5, p. 26](https://arxiv.org/pdf/2610.37783v1#page=26)

## Chordal Vertex Deletion Separates Atoms from Graphs Without Simplicial Vertices (Dagstuhl 25041 §4.3)

Chordal Vertex Deletion Separates Atoms from Graphs Without Simplicial Vertices（Dagstuhl 25041 §4.3）

**Lean module · 模块** · [Repository](https://github.com/zianyan233/dagstuhl-atoms-chordal-vertex-deletion) · [Record](../data/records/dagstuhl-atoms-chordal-vertex-deletion.json) · [PDF](https://github.com/zianyan233/dagstuhl-atoms-chordal-vertex-deletion/blob/0c6fca3c7191db1b3bcc2cb32d0c09d62188786d/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/dagstuhl-atoms-chordal-vertex-deletion/tree/0c6fca3c7191db1b3bcc2cb32d0c09d62188786d) · [10.5281/zenodo.25120743](https://doi.org/10.5281/zenodo.25120743)

Yuanhongde Wang

Resolves Dagstuhl 25041 §4.3: proves Chordal Vertex Deletion strictly separates clique-cutset atoms from graphs without simplicial vertices, with Lean 4 formalization and exhaustive small-graph verification.

解决 Dagstuhl 25041 §4.3：证明弦图点删问题（Chordal Vertex Deletion）严格分离无团割原子与无单纯顶点图类，附 Lean 4 形式化与穷举小图验证。

## Clique sums and planar duality for inverse powers of spanning-tree polynomials

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/scott-sokal-clique-duality) · [Record](../data/records/scott-sokal-clique-duality.json) · [PDF](https://github.com/zianyan233/scott-sokal-clique-duality/blob/65b016d64abaef56fd0a572e2d54255c602d771b/paper/main.pdf) · [Tree · 9 Lean](https://github.com/zianyan233/scott-sokal-clique-duality/tree/65b016d64abaef56fd0a572e2d54255c602d771b) · [10.5281/zenodo.25216004](https://doi.org/10.5281/zenodo.25216004)

Yuanhongde Wang

[Acta Mathematica · Scott–Sokal, §7.1 remarks (1)–(2), pp. 376–377](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6797-11511_2014_Article_121.pdf#page=54). Proves clique-sum closure and gives planar-duality counterexamples for non-half-integer exponents above one. The 34 Lean checks cover abstract finite differences and an octahedral certificate.

[Acta Mathematica · Scott–Sokal, §7.1 remarks (1)–(2), pp. 376–377](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6797-11511_2014_Article_121.pdf#page=54). 证明任意阶团和封闭，并给出大于 1 的非半整数指数下平面对偶失效的反例。34 项 Lean 检查覆盖抽象有限差分和八面体证书。

**Reported checks** · Proves clique-sum closure and gives planar-duality counterexamples for non-half-integer exponents above one. The 34 Lean checks cover abstract finite differences and an octahedral certificate.

[Source · Acta Mathematica · Scott–Sokal, §7.1 remarks (1)–(2), pp. 376–377](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6797-11511_2014_Article_121.pdf#page=54)

## Coloring 2-Dicolorable Digraphs with Any Fixed Number of Colors Is NP-Hard

两色可着色有向图上的定色数困难性

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/interval-dicoloring-hardness) · [Record](../data/records/interval-dicoloring-hardness.json) · [PDF](https://github.com/zianyan233/interval-dicoloring-hardness/blob/d7093d0d0c2e9994c170c483c7d467759aa4c611/paper/main.pdf) · [Tree · 5 Lean](https://github.com/zianyan233/interval-dicoloring-hardness/tree/d7093d0d0c2e9994c170c483c7d467759aa4c611) · [10.5281/zenodo.25136297](https://doi.org/10.5281/zenodo.25136297)

Yuanhongde Wang

For every fixed k≥2, finding a k-dicoloring of a 2-dicolorable oriented graph is NP-hard, even with a valid (k+1)-dicoloring supplied and with only monochromatic directed triangles forbidden. This answers ICALP 2026 article 53, Question 2, not the separate subpolynomial-color or tournament questions.

回答 ICALP 2026 第 53 篇问题 2：即使已给出 k+1 色方案，且输出只须避免单色有向三角形，在承诺两色可行的定向图上找固定 k 色仍是 NP-hard。

**Reported checks** · Five Lean 4.33.1 modules and 29 standard-only probes check the reduction and graph bounds. Independent clean builds and exact ordered-interval tests pass; the source NP-hardness and reduction time are justified in the paper.

## Conditional dicoloring approaches

有向图染色的条件性方法

**Note · 研究笔记** · [Repository](https://github.com/zianyan233/icalp53-dicoloring-conditional-notes) · [Record](../data/records/icalp53-dicoloring-conditional-notes.json) · [PDF](https://github.com/zianyan233/icalp53-dicoloring-conditional-notes/blob/d9dce61ad58c0623a6a3cf34128e504f5350e616/paper/main.pdf) · [10.5281/zenodo.25150068](https://doi.org/10.5281/zenodo.25150068)

Yuanhongde Wang

**Unsolved research note** on the separate [ICALP 2026 article 53, §4 vertex-exponent question](https://drops.dagstuhl.de/storage/00lipics/lipics-vol374-icalp2026/LIPIcs.ICALP.2026.53/LIPIcs.ICALP.2026.53.pdf#page=19). Conditional rank/block recovery and tested barriers; no unrestricted improvement.

**未解研究笔记**：[ICALP 2026 第 53 篇 §4 的顶点数指数问题](https://drops.dagstuhl.de/storage/00lipics/lipics-vol374-icalp2026/LIPIcs.ICALP.2026.53/LIPIcs.ICALP.2026.53.pdf#page=19)。列出低秩或分块条件结论及方法障碍，没有无条件改进。

**Reported checks** · Lean 4.33.1 conditional cores and exact Python checks. Not an end-to-end implementation or full solution.

[Source · ICALP 2026, article 53, Section 4 · unnumbered vertex-exponent question](https://drops.dagstuhl.de/storage/00lipics/lipics-vol374-icalp2026/LIPIcs.ICALP.2026.53/LIPIcs.ICALP.2026.53.pdf#page=19)

## Directed Low Rank MSO Is Slice-Wise Polynomial

有向低秩 MSO 的切片多项式时间算法

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/directed-low-rank-mso) · [Record](../data/records/directed-low-rank-mso.json) · [PDF](https://github.com/zianyan233/directed-low-rank-mso/blob/b8324b1102acdbe9434140f9b7f5a40bbd8c73a3/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/directed-low-rank-mso/tree/b8324b1102acdbe9434140f9b7f5a40bbd8c73a3) · [10.5281/zenodo.25225125](https://doi.org/10.5281/zenodo.25225125)

Yuanhongde Wang

[LICS 2026 · Bojańczyk et al., Low Rank MSO, §7, Question 28, p. 22:19](https://drops.dagstuhl.de/storage/00lipics/lipics-vol380-lics2026/LIPIcs.LICS.2026.22/LIPIcs.LICS.2026.22.pdf#page=19). Every fixed directed low-rank MSO sentence in the source model is decidable in polynomial time; the exponent may depend on the sentence. Lean verifies seven semantic construction and compilation results, not the external complexity theorem.

[LICS 2026 · Bojańczyk et al., Low Rank MSO, §7, Question 28, p. 22:19](https://drops.dagstuhl.de/storage/00lipics/lipics-vol380-lics2026/LIPIcs.LICS.2026.22/LIPIcs.LICS.2026.22.pdf#page=19). 原文模型下，每条固定句子可在多项式时间判定，指数允许依赖句子。Lean 核验七项编码和语义归约结论，不含外部复杂度定理。

**Reported checks** · Lean 4.33.1 checks seven results on the encoding, arc recovery, coherent cuts, the 1 + 2k rank cap, profile counts and semantic compilation. The paper expands the first-order guards, proves the sharper rank bound and applies published Corollary 5.

[Source · LICS 2026 · Bojańczyk et al., Low Rank MSO, §7, Question 28, p. 22:19](https://drops.dagstuhl.de/storage/00lipics/lipics-vol380-lics2026/LIPIcs.LICS.2026.22/LIPIcs.LICS.2026.22.pdf#page=19)

## Every multiplicity threshold for precoloring extension: Disjoint neighborhoods that meet every cycle of a core

预着色扩张的每一道重数门槛：以互不相交的邻域截断核心中的所有环

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/dagstuhl-19271-precoloring-multiplicity) · [Record](../data/records/dagstuhl-19271-precoloring-multiplicity.json) · [PDF](https://github.com/zianyan233/dagstuhl-19271-precoloring-multiplicity/blob/fa212b59832794a8406331c83c16d56005c965e6/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/dagstuhl-19271-precoloring-multiplicity/tree/fa212b59832794a8406331c83c16d56005c965e6) · [10.5281/zenodo.25754363](https://doi.org/10.5281/zenodo.25754363)

Yuanhongde Wang

[Zsolt Tuza, Dagstuhl Seminar 19271, §4.6, Problem 1, p. 141](https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume09/issue06/19271/DagRep.9.6.125/DagRep.9.6.125.pdf#page=17). For every fixed integer t > 1 we construct a polynomially recognizable class of connected graphs on which t-PrExt is in P for any input integer k ≥ 0 and any proper precoloring of an induced subgraph within the bound, but (t+1)-PrExt is NP-complete even at k = 4t+5 with independent pins. The bound counts occurrences of each color in the input only. No hereditary-class claim or solution to Problem 2. The complexity proof is on paper.

[Zsolt Tuza，Dagstuhl 19271，§4.6 问题 1，第 141 页](https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume09/issue06/19271/DagRep.9.6.125/DagRep.9.6.125.pdf#page=17)。对每个固定整数 t>1，构造一个可多项式识别的连通图类。每色至多预用 t 次时对任意输入整数 k≥0 及任意诱导子图上的合法预着色有多项式算法；改为 t+1 次即 NP 完全，甚至可固定 k=4t+5 且预着色点独立。重数只限输入。不要求遗传性，不涉及问题 2。完整复杂度证明在正文。

**Reported checks** · Lean 4.36.0 with Std only; 14 axiom reports. Counting from block totals, graph restoration, list elimination along any valid supplied order, extension versus a passing branch under the local hypotheses, and the path and compressed SAT equivalences are formalized. Partition search, derivation of the hypotheses and order, graph assembly, and complexity bounds are on paper. Standard-library Python regression: 39 graphs (33 yes, 6 no). PDF built separately with cached Tectonic.

[Source · Zsolt Tuza · Dagstuhl Reports 9(6), Seminar 19271, §4.6, Problem 1, p. 141](https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume09/issue06/19271/DagRep.9.6.125/DagRep.9.6.125.pdf#page=17)

[Source · Graph Colouring: from Structure to Algorithms, 125–142 (2019)](https://doi.org/10.4230/DagRep.9.6.125)

[Source · Biró, Hujter &amp; Tuza · interval graphs, Theorems 4.1 and 5.1](https://doi.org/10.1016/0012-365X%2892%2990646-W)

[Source · Hujter &amp; Tuza · bipartite list simulation, Lemmas 2.2–2.4](https://math.bme.hu/~hujter/prext2.pdf#page=3)

[Source · Chlebíková &amp; Jansen · degeneracy and safe elimination](https://doi.org/10.1016/j.disc.2005.12.049)

[Source · Marx · chordal graphs, Theorem 4.1](https://www.cs.bme.hu/~dmarx/papers/marx-chordal-prext.pdf)

## Exact Global Minimum Cut in Directed Graphs with Truly Subquadratic Cut Queries

用严格次二次规模的割查询求有向图的精确全局最小割

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/subquadratic-directed-mincut-queries) · [Record](../data/records/subquadratic-directed-mincut-queries.json) · [PDF](https://github.com/zianyan233/subquadratic-directed-mincut-queries/blob/2296ab3b78a11e4fee7033919ec1091fe9a9fda1/paper/main.pdf) · [Tree · 2 Lean](https://github.com/zianyan233/subquadratic-directed-mincut-queries/tree/2296ab3b78a11e4fee7033919ec1091fe9a9fda1) · [10.5281/zenodo.25264565](https://doi.org/10.5281/zenodo.25264565)

Yuanhongde Wang

[arXiv:2607.26630v2 · Bals, Tinca and Nazari, §10 (p. 25)](https://arxiv.org/pdf/2607.26630v2#page=25). Finds an exact cut in simple unweighted digraphs with probability at least 1−exp(−2) using O(n^(11/6) log(2n)) queries. Lean checks finite implications, not the probability or query bounds.

[arXiv:2607.26630v2 · Bals, Tinca and Nazari, §10 (p. 25)](https://arxiv.org/pdf/2607.26630v2#page=25). 对简单无权有向图，以至少 1−exp(−2) 的概率用 O(n^(11/6) log(2n)) 次查询找到精确最小割。Lean 核验有限推论，不含概率与查询复杂度界。

**Reported checks** · Lean 4.33.1 checks the finite identities, degree bound, row restriction, transpose and terminal witness implications, but not the oracle primitives, probability analysis, query bound or communication lower bound. All 11 axiom reports list standard axioms only. Python checks finite instances with reference implementations of the oracle interfaces.

[Source · arXiv:2607.26630v2 · Bals, Tinca and Nazari, §10 (p. 25)](https://arxiv.org/pdf/2607.26630v2#page=25)

## Exact Recurrences and Structural Barriers for Counting Labeled Graphs with Vertex Cover $\le k$ (Dagstuhl 25041 §4.4)

Exact Recurrences and Structural Barriers for Counting Labeled Graphs with Vertex Cover $\le k$（Dagstuhl 25041 §4.4）

**Lean module · 模块** · [Repository](https://github.com/zianyan233/vertex-cover-counting-barriers) · [Record](../data/records/vertex-cover-counting-barriers.json) · [Tree · 9 Lean](https://github.com/zianyan233/vertex-cover-counting-barriers/tree/53e5c3f1ec44cfb330a5c31e4874d42a23a85092) · [10.5281/zenodo.25120747](https://doi.org/10.5281/zenodo.25120747)

Yuanhongde Wang

Formalizes exact $n > 2k$ recurrence ($2^{o(n^2)}$ for $k = o(n)$), polynomial-time diagonal correction at $n = 2k$, sharpened interior bound, and rank/LP-kernel barriers (uniform $2^{o(n^2)}$ remains open).

形式化 $n > 2k$ 精确递推（$k = o(n)$ 时达 $2^{o(n^2)}$）、$n = 2k$ 多项式时间对角修正、加强的内部计数界，以及固定边布局/容斥/半整数 LP 核障碍（统一 $2^{o(n^2)}$ 仍开放）。

## Functionally Equivalent Annotated Parameters Can Define Different Logics

函数等价的带标注参数可以定义不同的逻辑

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/cmso-fragment-separation-without-dp) · [Record](../data/records/cmso-fragment-separation-without-dp.json) · [PDF](https://github.com/zianyan233/cmso-fragment-separation-without-dp/blob/c238a020d069b89c93c8adab7ad940faa0754149/paper/main.pdf) · [Tree · 4 Lean](https://github.com/zianyan233/cmso-fragment-separation-without-dp/tree/c238a020d069b89c93c8adab7ad940faa0754149) · [10.5281/zenodo.25264627](https://doi.org/10.5281/zenodo.25264627)

Yuanhongde Wang

[LICS 2026 · Sau et al., §11, item 2 (p. 80:23), functional equivalence without dp](https://drops.dagstuhl.de/storage/00lipics/lipics-vol380-lics2026/LIPIcs.LICS.2026.80/LIPIcs.LICS.2026.80.pdf#page=23). Separates the general CMSO implication without disjoint paths, not the two example pairs. Lean checks monotonicity, a translation and the separating sentence; the reverse translation is on paper.

[LICS 2026 · Sau et al., §11, item 2 (p. 80:23), functional equivalence without dp](https://drops.dagstuhl.de/storage/00lipics/lipics-vol380-lics2026/LIPIcs.LICS.2026.80/LIPIcs.LICS.2026.80.pdf#page=23). 在不含不交路径谓词的 CMSO 中反驳一般蕴涵，不处理两个指定实例。Lean 核验单调性、正向翻译与区分句，逆向翻译见正文。

**Reported checks** · Lean 4.33.1 checks the parameter bounds and monotonicity, the size-fragment translation, the back-and-forth obstruction and the separating sentence. The reverse translation and annotated-extension description are proved on paper. Python checks 1,100 graphs, 586,243 minor operations and three finite games. All 6 axiom queries report only standard axioms.

[Source · LICS 2026 · Sau et al., §11, item 2 (p. 80:23), functional equivalence without dp](https://drops.dagstuhl.de/storage/00lipics/lipics-vol380-lics2026/LIPIcs.LICS.2026.80/LIPIcs.LICS.2026.80.pdf#page=23)

## Gaussian projections of maximum Euclidean tours

最大欧氏旅行商巡回的高斯投影

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/gaussian-projections-max-tsp) · [Record](../data/records/gaussian-projections-max-tsp.json) · [PDF](https://github.com/zianyan233/gaussian-projections-max-tsp/blob/54eaf3343748f2514b41e0456351acff4dc42309/paper/main.pdf) · [Tree · 3 Lean](https://github.com/zianyan233/gaussian-projections-max-tsp/tree/54eaf3343748f2514b41e0456351acff4dc42309) · [10.5281/zenodo.25236043](https://doi.org/10.5281/zenodo.25236043)

Yuanhongde Wang

[ICML 2025 · Gao et al., Appendix E, p. 21 (PMLR p. 18383), conjecture preceding Theorem E.1](https://raw.githubusercontent.com/mlresearch/v267/main/assets/gao25e/gao25e.pdf#page=21). Proves the Gaussian optimal-value bound; Lean checks seven finite geometric and deterministic steps, not the probability argument or arbitrary tour lifting.

[ICML 2025 · Gao et al., Appendix E, p. 21 (PMLR p. 18383), conjecture preceding Theorem E.1](https://raw.githubusercontent.com/mlresearch/v267/main/assets/gao25e/gao25e.pdf#page=21). 证明高斯投影的最优值界；Lean 核验七个有限几何与确定性步骤，不涵盖概率论证或任意巡回的提升。

**Reported checks** · Lean 4.33.1 verifies endpoint balancing, recentering, the joining recurrence and the deterministic factor comparison under explicit median, matching/joining and projection event inputs. Seven axiom reports use only the standard axioms. The paper proves realization of the inputs, Gaussian concentration and sharpness. The exact Python checker verifies 7,984 path joins and additional integer/rational geometric cases.

[Source · ICML 2025 · Gao et al., Appendix E, p. 21 (PMLR p. 18383), conjecture preceding Theorem E.1](https://raw.githubusercontent.com/mlresearch/v267/main/assets/gao25e/gao25e.pdf#page=21)

## Linear-Radius NP-Hardness for Sidestep Hamiltonian Cycle under Edge Edits (Dagstuhl 25041 §4.1 / ESA 2026)

Linear-Radius NP-Hardness for Sidestep Hamiltonian Cycle under Edge Edits（Dagstuhl 25041 §4.1 / ESA 2026）

**Lean module · 模块** · [Repository](https://github.com/zianyan233/sidestep-hamiltonian-linear-radius) · [Record](../data/records/sidestep-hamiltonian-linear-radius.json) · [PDF](https://github.com/zianyan233/sidestep-hamiltonian-linear-radius/blob/c6c0c8c825518534eb4cbafb1bdf1f140a2ae64f/paper/main.pdf) · [Tree · 4 Lean](https://github.com/zianyan233/sidestep-hamiltonian-linear-radius/tree/c6c0c8c825518534eb4cbafb1bdf1f140a2ae64f) · [10.5281/zenodo.25120739](https://doi.org/10.5281/zenodo.25120739)

Yuanhongde Wang

Proves NP-hardness at a linear radius, settling the asymptotic scale alongside the known linear algorithmic bound. **The exact tractability threshold remains open.** Lean checks the core graph-reduction and rounding lemmas, not the end-to-end NP-hardness argument.

证明线性半径上的 NP-hardness，结合已知线性算法界确定渐近量级。**最小可解半径的精确常数仍未确定。** Lean 验证归约核心图论引理与取整，不是 NP-hardness 的端到端形式化。

## Linear-Surplus Ramsey Multiplicity and Exact Stability for Odd Cycles

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/odd-cycle-ramsey-multiplicity) · [Record](../data/records/odd-cycle-ramsey-multiplicity.json) · [PDF](https://github.com/zianyan233/odd-cycle-ramsey-multiplicity/blob/982e73e7bdd6c1805c628976c0251a6128fd23f7/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/odd-cycle-ramsey-multiplicity/tree/982e73e7bdd6c1805c628976c0251a6128fd23f7) · [10.5281/zenodo.24940191](https://doi.org/10.5281/zenodo.24940191)

Yuanhongde Wang

Selected algebraic or finite checks only. The general argument is on paper.

局部代数引理或有限实例核验；一般论证依赖纸面证明。

## Locally Balanced Weighted Three-Colourings for Erdős Problem #23

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/erdos23-local-balance) · [Record](../data/records/erdos23-local-balance.json) · [PDF](https://github.com/zianyan233/erdos23-local-balance/blob/058ba2952e71fc619c6fc35410097762b4ae1d19/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/erdos23-local-balance/tree/058ba2952e71fc619c6fc35410097762b4ae1d19) · [10.5281/zenodo.25120749](https://doi.org/10.5281/zenodo.25120749) · [Dependencies](claims.md#erdos23-local-balance)

Yuanhongde Wang

Partial result for Erdős #23: proves the exact $1/25$ weighted bipartization bound for locally balanced weighted three-colourable triangle-free graphs (general #23 remains open).

Erdős #23 部分结果：证明局部平衡加权三色无三角图满足精确 $1/25$ 二分删边界（一般 #23 仍开放）。

## Near balance and exact separation fairness for grid two-forests

网格生成二森林的近均分计数与严格平分下的分离公平性

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/near-balanced-grid-forests) · [Record](../data/records/near-balanced-grid-forests.json) · [PDF](https://github.com/zianyan233/near-balanced-grid-forests/blob/af9234ff00c44103aaee25998a11cc4da0b63f29/paper/main.pdf) · [Tree · 25 Lean](https://github.com/zianyan233/near-balanced-grid-forests/tree/af9234ff00c44103aaee25998a11cc4da0b63f29) · [10.5281/zenodo.25842001](https://doi.org/10.5281/zenodo.25842001)

Yuanhongde Wang

Uniform spanning two-forests on even-area rectangular grids, arbitrary aspect ratio. With m half the area and k the shorter side, the probability ratio p(m)/p(m−j) is 1/2 + O(j sqrt(log k/k)) for positive j=o(sqrt(k/log k)). This resolves Conjecture 1 and, via local comparison with a fixed positive penalty, gives constant separation fairness at exact balance for sufficiently large dimensions. The fixed-offset comparison extends to bounded widths. Two districts only.

在面积为 2m 的矩形网格上均匀取恰有两棵树的生成森林。当短边 k 趋于无穷时，较小部分恰为 m 与恰为 m−j 的概率比为 1/2 + O(j √(log k/k))，适用于正整数 j=o(√(k/log k))，不限长宽比。由局部观测比较和平滑分离定理还得到严格平分时相邻点同区概率的常数下界。仅限两个区。Lean 核验局部改造、编码、给定分层数据下的有限比较及加权转移；网格实例化与渐近结论等见纸证。

**Reported checks** · Lean 4.36.0, mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842. All 25 modules exited 0 under warnings-as-errors. All 49 axiom reports use only propext, Classical.choice and Quot.sound. The finite switch, repair and entropy arguments, quantitative three-offset comparison from stratum data, and weighted probability comparison are verified. Grid instantiation, asymptotics and use of the smooth theorem are paper arguments. Three independent-check scripts exited 0. Independent replay with Lean 4.37: all 25 original modules pass with warnings as errors, all 49 axiom reports exactly match the archival reports, and three Python replays are byte-identical. Original Lean 4.36 archive remains intact.

[Source · H. Chen, K. Munagala and G. S. Sankar, Balanced Spanning Tree Distributions Have Separation Fairness, SODA 2026, pp. 2337–2402](https://doi.org/10.1137/1.9781611978971.84)

[Source · Author version, Definition 4: tree-weighted partitions](https://arxiv.org/pdf/2509.15137v2#page=8)

[Source · Author version, section 6: exact separation fairness and Conjecture 1, p. 42](https://arxiv.org/pdf/2509.15137v2#page=42)

[Source · Author version, Theorem 1: fixed-penalty separation fairness](https://arxiv.org/pdf/2509.15137v2#page=4)

[Source · Cannon, Pegden and Tucker-Foltz, Lemma 12: central-edge splitting probability](https://arxiv.org/pdf/2310.15152v3#page=11)

## Neighborly Graph Metrizability via Punctured Triangle Diagrams

邻边可度量图的穿孔三角图刻画

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/neighborly-graph-metrizability) · [Record](../data/records/neighborly-graph-metrizability.json) · [PDF](https://github.com/zianyan233/neighborly-graph-metrizability/blob/f6d84de99f262ad901d30751972f356c7c2e1999/paper/main.pdf) · [Tree · 11 Lean](https://github.com/zianyan233/neighborly-graph-metrizability/tree/f6d84de99f262ad901d30751972f356c7c2e1999) · [10.5281/zenodo.25133652](https://doi.org/10.5281/zenodo.25133652)

Yuanhongde Wang

Answers the weak neighborly classification question in OWR 1/2026 with a graph-interval catalogue. Eight missing edges is the sharp threshold for failure at each order at least seven.

用可生成的图区间精确刻画 OWR 1/2026 的允许并列最短路情形。对每个至少七个顶点的阶数，失败图最少恰缺八条边。

**Reported checks** · 11 Lean 4.33.1 modules check the finite and algebraic arguments. Independent exact scripts and cold Lean replay. The boundary for graphs of order at most six is a cited result.

## Odd-size inversions and arc connectivity in tournaments

锦标赛中奇数规模反转与弧连通性

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/tournament-inversions-arc-connectivity) · [Record](../data/records/tournament-inversions-arc-connectivity.json) · [PDF](https://github.com/zianyan233/tournament-inversions-arc-connectivity/blob/020929c95bcdb5b8d0677baff39e80f2b9de2aba/paper/main.pdf) · [Tree · 2 Lean](https://github.com/zianyan233/tournament-inversions-arc-connectivity/tree/020929c95bcdb5b8d0677baff39e80f2b9de2aba) · [10.5281/zenodo.25222208](https://doi.org/10.5281/zenodo.25222208)

Yuanhongde Wang

[MFCS 2026 · Hörsch–Picasarri-Arrieta, Question 17](https://drops.dagstuhl.de/storage/00lipics/lipics-vol386-mfcs2026/html/LIPIcs.MFCS.2026.52/LIPIcs.MFCS.2026.52.html#Thmtheorem17). A six-vertex tournament with underlying min-cut five cannot be made 2-arc-strong by triple inversions. Lean checks the existential witness; the general tournament threshold is proved in the manuscript.

[MFCS 2026 · Hörsch–Picasarri-Arrieta, Question 17](https://drops.dagstuhl.de/storage/00lipics/lipics-vol386-mfcs2026/html/LIPIcs.MFCS.2026.52/LIPIcs.MFCS.2026.52.html#Thmtheorem17). 六顶点反例的底图最小割为 5，但任意序列的三顶点反转都无法使其达到 2 弧强连通。Lean 核对该存在性反例；一般锦标赛阈值见正文。

**Reported checks** · Lean 4.33.1 checks the six-vertex existential answer. The more general tournament-order theorem has a mathematical proof, not an end-to-end Lean verification.

[Source · MFCS 2026 · Hörsch–Picasarri-Arrieta, §3, Question 17](https://drops.dagstuhl.de/storage/00lipics/lipics-vol386-mfcs2026/html/LIPIcs.MFCS.2026.52/LIPIcs.MFCS.2026.52.html#Thmtheorem17)

## Random access to a cyclic pivot Gray code for labelled trees

带标签生成树的循环枢轴格雷码及其随机访问

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/cayley-pivot-random-access) · [Record](../data/records/cayley-pivot-random-access.json) · [PDF](https://github.com/zianyan233/cayley-pivot-random-access/blob/8e26ebadb2dc1f64986588360827c7b68cc30f59/paper/main.pdf) · [Tree · 2 Lean](https://github.com/zianyan233/cayley-pivot-random-access/tree/8e26ebadb2dc1f64986588360827c7b68cc30f59) · [10.5281/zenodo.25142719](https://doi.org/10.5281/zenodo.25142719)

Yuanhongde Wang

Addresses the complete-graph indexing target in SICOMP 2024 §9: a cyclic pivot order with mutually inverse polynomial-time rank and unrank. Not the first pivot order, and not an index for GenG.

回应 SICOMP 2024 §9 的完全图生成树索引目标：给出循环枢轴顺序及其同序多项式时间排名和反排名。不是第一个枢轴次序，也不为 GenG 的指定次序索引。

**Reported checks** · Lean 4.33.1 + Mathlib: combinatorics, inverse laws, cyclic pivots, and the binary suffix-interval property; 98 standard-only axiom reports. Independent exact Prüfer checks covered 18,247 small trees and 525 larger boundary and randomized queries.

[Source · SICOMP 2024 · §9, final question](https://wrap.warwick.ac.uk/id/eprint/177074/7/WRAP-traversing-combinatorial-0-1-polytopes-optimization-Mutze-2023.pdf#page=32)

## Recognizing communities is NP-complete for every fixed k ≥ 2: A reduction without a balance condition

对每个固定 k ≥ 2，无平衡约束的社区划分判定均为 NP 完全

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/dagstuhl-22481-fixed-k-community-recognition) · [Record](../data/records/dagstuhl-22481-fixed-k-community-recognition.json) · [PDF](https://github.com/zianyan233/dagstuhl-22481-fixed-k-community-recognition/blob/5be37957569e9679886190d75b48c7cc730d53a3/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/dagstuhl-22481-fixed-k-community-recognition/tree/5be37957569e9679886190d75b48c7cc730d53a3) · [10.5281/zenodo.25751793](https://doi.org/10.5281/zenodo.25751793)

Yuanhongde Wang

[Telle, Seminar 22481, §4.4, p. 122](https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume12/issue11/22481/DagRep.12.11.109/DagRep.12.11.109.pdf#page=14). NP-completeness for every fixed k ≥ 2 without size promises, even on connected graphs. The two-group construction is followed by a center-and-private-leaves reduction.

[Telle，22481 §4.4，第 122 页](https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume12/issue11/22481/DagRep.12.11.109/DagRep.12.11.109.pdf#page=14)。对每个固定 k ≥ 2 均证明 NP 完全，不指定各组规模，即使输入连通。先证二组情形，再用中心与私有叶子推广。

**Reported checks** · Lean 4.37.0 Std: 24 axiom checks for ratio arithmetic, twin and core tests, rounding, module bounds gate counts and local inequalities for the k-group extension. The graph construction, derivation of the counts, reduction and complexity theorem are on paper. Integer regression on 834 canonical partitions and 584497 score cases.

[Source · Jan Arne Telle, k-Community, Dagstuhl Seminar 22481 §4.4, Dagstuhl Reports 12(11), p. 122](https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume12/issue11/22481/DagRep.12.11.109/DagRep.12.11.109.pdf#page=14)

## Recognizing Graph Sandwich CSPs Is Undecidable

识别图夹层问题是否为 CSP 不可判定

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/graph-sandwich-csp-undecidable) · [Record](../data/records/graph-sandwich-csp-undecidable.json) · [PDF](https://github.com/zianyan233/graph-sandwich-csp-undecidable/blob/48afdd0c06aea863b1dc8784eb1bf32e1817a02b/paper/main.pdf) · [Tree · 2 Lean](https://github.com/zianyan233/graph-sandwich-csp-undecidable/tree/48afdd0c06aea863b1dc8784eb1bf32e1817a02b) · [10.5281/zenodo.25222656](https://doi.org/10.5281/zenodo.25222656)

Yuanhongde Wang

[SODA 2026 · Bodirsky–Guzmán-Pro, full version §10](https://arxiv.org/html/2510.09128v2#S10). Undecidability of recognizing graph sandwich CSPs from finite forbidden induced-subgraph lists, even if all obstructions are point-determining. Lean checks the local obstruction and transfer lemmas.

[SODA 2026 · Bodirsky–Guzmán-Pro, full version §10](https://arxiv.org/html/2510.09128v2#S10). 从有限集诱导禁图识别图夹层决策语言是否等于固定二色边模板的 CSP 不可判定，即使禁图均为点可区分图；Lean 核对局部构造与转移。

**Reported checks** · Lean 4.33.1 checks the bounded point-determining obstruction compiler, transfer under cofinality, and abstract tile-guard lemmas; the full tiling reduction is in the paper.

[Source · SODA 2026 · Bodirsky–Guzmán-Pro, full version §10, second question](https://arxiv.org/html/2510.09128v2#S10)

## Reconfiguring Independent Sets at Logarithmic Treewidth

对数树宽下独立集重构的近似方案

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/mmisr-logarithmic-treewidth) · [Record](../data/records/mmisr-logarithmic-treewidth.json) · [PDF](https://github.com/zianyan233/mmisr-logarithmic-treewidth/blob/604dde3829ffd3e613609161e93ce448f2e3d879/paper/main.pdf) · [Tree · 15 Lean](https://github.com/zianyan233/mmisr-logarithmic-treewidth/tree/604dde3829ffd3e613609161e93ce448f2e3d879) · [10.5281/zenodo.25136339](https://doi.org/10.5281/zenodo.25136339)

Yuanhongde Wang

A deterministic path-producing PTAS for MaxMin Independent Set Reconfiguration on graphs of logarithmic treewidth, and an EPTAS for effectively sublogarithmic width. Answers ICALP 2026 article 108, §1.1. No EPTAS is claimed at the full logarithmic width bound.

回答 ICALP 2026 第 108 篇 §1.1：对数树宽有多项式时间近似方案，能构造实际重构路径；对可有效界定的次对数树宽有 EPTAS。

**Reported checks** · 15 Lean 4.33.1 modules and 64 standard-only probes verify the search, approximation, path and size bounds. Five exact Python suites and independent clean replay passed. Dynamic programming and running time are justified in the paper.

## Sensitivity of maximum clique under expected approximation guarantees

期望近似保证下最大团算法的敏感性

**Conditional Lean · 有前提** · [Repository](https://github.com/zianyan233/soda-expected-clique-sensitivity) · [Record](../data/records/soda-expected-clique-sensitivity.json) · [PDF](https://github.com/zianyan233/soda-expected-clique-sensitivity/blob/99b791c1119de85a309ae64ecb3df6c88180354a/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/soda-expected-clique-sensitivity/tree/99b791c1119de85a309ae64ecb3df6c88180354a) · [10.5281/zenodo.25740544](https://doi.org/10.5281/zenodo.25740544)

Yuanhongde Wang

[Fleming–Yoshida, §1.3, Serial Repetition](https://noahrfleming.github.io/papers/Sensitivity.pdf#page=4). A polynomial one-edge sensitivity lower bound for expected inverse-polynomial approximation. The manuscript proves a uniform Ω(nρ^C) bound for nρ^C sufficiently large. Lean derives the original existential expectation claim from the sure-output special case of Theorem 1.1 and checks selected direct-proof lemmas.

[Fleming–Yoshida，§1.3 Serial Repetition](https://noahrfleming.github.io/papers/Sensitivity.pdf#page=4)。仅期望达到逆多项式近似也需要多项式单边敏感性。纸面证明在 nρ^C 足够大时统一下界 Ω(nρ^C)。Lean 从 Theorem 1.1 的零失败特例推出所问的存在性结论，另验证直接证明的若干关键引理。

**Reported checks** · Lean 4.36.0 with local Mathlib, one module and 13 standard-axiom reports. Finite coupling completion, reweighting, actual clique laws, edge deletion and asymptotic transfer; subcube, observable and sign-reversal lemmas. The published premise is explicit. The code family, repetition, graph reduction, direct uniform conclusion and trimming refinement are not fully formalized. Exact rational Python checks included.

[Source · SODA 2026 · Fleming–Yoshida, pp. 4043–4076, §1.3, Serial Repetition, conference PDF p. 4](https://noahrfleming.github.io/papers/Sensitivity.pdf#page=4)

[Source · Fleming–Yoshida · Theorem 1.1, DOI 10.1137/1.9781611978971.149](https://doi.org/10.1137/1.9781611978971.149)

[Source · Yoshida–Zhang · Theorem 1.4, high-probability comparison](https://arxiv.org/pdf/2606.31657v1#page=5)

[Source · Dinur–Evra–Livne–Lubotzky–Mozes · coding input, proof of Theorem 1.1](https://arxiv.org/pdf/2111.04808v2#page=23)

## The Semple–Steel Threshold for Six-State Characters Is $n_6 = 19$

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/semple-steel-six-states) · [Record](../data/records/semple-steel-six-states.json) · [PDF](https://github.com/zianyan233/semple-steel-six-states/blob/c12e7e99771a3f6f8b127ed4aa77920800be971a/paper/main.pdf) · [Tree · 27 Lean](https://github.com/zianyan233/semple-steel-six-states/tree/c12e7e99771a3f6f8b127ed4aa77920800be971a) · [10.5281/zenodo.25120741](https://doi.org/10.5281/zenodo.25120741)

Yuanhongde Wang

Proves the exact Semple–Steel six-state phylogenetic tree threshold $n_6 = 19$ via Lean 4 formalization of the DP upper-bound certificate combined with published lower bounds and independent finite checks.

证明 Semple–Steel 六状态系统发育树定义阈值为精确值 $n_6 = 19$，附完整 DP 上界证书 Lean 4 形式化、已发表下界衔接与独立有限校验。

## Two Induced Disjoint Paths without an H₃ Subgraph

无 H₃ 子图的导出不交路径

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/h3-free-induced-disjoint-paths) · [Record](../data/records/h3-free-induced-disjoint-paths.json) · [PDF](https://github.com/zianyan233/h3-free-induced-disjoint-paths/blob/26f77143d540b7a773a47bc47037a85aaa81f71f/paper/main.pdf) · [Tree · 8 Lean](https://github.com/zianyan233/h3-free-induced-disjoint-paths/tree/26f77143d540b7a773a47bc47037a85aaa81f71f) · [10.5281/zenodo.25132534](https://doi.org/10.5281/zenodo.25132534)

Yuanhongde Wang

Answers Dagstuhl 25041 §4.7: NP-complete for every fixed k≥2 excluding H₃ as an ordinary subgraph, with polynomial-time solvability for k=1.

回答 Dagstuhl 25041 §4.7：排除普通 H₃ 子图时，每个固定 k≥2 的判定问题 NP 完全；k=1 为多项式时间。

**Reported checks** · Seven Lean 4.33.1 modules check the gadget reasoning and local reductions. The manuscript gives the global complexity argument; independent exact checks cover the finite gadget conditions.

## Two Near-Linear DAGs Preserve Directed Planar Distances Exactly

两张近线性规模 DAG 精确保留有向平面距离

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/exact-planar-dag-covers) · [Record](../data/records/exact-planar-dag-covers.json) · [PDF](https://github.com/zianyan233/exact-planar-dag-covers/blob/a9722b62e9e359d056cd97eba51c039cbd2114e1/paper/main.pdf) · [Tree · 3 Lean](https://github.com/zianyan233/exact-planar-dag-covers/tree/a9722b62e9e359d056cd97eba51c039cbd2114e1) · [10.5281/zenodo.25221979](https://doi.org/10.5281/zenodo.25221979)

Yuanhongde Wang

[ESA 2026 · Bhore et al., §7, item 4](https://drops.dagstuhl.de/storage/00lipics/lipics-vol388-esa2026/html/LIPIcs.ESA.2026.94/LIPIcs.ESA.2026.94.html#S7). Two Steiner DAGs have O(n log(2+n)) arcs and O(n) vertices in total for every positively weighted directed planar graph. Answers near-linear existence, not optimality; 38 Lean checks cover abstract routing and finite budgets.

[ESA 2026 · Bhore et al., §7, item 4](https://drops.dagstuhl.de/storage/00lipics/lipics-vol388-esa2026/html/LIPIcs.ESA.2026.94/LIPIcs.ESA.2026.94.html#S7). 对任意正权有向平面图构造两张 Steiner DAG，总计 O(n log(2+n)) 条边和 O(n) 个顶点。回答近线性存在性，不确定最优边数；38 项 Lean 核查只覆盖抽象路由与有限计数。

**Reported checks** · Exact two-DAG planar upper bound. Lean 4.33.1 checks the abstract routing and finite budget lemmas. The cited planar separator theorem and application are in the paper.

[Source · ESA 2026 · Bhore et al., §7, item 4](https://drops.dagstuhl.de/storage/00lipics/lipics-vol388-esa2026/html/LIPIcs.ESA.2026.94/LIPIcs.ESA.2026.94.html#S7)

## Undecidability of tractability for graph sandwich problems

图夹心问题的易解性不可判定

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/graph-sandwich-tractability) · [Record](../data/records/graph-sandwich-tractability.json) · [PDF](https://github.com/zianyan233/graph-sandwich-tractability/blob/e48076e2edf94c00897dc8c96cc12cdfcd30f12b/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/graph-sandwich-tractability/tree/e48076e2edf94c00897dc8c96cc12cdfcd30f12b) · [10.5281/zenodo.25707017](https://doi.org/10.5281/zenodo.25707017)

Yuanhongde Wang

[SODA 2026 · Bodirsky and Guzmán-Pro, full version §10, third question](https://arxiv.org/html/2510.09128v2#S10). Assuming P ≠ NP, tractability is undecidable for finite lists of connected point-determining forbidden induced subgraphs. Lean checks the separated Boolean criterion and twin folding; the compiler and complexity reduction are paper proofs.

[SODA 2026 · 完整版第 10 节第三问](https://arxiv.org/html/2510.09128v2#S10). 假设 P ≠ NP，不能从有限个连通且开邻域互异的禁诱导子图判定相应图夹心问题是否属于 P。Lean 核验分离后的布尔赋值准则和孪生点折叠；图编码与复杂度归约为纸面证明。

**Reported checks** · Lean checks a separated Boolean feasibility criterion and folding under adjacency equivalence. The graph encoding, grammar reduction and complexity arguments are paper proofs. Node.js checks finite instances.

[Source · SODA 2026 · Bodirsky and Guzmán-Pro, full version §10, third question](https://arxiv.org/html/2510.09128v2#S10)

## Why weak oddomorphisms preserve planarity: A proof by transporting crossing parities

弱奇同态为何保持平面性：交叉奇偶性的传递

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/oddomorphism-planarity-hanani-tutte) · [Record](../data/records/oddomorphism-planarity-hanani-tutte.json) · [PDF](https://github.com/zianyan233/oddomorphism-planarity-hanani-tutte/blob/2127056d1fa33b3a889654aa4e338ffb4b98eb15/paper/main.pdf) · [Tree · 2 Lean](https://github.com/zianyan233/oddomorphism-planarity-hanani-tutte/tree/2127056d1fa33b3a889654aa4e338ffb4b98eb15) · [10.5281/zenodo.25554562](https://doi.org/10.5281/zenodo.25554562)

Yuanhongde Wang

[LICS 2026 · Neuen and Seppelt, §7, p. 75:24, request for a graph-theoretic proof of Lemma 2.7(a)](https://drops.dagstuhl.de/storage/00lipics/lipics-vol380-lics2026/LIPIcs.LICS.2026.75/LIPIcs.LICS.2026.75.pdf#page=24). Gives a graph-theoretic proof of Lemma 2.7(a), not the one-vortex claim. Lean checks the finite transfer; the planarity criterion is cited.

[LICS 2026 · Neuen and Seppelt, §7, p. 75:24, request for a graph-theoretic proof of Lemma 2.7(a)](https://drops.dagstuhl.de/storage/00lipics/lipics-vol380-lics2026/LIPIcs.LICS.2026.75/LIPIcs.LICS.2026.75.pdf#page=24). 给出引理 2.7(a) 的图论证明，不处理单漩涡问题。Lean 核验有限传递步骤，平面性判据引用已有定理。

**Reported checks** · Lean 4.33.1 checks the finite crossing-switch transfer and restriction to a witness subgraph. Five axiom reports use only standard axioms. The equivalence of the switch equations with drawing planarity is a cited theorem, not re-formalized. The Python replay checks 288 systems and 36,576 lift pairs.

[Source · LICS 2026 · Neuen and Seppelt, §7, p. 75:24, request for a graph-theoretic proof of Lemma 2.7(a)](https://drops.dagstuhl.de/storage/00lipics/lipics-vol380-lics2026/LIPIcs.LICS.2026.75/LIPIcs.LICS.2026.75.pdf#page=24)
