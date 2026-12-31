[Proof Atlas](../README.md) · [中文](../README.zh-CN.md) · [CSV](catalog.csv) · [Map](claims.md) · [Topics](README.md)

# Logic, languages & computability · 逻辑、形式语言与可计算性

30 records · [Evidence labels / 核验口径](../docs/method.md) · DOI links follow the original entries.

## A Doubly Exponential Cut-off for Random Population Control

随机种群控制的双指数临界规模

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/random-population-cutoff) · [Record](../data/records/random-population-cutoff.json) · [PDF](https://github.com/zianyan233/random-population-cutoff/blob/47c0990548c66d316ad8c00fadc716865d5ec269/paper/main.pdf) · [Tree · 34 Lean](https://github.com/zianyan233/random-population-cutoff/tree/47c0990548c66d316ad8c00fadc716865d5ec269) · [10.5281/zenodo.25134899](https://doi.org/10.5281/zenodo.25134899)

Yuanhongde Wang

Answers the cutoff question in ICALP 2026 article 180 §8: the least losing population, if finite, is at most doubly exponential in the state count. The lower bound matches the tower height, not the inner exponent.

回答 ICALP 2026 第 180 篇 §8：若存在首次失败规模，其大小至多是状态数的双指数。上下界匹配指数塔高度，不是内层最优指数。

**Reported checks** · 34 Lean 4.33.1 modules and 91 standard-only probes check the quantitative upper argument under explicitly stated finite-MDP and published fair-flow interfaces; the paper justifies those interfaces and the lower construction. Independently cold replayed and five exact scripts passed.

## A finitely bounded CSP without a connected monotone extensional SNP definition

原签名下不能以连通单调外延 SNP 定义的有限有界 CSP

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/extensional-snp-connected-counterexample) · [Record](../data/records/extensional-snp-connected-counterexample.json) · [PDF](https://github.com/zianyan233/extensional-snp-connected-counterexample/blob/b95c61abbe0c744359dd14d3bf2b1ab6afe44251/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/extensional-snp-connected-counterexample/tree/b95c61abbe0c744359dd14d3bf2b1ab6afe44251) · [10.5281/zenodo.25263658](https://doi.org/10.5281/zenodo.25263658)

Yuanhongde Wang

[LICS 2026 · Bodirsky and Guzmán-Pro, §8, open problem 5, p. 20:24](https://drops.dagstuhl.de/storage/00lipics/lipics-vol380-lics2026/LIPIcs.LICS.2026.20/LIPIcs.LICS.2026.20.pdf#page=24). Answers Problem 5 negatively on the original signature. Lean checks the template, finite induced bounds and equality-free normal form; the syntax translation is on paper.

[LICS 2026 · Bodirsky and Guzmán-Pro, §8, open problem 5, p. 20:24](https://drops.dagstuhl.de/storage/00lipics/lipics-vol380-lics2026/LIPIcs.LICS.2026.20/LIPIcs.LICS.2026.20.pdf#page=24). 在原签名下否定问题 5。Lean 核验模板、有限诱导禁形界与无等号正规形的不可定义性，语法转换由正文证明。

**Reported checks** · Lean 4.33.1 checks template validity, its finite age and induced bounds, and nondefinability in the equality-free connected extensional normal form. The paper gives the countability argument and the translation from the published syntax.

[Source · LICS 2026 · Bodirsky and Guzmán-Pro, §8, open problem 5, p. 20:24](https://drops.dagstuhl.de/storage/00lipics/lipics-vol380-lics2026/LIPIcs.LICS.2026.20/LIPIcs.LICS.2026.20.pdf#page=24)

## A non-special product rule with decidable equivalence

具有可判定等价性的非特殊乘积规则

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/nonspecial-product-decidable-equivalence) · [Record](../data/records/nonspecial-product-decidable-equivalence.json) · [PDF](https://github.com/zianyan233/nonspecial-product-decidable-equivalence/blob/9793ae386b36ab8b166d3be13944b40ceb6db67d/paper/main.pdf) · [Tree · 2 Lean](https://github.com/zianyan233/nonspecial-product-decidable-equivalence/tree/9793ae386b36ab8b166d3be13944b40ceb6db67d) · [10.5281/zenodo.25222442](https://doi.org/10.5281/zenodo.25222442)

Yuanhongde Wang

[LICS 2026 · Clemente, §6, first non-special product challenge](https://drops.dagstuhl.de/storage/00lipics/lipics-vol380-lics2026/LIPIcs.LICS.2026.29/LIPIcs.LICS.2026.29.pdf#page=20). A non-special product strictly extends rational-series expressiveness while retaining decidable automaton equivalence; the separate undecidability challenge is not claimed.

[LICS 2026 · Clemente, §6, first non-special product challenge](https://drops.dagstuhl.de/storage/00lipics/lipics-vol380-lics2026/LIPIcs.LICS.2026.29/LIPIcs.LICS.2026.29.pdf#page=20). 构造一个非特殊乘积规则，其有限级数严格包含有理级数，且自动机等价性可判定；不是相邻的不可判定性问题。

**Reported checks** · Lean 4.33.1 checks the algebraic semantics, the finite ideal certificate and the strict inclusion; the executable Gröbner procedure is not extracted from Lean.

[Source · LICS 2026 · Lorenzo Clemente, §6, first non-special product challenge](https://drops.dagstuhl.de/storage/00lipics/lipics-vol380-lics2026/LIPIcs.LICS.2026.29/LIPIcs.LICS.2026.29.pdf#page=20)

## A self-uniformising cofinal selector on countable ordinals

可自我一致化的可数序数共终选择器

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/self-uniformising-cofinal-selector) · [Record](../data/records/self-uniformising-cofinal-selector.json) · [PDF](https://github.com/zianyan233/self-uniformising-cofinal-selector/blob/ced341ba1e3ba4a878e603eb35c66f3f63832aac/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/self-uniformising-cofinal-selector/tree/ced341ba1e3ba4a878e603eb35c66f3f63832aac) · [10.5281/zenodo.25225346](https://doi.org/10.5281/zenodo.25225346)

Yuanhongde Wang

[LICS 2026 · Colcombet–Rabinovich, §6, Open Question 2 (p. 30:20)](https://drops.dagstuhl.de/storage/00lipics/lipics-vol380-lics2026/html/LIPIcs.LICS.2026.30/LIPIcs.LICS.2026.30.html#Thmopenquestion2). One cofinal selector makes its own monadic second-order expansion uniformising on countable ordinals, answering the existence question only. Lean checks the coding and least-witness core.

[LICS 2026 · Colcombet–Rabinovich, §6, Open Question 2 (p. 30:20)](https://drops.dagstuhl.de/storage/00lipics/lipics-vol380-lics2026/html/LIPIcs.LICS.2026.30/LIPIcs.LICS.2026.30.html#Thmopenquestion2). 给出一个使其自身单子二阶扩展具有一致化性质的共终选择器；只回答存在性，不涉及判定问题。Lean 核验编码与最小见证引理。

**Reported checks** · Lean 4.33.1 checks cofinal sequences, coding and decoding, and least-witness selection; seven axiom queries report only standard axioms. The MSO syntax and ordinal interpretation are proved on paper. Exact Python fixtures check the coding and comparison rules.

[Source · LICS 2026 · Colcombet–Rabinovich, §6, Open Question 2 (p. 30:20)](https://drops.dagstuhl.de/storage/00lipics/lipics-vol380-lics2026/html/LIPIcs.LICS.2026.30/LIPIcs.LICS.2026.30.html#Thmopenquestion2)

## A Unary Probabilistic Language with No Finite Syntactic Presentation

一元概率语言无有限句法表示

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/unary-pfa-no-finite-syntactic-presentation) · [Record](../data/records/unary-pfa-no-finite-syntactic-presentation.json) · [PDF](https://github.com/zianyan233/unary-pfa-no-finite-syntactic-presentation/blob/13504a0dc746eaf29814fb22d134f9244e2ae00f/paper/main.pdf) · [Tree · 13 Lean](https://github.com/zianyan233/unary-pfa-no-finite-syntactic-presentation/tree/13504a0dc746eaf29814fb22d134f9244e2ae00f) · [10.5281/zenodo.25129027](https://doi.org/10.5281/zenodo.25129027)

Yuanhongde Wang

ICALP 2025 §3.5 / Dagstuhl 25141 §3.17. A rational three-state automaton whose syntactic convex monoid has no finite presentation.

ICALP 2025 §3.5 / Dagstuhl 25141 §3.17。一个三状态有理概率自动机识别的语言，其句法凸幺半群没有有限表示。

**Reported checks** · The proof is independently replayed in 13 Lean 4.33.1 modules, with 36 standard-only axiom checks and independent exact Python computations.

## An infinite invariant filtration on the countable atomless Boolean algebra

可数无原子布尔代数上的无限不变过滤

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/oligomorphic-infinite-descent) · [Record](../data/records/oligomorphic-infinite-descent.json) · [PDF](https://github.com/zianyan233/oligomorphic-infinite-descent/blob/9bedfc41d582ab7c29afdb090f37be91e4acbd7e/paper/main.pdf) · [Tree · 3 Lean](https://github.com/zianyan233/oligomorphic-infinite-descent/tree/9bedfc41d582ab7c29afdb090f37be91e4acbd7e) · [10.5281/zenodo.25405246](https://doi.org/10.5281/zenodo.25405246)

Yuanhongde Wang

[LICS 2026 · Yang, Bojańczyk and Klin, §9, third question (p. 82:25)](https://drops.dagstuhl.de/storage/00lipics/lipics-vol380-lics2026/LIPIcs.LICS.2026.82/LIPIcs.LICS.2026.82.pdf#page=25). An infinite strict invariant chain defeats finite length for the countable atomless Boolean algebra. Lean checks countability and the chain; the paper proves oligomorphy. The other two questions are not addressed.

[LICS 2026 · Yang、Bojańczyk 与 Klin，第 9 节第三问（p. 82:25）](https://drops.dagstuhl.de/storage/00lipics/lipics-vol380-lics2026/LIPIcs.LICS.2026.82/LIPIcs.LICS.2026.82.pdf#page=25)。可数无原子布尔代数的自由置换模具有无限严格下降链。Lean 检查可数性和不变下降链，寡态性由论文给出；不解决另外两问。

**Reported checks** · Lean 4.36.0 checks countability and the strict invariant chain on the Cantor clopen algebra. Oligomorphy is proved in the manuscript. Python independently checks finite incidence identities.

[Source · LICS 2026 · Yang, Bojańczyk and Klin, §9, third question (p. 82:25)](https://drops.dagstuhl.de/storage/00lipics/lipics-vol380-lics2026/LIPIcs.LICS.2026.82/LIPIcs.LICS.2026.82.pdf#page=25)

## An Irrational Parikh Image with Two Registers

两个寄存器的非有理 Parikh 像

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/two-register-irrational-parikh) · [Record](../data/records/two-register-irrational-parikh.json) · [PDF](https://github.com/zianyan233/two-register-irrational-parikh/blob/3f3b2e7be0695e84047e7ca4ff67977db52910b6/paper/main.pdf) · [Tree · 2 Lean](https://github.com/zianyan233/two-register-irrational-parikh/tree/3f3b2e7be0695e84047e7ca4ff67977db52910b6) · [10.5281/zenodo.25224299](https://doi.org/10.5281/zenodo.25224299)

Yuanhongde Wang

[LICS 2026 · Yoav Danieli, §7, p. 35:24, rationality with two registers](https://drops.dagstuhl.de/storage/00lipics/lipics-vol380-lics2026/LIPIcs.LICS.2026.35/LIPIcs.LICS.2026.35.pdf#page=24). One deterministic two-register automaton and one two-register grammar generate the same language with nonrational Parikh image. Lean checks five counting and matching lemmas, not the full model comparison.

[LICS 2026 · Yoav Danieli, §7, p. 35:24, rationality with two registers](https://drops.dagstuhl.de/storage/00lipics/lipics-vol380-lics2026/LIPIcs.LICS.2026.35/LIPIcs.LICS.2026.35.pdf#page=24). 给出同一反例语言的两寄存器自动机与文法。Lean 核验五项计数与匹配引理，不比较两类模型整体。

**Reported checks** · Lean 4.33.1 checks five matching, saturation and counting lemmas. The automaton, exact production rules, derivation argument and application of orbit-finite normal form are given in the paper.

[Source · LICS 2026 · Yoav Danieli, §7, p. 35:24, rationality with two registers](https://drops.dagstuhl.de/storage/00lipics/lipics-vol380-lics2026/LIPIcs.LICS.2026.35/LIPIcs.LICS.2026.35.pdf#page=24)

## An oligomorphic permutation module with an infinite ascending chain

具有无限严格升链的寡轨置换模

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/oligomorphic-ascending-chain) · [Record](../data/records/oligomorphic-ascending-chain.json) · [PDF](https://github.com/zianyan233/oligomorphic-ascending-chain/blob/6194e299a6b78133f7c8abe37d347a389ddc261c/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/oligomorphic-ascending-chain/tree/6194e299a6b78133f7c8abe37d347a389ddc261c) · [10.5281/zenodo.25706611](https://doi.org/10.5281/zenodo.25706611)

Yuanhongde Wang

[LICS 2026 · Yang, Bojańczyk and Klin, §9, first question (p. 82:25)](https://drops.dagstuhl.de/storage/00lipics/lipics-vol380-lics2026/LIPIcs.LICS.2026.82/LIPIcs.LICS.2026.82.pdf#page=25). A transitive oligomorphic structure has a strict infinite invariant ascending chain in degree one over the binary field. Lean checks local length, kernel-test and chain lemmas; the countable limit and oligomorphy are paper proofs.

[LICS 2026 · 第 9 节第一问（第 82:25 页）](https://drops.dagstuhl.de/storage/00lipics/lipics-vol380-lics2026/LIPIcs.LICS.2026.82/LIPIcs.LICS.2026.82.pdf#page=25). 在二元域上，原子单轨、幂次为一的自由置换模即有无限严格不变升链。Lean 核验长度、核判定和升链的局部引理；可数极限与寡轨性为纸面证明。

**Reported checks** · Lean checks the short-kernel argument, length stabilization, invariance of finite-list zero tests and conditional chain implications. The limit, oligomorphy and realization of the witnesses are paper arguments. Python checks finite amalgams and Hamming examples.

[Source · LICS 2026 · Yang, Bojańczyk and Klin, §9, first question (p. 82:25)](https://drops.dagstuhl.de/storage/00lipics/lipics-vol380-lics2026/LIPIcs.LICS.2026.82/LIPIcs.LICS.2026.82.pdf#page=25)

## Computing piecewise FIFO limit languages with cyclic message routes

含环消息路由下分段 FIFO 极限语言的有效构造

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/tocl-piecewise-fifo-cyclic-limit) · [Record](../data/records/tocl-piecewise-fifo-cyclic-limit.json) · [PDF](https://github.com/zianyan233/tocl-piecewise-fifo-cyclic-limit/blob/5c03fb8f5e23958b31e3773262b1743ffcf54bef/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/tocl-piecewise-fifo-cyclic-limit/tree/5c03fb8f5e23958b31e3773262b1743ffcf54bef) · [10.5281/zenodo.25741725](https://doi.org/10.5281/zenodo.25741725)

Yuanhongde Wang

[Ghafari et al., after Theorem 5.13](https://www.cs.utexas.edu/~tocl/a/465ghafari.pdf#page=21). The manuscript gives a construction of the full joint limit language for arbitrary communication cycles, including conditional transfers. Four supporting results are checked in Lean; the algorithm and completeness proof are on paper.

[Ghafari 等，定理 5.13 后](https://www.cs.utexas.edu/~tocl/a/465ghafari.pdf#page=21)。论文给出允许任意通信环及条件转发的联合极限语言构造。Lean 核验四项支撑结果，主算法与完备性为纸面证明。

**Reported checks** · Lean 4.37.0 with Std: Excursion.overtake, Lift.threeRows, Routing.projectRun and Routing.sweep use only standard axioms. Seven finite cyclic routing regressions passed. Component classification, Ramsey extraction, certificate completeness and reduction to languages are not formalized.

[Source · Ghafari, Gurfinkel, Klarlund and Trefler, ACM Trans. Comput. Logic 13(1), 7:1–7:33 (2012), §5, public manuscript p. 21](https://www.cs.utexas.edu/~tocl/a/465ghafari.pdf#page=21)

[Source · Reachability Problems in Piecewise FIFO Systems](https://doi.org/10.1145/2071368.2071375)

## Counting grandchildren in branching time: an exponential gap between GCTL* and Counting-CTL*

分支时间逻辑中的孙辈计数：GCTL* 与 Counting-CTL* 的指数简洁性差距

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/tocl-graded-path-threshold-spectrum) · [Record](../data/records/tocl-graded-path-threshold-spectrum.json) · [PDF](https://github.com/zianyan233/tocl-graded-path-threshold-spectrum/blob/50fe55d6032816c69a48222216fb69d60dfb11a4/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/tocl-graded-path-threshold-spectrum/tree/50fe55d6032816c69a48222216fb69d60dfb11a4) · [10.5281/zenodo.25738224](https://doi.org/10.5281/zenodo.25738224)

Yuanhongde Wang

[Bianco–Mogavero–Murano, Section 9, p. 25:50](https://www.fabiomogavero.com/publications/jarticles/2012/bmm%28tocl12%29.pdf#page=50). Every Counting-CTL* equivalent of the graded two-step test needs all thresholds 2 through g. Lean proves the exponential lower bound already from agreement on the test trees. The all-model constructions and the profile theorem are on paper.

[Bianco–Mogavero–Murano，第 9 节，25:50](https://www.fabiomogavero.com/publications/jarticles/2012/bmm%28tocl12%29.pdf#page=50)。分级两步测试的每个 Counting-CTL* 等价式均须含 2 至 g 的所有阈值。Lean 证明仅在证据树族上一致即蕴含指数下界。全模型上的上界构造与计数刻画为纸面证明。

**Reported checks** · Lean 4.36.0 with local Mathlib, one module and 18 standard-axiom checks. Indexed state/path syntax, path matching, strong-next prefix classes, mandatory thresholds and explicit bit bound. The all-model constructions and profile theorem are paper proofs.

[Source · ACM TOCL 13(3), Article 25 (2012) · Bianco–Mogavero–Murano, Section 9, p. 25:50, unnumbered conjecture](https://www.fabiomogavero.com/publications/jarticles/2012/bmm%28tocl12%29.pdf#page=50)

[Source · Moller–Rabinovich, Information and Computation 184 (2003), Section 1.3](https://www.math.tau.ac.il/~rabinoa/count.pdf#page=4)

[Source · Aminof–Murano–Rubin, Information and Computation 262 (2018)](https://doi.org/10.1016/j.ic.2018.05.001)

[Source · TOCL manuscript, Section 9, p. 53](https://www.cs.utexas.edu/~tocl/a/tocl-2010-0006-mogavero.pdf#page=53)

## Double-exponential size of unique fitting tree queries

唯一拟合树合取查询的显式大小下界

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/unique-tree-cq-size) · [Record](../data/records/unique-tree-cq-size.json) · [PDF](https://github.com/zianyan233/unique-tree-cq-size/blob/3f05d9c93c78d0e30f4ff432cb6f039b8a47387e/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/unique-tree-cq-size/tree/3f05d9c93c78d0e30f4ff432cb6f039b8a47387e) · [10.5281/zenodo.25143285](https://doi.org/10.5281/zenodo.25143285)

Yuanhongde Wang

Answers the explicit-size question of the extended JACM source, v3 §5.5, for unique, most-specific and strongly most-general tree fits over a fixed schema. Basis member size, not basis cardinality.

回应 JACM 作者完整版 v3 §5.5：固定签名下唯一、最特定及强最一般树查询的显式大小双指数下界；只约束基成员大小，不是基的个数。

**Reported checks** · Lean 4.33.1 + Mathlib verifies the explicit construction, uniqueness and binary atom lower bound. 74 standard-only axiom reports. Independent exact graph and proof checks; syntactic translation and fact count in the manuscript.

[Source · JACM source · extended v3, §5.5, p. 56](https://arxiv.org/pdf/2206.05080v3#page=56)

## Finite Threshold Tests for Monus Extensions of Semirings

半环嵌入 Monus 扩张的有限阈值检验

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/monus-semiring-embedding) · [Record](../data/records/monus-semiring-embedding.json) · [PDF](https://github.com/zianyan233/monus-semiring-embedding/blob/61b20547b06da5acf4a04a3f05d4612846cb0976/paper/main.pdf) · [Tree · 17 Lean](https://github.com/zianyan233/monus-semiring-embedding/tree/61b20547b06da5acf4a04a3f05d4612846cb0976) · [10.5281/zenodo.25126781](https://doi.org/10.5281/zenodo.25126781)

Yuanhongde Wang

Answers Dagstuhl 25081 §4.3: an exact source-only characterization by an infinite family of bounded finite tests, including a sharp classification through four elements. This is not a global decision algorithm.

回答 Dagstuhl 25081 §4.3：用无穷族有界有限检验精确刻画哪些半环可以嵌入，并分类至四个元素。不声称得到通用判定算法。

**Reported checks** · Lean 4.33.1 checks the embedding criterion, the directed reachability test, and the classification through four elements. An independent cold replay checked 52 declarations with standard axioms. Four exact Python scripts supply regression checks. The pure-semiring implication enumeration is explained in the manuscript, not independently formalized.

## Graphs versus Indices of One-One Reductions

一一归约：给出函数图与给出程序索引的差异

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/weihrauch-index-set-separation) · [Record](../data/records/weihrauch-index-set-separation.json) · [PDF](https://github.com/zianyan233/weihrauch-index-set-separation/blob/2a949f28b392478ccc310e22d1d7b18ce263af98/paper/main.pdf) · [Tree · 10 Lean](https://github.com/zianyan233/weihrauch-index-set-separation/tree/2a949f28b392478ccc310e22d1d7b18ce263af98) · [10.5281/zenodo.25124816](https://doi.org/10.5281/zenodo.25124816) · [10.5281/zenodo.25122960](https://doi.org/10.5281/zenodo.25122960)

Yuanhongde Wang

Resolves both questions of Dagstuhl 25131 §4.5, using computable characteristic graphs of productive functions: IndProd and IndRed are strongly Weihrauch equivalent, and IndRed is strictly below its index-output version under ordinary Weihrauch reducibility.

回答 Dagstuhl 25131 §4.5 两问。在以生产函数的可计算特征图为输出的定义下，IndProd 和 IndRed 强 Weihrauch 等价；而 IndRed 在普通 Weihrauch 度下严格弱于输出程序索引的版本。

## Matching coloured brackets without looking up their partners

不查找配对位置的多类括号动态维护

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/tocl-dyck-cutoff-profiles) · [Record](../data/records/tocl-dyck-cutoff-profiles.json) · [PDF](https://github.com/zianyan233/tocl-dyck-cutoff-profiles/blob/2725297dd05f676aafbe8ee7b715dcf8c5bf5600/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/tocl-dyck-cutoff-profiles/tree/2725297dd05f676aafbe8ee7b715dcf8c5bf5600) · [10.5281/zenodo.25834042](https://doi.org/10.5281/zenodo.25834042)

Yuanhongde Wang

[Gelade–Marquardt–Schwentick, TOCL §7, second bullet, public manuscript p. 33](https://www.cs.utexas.edu/~tocl/a/TOCL-2010-0009.pdf#page=33). The proposed nonmembership fails: two bracket types are maintainable in DynPROP(Succ, Rel). The construction works for every fixed positive number of types, all positive domain sizes, and arbitrary overwrites and resets. Mutable arity at most eight; static relations, read-only successor, predecessor and minimum. No priority or work-efficiency claim.

[Gelade、Marquardt、Schwentick，TOCL §7 第二问，公开稿第 33 页](https://www.cs.utexas.edu/~tocl/a/TOCL-2010-0009.pdf#page=33)。原问的非归属不成立：两类括号属于 DynPROP(Succ, Rel)。进一步对每个固定正类型数、任意正域大小和任意覆盖写及清空序列成立。可变辅助关系至多八元；允许静态关系，只读函数限后继、前驱和最小元。不主张首创或并行工作量优势。

**Reported checks** · Lean 4.37.0, Std only, 26 axiom reports. The grammar test, arbitrary single-edit answer from semantic old summaries, split and translation, clipped disagreement identities and numerical boundary lemmas are checked. The synchronous table invariant, actual relation and term compilation and arity bound are paper proofs. Separate Python stack comparisons for 2,225 edits.

[Source · Gelade, Marquardt and Schwentick · ACM TOCL 13(3), 19:1–19:36 (2012) · public manuscript §7, p. 33, second question](https://www.cs.utexas.edu/~tocl/a/TOCL-2010-0009.pdf#page=33)

[Source · The dynamic complexity of formal languages · journal record](https://doi.org/10.1145/2287718.2287719)

[Source · STACS 2009 · p. 492](https://doi.org/10.4230/LIPIcs.STACS.2009.1829)

[Source · Schmidt et al. · extended FoSSaCS 2021 paper, §6.2](https://arxiv.org/pdf/2101.08735#page=16)

[Source · Albert · CPM 2026, §7.1, Corollary 15](https://doi.org/10.4230/LIPIcs.CPM.2026.20)

[Source · Nipkow and Roos · Dyck Language, Archive of Formal Proofs](https://www.isa-afp.org/entries/Dyck_Language.html)

## One variable separates three classes of monoids in trivial phase semantics

一个变元分离平凡相语义中的三类幺半群

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/tocl-trivial-ill-one-variable) · [Record](../data/records/tocl-trivial-ill-one-variable.json) · [PDF](https://github.com/zianyan233/tocl-trivial-ill-one-variable/blob/118fcc2d9011bbe10b2e87c69d1c2be9ba58afca/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/tocl-trivial-ill-one-variable/tree/118fcc2d9011bbe10b2e87c69d1c2be9ba58afca) · [10.5281/zenodo.25741459](https://doi.org/10.5281/zenodo.25741459)

Yuanhongde Wang

[Larchey-Wendling and Galmiche, remark following Proposition 6.5](https://www.cs.utexas.edu/~tocl/a/TOCL-2011-0020.R1.pdf#page=26). Both inclusions of trivial ILL validities are proper. One variable is optimal, and the least counterframe sizes are three and two. A separate translation preserves BBI validity on each frame.

[Larchey-Wendling 与 Galmiche，命题 6.5 后注记](https://www.cs.utexas.edu/~tocl/a/TOCL-2011-0020.R1.pdf#page=26)。平凡 ILL 的两处包含均严格。一个变元最优，最小反模型分别为三点和二点。另有保持各框架 BBI 有效性的翻译。

**Reported checks** · Lean 4.37.0, Init only, one module, 21 axiom reports. Atlas.journal proves both proper inclusions, with oneLetter, noLetters, twoBound and singletonBound proving sharpness. B.frameTransfer uses the Boolean basis with negation. Independent set calculations check the two countervaluations. No novelty claim.

[Source · ACM TOCL 14(1), 6:1–6:41 (2013) · Larchey-Wendling and Galmiche](https://doi.org/10.1145/2422085.2422091)

[Source · Journal manuscript §3.3, p. 1:10 · after Definition 3.9](https://www.cs.utexas.edu/~tocl/a/TOCL-2011-0020.R1.pdf#page=10)

[Source · Journal manuscript §6.2, p. 1:26 · unnumbered remark after Proposition 6.5](https://www.cs.utexas.edu/~tocl/a/TOCL-2011-0020.R1.pdf#page=26)

## One variable, two thresholds: model checking prefix averages

一个变量、两个阈值：前缀平均值的模型检测

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/tocl-one-variable-prefix-averages) · [Record](../data/records/tocl-one-variable-prefix-averages.json) · [PDF](https://github.com/zianyan233/tocl-one-variable-prefix-averages/blob/fd13004d2ffe8a141fff5401b0920be379c586d4/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/tocl-one-variable-prefix-averages/tree/fd13004d2ffe8a141fff5401b0920be379c586d4) · [10.5281/zenodo.25736630](https://doi.org/10.5281/zenodo.25736630)

Yuanhongde Wang

[Boker et al., Section 1, p. A:3](https://faculty.runi.ac.il/udiboker/files/AccumulativeValuesJ.pdf#page=3). One numeric variable does not restore decidability. Lean proves the EG, EU and universal LTL simulation equivalences. The bit construction and slope dichotomy are on paper.

[Boker 等，§1，A:3](https://faculty.runi.ac.il/udiboker/files/AccumulativeValuesJ.pdf#page=3)。单个数值变量仍不足以恢复可判定性。Lean 验证 EG、强 EU 及全称 LTL 的模拟等价；布尔化和斜率二分在论文中证明。

**Reported checks** · Lean 4.37.0, Std, one module, 11 axiom checks. Explicit state paths, prefix sums, forced instruction segments, three semantic equivalences and a two-position arithmetic lemma. The source undecidability theorem is cited; effective coding, the general bit reduction and slope theorem are paper arguments. Exact arithmetic regression and offline PDF build passed.

[Source · ACM TOCL 15(4), article 27 (2014) · Boker–Chatterjee–Henzinger–Kupferman](https://doi.org/10.1145/2629686)

[Source · Journal author manuscript · Section 1, p. A:3, unnumbered single-variable question](https://faculty.runi.ac.il/udiboker/files/AccumulativeValuesJ.pdf#page=3)

## Pareto Cofinality in Partially Observable Markov Decision Processes

部分可观测马尔可夫决策过程的 Pareto 共终性

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/pareto-cofinality-pomdps) · [Record](../data/records/pareto-cofinality-pomdps.json) · [PDF](https://github.com/zianyan233/pareto-cofinality-pomdps/blob/f95e2b8f1d2d1424e373c989c36848f1c05ad208/paper/main.pdf) · [Tree · 15 Lean](https://github.com/zianyan233/pareto-cofinality-pomdps/tree/f95e2b8f1d2d1424e373c989c36848f1c05ad208) · [10.5281/zenodo.25135872](https://doi.org/10.5281/zenodo.25135872)

Yuanhongde Wang

An exact pure-vector criterion characterizes when every achievable payoff is dominated by a Pareto-optimal one in countable POMDPs, including infinite expectations. This is not a general decision procedure on payoff programs.

回答 LICS 2026 第 68 篇 §7：用纯策略期望向量刻画所有可达收益均受某个 Pareto 最优收益支配的条件，允许无限期望。不是任意收益程序的通用判定器。

**Reported checks** · 15 Lean 4.33.1 modules and 45 standard-only probes verify the cofinality equivalence on signed nonnegative pure data. The POMDP-to-table step and computability conclusions are on paper; independent clean replay and exact scripts passed.

## Positive Strong Finite-State Dimension Can Be Amplified Arbitrarily Close to One

正的强有限状态维数可放大至任意接近 1

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/finite-state-strong-dimension-extraction) · [Record](../data/records/finite-state-strong-dimension-extraction.json) · [PDF](https://github.com/zianyan233/finite-state-strong-dimension-extraction/blob/121a6713af3e9aba04332ce4ca6a8f82ba089ebd/paper/main.pdf) · [Tree · 2 Lean](https://github.com/zianyan233/finite-state-strong-dimension-extraction/tree/121a6713af3e9aba04332ce4ca6a8f82ba089ebd) · [10.5281/zenodo.25224009](https://doi.org/10.5281/zenodo.25224009)

Yuanhongde Wang

[LICS 2026 · Subin Pulari and Akhil S, §5, p. 78:24, strong-dimension extraction question](https://drops.dagstuhl.de/storage/00lipics/lipics-vol380-lics2026/LIPIcs.LICS.2026.78/LIPIcs.LICS.2026.78.pdf#page=24). Every positive strong finite-state dimension admits amplification to any strictly subunit target. The zero endpoint is separate. Lean checks eventual-rate amplification.

[LICS 2026 · Subin Pulari and Akhil S, §5, p. 78:24, strong-dimension extraction question](https://drops.dagstuhl.de/storage/00lipics/lipics-vol380-lics2026/LIPIcs.LICS.2026.78/LIPIcs.LICS.2026.78.pdf#page=24). 任意正强维数可放大到任意小于 1 的目标；零维端点单独处理。Lean 核验最终速率的放大定理。

**Reported checks** · Lean 4.33.1 checks lossless composition, cofinality, the output stream and amplification in the eventual-rate formulation. The limsup identification and zero endpoint are proved in the paper.

[Source · LICS 2026 · Subin Pulari and Akhil S, §5, p. 78:24, strong-dimension extraction question](https://drops.dagstuhl.de/storage/00lipics/lipics-vol380-lics2026/LIPIcs.LICS.2026.78/LIPIcs.LICS.2026.78.pdf#page=24)

## Reordering excursions in data words: a palette proof for two variables with successor

重排数据词中的回返路径：带后继的二变量逻辑的着色证明

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/tocl-data-words-excursion-palette) · [Record](../data/records/tocl-data-words-excursion-palette.json) · [PDF](https://github.com/zianyan233/tocl-data-words-excursion-palette/blob/9081d27a089c5ed277c5defe8573d85df63e90d0/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/tocl-data-words-excursion-palette/tree/9081d27a089c5ed277c5defe8573d85df63e90d0) · [10.5281/zenodo.25754196](https://doi.org/10.5281/zenodo.25754196)

Yuanhongde Wang

[Bojańczyk et al., TOCL 12(4), article 27, author version §10, p. 22](https://www.labri.fr/perso/anca/Publications/bdmss11.pdf#page=22). An alternative proof of the known finite-word NEXPTIME upper bound ([Niewerth, Theorem 12.2](https://www.theoinf.uni-bayreuth.de/pool/documents/Other/Data_Definition_Languages_for_XML_Repository_Management_Systems_thesis.pdf#page=183)), not a first solution. Reordering whole subruns at three equal states gives a bounded coloring before counting. The paper proves NEXPTIME-completeness of satisfiability with data equality and immediate successor on finite words and separately on omega-words, and NP-completeness of weak data automaton nonemptiness in both cases. No position order, class successor or arbitrary regular class constraints. No priority claim.

[Bojańczyk 等，TOCL 12(4) 第 27 篇，作者版 §10 第 22 页](https://www.labri.fr/perso/anca/Publications/bdmss11.pdf#page=22)。有限词 NEXPTIME 上界是[已知定理（Niewerth 定理 12.2）](https://www.theoinf.uni-bayreuth.de/pool/documents/Other/Data_Definition_Languages_for_XML_Repository_Management_Systems_thesis.pdf#page=183)的另一证明，不是首次解题。以同一状态的三处切口重排整段路径，先给数据类着色再计数。纸面分别证明数据相等与直接后继下二变量逻辑在有限词、ω 词上的可满足性为 NEXPTIME 完全，以及对应弱数据自动机非空性为 NP 完全。不含位置序、类内后继或任意正则类条件。不主张优先权。

**Reported checks** · Lean 4.36.0 with prebuilt Mathlib, one module, eight standard-axiom checks. Excursions.optimal_palette derives finite coloring from numerical optimality, orientation and symmetry. Cyclic gains and two cap inequalities are checked. The run-to-record reduction, infinite palette, counting certificate and complexity results are paper proofs. Python tests cover cuts, histograms and marker alignment.

[Source · Bojańczyk, David, Muscholl, Schwentick and Segoufin, ACM TOCL 12(4), 27:1–27:26 (2011), §10, author p. 22, unnumbered conjecture](https://www.labri.fr/perso/anca/Publications/bdmss11.pdf#page=22)

[Source · Two-variable logic on data words, journal record](https://doi.org/10.1145/1970398.1970403)

[Source · LICS 2006, 7–16, final discussion](https://www.labri.fr/perso/anca/Publications/bmssd06.pdf#page=10)

[Source · Niewerth and Schwentick, ICDT 2011, §3](https://doi.org/10.1145/1938551.1938571)

[Source · Niewerth, TU Dortmund dissertation (2015), Theorem 12.2 and Algorithm 11](https://www.theoinf.uni-bayreuth.de/pool/documents/Other/Data_Definition_Languages_for_XML_Repository_Management_Systems_thesis.pdf#page=183)

[Source · Kara, Schwentick and Tan, LATA 2012, full version §§3, 5–6](https://arxiv.org/pdf/1110.1221)

## Sharp growth of fitting CQ bases

拟合合取查询的最优三重指数基数

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/triply-exponential-cq-bases) · [Record](../data/records/triply-exponential-cq-bases.json) · [PDF](https://github.com/zianyan233/triply-exponential-cq-bases/blob/0c371da09b4343d6f5533630c4765503a2e27a18/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/triply-exponential-cq-bases/tree/0c371da09b4343d6f5533630c4765503a2e27a18) · [10.5281/zenodo.25145574](https://doi.org/10.5281/zenodo.25145574) · [10.5281/zenodo.25144034](https://doi.org/10.5281/zenodo.25144034)

Yuanhongde Wang

Matching worst-case orders after three logarithms, for three fixed-schema CQ classes admitting a finite basis. The upper bound allows arbitrary negatives; the lower bound needs one fixed seven-point negative. Counts basis members, not query size.

固定签名下三类有限拟合基的最坏基数，上下界在取三次对数后同阶。上界允许任意负例，下界只需一个固定七点负例。结论针对成员数量，不是单条查询大小。

**Reported checks** · Lean 4.33.1 mathematical core: 174 declarations with only standard axioms. Paper-level asymptotic and cited-duality arguments were independently reviewed; exact Python checks accompany the preprint.

[Source · JACM author version v3 · §3.3 and §5 (basis bounds)](https://arxiv.org/pdf/2206.05080v3#page=24)

## The last marked valuation: a doubly exponential lower bound from LTL to nondeterministic co-Büchi automata

最后一次标记的赋值：从 LTL 到非确定型共布希自动机的双指数下界

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/tocl-last-mark-ltl-ncw) · [Record](../data/records/tocl-last-mark-ltl-ncw.json) · [PDF](https://github.com/zianyan233/tocl-last-mark-ltl-ncw/blob/4e6a2b67c3b9078010716762d338aa398c6585c0/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/tocl-last-mark-ltl-ncw/tree/4e6a2b67c3b9078010716762d338aa398c6585c0) · [10.5281/zenodo.25835133](https://doi.org/10.5281/zenodo.25835133)

Yuanhongde Wang

[Kupferman–Vardi, §6, final paragraph](https://www.cs.rice.edu/~vardi/papers/lics98rj.pdf#page=19). Negative answer for LTL to nondeterministic co-Büchi word automata whenever possible, and dually universal Büchi. A size 26n+12 formula admits a deterministic co-Büchi monitor yet forces at least 2^(2^n) states in every NCW. This is not an AFMC lower bound or a priority claim. The related tocl-pointed-subset-packing concerns NBW input instead.

[Kupferman–Vardi，§6 末段](https://www.cs.rice.edu/~vardi/papers/lics98rj.pdf#page=19)。对可翻译的 LTL 公式，单指数规模的非确定型共布希自动机并不总是存在；对偶的全称布希问题亦同。大小 26n+12 的公式有确定型共布希监控器，但任意 NCW 至少需 2^(2^n) 个状态。不声称解决 AFMC 问题或取得优先权。相关条目 tocl-pointed-subset-packing 的输入是 NBW。

**Reported checks** · Lean 4.36.0 with prebuilt Mathlib, one module, ten standard-axiom checks. Includes syntax size, word semantics, monitor correctness and cardinality, history intersections, arbitrary NCW lower bound and universal dual. General upper bound by citation, asymptotics and fixed-alphabet extension on paper.

[Source · Kupferman and Vardi · ACM TOCL 6(2), 273–294 (2005)](https://doi.org/10.1145/1055686.1055689)

[Source · Author full version · §6, p. 19, unnumbered final paragraph](https://www.cs.rice.edu/~vardi/papers/lics98rj.pdf#page=19)

[Source · Precursor · LICS 1998](https://www.cs.rice.edu/~vardi/papers/lics98.pdf)

[Source · Boker and Kupferman · upper construction, Theorem 3.6](https://faculty.runi.ac.il/udiboker/files/TranslatingToCoBuchi.pdf#page=8)

## Tight space bounds for binary DFA intersection

显式二元 DFA 求交的紧空间界

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/dfa-intersection-tight-space) · [Record](../data/records/dfa-intersection-tight-space.json) · [PDF](https://github.com/zianyan233/dfa-intersection-tight-space/blob/9da324a97046f8e0a6e7a08cd4e28dff624a4867/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/dfa-intersection-tight-space/tree/9da324a97046f8e0a6e7a08cd4e28dff624a4867) · [10.5281/zenodo.25144961](https://doi.org/10.5281/zenodo.25144961)

Yuanhongde Wang

Matching nondeterministic workspace scales and shortest-witness exponents for a variable list of explicit complete binary DFAs; strengthens Wehar §4, not the §7 fixed-k time question.

给出可变数量显式完整二元 DFA 求交的紧非确定性空间界和最短见证指数。改进 Wehar §4；不解决 §7 固定 k 的时间问题。

**Reported checks** · Lean 4.33.1 + Mathlib verifies the automaton and combinatorial proof core; 92 standard-only axiom probes. Exact Python and independent replay; complexity-class transfer proved in the paper.

[Source · Wehar · arXiv v2 §4, Theorem 4 (prior space bound)](https://arxiv.org/pdf/2512.00297v2#page=5)

## Two directions, one witness: two-variable logic on asymmetric distance spaces

两个方向，同一见证：非对称距离空间上的二变量逻辑

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/tocl-two-directions-one-witness) · [Record](../data/records/tocl-two-directions-one-witness.json) · [PDF](https://github.com/zianyan233/tocl-two-directions-one-witness/blob/b9ba98d511640d141c8193727c0f75f445d7fb89/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/tocl-two-directions-one-witness/tree/b9ba98d511640d141c8193727c0f75f445d7fb89) · [10.5281/zenodo.25738256](https://doi.org/10.5281/zenodo.25738256)

Yuanhongde Wang

[Kutz et al., §6(1)](https://www.inf.unibz.it/~okutz/resources/metric_tocl.pdf#page=32). On both D and D_tr, MS[M] embeds into FM²[M], with equality of sentence expressiveness exactly for M={0}. Lean verifies the full two-class answer. Graded, inverse, finite-class and joint-guard refinements are on paper.

[Kutz 等 §6(1)](https://www.inf.unibz.it/~okutz/resources/metric_tocl.pdf#page=32)。D 和 D_tr 上均恰在 M={0} 时两语言等价，否则二变量逻辑严格更强。Lean 验证两类原题；计数、逆算子、有限类及联合守卫结果为纸面证明。

**Reported checks** · Lean 4.36.0 with local Mathlib, Distance.answer and 11 supporting axiom checks: standard axioms only. Exact Python regressions and cached untrusted Tectonic passed.

[Source · Kutz et al., ACM Transactions on Computational Logic 4(2), 260–294 (2003), §6 question (1), author manuscript p. 32](https://www.inf.unibz.it/~okutz/resources/metric_tocl.pdf#page=32)

[Source · Original article DOI](https://doi.org/10.1145/635499.635504)

## Two generators are necessary and sufficient for trivial phase completeness of eILL

eILL 平凡相语义完备所需的最小生成元数是二

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/tocl-eill-rank-two) · [Record](../data/records/tocl-eill-rank-two.json) · [PDF](https://github.com/zianyan233/tocl-eill-rank-two/blob/d2e6a2a52d910d5c8772346086e1655644f37fc5/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/tocl-eill-rank-two/tree/d2e6a2a52d910d5c8772346086e1655644f37fc5) · [10.5281/zenodo.25738594](https://doi.org/10.5281/zenodo.25738594)

Yuanhongde Wang

[Larchey-Wendling and Galmiche, remark after Theorem 5.8](https://www.cs.utexas.edu/~tocl/a/TOCL-2011-0020.R1.pdf#page=21). Equality for all elementary sequents between S-ILL provability and trivial phase validity over the fixed free commutative monoid of rank two. A three-atom sequent separates rank one.

[TOCL 公开稿 Theorem 5.8 后的问题](https://www.cs.utexas.edu/~tocl/a/TOCL-2011-0020.R1.pdf#page=21)。所有初等序列的 S-ILL 可证性恰等于固定二生成元自由交换幺半群上的平凡相语义有效性。三原子序列严格分离一维与二维。

**Reported checks** · Lean 4.37.0 with Std only; sh verify.sh. RankTwo.threshold proves the equivalence, inclusion and strict separation. All 14 axiom checks report subsets of propext, Classical.choice and Quot.sound. No priority claim.

[Source · ACM TOCL 14(1), 6:1–6:41 (2013) · Larchey-Wendling and Galmiche](https://doi.org/10.1145/2422085.2422091)

[Source · Public TOCL manuscript · §5.4, p. 1:21, unnumbered remark after Theorem 5.8](https://www.cs.utexas.edu/~tocl/a/TOCL-2011-0020.R1.pdf#page=21)

## Two layers suffice for near and far modalities with binary rational thresholds

二进制有理阈值下近远模态的双层模型与判定

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/tocl-near-far-binary-thresholds) · [Record](../data/records/tocl-near-far-binary-thresholds.json) · [PDF](https://github.com/zianyan233/tocl-near-far-binary-thresholds/blob/0347a73756bb5560ee3e7173efd60a86bd3869df/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/tocl-near-far-binary-thresholds/tree/0347a73756bb5560ee3e7173efd60a86bd3869df) · [10.5281/zenodo.25741629](https://doi.org/10.5281/zenodo.25741629)

Yuanhongde Wang

[Kutz et al., Section 6, Question (3)](https://www.inf.unibz.it/~okutz/resources/metric_tocl.pdf#page=32). Satisfiability for MS# with binary nonnegative rational thresholds is ExpTime-complete over metric and directed triangular spaces. This includes nominals and strict and exact named comparisons. The NExpTime upper bounds without triangles already follow from their Theorem 5.1. Refines the earlier copying construction (Kutz et al., §4.2 and §5, Step 4; two copies for metrics, three for directed distances) using polynomial-width binary distance-to-set records and scalar-separator elimination. No novelty claim for the metric two-layer idea itself.

[Kutz 等，§6 第 (3) 问](https://www.inf.unibz.it/~okutz/resources/metric_tocl.pdf#page=32)。二进制非负有理阈值 MS# 在度量及有向三角距离空间上的可满足性为 ExpTime 完全，包含单点、具名严格比较及等式。无三角约束的两类已有原文定理 5.1 的 NExpTime 上界。本工作改进原文已有的复制技术（§4.2 与 §5 的 Step 4，原度量构造使用双副本，有向构造使用三副本），采用多项式位宽的二进制集距离记录与标量分隔消除法；不将度量情形的双层构造本身主张为新成果。

**Reported checks** · Lean 4.37.0, Std only, sh verify.sh. 29 axiom reports. Layers.Grid.compression constructs a truth-preserving bounded integer model, retaining symmetry when present. Width and injectivity certify the record encoding. The full grid reduction, algorithm, time and size estimates, and hardness proof are on paper.

[Source · Kutz, Wolter, Sturm, Suzuki and Zakharyaschev · ACM TOCL 4(2), 260–294 (2003), Section 6, Question (3), author version p. 32](https://www.inf.unibz.it/~okutz/resources/metric_tocl.pdf#page=32)

[Source · Logics of metric spaces · journal DOI](https://doi.org/10.1145/635499.635504)

[Source · Kurucz, Wolter and Zakharyaschev · Modal logics for metric spaces: open problems, Problem 1](https://nms.kcl.ac.uk/agi.kurucz/publi/metric.pdf)

[Source · Kontchakov et al. · Spatial logic + temporal logic = ?, Theorems 1.10 and 1.11](https://nms.kcl.ac.uk/agi.kurucz/publi/st.pdf#page=27)

## Unbounded shortest cycles in two-variable integer linear-constraint loops

两变量整数线性循环的最短周期无界

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/integer-loops-unbounded-cycle-length) · [Record](../data/records/integer-loops-unbounded-cycle-length.json) · [PDF](https://github.com/zianyan233/integer-loops-unbounded-cycle-length/blob/0c7f15d6989429e164159567c47f45b4ccb5bfff/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/integer-loops-unbounded-cycle-length/tree/0c7f15d6989429e164159567c47f45b4ccb5bfff) · [10.5281/zenodo.25136508](https://doi.org/10.5281/zenodo.25136508)

Yuanhongde Wang

Integer single-path linear-constraint loops can have arbitrarily long shortest positive cycles even with two state variables and two inequality rows. A bounded full-dimensional five-facet simplex can also have exactly the transitions of one prescribed cycle. This answers Carelli's ICALP 2026 Question 12.

回答 ICALP 2026 第 175 篇问题 12：仅两个状态变量、两条线性不等式就能得到任意长的最短正周期；也给出整点恰为完整环的五面有界单纯形。

**Reported checks** · Lean 4.33.1 checks the exact cycle spectrum, integer transition matrices and geometry through 36 standard-only probes. Two exact suites and independent clean replay passed. The published one-variable upper bound is attributed to Carelli.

## Undecidability of Embedding Finite Semirings in Semirings with Monus

有限半环嵌入 Monus 半环的不可判定性

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/monus-embedding-undecidability) · [Record](../data/records/monus-embedding-undecidability.json) · [PDF](https://github.com/zianyan233/monus-embedding-undecidability/blob/c470be1210f13504da8f4040ecfc6d4666cb8d16/paper/main.pdf) · [Tree · 21 Lean](https://github.com/zianyan233/monus-embedding-undecidability/tree/c470be1210f13504da8f4040ecfc6d4666cb8d16) · [10.5281/zenodo.25130041](https://doi.org/10.5281/zenodo.25130041)

Yuanhongde Wang

No algorithm decides whether a finite naturally ordered unital semiring embeds into a monus semiring, for either arbitrary or finite targets. Multiplication need not commute; the commutative-only case is outside this version. Lean verifies the core reductions.

给定有限自然有序有单位半环的完整运算表，判定是否存在嵌入不可判定，无论目标半环是任意还是有限。允许乘法不交换；此版本不主张交换输入子类的结果。Lean 核验核心归约。

**Reported checks** · Independently checked Lean 4.33.1 proof of bounded-table reductions and finite-source separation, 21 modules and 98 standard-only axiom probes. Hirsch–Jackson undecidability and meta-computability are invoked in prose.

## Universal Integrability Does Not Close Payoff Sets

普遍可积不保证收益集合闭合

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/integrability-pomdp-payoff-sets) · [Record](../data/records/integrability-pomdp-payoff-sets.json) · [PDF](https://github.com/zianyan233/integrability-pomdp-payoff-sets/blob/f1715b9a4edb9124f2695e75e66172f5f8351851/paper/main.pdf) · [Tree · 8 Lean](https://github.com/zianyan233/integrability-pomdp-payoff-sets/tree/f1715b9a4edb9124f2695e75e66172f5f8351851) · [10.5281/zenodo.25134901](https://doi.org/10.5281/zenodo.25134901)

Yuanhongde Wang

A two-state counterexample to the proposed universal-first-moment extension in LICS 2026 article 68 §6. Neither pure nor full payoff/achievable sets need be compact.

用两状态反例否定 LICS 2026 第 68 篇 §6 的一阶矩推广。纯策略和全策略的收益及可达集合都未必紧。

**Reported checks** · Eight Lean 4.33.1 modules and 31 standard-only probes verify the explicit probability, topology, and expectation calculation. Two independent hostile readers checked the precise source assumptions; the exact Python checks reproduce.

## Wang Tiles and Monus Extensions of Finite Commutative Semirings

王氏瓦片与有限交换半环的 Monus 扩张

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/commutative-monus-tiling) · [Record](../data/records/commutative-monus-tiling.json) · [PDF](https://github.com/zianyan233/commutative-monus-tiling/blob/6c5ed066da46e3bf371e64c7c0d8515b701be327/paper/main.pdf) · [Tree · 15 Lean](https://github.com/zianyan233/commutative-monus-tiling/tree/6c5ed066da46e3bf371e64c7c0d8515b701be327) · [10.5281/zenodo.25133654](https://doi.org/10.5281/zenodo.25133654)

Yuanhongde Wang

A separate tiling construction proves undecidability even for finite commutative inputs, for commuting or unrestricted, finite or unrestricted targets.

独立的平铺归约证明，即使有限输入交换，嵌入判定仍不可判定。覆盖目标是否限定为有限或交换的四种组合。

**Reported checks** · 15 Lean 4.33.1 modules with 54 standard-only axiom checks verify the finite-table and tiling bridges. The cited tiling undecidability and metacomputability steps are given in prose.

## Weakly most-general conjunctive queries over a fixed schema

固定签名下的弱最一般合取查询

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/fixed-schema-cq-fitting) · [Record](../data/records/fixed-schema-cq-fitting.json) · [PDF](https://github.com/zianyan233/fixed-schema-cq-fitting/blob/4b18b683233aebc5c1f6c531e77c42fb29adbb02/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/fixed-schema-cq-fitting/tree/4b18b683233aebc5c1f6c531e77c42fb29adbb02) · [10.5281/zenodo.25142826](https://doi.org/10.5281/zenodo.25142826)

Yuanhongde Wang

Addresses the fixed-schema conjecture in JACM author version v3 §5.5: EXPTIME-completeness for unary conjunctive queries and for tree conjunctive queries. Documents the overlapping statement in the preliminary PODS version.

回应 JACM 作者完整版 v3 §5.5：固定一元/二元签名下，一元一般与树合取查询的弱最一般拟合存在性均为 EXPTIME 完全。文中核对并注明 PODS 早期版本的重叠陈述。

**Reported checks** · Lean 4.33.1 + Mathlib: fixed obstruction, machine synchronization, tree witnesses, strictness, and two reduction equivalences; 15 included and 63 independent standard-only axiom reports. Exact Python checks. The complexity upper bounds are cited and the bit-cost analysis is proved in the manuscript.

[Source · JACM · §5.5, before Theorem 5.36 (author version)](https://arxiv.org/html/2206.05080v3#S5.SS5)
