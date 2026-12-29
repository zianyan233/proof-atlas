[Proof Atlas](../README.md) · [中文](../README.zh-CN.md) · [CSV](catalog.csv) · [Map](claims.md) · [Topics](README.md)

# Analysis, dynamics & probability · 分析、动力系统与概率

16 records · [Evidence labels / 核验口径](../docs/method.md) · DOI links follow the original entries.

## A dihedral counterexample to simultaneous infinite product sets

同时无限乘积集的二面体反例

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/dihedral-two-order-sumset-counterexample) · [Record](../data/records/dihedral-two-order-sumset-counterexample.json) · [PDF](https://github.com/zianyan233/dihedral-two-order-sumset-counterexample/blob/fbf252ef50486f63a58b12d38cf5e862ad402ab7/paper/main.pdf) · [Tree · 5 Lean](https://github.com/zianyan233/dihedral-two-order-sumset-counterexample/tree/fbf252ef50486f63a58b12d38cf5e862ad402ab7) · [10.5281/zenodo.25202613](https://doi.org/10.5281/zenodo.25202613)

Yuanhongde Wang

Answers [JAMS Question 8.7, §8.3](https://par.nsf.gov/servlets/purl/10501685#page=44) negatively: density 1/4 along two-sided Følner windows in the infinite dihedral group, yet containment of both products forces one factor to be finite. The full witness is checked in Lean 4.

否定解答 [JAMS 原论文 §8.3 第 8.7 问](https://par.nsf.gov/servlets/purl/10501685#page=44)：无限二面体群中构造双侧 Følner 密度为 1/4 的集合；若两个次序的乘积都在其中，至少一个因子有限。反例已在 Lean 4 中验证。

**Reported checks** · Lean 4.33.1 verifies the concrete dihedral group, both Følner intersection limits, density 1/4, and the two-order obstruction to infinite product sets. Fourteen named independent-import checks.

[Source · Journal of the American Mathematical Society 37 (2024) · §8.3, Question 8.7, PDF p. 44](https://par.nsf.gov/servlets/purl/10501685#page=44)

[Source · Journal of the American Mathematical Society · Source paper](https://doi.org/10.1090/jams/1030)

## A Machine-Checked Proof in Lean 4 that Every Infinite-Dimensional Banach Space is Homeomorphic to Its Unit Sphere

**Lean module · 模块** · [Repository](https://github.com/zianyan233/banach-sphere-homeomorphism-lean4) · [Record](../data/records/banach-sphere-homeomorphism-lean4.json) · [PDF](https://github.com/zianyan233/banach-sphere-homeomorphism-lean4/blob/98d0d0518a1a8a0b04ab3af7bcc1f9193ead0627/paper/main.pdf) · [Tree · 3 Lean](https://github.com/zianyan233/banach-sphere-homeomorphism-lean4/tree/98d0d0518a1a8a0b04ab3af7bcc1f9193ead0627) · [10.5281/zenodo.24931561](https://doi.org/10.5281/zenodo.24931561)

Yuanhongde Wang

Complete end-to-end formalization in Lean 4 of the Klee / Bessaga–Pełczyński homeomorphism between every infinite-dimensional Banach space and its unit sphere.

在 Lean 4 中完整端到端形式化证明任意无穷维 Banach 空间同胚于其单位球面（Klee / Bessaga–Pełczyński 定理）。

## A non-progressive arithmetic orbit limit in the binary shift

二元移位中非渐进的算术轨道极限

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/nonprogressive-orbit-limit) · [Record](../data/records/nonprogressive-orbit-limit.json) · [PDF](https://github.com/zianyan233/nonprogressive-orbit-limit/blob/df4e9562748617baa6ca06c57fe45047d43087dc/paper/main.pdf) · [Tree · 7 Lean](https://github.com/zianyan233/nonprogressive-orbit-limit/tree/df4e9562748617baa6ca06c57fe45047d43087dc) · [10.5281/zenodo.25172825](https://doi.org/10.5281/zenodo.25172825)

Yuanhongde Wang

Answers the unnumbered question after (4.1) in [Kra–Moreira–Richter–Robertson, Inventiones mathematicae 243 (2026), §4.1](https://link.springer.com/content/pdf/10.1007/s00222-025-01371-8.pdf#page=11): a raw joint orbit limit need not be progressive. Lean checks the point-mass counterexample; the full-support Bernoulli example is proved in the preprint.

回答 [Kra–Moreira–Richter–Robertson，Inventiones mathematicae 243（2026），§4.1](https://link.springer.com/content/pdf/10.1007/s00222-025-01371-8.pdf#page=11) 式 (4.1) 后的未编号问题：原始联合轨道极限不必是 progressive。Lean 核验点质量反例；满支撑的 Bernoulli 反例由预印本证明。

**Reported checks** · Six Lean 4.33.1 modules compiled from fresh project output. A separate consumer checked 138 declarations, 87 named theorems using only standard axioms, and the full point-mass theorem signature. The 18 original probes are included in the 87. The full-support Bernoulli example is proved on paper.

[Source · Inventiones mathematicae 243 (2026) · Kra, Moreira, Richter and Robertson](https://doi.org/10.1007/s00222-025-01371-8)

[Source · Published text · §4.1, p. 11, immediately after (4.1)](https://link.springer.com/content/pdf/10.1007/s00222-025-01371-8.pdf#page=11)

[Source · arXiv:2504.06424v3 · §4.1, p. 10](https://arxiv.org/pdf/2504.06424v3#page=10)

## A Quantile Formula for Shannon Common Entropy in Random Triangle Models

随机三角模型中香农共同熵的分位数公式

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/common-entropy-conditional-quantiles) · [Record](../data/records/common-entropy-conditional-quantiles.json) · [PDF](https://github.com/zianyan233/common-entropy-conditional-quantiles/blob/20b50e804fd42e47a20f878b355a3a701af1a83c/paper/main.pdf) · [Tree · 2 Lean](https://github.com/zianyan233/common-entropy-conditional-quantiles/tree/20b50e804fd42e47a20f878b355a3a701af1a83c) · [10.5281/zenodo.25217036](https://doi.org/10.5281/zenodo.25217036)

Yuanhongde Wang

[NeurIPS 2020 · Kocaoglu et al., §3, Conjecture 1, p. 6](https://proceedings.neurips.cc/paper_files/paper/2020/file/cae7115f44837c806c9b23ed00a1a28a-Paper.pdf#page=6). Refutes the uniform constant bound when the latent prior may grow in support; proves a conditional-quantile first-order formula and positive subclasses. Lean checks 18 finite and scalar declarations, not the full asymptotic proof.

[NeurIPS 2020 · Kocaoglu et al., §3, Conjecture 1, p. 6](https://proceedings.neurips.cc/paper_files/paper/2020/file/cae7115f44837c806c9b23ed00a1a28a-Paper.pdf#page=6). 反驳潜变量支撑可增长时的通用常数下界，并给出条件分位数的一阶公式及成立的子类。Lean 核对 18 项有限与标量结论，不含完整渐近证明。

**Reported checks** · Refutes the uniform constant bound when the latent prior may grow in support; proves a conditional-quantile first-order formula and positive subclasses. Lean checks 18 finite and scalar declarations, not the full asymptotic proof.

[Source · NeurIPS 2020 · Kocaoglu et al., §3, Conjecture 1, p. 6](https://proceedings.neurips.cc/paper_files/paper/2020/file/cae7115f44837c806c9b23ed00a1a28a-Paper.pdf#page=6)

## A single double zero determines the complete monotonicity threshold for $s^{-b}(1+s^2)^{-a}$

由唯一双零点确定完全单调性的临界指数

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/acta-complete-monotonicity-double-zero) · [Record](../data/records/acta-complete-monotonicity-double-zero.json) · [PDF](https://github.com/zianyan233/acta-complete-monotonicity-double-zero/blob/6b54fc103abf711ecac3eec3cf1985d21ff91fa1/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/acta-complete-monotonicity-double-zero/tree/6b54fc103abf711ecac3eec3cf1985d21ff91fa1) · [10.5281/zenodo.25740821](https://doi.org/10.5281/zenodo.25740821)

Yuanhongde Wang

[Scott–Sokal, Example 2.6](https://doi.org/10.1007/s11511-014-0121-6), parameter question. For 0<a<1 one pair of equations on (a,1) × (π,2π) has a unique solution (b,T); b is the exact threshold. The paper treats all real parameters and proves 0<B'(a)<2. The continuity question was already answered by Zastavnyi.

[Scott–Sokal 例 2.6](https://doi.org/10.1007/s11511-014-0121-6) 的全参数分类。0<a<1 时以 (a,1) × (π,2π) 中唯一双零解确定阈值，并证明解析性与严格导数界。全体实参数在文中处理；连续性已有 Zastavnyi 的证明。

**Reported checks** · Lean 4.36.0, one file, 13 standard-axiom reports. Window.compact_test checks the finite-window equivalence for the stated ODE mode. Backwards.reverse_positive checks positivity for the normalized reverse system under coefficient bounds. Identifying the systems, Laplace inversion, the spectral parameter result and derivatives are on paper. A rational Bernstein certificate brackets M(1/2).

[Source · Acta Mathematica 213 (2014) · Scott–Sokal, §2 Example 2.6, p. 344](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6797-11511_2014_Article_121.pdf#page=22)

[Source · Scott–Sokal · author version, Example 2.6](https://arxiv.org/pdf/1301.2449v3#page=22)

## A smooth potential is detectable in the directed landscape

有向景观中光滑紧支集势函数的可检测性

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/directed-landscape-smooth-shift-singularity) · [Record](../data/records/directed-landscape-smooth-shift-singularity.json) · [PDF](https://github.com/zianyan233/directed-landscape-smooth-shift-singularity/blob/b0501be76fd53c4f330ba37639eaf32ec3ae3cb5/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/directed-landscape-smooth-shift-singularity/tree/b0501be76fd53c4f330ba37639eaf32ec3ae3cb5) · [10.5281/zenodo.25554462](https://doi.org/10.5281/zenodo.25554462)

Yuanhongde Wang

Mutual singularity of smooth compactly supported shifts of the directed landscape (Dauvergne–Ortmann–Virág, Acta Mathematica 2022, Question 14.6), with Lean 4 + Mathlib proof and exact checks.

有向景观光滑紧支集平移的互奇异性（Dauvergne–Ortmann–Virág，Acta Mathematica 2022，问题 14.6），附 Lean 4 + Mathlib 证明与精确检验。

## A transient switch obstructs the projected-pressure variational formula

投影压力变分公式的奇异情形障碍

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/singular-self-affine-projected-pressure) · [Record](../data/records/singular-self-affine-projected-pressure.json) · [PDF](https://github.com/zianyan233/singular-self-affine-projected-pressure/blob/34d84cfdd0277e1ba50eebbdba07a60399c39f0f/paper/main.pdf) · [Tree · 6 Lean](https://github.com/zianyan233/singular-self-affine-projected-pressure/tree/34d84cfdd0277e1ba50eebbdba07a60399c39f0f) · [10.5281/zenodo.25226059](https://doi.org/10.5281/zenodo.25226059)

Yuanhongde Wang

[Inventiones mathematicae 2026 · Morris–Sert, §2, Contextual Remark 3 (PDF p. 13), and Theorem 1(b), equation (2.5) (PDF p. 11)](https://wrap.warwick.ac.uk/id/eprint/202458/1/Morris_et_al-2026-Inventiones_mathematicae.pdf#page=13). Two singular contractions make the unchanged projected-pressure formula fail for 1/2 < s ≤ 1. Neither the invertible theorem nor alternative singular formulations are ruled out. Lean checks the strict gap at s = 1.

[Inventiones mathematicae 2026 · Morris–Sert, §2, Contextual Remark 3 (PDF p. 13), and Theorem 1(b), equation (2.5) (PDF p. 11)](https://wrap.warwick.ac.uk/id/eprint/202458/1/Morris_et_al-2026-Inventiones_mathematicae.pdf#page=13). 两枚奇异压缩给出原公式在 1/2 < s ≤ 1 的严格差距。这不影响可逆情形，也不排除另一种奇异系统变分公式。Lean 核验 s = 1 的严格差距。

**Reported checks** · Lean 4.33.1 verifies the projected matrix product, the s = 1 partition limit and an eventual almost-sure upper bound with the same limiting constant strictly below that limit for every invariant probability. The exact stationary value, general s, rank-one norm identification and affine realization are proved on paper. Six axiom reports use only standard axioms. Exact Python checks cover 2,047 finite products and additional identities.

[Source · Inventiones mathematicae 2026 · Morris–Sert, §2, Contextual Remark 3 (PDF p. 13), and Theorem 1(b), equation (2.5) (PDF p. 11)](https://wrap.warwick.ac.uk/id/eprint/202458/1/Morris_et_al-2026-Inventiones_mathematicae.pdf#page=13)

## A two-polynomial counterexample to the contractive column-row property

列行性质常数 1 的双多项式反例

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/hartz-column-row-counterexample) · [Record](../data/records/hartz-column-row-counterexample.json) · [PDF](https://github.com/zianyan233/hartz-column-row-counterexample/blob/b6c9155d5204f7c81939160162be2e5505548a87/paper/main.pdf) · [Tree · 3 Lean](https://github.com/zianyan233/hartz-column-row-counterexample/tree/b6c9155d5204f7c81939160162be2e5505548a87) · [10.5281/zenodo.25150058](https://doi.org/10.5281/zenodo.25150058)

Yuanhongde Wang

Negative answer to [Hartz, Acta Mathematica 231, Question 5.3](https://intlpress.com/site/pub/files/_fulltext/journals/acta/2023/0231/0002/ACTA-2023-0231-0002-a002.pdf#page=40): two explicit multipliers give a contractive column but not a contractive row at d=4, a=231/100. Does not classify all parameters; the analytic identification is in the paper.

否定 [Hartz，Acta Mathematica 231，问题 5.3](https://intlpress.com/site/pub/files/_fulltext/journals/acta/2023/0231/0002/ACTA-2023-0231-0002-a002.pdf#page=40) 的普遍说法：d=4、a=231/100 时列收缩但行不收缩。非全参数分类；解析空间对应由正文证明。

**Reported checks** · Lean 4.33.1 with all 15 probes using only standard axioms; weighted coefficient model at d=4, a=231/100, and exact rational independent verification. Analytic identification and the parameter interval are presented in the paper.

[Source · Acta Mathematica 231 (2023) · Hartz, Question 5.3, p. 384](https://intlpress.com/site/pub/files/_fulltext/journals/acta/2023/0231/0002/ACTA-2023-0231-0002-a002.pdf#page=40)

## Analytic convergence of the symmetric-group KP series

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/analytic-symmetric-group-kp) · [Record](../data/records/analytic-symmetric-group-kp.json) · [PDF](https://github.com/zianyan233/analytic-symmetric-group-kp/blob/f12b4f65b27a6a08de6981f3bc61ee18b6ce9b03/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/analytic-symmetric-group-kp/tree/f12b4f65b27a6a08de6981f3bc61ee18b6ce9b03) · [10.5281/zenodo.25216030](https://doi.org/10.5281/zenodo.25216030)

Yuanhongde Wang

[JAMS (to appear) · Karp–Purbhoo, §5.5, Problem 5.26, arXiv v2 p. 68](https://arxiv.org/pdf/2309.04645v2#page=68). An analytic KP identity with sharp regular-Schatten convergence conditions and a scalar Wronskian realization. Three Lean checks cover finite permutation branch counting only.

[JAMS (to appear) · Karp–Purbhoo, §5.5, Problem 5.26, arXiv v2 p. 68](https://arxiv.org/pdf/2309.04645v2#page=68). 给出解析 KP 恒等式、正则 Schatten 范数的精确收敛条件及标量 Wronskian 实现。三项 Lean 检查仅覆盖有限排列分支计数。

**Reported checks** · An analytic KP identity with sharp regular-Schatten convergence conditions and a scalar Wronskian realization. Three Lean checks cover finite permutation branch counting only.

[Source · JAMS (to appear) · Karp–Purbhoo, §5.5, Problem 5.26, arXiv v2 p. 68](https://arxiv.org/pdf/2309.04645v2#page=68)

## Continuous ergodic decompositions and a single test measure

连续遍历分解与单一测试测度

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/continuous-ergodic-decomposition-characterization) · [Record](../data/records/continuous-ergodic-decomposition-characterization.json) · [PDF](https://github.com/zianyan233/continuous-ergodic-decomposition-characterization/blob/2f10cb4f055e55bea9736882d73d5f7782964820/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/continuous-ergodic-decomposition-characterization/tree/2f10cb4f055e55bea9736882d73d5f7782964820) · [10.5281/zenodo.25554453](https://doi.org/10.5281/zenodo.25554453)

Yuanhongde Wang

Characterization of topological dynamical systems admitting continuous ergodic decompositions (Kra–Moreira–Richter–Robertson, JAMS 2024 Question 8.5), with Lean 4 + Mathlib proof and exact checks.

刻画允许连续遍历分解的拓扑动力系统（Kra–Moreira–Richter–Robertson，JAMS 2024 问题 8.5），附 Lean 4 + Mathlib 证明与精确检验。

## Decimation, Maximal Dimension, and Self-Similarity of $p$-adic Path Sets

**Python · 计算** · [Repository](https://github.com/zianyan233/hare-vavra-padic-decimation) · [Record](../data/records/hare-vavra-padic-decimation.json) · [PDF](https://github.com/zianyan233/hare-vavra-padic-decimation/blob/f8e10b63af5cce389c01aeb443e7355c7403236e/paper/main.pdf) · [10.5281/zenodo.25557614](https://doi.org/10.5281/zenodo.25557614)

Yuanhongde Wang

Addresses Hare & Vávra (*J. Fractal Geom.* **11** (2024), 247–287, DOI `10.4171/JFG/154`), §8 open questions (pp. 284–285). Complete phase-class dimension formula and small-stride forbidden-word test for (Q1); finite-quotient characterization, saturated carry automaton (automatic translation rationality and fixed-arity condition (C) decision with unknown exponents), affine rigidity & de Bruijn cycle criterion for $A_0 + p^L C_D$, explicit non-self-similar maximal-dimension decimations, and a self-contained Fourier-decay decimation theorem for (Q2). Unbounded-arity condition (C) decidability remains open.

针对 Hare & Vávra（*J. Fractal Geom.* **11** (2024), 247–287, DOI `10.4171/JFG/154`）§8（pp. 284–285）两个开放问题：完全解答 Q1（精确相位维数公式与小步长禁字测试）；针对 Q2 给出有限模覆盖数刻画、饱和进位安全自动机（有理平移自动推导与未知指数固定重数条件 (C) 判定）、$A_0 + p^L C_D$ 仿射刚性与有限 de Bruijn 圈判据、显式非自相似最大维数抽样反例，以及自包含傅里叶衰减抽样定理。无界映射重数 $N$ 下条件 (C) 的可判定性仍开放。

## Fixed Points of Compositions of Monotone Polynomials

**Lean module · 模块** · [Repository](https://github.com/zianyan233/monotone-polynomial-fixed-points) · [Record](../data/records/monotone-polynomial-fixed-points.json) · [PDF](https://github.com/zianyan233/monotone-polynomial-fixed-points/blob/2d50f508e45f843967da2cc52ade60ab451eb61f/paper/main.pdf) · [Tree · 3 Lean](https://github.com/zianyan233/monotone-polynomial-fixed-points/tree/2d50f508e45f843967da2cc52ade60ab451eb61f) · [10.5281/zenodo.25110288](https://doi.org/10.5281/zenodo.25110288)

Yuanhongde Wang

Resolves Dagstuhl Seminar 25372 §5.5: Lean 4 formalization (1,309 lines, 0 `sorry`, 23 `#print axioms` checks) of the unconditional complex-analytic Fatou lemma, general upper bound $1+\sum_i(d_i-1)$, independent Rolle+Descartes proof of $N(3)\le 5$, and exact `IsGreatest` sharpness for $(3,3),(3,5),(5,5),(7,7)$. General Brouwer rational attainment, real-multiplicity bound, and two-chain $F=G$ bounds ($4k-1$ rational family, $I(2,1)=5$, $I(2,2)\in\{7,9\}$) are proved in the paper with exact rational Sturm/interval scripts (`scripts/`).

解决 Dagstuhl 25372 §5.5：在 Lean 4（1,309 行，零 `sorry`，23 条 `#print axioms`）中形式化复解析 Fatou 吸引盆引理、通用上界 $1+\sum_i(d_i-1)$、独立 Rolle+Descartes 三次上界 $N(3)\le 5$ 及 $(3,3),(3,5),(5,5),(7,7)$ 精确 `IsGreatest` 紧性；一般 Brouwer 有理可达性、重根计数加强与双链相交界（$4k-1$ 有理族、$I(2,1)=5$、$I(2,2)\in\{7,9\}$）见论文正文与 `scripts/` 精确有理 Sturm/区间验证脚本。

## Infinite ordered products in amenable groups

可均群中的无穷有序乘积

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/amenable-infinite-ordered-products) · [Record](../data/records/amenable-infinite-ordered-products.json) · [PDF](https://github.com/zianyan233/amenable-infinite-ordered-products/blob/cf77313969c6ef7d34deaa08f562275930672597/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/amenable-infinite-ordered-products/tree/cf77313969c6ef7d34deaa08f562275930672597) · [10.5281/zenodo.25554445](https://doi.org/10.5281/zenodo.25554445)

Yuanhongde Wang

Partial results on Kra–Moreira–Richter–Robertson (JAMS 2024, Question 8.6): infinite ordered products in amenable groups, with scoped Lean checks.

Kra–Moreira–Richter–Robertson（JAMS 2024，问题 8.6）部分结果：可均群中的无穷有序乘积，附限定范围 Lean 核验。

**Reported checks** · Exact finite replay and Lean 4.33.1 checks of the extraction and final matching implications; the analytic proof is not fully formalized.

[Source · JAMS 2024 · Kra–Moreira–Richter–Robertson, §8.3, Question 8.6](https://par.nsf.gov/servlets/purl/10501685#page=43)

## One-sided Følner density and infinite product sets

单侧 Følner 密度与无限乘积集

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/one-sided-folner-product-sets) · [Record](../data/records/one-sided-folner-product-sets.json) · [PDF](https://github.com/zianyan233/one-sided-folner-product-sets/blob/2239657538760b487160c7a974f35d839cbc4b92/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/one-sided-folner-product-sets/tree/2239657538760b487160c7a974f35d839cbc4b92) · [10.5281/zenodo.25223797](https://doi.org/10.5281/zenodo.25223797)

Yuanhongde Wang

[JAMS 2024 · Kra–Moreira–Richter–Robertson, §8.3, Question 8.8](https://par.nsf.gov/servlets/purl/10501685#page=44). Either one-sided hypothesis suffices exactly when the FC-centre has finite index. Lean checks the classification with the published two-sided theorem as an explicit input.

[JAMS 2024 · Kra–Moreira–Richter–Robertson, §8.3, Question 8.8](https://par.nsf.gov/servlets/purl/10501685#page=44). 单侧条件各自足够，当且仅当 FC 中心的指数有限。Lean 以已发表的双侧定理为显式输入核验分类。

**Reported checks** · Lean 4.33.1 verifies the classification using the published two-sided theorem as an explicit hypothesis; nine probes report only standard axioms. Exact Python checks verify finite examples and counting identities.

[Source · JAMS 2024 · Kra–Moreira–Richter–Robertson, §8.3, Question 8.8](https://par.nsf.gov/servlets/purl/10501685#page=44)

## The relative dimension gap of Barański sponges grows as half the ambient dimension

Barański 海绵的最大相对维数差渐近于环境维数的一半

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/baranski-relative-dimension-gap) · [Record](../data/records/baranski-relative-dimension-gap.json) · [PDF](https://github.com/zianyan233/baranski-relative-dimension-gap/blob/28e37e0a21e4b53fce77ee763827ff6f7006d645/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/baranski-relative-dimension-gap/tree/28e37e0a21e4b53fce77ee763827ff6f7006d645) · [10.5281/zenodo.25738277](https://doi.org/10.5281/zenodo.25738277)

Yuanhongde Wang

[Das–Simmons, Questions 9.2, final asymptotic question](https://d-nb.info/1132306523/34#page=47). The paper proves floor((d−1)/2)−1 ≤ MDG′(d) ≤ d/2−1 and MDG(d)/d → 1, also under strong separation and strict ordering. The exact finite-dimensional suprema and their equality across classes are not claimed.

[Das–Simmons，Questions 9.2 末问](https://d-nb.info/1132306523/34#page=47)。纸面证明最大相对维数差为 d/2+O(1)，最大绝对差除以 d 趋于 1；强分离且严格有序时也成立。不主张固定维数精确极值或两类逐维相等。

**Reported checks** · Lean 4.36.0: Key.lean, nine standard-axiom checks. Reciprocal matrix bound, support slope given scalar inequalities, phase/prefix estimates at all sufficiently large scales for r=2, and the numerical squeeze given the bounds. The dimension theorem, entropy, integration and covering arguments remain paper proofs. Exact arithmetic regression and cached Tectonic build passed.

[Source · Inventiones mathematicae 210 (2017), 85–134 · Das–Simmons, Questions 9.2, p. 131](https://d-nb.info/1132306523/34#page=47)

[Source · Source article · Das and Simmons](https://doi.org/10.1007/s00222-017-0725-5)

[Source · Correction · scope of the original variational estimates](https://doi.org/10.1007/s00222-025-01395-0)

[Source · Barral–Brunet · related inhomogeneous variational principles](https://arxiv.org/abs/2505.11721v3)

## Verification materials for Refutation of the Simple Random Walk Green's Function Metric Conjecture on $\mathbb{Z}^n$

**Lean module · 模块** · [Repository](https://github.com/zianyan233/random-walk-green-metric-refutation) · [Record](../data/records/random-walk-green-metric-refutation.json) · [PDF](https://github.com/zianyan233/random-walk-green-metric-refutation/blob/43782dca0765452ef343241c4a7b91daa156cde1/paper/main.pdf) · [Tree · 3 Lean](https://github.com/zianyan233/random-walk-green-metric-refutation/tree/43782dca0765452ef343241c4a7b91daa156cde1) · [10.5281/zenodo.24931567](https://doi.org/10.5281/zenodo.24931567)

Yuanhongde Wang

End-to-end refutation in Lean 4 of the simple random walk Green's function metric conjecture on $\mathbb{Z}^4$ and its positivity sub-hypothesis.

在 Lean 4 中端到端反驳 $\mathbb{Z}^4$ 上简单随机游走格林函数度量猜想及其正定性子假设。
