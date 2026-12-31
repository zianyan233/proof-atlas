[Proof Atlas](../README.md) · [中文](../README.zh-CN.md) · [CSV](catalog.csv) · [Map](claims.md) · [Topics](README.md)

# Games, mechanisms & markets · 博弈、机制设计与市场

31 records · [Evidence labels / 核验口径](../docs/method.md) · DOI links follow the original entries.

## A deletion normal form for many-to-many matching

多对多匹配的删除正规形

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/geb-many-to-many-deletion-normal-form) · [Record](../data/records/geb-many-to-many-deletion-normal-form.json) · [PDF](https://github.com/zianyan233/geb-many-to-many-deletion-normal-form/blob/0313116ee7e17f155fe8ae10d35be05ea47cb112/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/geb-many-to-many-deletion-normal-form/tree/0313116ee7e17f155fe8ae10d35be05ea47cb112) · [10.5281/zenodo.25753289](https://doi.org/10.5281/zenodo.25753289)

Yuanhongde Wang

Motivated by [Gutin, Neary and Yeo, §5, p. 541](https://arxiv.org/pdf/2106.12977v4#page=26); [Sadler (JET 2026), §4 Proposition 2](https://doi.org/10.1016/j.jet.2026.106208) already gives a many-to-many normal-form uniqueness characterization in a finite network-formation model. This independent contract-choice formulation assumes substitutes, set IRC and blocking by sets of new contracts, allowing arbitrary bilateral contract sets and multiple contracts per pair. Every exhaustive batch order preserves the stable family and computes the greatest fixed menu; uniqueness is full acceptance or a sink in every nonempty induced rejection subgraph (acyclicity for finite menus). The two-witness description and fixed-menu interval correspondence are established for this formulation. Stable existence and interval reduction have known proofs. We do not identify the two models, claim a strict generalization or priority, or cover one-sided networks, unrestricted complementarities or every core notion.

[Gutin、Neary 与 Yeo 第5节第541页历史问题](https://arxiv.org/pdf/2106.12977v4#page=26)；[Sadler（JET 2026）第4节命题2](https://doi.org/10.1016/j.jet.2026.106208) 已在有限网络形成模型中给出多对多正规形唯一性判据。本文独立采用双边合同选择函数、可替代性、集合式 IRC、新合同集阻挡，允许任意合同集合和每对主体多个合同。任意穷尽分批删除保持全部稳定结果并得到最大不动菜单；唯一性等价于共同接受全部菜单、每个非空诱导拒绝子图有汇点（有限时即无环）。在这一模型中证明双见证描述与不动菜单/稳定区间对应。稳定存在性与区间约化已有证明。不主张两个模型等价、严格推广或首解，也不涵盖单侧网络、任意互补性或所有核心概念。

**Reported checks** · Lean 4.36.0, Mathlib v4.36.0: one portable module, 19 standard-axiom checks. Generated-menu existence and preservation, greatest fixed point, set-blocking characterization, split witnesses, finite cycles and interval cuts. Agent aggregation, ordinal scheduling, quota specialization, translation of opposite comparisons and examples on paper. Independent Python checks on 1,225 ordered three-contract markets and finite examples.

[Source · Gutin, Neary and Yeo, Games and Economic Behavior 141 (2023), 529–547, §5 p. 541, historical many-to-many question (author manuscript §5 p. 26)](https://arxiv.org/pdf/2106.12977v4#page=26)

[Source · Unique stable matchings, Theorem 1, p. 536](https://doi.org/10.1016/j.geb.2023.07.010)

[Source · Sadler, Classical matching via network formation, Journal of Economic Theory 236 (2026), 106208, §4 Proposition 2 (prior many-to-many normal-form uniqueness characterization)](https://doi.org/10.1016/j.jet.2026.106208)

[Source · Hatfield and Kominers, Games and Economic Behavior 101 (2017), 78–97, Definition 2](https://doi.org/10.1016/j.geb.2016.01.002)

[Source · Danilov and Koshevoy, Stable sets of contracts in two-sided markets](https://arxiv.org/abs/2108.06786)

[Source · Bonifacio et al., Cycles to compute the full set of many-to-many stable matchings](https://doi.org/10.1016/j.mathsocsci.2022.03.001)

[Source · Bonifacio et al., RedNIE 99, §3, Theorem 1 (interval reduction)](https://rednie.eco.unc.edu.ar/files/DT/99.pdf#page=9)

[Source · Danilov and Shamkanov, A short way to stability, Lemmas 1–2](https://arxiv.org/abs/2511.16104v2)

[Source · Lehmann, Revealed Preferences for Matching with Contracts, §7.1 (2)](https://arxiv.org/pdf/1908.08823#page=12)

[Source · Gutin, Neary and Yeo, Finding all stable matchings with assignment constraints](https://doi.org/10.1016/j.geb.2024.09.004)

## A midpoint test for random stable lattices without aggregate demand

无总需求律时随机稳定匹配格的中点检验

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/geb-random-stable-midpoints) · [Record](../data/records/geb-random-stable-midpoints.json) · [PDF](https://github.com/zianyan233/geb-random-stable-midpoints/blob/f5c42a86212453fe919126f7cdf6168e39df6b97/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/geb-random-stable-midpoints/tree/f5c42a86212453fe919126f7cdf6168e39df6b97) · [10.5281/zenodo.25749338](https://doi.org/10.5281/zenodo.25749338)

Yuanhongde Wang

Negative answer to the substitutes-only extension in [Juárez, Neme and Oviedo, GEB 132 (2022), author version §6, p. 18](https://arxiv.org/pdf/2002.08156#page=18). With four firms and unit-demand workers, stochastic dominance on ex post stable matrices need not have joins, even for a Boolean deterministic lattice. For finite strict subset preferences with substitutes, the ordered-representation construction works exactly when every stable pair conserves edge counts under join and meet. Not a characterization of arbitrary orders or a priority claim.

否定回答 [Juárez、Neme、Oviedo，GEB 132 (2022)，作者版 §6 第18页](https://arxiv.org/pdf/2002.08156#page=18) 中只保留可替代性的推广问题。四家企业、单位需求工人且确定性稳定格为布尔格时，事后稳定边际矩阵按工人一阶随机占优仍可缺上确界。有限市场、严格子集偏好及双侧可替代性下，原文有序表示构造成立当且仅当每对稳定匹配替换为上下确界时各边出现次数守恒。不刻画任意另定偏序，不主张首解。

**Reported checks** · Lean 4.36.0, pinned Mathlib, 11 standard-axiom checks. Acceptable-edge rules, substitutes, stable cube, worker comparisons, law identification, no join over all real laws and midpoint obstruction. Strict preference implementation, translation to the economic model and the general midpoint characterization are proved on paper.

[Source · Juárez, Neme and Oviedo · Games and Economic Behavior 132 (2022), 255–273](https://doi.org/10.1016/j.geb.2021.12.005)

[Source · Author version §6, p. 18 · extension beyond LAD](https://arxiv.org/pdf/2002.08156#page=18)

[Source · Definition 2, p. 11 · side comparisons](https://arxiv.org/pdf/2002.08156#page=11)

[Source · Faenza and Zhang · Mathematical Programming 197 (2023), 721–760](https://doi.org/10.1007/s10107-022-01838-z)

[Source · En and Faenza · deterministic lattice realization](https://arxiv.org/pdf/2504.17916)

[Source · Karzanov · cardinal monotonicity and rotations](https://arxiv.org/pdf/2408.17067)

## A price-level proof of the endowed assignment separation

禀赋指派估值分离定理的价格分层证明

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/aer-endowed-assignment-price-levels) · [Record](../data/records/aer-endowed-assignment-price-levels.json) · [PDF](https://github.com/zianyan233/aer-endowed-assignment-price-levels/blob/64d05d5881a72dc2316acd2a8115491d9c82f289/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/aer-endowed-assignment-price-levels/tree/64d05d5881a72dc2316acd2a8115491d9c82f289) · [10.5281/zenodo.25751432](https://doi.org/10.5281/zenodo.25751432)

Yuanhongde Wang

[Hatfield and Milgrom, §IV, p. 927, after Theorem 14](https://cramton.umd.edu/market-design-papers/hatfield-milgrom-matching-with-contracts.pdf#page=15). Another proof of the known negative answer of [Ostrovsky and Paes Leme, Theorem 1](https://doi.org/10.3982/TE1840), not a first solution. Five assignment price systems yield an Ingleton inequality violated by the eight-item Vámos rank. The minimum maximum absolute error on the ten displayed bundles is exactly 1/10, not a claim about the full power set. Lean checks finite matrices, demand at all real prices and both bounds. Infinite-market suprema and comparison with strong exchangeability are on paper.

[Hatfield 与 Milgrom，§IV 第 927 页定理 14 后](https://cramton.umd.edu/market-design-papers/hatfield-milgrom-matching-with-contracts.pdf#page=15)。[Ostrovsky 与 Paes Leme 定理 1](https://doi.org/10.3982/TE1840) 已知否定答案的另一证明，非首解。五组指派价格推出 Ingleton 不等式，八元 Vámos 秩违反该式。指定十束上的最小最大绝对误差恰为 1/10，不断言全幂集上的最优值。Lean 验证有限矩阵、任意实价需求及双边界；无限市场的上确界扩展与强交换性比较仅在正文证明。

**Reported checks** · Lean 4.36.0 with Mathlib pinned at fc4f59e577feb1a4956671bc04ac18aaaf8cd842. One standalone module, 20 standard-axiom checks including Eight.gs, MatrixForm.separation, MatrixForm.compareSchedules, MatrixForm.oneSided and Sharp.attained. The regression checks all 32 masks, 16 overlap patterns, 131072 exchange obligations, 4225 ordered basis pairs and computes all ten assignment optima by dynamic programming.

[Source · Hatfield and Milgrom, American Economic Review 95(4) (2005), 913–935, §IV p. 927, unnumbered question after Theorem 14](https://doi.org/10.1257/0002828054825466)

[Source · Ostrovsky and Paes Leme, Theoretical Economics 10 (2015), 853–865, Theorem 1 p. 856 (prior solution)](https://doi.org/10.3982/TE1840)

[Source · Živný, Cohen and Jeavons, Discrete Applied Mathematics 157 (2009), 3347–3358, preprint Figures 2–3 (Boolean antecedent)](https://arxiv.org/pdf/0811.1885#page=10)

[Source · Bonin and Savitsky, Linear Algebra and its Applications 488 (2016), 396–429, on strong base-orderability](https://arxiv.org/abs/1507.05521)

[Source · Husić, Loho, Smith and Végh, TheoretiCS 3 (2024), Article 24 (broader class)](https://doi.org/10.46298/theoretics.24.24)

## A private price in a first-price auction: correlation beyond mixtures of Bayes–Nash outcomes

首价拍卖中的私有价格：超出贝叶斯纳什混合的相关结果

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/wine-private-price-beyond-bayes-nash) · [Record](../data/records/wine-private-price-beyond-bayes-nash.json) · [PDF](https://github.com/zianyan233/wine-private-price-beyond-bayes-nash/blob/4769e5e9e1d1267798216de5eac9acab6aa344a4/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/wine-private-price-beyond-bayes-nash/tree/4769e5e9e1d1267798216de5eac9acab6aa344a4) · [10.5281/zenodo.25741963](https://doi.org/10.5281/zenodo.25741963)

Yuanhongde Wang

[Feldman, Lucier and Nisan, WINE 2016, author version p. 3](https://www.cs.tau.ac.il/~mfeldman/papers/FLNa16.pdf#page=3). Yes: with three asymmetric independent private values, a type-independent draw of private bidding strategies gives a winner/payment law outside even the weak closure of mixtures of mixed Bayes–Nash outcomes. A second example avoids ties for every tie rule. Losing overbids are allowed. This is an existence result, not universal strictness or a priority claim.

[Feldman、Lucier、Nisan，WINE 2016，作者版第 3 页](https://www.cs.tau.ac.il/~mfeldman/papers/FLNa16.pdf#page=3)。肯定回答存在性问题：三名非对称独立私人价值竞买人中，独立于类型私下推荐完整报价函数，可使赢家与成交价的联合律超出混合贝叶斯纳什均衡结果之任意混合的弱闭包。另有任意并列规则下无并列的构造。允许落败者超值出价，不主张每一非对称先验都严格扩大或首次证明。

**Reported checks** · Lean 4.36.0 and pinned Mathlib, sh verify.sh, ten standard-axiom checks. Binary obedience and score, low-state loss comparison, the cap and mixture separator conditional on Tests, the approximate test inequality, and two continuous-example algebraic bounds. The reduction from independent bidding, observable identification, continuous laws, general ties, weak limits and the price slice are paper proofs.

[Source · Feldman, Lucier and Nisan · WINE 2016, 131–144 · author version, pp. 2–3, unnumbered question and note 7](https://www.cs.tau.ac.il/~mfeldman/papers/FLNa16.pdf#page=3)

[Source · WINE proceedings · LNCS 10123](https://doi.org/10.1007/978-3-662-54110-4_10)

[Source · Āzacis and Vida · symmetric two-valued devices, Corollary 1](https://doi.org/10.1007/s00199-013-0778-7)

[Source · Fu and Lin · strategic-form recommendations, Definition 2.2](https://arxiv.org/pdf/2507.02801#page=6)

[Source · Ahunbay and Bichler · SODA 2025, symmetric Bayesian coarse correlation](https://doi.org/10.1137/1.9781611978322.82)

## A Query Lower Bound for Computing One Vector of Approximate XOS Median Prices (FOCS 2024 §§II, IV.E)

A Query Lower Bound for Computing One Vector of Approximate XOS Median Prices（FOCS 2024 §§II, IV.E）

**Lean module · 模块** · [Repository](https://github.com/zianyan233/xos-fixed-median-price-query-lower-bound) · [Record](../data/records/xos-fixed-median-price-query-lower-bound.json) · [PDF](https://github.com/zianyan233/xos-fixed-median-price-query-lower-bound/blob/b057b50df5b68e1aa592e5b65f381875af76742f/paper/main.pdf) · [Tree · 31 Lean](https://github.com/zianyan233/xos-fixed-median-price-query-lower-bound/tree/b057b50df5b68e1aa592e5b65f381875af76742f) · [10.5281/zenodo.25121768](https://doi.org/10.5281/zenodo.25121768)

Yuanhongde Wang

Proves a $2^{\Omega(\sqrt{m})}$ valuation-query lower bound for computing one approximate median price vector for two independent buyers (additive + monotone XOS), conditional on Babichenko's external Brouwer fixed-point query bound (`PaperAFP`).

针对两位独立买家（加性 + 单调 XOS），在 Babichenko 外部 Brouwer 不动点查询下界（`PaperAFP`）条件下证明计算单一近似中位价向量的 $2^{\Omega(\sqrt{m})}$ 估值查询下界。

## A sharp welfare bound for competitive information disclosure

竞争性信息披露的紧福利损失界

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/sharp-competitive-information-disclosure) · [Record](../data/records/sharp-competitive-information-disclosure.json) · [PDF](https://github.com/zianyan233/sharp-competitive-information-disclosure/blob/45f34dd82415f798cf06f9fc65ce046c636d4fa4/paper/paper.pdf) · [Tree · 12 Lean](https://github.com/zianyan233/sharp-competitive-information-disclosure/tree/45f34dd82415f798cf06f9fc65ce046c636d4fa4) · [10.5281/zenodo.25530422](https://doi.org/10.5281/zenodo.25530422)

Yuanhongde Wang

Independent STOC 2026 problem-source preprint: sharp welfare loss factor $1 + \sqrt{2}$ in competitive information disclosure; Lean 4 scalar core and exact checks.

独立 STOC 2026 问题源预印本：竞争性信息披露的精确福利损失因子为 $1 + \sqrt{2}$，附 Lean 4 标量核心与精确检验。

## An Exact Sublinear-Exponent Characterization for Approximately Truthful Calibration Measures

**Lean module · 模块** · [Repository](https://github.com/zianyan233/truthful-calibration-threshold) · [Record](../data/records/truthful-calibration-threshold.json) · [PDF](https://github.com/zianyan233/truthful-calibration-threshold/blob/eb8cc909c361800ce28c468bb97afc27aa2108e1/paper/main.pdf) · [Tree · 2 Lean](https://github.com/zianyan233/truthful-calibration-threshold/tree/eb8cc909c361800ce28c468bb97afc27aa2108e1) · [10.5281/zenodo.24934448](https://doi.org/10.5281/zenodo.24934448)

Yuanhongde Wang

Formalizes forecast transcripts, joint/product outcome laws, completeness, soundness, and approximate truthfulness, proving **Theorem 1** ($h(T)/T \to 0$ iff dichotomy), **Theorem 2** (finite certificate), and **Corollary 3** (sharp coefficient $((1+q)^T-1)^{-1}$). Note: Lemma 4 and Theorem 5 remain outside `EndToEnd.lean`.

从预测转录、联合/乘积分布、完备性、可靠性与近似诚实定义出发，端到端证明 **Theorem 1**（$h(T)/T \to 0$ 充要二分）、**Theorem 2**（有限轮证书）与 **Corollary 3**（最优端点系数 $((1+q)^T-1)^{-1}$）。注：Lemma 4 与 Theorem 5 仍在 `EndToEnd.lean` 之外。

## Bilateral substitutes along a cumulative offer path

累计报价路径的双边替代偏好表示

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/restud-bilateral-offer-replay) · [Record](../data/records/restud-bilateral-offer-replay.json) · [PDF](https://github.com/zianyan233/restud-bilateral-offer-replay/blob/605c98202fb27bfbc5822969fd8d00515cfcc6ad/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/restud-bilateral-offer-replay/tree/605c98202fb27bfbc5822969fd8d00515cfcc6ad) · [10.5281/zenodo.25752879](https://doi.org/10.5281/zenodo.25752879)

Yuanhongde Wang

[Hatfield, Kominers and Westkamp, Review of Economic Studies 88 (2021), 1457–1502; authors' full version, Appendix D.2, p. 96, n. 80](https://static1.squarespace.com/static/551c608ce4b0f5016a1edc0f/t/5dbc5dd190b63125db5af3d8/1572625875307/Many-to-One%2BStrategy-Proof%2BMatching%2B20191026.pdf#page=96). Negative answer to the separation question. For feasible IRC choice, observable substitutability across doctors is equivalent to bilateral rationalizability execution by execution. One strict ranking reproduces all prefixes of the given observable finite history; it may change across executions. A two-date criterion characterizes arbitrary finite records, even over an infinite contract universe. The finite necessity implication also follows from Gammie, §6.1; the construction proves sufficiency. No priority claim.

[Hatfield、Kominers、Westkamp，Review of Economic Studies 88 (2021)，1457–1502；作者全文附录 D.2，第 96 页及注 80](https://static1.squarespace.com/static/551c608ce4b0f5016a1edc0f/t/5dbc5dd190b63125db5af3d8/1572625875307/Many-to-One%2BStrategy-Proof%2BMatching%2B20191026.pdf#page=96)。否定分离问题。在可行性与 IRC 下，跨医生可观察替代性等价于逐次执行可由双边替代偏好解释。每条有限可观察历史用一个严格排序复制所有前缀，不同执行可以更换排序。任意有限记录有两时点充要判据，合同全集可无限。有限市场的必要性也可从 Gammie §6.1 推出；本文构造证明充分性。不主张首解。

**Reported checks** · Lean 4.36.0 with Mathlib; eleven standard-axiom checks. Replay.trace_iff verifies both directions for observable traces; pathwise covers separately reachable prefixes. Replay.exact_test assumes feasibility and (I) in Log; rule_of_delete converts finite IRC. Global execution projection and realization, and examples, are on paper. Independent Python regression: strict preference and IRC-table oracles through three contracts, construction through four.

[Source · Hatfield, Kominers and Westkamp · Review of Economic Studies 88 (2021), 1457–1502](https://doi.org/10.1093/restud/rdaa052)

[Source · Authors' full text, 1 November 2019, Appendix D.2, p. 96, note 80](https://static1.squarespace.com/static/551c608ce4b0f5016a1edc0f/t/5dbc5dd190b63125db5af3d8/1572625875307/Many-to-One%2BStrategy-Proof%2BMatching%2B20191026.pdf#page=96)

[Source · Flanagan · Economics Letters 123 (2014), 113–117, p. 115, as quoted in HKW](https://doi.org/10.1016/j.econlet.2014.01.040)

[Source · Hatfield and Kojima · Journal of Economic Theory 145 (2010), 1704–1723, Definition 3](https://kylewoodward.com/blog-data/pdfs/references/hatfield%2Bkojima-journal-of-economic-theory-2010A.pdf#page=6)

[Source · Schlegel · Games and Economic Behavior 123 (2020), 41–53, Theorem 1](https://arxiv.org/pdf/1812.10326#page=13)

[Source · Peter Gammie, Stable Matching, Archive of Formal Proofs, §6.1, pp. 46–48](https://isa-afp.org/browser_info/current/AFP/Stable_Matching/document.pdf#page=47)

## Calibrated Refinement Can Lower Revenue and Welfare at Every Pure Equilibrium

校准细化可使所有纯均衡的收入与福利下降

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/calibrated-pacing-selection) · [Record](../data/records/calibrated-pacing-selection.json) · [PDF](https://github.com/zianyan233/calibrated-pacing-selection/blob/ec08983df6589fbd263622b894007d93d2a90e07/paper/main.pdf) · [Tree · 11 Lean](https://github.com/zianyan233/calibrated-pacing-selection/tree/ec08983df6589fbd263622b894007d93d2a90e07) · [10.5281/zenodo.25156454](https://doi.org/10.5281/zenodo.25156454)

Yuanhongde Wang

[Badanidiyuru, ICML 2026, Appendix C, question 5](https://raw.githubusercontent.com/mlresearch/v306/main/assets/badanidiyuru26a/badanidiyuru26a.pdf#page=18): An unbudgeted first-price MAX-CPA market with three advertisers and three users loses both revenue and welfare under calibrated refinement for every choice of pure equilibria. Also gives a sharp finite-K welfare floor. No universal equilibrium-existence claim.

回答 [Badanidiyuru，ICML 2026，附录 C 第 5 问](https://raw.githubusercontent.com/mlresearch/v306/main/assets/badanidiyuru26a/badanidiyuru26a.pdf#page=18)的均衡选择部分：在三广告商、三用户的无预算一价 MAX-CPA 例子中，校准细化使任意纯均衡选择下的收入与福利均严格下降；另给出有限 K 的尖锐福利下界。不声称普遍存在纯均衡。

**Reported checks** · Lean 4.33.1 checks the explicit all-selection pure-equilibrium comparison against all real unilateral multipliers, and the general finite-K welfare lower bound. The paper proves the parameter families, minimality, sharpness and nonattainment.

[Source · Badanidiyuru, ICML 2026, Appendix C, question 5 (p. 18)](https://raw.githubusercontent.com/mlresearch/v306/main/assets/badanidiyuru26a/badanidiyuru26a.pdf#page=18)

[Source · Source paper in PMLR](https://proceedings.mlr.press/v306/badanidiyuru26a.html)

## Changing probabilistic serial at a single first-choice profile

只在一个首选向量上改变概率序列分配

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/jet-serial-local-faces) · [Record](../data/records/jet-serial-local-faces.json) · [PDF](https://github.com/zianyan233/jet-serial-local-faces/blob/530d999c72c118e6fdeabecdf7fb9374061b4f35/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/jet-serial-local-faces/tree/530d999c72c118e6fdeabecdf7fb9374061b4f35) · [10.5281/zenodo.25747105](https://doi.org/10.5281/zenodo.25747105)

Yuanhongde Wang

Another proof of a known negative answer to [Alcalde and Peris, JET 218 (2024), 105845, abstract p. 1](https://doi.org/10.1016/j.jet.2024.105845). [Saban and Sethuraman, Algorithm 1 and Theorem 2](https://www.columbia.edu/~js1353/pubs/ds-lex.pdf#page=9) already establish nonuniqueness. For every n ≥ 3 on the full strict unit assignment domain there are independent changes at labelled first-choice vectors with one duplicate, preserving support for weights below one, lexicographic efficiency, envy-freeness and strategy-proofness. A separate argument classifies all three-agent rules without symmetry assumptions. Not a refutation of the SD-envy characterization; no priority claim.

[Alcalde 与 Peris，JET 218 (2024)，105845，第 1 页摘要](https://doi.org/10.1016/j.jet.2024.105845) 所问唯一性已有 [Saban 与 Sethuraman 算法 1、定理 2](https://www.columbia.edu/~js1353/pubs/ds-lex.pdf#page=9) 的否定答案。本稿是已知结论的另一证明：任意 n≥3、单位供需、完整严格排序域，分别在仅一项首选重复的向量上调整分配；权重小于一时不改支持，保持字典序效率、无嫉妒和如实报告的激励相容性。另独立刻画三人情形的所有规则，不假定匿名性或中立性。不反驳随机占优无嫉妒的刻画，不主张首解。

**Reported checks** · Lean 4.36.0, pinned Mathlib, one portable module and eight standard-axiom checks. Real-matrix support transfer and a conditional gluing theorem for all three axioms are verified. PS inputs, collision timing and bounds, parameter recovery and the three-agent classification are paper proofs.

[Source · Alcalde and Peris · Journal of Economic Theory 218 (2024), 105845, abstract p. 1](https://doi.org/10.1016/j.jet.2024.105845)

[Source · Question · authors' abstract](https://personal.ua.es/jose.alcalde/cor.html)

[Source · Saban and Sethuraman · Journal of Mathematical Economics 50 (2014), 283–289](https://doi.org/10.1016/j.jmateco.2013.12.002)

[Source · Earlier proof · Hybrid, Algorithm 1 and Theorem 2](https://www.columbia.edu/~js1353/pubs/ds-lex.pdf#page=9)

[Source · Bogomolnaia · Theorem 2 and Remark 6](https://doi.org/10.1016/j.jet.2015.04.008)

[Source · Schulman and Vazirani · Theorems 1 and 2](https://doi.org/10.4230/LIPIcs.FSTTCS.2015.543)

## Computing dynamically stable matchings by learning from blocking pairs

用阻挡对修复动态匹配

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/te-dynamic-matching-block-repair) · [Record](../data/records/te-dynamic-matching-block-repair.json) · [PDF](https://github.com/zianyan233/te-dynamic-matching-block-repair/blob/55aca396b63256fbe24e111cb3a42851f42fcd2d/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/te-dynamic-matching-block-repair/tree/55aca396b63256fbe24e111cb3a42851f42fcd2d) · [10.5281/zenodo.25744790](https://doi.org/10.5281/zenodo.25744790)

Yuanhongde Wang

[Doval, Theoretical Economics 17 (2022), §4, p. 703, Algorithms, unnumbered question](https://econtheory.org/ojs/index.php/te/article/viewFile/4187/33808/982#page=17). For every finite horizon, including T ≥ 3, compute a Definition 6 dynamically stable plan in the known-arrival irreversible marriage model. One stable continuation per trial, at most ab+1 trials per state; polynomial for fixed horizon. A separate signature algorithm recovers each agent’s worst stable plan. Existence was known; this is an algorithmic answer and an alternative existence proof, not a priority claim or a joint polynomial bound.

[Doval，Theoretical Economics 17 (2022) §4 第 703 页 Algorithms 无编号问句](https://econtheory.org/ojs/index.php/te/article/viewFile/4187/33808/982#page=17)。已知到达、不可逆一对一模型中，任意有限期（含 T≥3）计算定义 6 的动态稳定计划。每轮只需一个稳定续局，每状态至多 ab+1 轮，固定期数为多项式。另用联合签名求各自最坏稳定计划。存在性已知；本文为算法回答兼已知存在性的另一证明，不主张首创或联合多项式界。

**Reported checks** · Lean 4.36.0 with pinned Mathlib, sh verify.sh, ten standard-axiom checks. Recursive stability, exit-only certification, strict growth and bounded local repair given stable children, and horizon induction under a static solver specification. Static DA instantiation, economic interpretation, global cost and exact worst-plan compression are on paper. Exact Python regression: 161 small markets and 2405 individual minimum checks.

[Source · Laura Doval · Dynamically stable matching · Theoretical Economics 17 (2022), 687–724 · §4 p.703](https://econtheory.org/ojs/index.php/te/article/viewFile/4187/33808/982#page=17)

[Source · Journal article · Definitions 5–7, equation (1), Theorem 1, Appendix A.1](https://doi.org/10.3982/TE4187)

[Source · Doval · Dynamic Matching · author chapter, June 2025, p.42](https://static1.squarespace.com/static/63aa4edf709f275ab6a8f017/t/6850fe2bb93cc745c35a8b1c/1750138412234/chapter-05.31.25.pdf#page=42)

[Source · Doval and Schenone · Consistent conjectures in dynamic matching markets · Mathematical Social Sciences 132 (2024), 114–127](https://doi.org/10.1016/j.mathsocsci.2024.11.002)

[Source · Gale and Shapley · College admissions and the stability of marriage · American Mathematical Monthly 69 (1962), 9–15](https://doi.org/10.1080/00029890.1962.11989827)

## Computing the meet of worker-quasi-stable matchings

工人准稳定匹配的交运算

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/geb-worker-quasi-stable-ceiling-meet) · [Record](../data/records/geb-worker-quasi-stable-ceiling-meet.json) · [PDF](https://github.com/zianyan233/geb-worker-quasi-stable-ceiling-meet/blob/e912b29fc211fd00fe98ec4db87700ca52b2a5c2/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/geb-worker-quasi-stable-ceiling-meet/tree/e912b29fc211fd00fe98ec4db87700ca52b2a5c2) · [10.5281/zenodo.25745547](https://doi.org/10.5281/zenodo.25745547)

Yuanhongde Wang

[Bonifacio et al., §6, author version p. 20](https://arxiv.org/pdf/2103.16330v4#page=20). Another proof of the known finite lattice meet theorem and a direct answer to the computational question. For any two worker-quasi-stable matchings, delete rejected offers under both firm Blair ceilings in at most as many strict rounds as contracts. Unlike [Yang, Theorem 2](https://arxiv.org/pdf/2305.17948v11#page=9), this does not list common lower bounds. No priority claim.

[Bonifacio 等，§6 作者稿第20页](https://arxiv.org/pdf/2103.16330v4#page=20)。已知有限格中交存在性的另一证明，并直接回答如何计算。任取两个工人准稳定匹配，在两个企业 Blair 上界下逐轮删去被拒邀约，严格更新次数不超过合同数。区别于 [Yang 定理2](https://arxiv.org/pdf/2305.17948v11#page=9)，无须先列全部共同下界。不主张首解。

**Reported checks** · Lean 4.36.0 and Mathlib 4.36.0, one portable module, eight standard-axiom checks. The edge-level blocking-pair statement, all-submenus equivalence, finite deletion theorem and arbitrary-family existence are checked. Aggregation from individual firms, oracle accounting, asynchronous schedules, transfinite iteration and the exact ordinal examples are on paper. Independent finite regression passed.

[Source · Bonifacio, Guiñazú, Juarez, Neme and Oviedo · Games and Economic Behavior 135 (2022), 188–200](https://doi.org/10.1016/j.geb.2022.06.004)

[Source · Original unnumbered meet question · author version §6 p. 20; model and Theorem 1 pp. 4–5](https://arxiv.org/pdf/2103.16330v4#page=20)

[Source · Bonifacio, Juarez and Manasero · many-to-many extension, §5 p. 15](https://arxiv.org/pdf/2407.21198v4#page=15)

[Source · Yang · Reachable Stability Lattices after Population Shocks, Theorem 2, pp. 8–9](https://arxiv.org/pdf/2305.17948v11#page=9)

[Source · Danilov and Shamkanov · A short way to stability, Lemma 1 and §6](https://arxiv.org/pdf/2511.16104#page=4)

## Constant-Accuracy Hardness of Constrained Correlated Equilibria

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/constrained-correlated-equilibria-constant-hardness) · [Record](../data/records/constrained-correlated-equilibria-constant-hardness.json) · [PDF](https://github.com/zianyan233/constrained-correlated-equilibria-constant-hardness/blob/6c3af93d42d00e144f6052f0ae664c9f79b29095/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/constrained-correlated-equilibria-constant-hardness/tree/6c3af93d42d00e144f6052f0ae664c9f79b29095) · [10.5281/zenodo.25215994](https://doi.org/10.5281/zenodo.25215994)

Yuanhongde Wang

[NeurIPS 2025 · Bernasconi–Castiglioni–Celli–Farina, §3.2, p. 8](https://arxiv.org/pdf/2506.01899v2#page=8). Constant-accuracy PPAD-hardness with two actions and at most two costs per player, for constrained CE and CCE. Three Lean checks cover arithmetic transfer, not the whole reduction.

[NeurIPS 2025 · Bernasconi–Castiglioni–Celli–Farina, §3.2, p. 8](https://arxiv.org/pdf/2506.01899v2#page=8). 对每人两动作、至多两个成本约束的受限 CE/CCE，证明常数精度 PPAD-hard；三项 Lean 检查覆盖误差传递。

**Reported checks** · Constant-accuracy PPAD-hardness with two actions and at most two costs per player, for constrained CE and CCE. Three Lean checks cover arithmetic transfer, not the whole reduction.

[Source · NeurIPS 2025 · Bernasconi–Castiglioni–Celli–Farina, §3.2, p. 8](https://arxiv.org/pdf/2506.01899v2#page=8)

## Convergence rates for Lindahl proportional response under gross substitutes

总替代条件下林达尔比例响应的收敛速度

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/lindahl-proportional-response-rates) · [Record](../data/records/lindahl-proportional-response-rates.json) · [PDF](https://github.com/zianyan233/lindahl-proportional-response-rates/blob/a8454e2b780ca789d84306b1be8607f4962d06fe/paper/main.pdf) · [Tree · 24 Lean](https://github.com/zianyan233/lindahl-proportional-response-rates/tree/a8454e2b780ca789d84306b1be8607f4962d06fe) · [10.5281/zenodo.25840564](https://doi.org/10.5281/zenodo.25840564)

Yuanhongde Wang

PRD-Lindahl-GS has no common decaying allocation or relative entropy rate under gross substitutes and normality. One fixed smooth two-by-two market defeats each proposed rate. All instances have a market-dependent static last-iterate bound, and the averages of a capped welfare residual and funded-price relative entropy are O(1/T). Each semialgebraic market admits a power rate, without a common exponent.

在总替代和正常品条件下，实际分配和相对熵不存在统一的趋零速率。对任意趋零的正数序列，都有一个固定的两人两商品市场，效用光滑，收敛却比该序列更慢。对一般市场给出依赖静态最小化的末次迭代界，以及福利残差和均衡中获正额出资的商品的价格相对熵的 O(1/T) 平均界。半代数市场逐实例有幂速率，但没有统一指数。Lean 核验 C¹ 构造和一般速率界；光滑强化、半代数推论等见纸证。

**Reported checks** · Lean 4.36.0, mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842. All 24 modules exited 0 under warnings-as-errors. All 60 axiom reports use only propext, Classical.choice and Quot.sound. The arbitrary-slow C¹ construction and the static last-iterate bound are proved in the formal market models. The smooth strengthening and semialgebraic results are on paper. Both Python checks exited 0. Independent replay with Lean 4.37: all 24 original modules pass with warnings as errors, all 60 axiom checks use only the three standard axioms; Python replay byte-identical. Original Lean 4.36 verification archive remains intact.

[Source · Y. Tao and W. Zheng, Fisher Meets Lindahl: A Unified Duality Framework for Market Equilibrium, STOC 2026, pp. 286–297](https://doi.org/10.1145/3798129.3800748)

[Source · STOC 2026 official table of contents](https://acm-stoc.org/stoc2026/toc.html)

[Source · Author full version, section 5.1 after Theorem 6, printed p. 19](https://arxiv.org/pdf/2511.04572v2#page=21)

[Source · Author full version, section 7.6 (update and KL analysis)](https://arxiv.org/pdf/2511.04572v2#page=36)

[Source · Cheung, Cole and Tao, price comparison for private goods, Lemmas 13 and 14](https://arxiv.org/pdf/2506.02852v1#page=7)

## Disclosing consent can create regret without crossing the assigned school

不越过原分配学校的改报也能在披露同意后引发后悔

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/te-consent-disclosure-regret) · [Record](../data/records/te-consent-disclosure-regret.json) · [PDF](https://github.com/zianyan233/te-consent-disclosure-regret/blob/9a644af75ad2ed150f604ddbc6b60a4de20202ef/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/te-consent-disclosure-regret/tree/9a644af75ad2ed150f604ddbc6b60a4de20202ef) · [10.5281/zenodo.25834346](https://doi.org/10.5281/zenodo.25834346)

Yuanhongde Wang

Counterexample to necessity in [Chen and Möller, Theoretical Economics 19(2), p. 647, n. 8](https://www.econstor.eu/bitstream/10419/320249/1/1895105897.pdf#page=14). In responsive EDA all four schools fill and the student has no justified envy, excluding Case 3.2.2.1. Without disclosure no deviation induces regret. For one feasible vector, the fixed report ABDC instead of ABCD is weakly safe for every compatible profile of strict orders and real scores, sometimes strictly better and sometimes tied. At the strict witness a single consent flip preserves the truthful matching and cutoffs but changes the gain to a loss. Paper proof with partial formalization; no classification, flexible-priorities result or priority claim. Offline replay from a trusted root: preinstall Lean 4.36.0 and Python 3; use `LEAN_PATH=. sh verify.sh`. An empty or unset path can trigger Lake in the portable wrapper.

否定回答 [Chen 与 Möller，Theoretical Economics 19(2)，第647页注8](https://www.econstor.eu/bitstream/10419/320249/1/1895105897.pdf#page=14) 的必要性问题。响应式 EDA 中四校均满且该生无正当嫉妒，不属 Case 3.2.2.1。未披露时不存在导致后悔的改报。披露一个可行同意向量后，固定改报 ABDC 相对真报 ABCD 在全部相容严格序及实数分数上不差，有时严格获益，有时持平。在严格获益情景只改一位同意决定，真报匹配和分数线不变，获益转为损失。纸面全证、部分形式化；不作完整分类、灵活优先权或首创主张。 离线复核须预装 Lean 4.36.0 和 Python 3，在可信根目录运行 `LEAN_PATH=. sh verify.sh`。便携入口在路径未设或为空时可能调用 Lake 取包。

**Reported checks** · Only Lean 4.36.0 (Std, -j1) is recorded: 24 axiom reports. Offline, use a trusted project root, preinstalled Lean 4.36.0 with Std and Python 3, and run `LEAN_PATH=. sh verify.sh`. The source script requires this setting and the standard Elan layout. Do not leave LEAN_PATH unset or empty: a generated portable wrapper may enter lake env and resolve or fetch the Mathlib Git dependency when a manifest and dependency tree are absent. That fallback is not tested. The script checks Lean and regression only. Build the PDF separately with a primed cache: `tectonic --only-cached --untrusted paper/main.tex`. Kernel checks cover histories, the one-bit reversal, the raised-score tie, the report partition, all nine exact adverse awards, and conditional proposal, first-trade, trajectory and disclosure lemmas. DA/TP foundations, lower-contour arguments, realization and the local hypotheses for arbitrary compatible real-score markets remain on paper. The standard-library regression compares dated EDA to serial DA plus TP on 4160 fixed-profile inputs and checks 24 histories in Example L.

[Source · Chen and Möller · Theoretical Economics 19 (2024), 635–666 · §6 p.647 n.8](https://doi.org/10.3982/TE4979)

[Source · Chen and Möller · journal text, §6, note 8 and Appendix C](https://onlinelibrary.wiley.com/doi/full/10.3982/TE4979)

[Source · Definition 1, p. 642 · inference and regret](https://www.econstor.eu/bitstream/10419/320249/1/1895105897.pdf#page=9)

[Source · Appendix C, Lemma 5, Case 3.2.2.1 · pp. 657–658](https://www.econstor.eu/bitstream/10419/320249/1/1895105897.pdf#page=24)

[Source · Appendix B, Lemma 2 · p. 650](https://www.econstor.eu/bitstream/10419/320249/1/1895105897.pdf#page=17)

[Source · Appendix C, Lemma 9 · pp. 660–662](https://www.econstor.eu/bitstream/10419/320249/1/1895105897.pdf#page=27)

[Source · Dur, Gitmez and Yılmaz · School choice under partial fairness · TP and permanence](https://doi.org/10.3982/TE2482)

[Source · Kesten · School choice with consent](https://doi.org/10.1162/qjec.2010.125.3.1297)

[Source · Belykh · Non-Obvious Manipulability and Regret-Free Truth-Telling for the School Choice Problem](https://doi.org/10.2139/ssrn.5196063)

[Source · Chen and Möller · working paper revised 2023](https://doi.org/10.2139/ssrn.3896306)

[Source · Afacan, Dur, Gitmez and Yılmaz · Improving the deferred acceptance with minimal compromise](https://doi.org/10.1016/j.geb.2025.12.001)

## Equilibrium Selection by the First Round of Regret Matching

遗憾匹配首轮决定均衡选择

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/regret-matching-equilibrium-selection) · [Record](../data/records/regret-matching-equilibrium-selection.json) · [PDF](https://github.com/zianyan233/regret-matching-equilibrium-selection/blob/a5260f7e15fb4fdbad4b85247cc97256c5d5f3e8/paper/main.pdf) · [Tree · 2 Lean](https://github.com/zianyan233/regret-matching-equilibrium-selection/tree/a5260f7e15fb4fdbad4b85247cc97256c5d5f3e8) · [10.5281/zenodo.25223342](https://doi.org/10.5281/zenodo.25223342)

Yuanhongde Wang

[ICML 2025 · Ju et al., §3.2, Conjecture 3.1](https://raw.githubusercontent.com/mlresearch/v267/main/assets/ju25b/ju25b.pdf#page=4). A three-action game selects distinct equilibrium limits from different starts. Refutes the initialization-independent reading, not convergence of individual trajectories. Lean checks the core calculation.

[ICML 2025 · Ju et al., §3.2, Conjecture 3.1](https://raw.githubusercontent.com/mlresearch/v267/main/assets/ju25b/ju25b.pdf#page=4). 三动作博弈从不同初始策略收敛到不同均衡。反驳与初始化无关的解读，不否定单条轨迹收敛。Lean 核验核心计算。

**Reported checks** · Lean 4.33.1 checks the Nash segment, exact regret dynamics, convergence and distinct initialized limits; this does not cover Preference-CFR or an experimental claim.

[Source · ICML 2025 · Ju et al., §3.2, Conjecture 3.1](https://raw.githubusercontent.com/mlresearch/v267/main/assets/ju25b/ju25b.pdf#page=4)

## Exact Horizon-Free Myerson Revenue Caps and Regret Separations in Strategically Robust Bidding

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/exact-myerson-cap-bidding) · [Record](../data/records/exact-myerson-cap-bidding.json) · [PDF](https://github.com/zianyan233/exact-myerson-cap-bidding/blob/bf65e551f1b78426a697a7facaa5a78f5410a2f1/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/exact-myerson-cap-bidding/tree/bf65e551f1b78426a697a7facaa5a78f5410a2f1) · [10.5281/zenodo.24940178](https://doi.org/10.5281/zenodo.24940178)

Yuanhongde Wang

Selected algebraic or finite checks only. The general argument is on paper.

局部代数引理或有限实例核验；一般论证依赖纸面证明。

## Exact Tightness of the Repair-LP Template for Symmetric Approximate Nash Equilibria

**Lean module · 模块** · [Repository](https://github.com/zianyan233/symmetric-nash-tightness) · [Record](../data/records/symmetric-nash-tightness.json) · [PDF](https://github.com/zianyan233/symmetric-nash-tightness/blob/6e60c306dfaf0647733afde87f75d29d8c7c0dbc/paper/main.pdf) · [Tree · 2 Lean](https://github.com/zianyan233/symmetric-nash-tightness/tree/6e60c306dfaf0647733afde87f75d29d8c7c0dbc) · [10.5281/zenodo.24934658](https://doi.org/10.5281/zenodo.24934658)

Yuanhongde Wang

Formalizes $[0,1]$ symmetric bimatrix games, simplex mixed strategies, $\varepsilon$-Nash regret, and Algorithm 2 prefix/repair-LP semantics, proving **Theorem 1** (exact threshold $T_{K,D}$ for all $K,D \ge 1$, rational $(K+3)$-action defeating game, and $\inf T_{K,D} = 1-1/\sqrt{2}$) and **Lemmas 3–4**. Note: Theorem 2, Lemma 5, Corollary 6, Theorem 7, and Proposition 8 remain outside `EndToEnd.lean`.

从 $[0,1]$ 对称双矩阵博弈、单纯形混合策略、$\varepsilon$-Nash 遗憾值与 Algorithm 2 前缀/修复 LP 语义出发，端到端证明 **Theorem 1**（任意 $K,D \ge 1$ 精确阈值 $T_{K,D}$、$(K+3)$ 策略有理反例博弈与 $\inf T_{K,D} = 1-1/\sqrt{2}$）与 **Lemmas 3–4**。注：Theorem 2、Lemma 5、Corollary 6、Theorem 7 与 Proposition 8 仍在 `EndToEnd.lean` 之外。

## Hidden Parities in Multi-Follower Bayesian Stackelberg Games

多跟随者贝叶斯 Stackelberg 博弈中的隐藏奇偶性

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/stackelberg-hidden-parities) · [Record](../data/records/stackelberg-hidden-parities.json) · [PDF](https://github.com/zianyan233/stackelberg-hidden-parities/blob/9d22dec91ecdbea7fece4cecfa5d2e87ec8f4db4/paper/main.pdf) · [Tree · 7 Lean](https://github.com/zianyan233/stackelberg-hidden-parities/tree/9d22dec91ecdbea7fece4cecfa5d2e87ec8f4db4) · [10.5281/zenodo.25140879](https://doi.org/10.5281/zenodo.25140879)

Yuanhongde Wang

Answers the action-feedback regret question in ICLR 2026 §5 for general joint type distributions: there is no uniform polynomial-in-game-size square-root regret bound, even with known payoffs. Independent follower types are outside scope.

回答 ICLR 2026 §5 的动作反馈问题：在一般联合类型分布下，即使收益已知，也不存在对博弈规模只有多项式依赖的统一平方根遗憾界。未处理独立类型。

**Reported checks** · Lean 4.33.1 + Mathlib: six modules and 71 standard-only axiom probes. Exact game and Bellman checks and an independent finite-policy verification. The private-tape to finite-policy-law passage is proved in the manuscript.

[Source · ICLR 2026 · §5, p. 10](https://proceedings.iclr.cc/paper_files/paper/2026/file/abec40b2dce2284c2376a411de44e8f8-Paper-Conference.pdf#page=10)

## Linear last-iterate convergence without restarts for two regret-matching algorithms

两种遗憾匹配算法在不重启时的末次迭代线性收敛

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/regret-matching-linear-last-iterate) · [Record](../data/records/regret-matching-linear-last-iterate.json) · [PDF](https://github.com/zianyan233/regret-matching-linear-last-iterate/blob/bd2f7552ba8498e57ea91862f01b3ff4e14bc1d4/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/regret-matching-linear-last-iterate/tree/bd2f7552ba8498e57ea91862f01b3ff4e14bc1d4) · [10.5281/zenodo.25707040](https://doi.org/10.5281/zenodo.25707040)

Yuanhongde Wang

ExRM+ and SPRM+ in fixed two-player zero-sum matrix games. Lean checks eight scalar lemmas, not the full theorem.

固定二人零和矩阵博弈中的 ExRM+ 与 SPRM+。Lean 验证了 8 条标量引理，未形式化完整定理。

**Reported checks** · Lean 4 checks eight scalar lemmas, not the full convergence theorem. Exact Python checks cover finite examples. The vector estimates, equilibrium error bound, limiting argument and worst-case lower bound are proved in the manuscript.

[Source · ICLR 2025 · Cai et al., Section 7, p. 10: rates for non-restarted ExRM+ and SPRM+](https://proceedings.iclr.cc/paper_files/paper/2025/file/7c20cba1f6aeeb219f9f9cbdde5c7382-Paper-Conference.pdf#page=10)

## Odd rings and the empty core in many-to-many matching

奇环与多对多匹配的空核

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/mss-odd-ring-empty-core) · [Record](../data/records/mss-odd-ring-empty-core.json) · [PDF](https://github.com/zianyan233/mss-odd-ring-empty-core/blob/c8ef38002fcde6d50af4aa4cdd2e512ce225917f/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/mss-odd-ring-empty-core/tree/c8ef38002fcde6d50af4aa4cdd2e512ce225917f) · [10.5281/zenodo.25752680](https://doi.org/10.5281/zenodo.25752680)

Yuanhongde Wang

[Sotomayor, Mathematical Social Sciences 38 (1999), pp. 56, 58–59](https://doi.org/10.1016/S0165-4896%2898%2900048-1): an independent counterexample under additive utilities and mutual acceptability of each link. [Konishi and Ünver, Example 2](https://econwpa.ub.uni-muenchen.de/econ-wp/game/papers/0309/0309005.pdf#page=11) establish empty cores under the broader responsive, bundle-rationality convention, not directly under this edge test. No priority claim. For each odd n ≥ 5 and even L ≥ 4 the constructed market has n hubs, quota two, positive values on every cross pair and strict bundle rankings. Every matching has an all-strict internal block of size three or L; at one pairwise stable matching the minimum is exactly L.

对 [Sotomayor，Mathematical Social Sciences 38 (1999)，第56、58–59页](https://doi.org/10.1016/S0165-4896%2898%2900048-1) 的核心存在性问题，在逐边互相可接受的可加模型中独立构造反例。[Konishi 与 Ünver 例2](https://econwpa.ub.uni-muenchen.de/econ-wp/game/papers/0309/0309005.pdf#page=11) 确立的是较宽的响应偏好、按整束对独处检验理性时的空核现象，不能直接用作逐边模型的反例。不主张优先权。对任意奇数 n≥5 和偶数 L≥4，构造有 n 个枢纽、限额全二、全跨侧配对双向正值、搭档集严格排序的市场。每个匹配都有三人或 L 人全员严格改善的内部阻挡；某个两两稳定匹配的最小此类阻挡恰为 L 人。

**Reported checks** · Lean 4.37.0, Std only, 11 standard-axiom checks. For every n = 2k+5, odd_certificate proves the binary occupancy alternative (interior rise, deficient hub or winning tile) from capacity, residual score and two direct-path conditions. Includes the double-step orbit. Bipartite realization, projection, perturbations, coalition interpretation and exact minimum are paper proofs. Independent Python regression on four finite markets.

[Source · Marilda Sotomayor · Mathematical Social Sciences 38 (1999), 55–70, p. 58](https://www.sciencedirect.com/science/article/pii/S0165489698000481)

[Source · Original text · introduction item (2) and pp. 58–59](https://www.academia.edu/104467613/Three_remarks_on_the_many_to_many_stable_matching_problem)

[Source · Hideo Konishi and M. Utku Ünver · Journal of Economic Theory 129 (2006), 57–80](https://doi.org/10.1016/j.jet.2005.02.001)

[Source · Konishi and Ünver · author version, pp. 6, 8, 11–12 (Example 2)](https://econwpa.ub.uni-muenchen.de/econ-wp/game/papers/0309/0309005.pdf#page=11)

[Source · Echenique and Oviedo · Theoretical Economics 1 (2006), 233–273, p. 241](https://eml.berkeley.edu/~fechenique/published/echen-oviedo-TE.pdf#page=9)

[Source · Biró and Csáji · Games and Economic Behavior 145 (2024), §§2, 5](https://doi.org/10.1016/j.geb.2024.03.010)

## Pairwise Shared Randomness in Matching Pennies

配对共享随机性的猜硬币博弈

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/dicey-matching-pennies-parity) · [Record](../data/records/dicey-matching-pennies-parity.json) · [PDF](https://github.com/zianyan233/dicey-matching-pennies-parity/blob/c6ae78b21e66383692b18135e5a29300ac6424d6/paper/main.pdf) · [Tree · 16 Lean](https://github.com/zianyan233/dicey-matching-pennies-parity/tree/c6ae78b21e66383692b18135e5a29300ac6424d6) · [10.5281/zenodo.25133650](https://doi.org/10.5281/zenodo.25133650)

Yuanhongde Wang

Proves the even-size formula of LICS 2026 Conjecture 36; an exact five-player counterexample defeats the proposed value for every odd size at least five. The new odd optima are not determined.

证明 LICS 2026 猜想 36 的偶数公式；一个精确五人反例否定所有至少五人的奇数公式。并未确定新的奇数最优值。

**Reported checks** · 16 Lean 4.33.1 modules with 50 standard-only axiom probes. Independently verified exact probability enumeration and warning-strict cold replay.

## PDF

匿名充电站选址的联合参数困难性

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/anonymous-charging-station-hardness) · [Record](../data/records/anonymous-charging-station-hardness.json) · [PDF](https://github.com/zianyan233/anonymous-charging-station-hardness/blob/9ff476e8fb83213f890a578526816db1c9762694/paper/main.pdf) · [Tree · 14 Lean](https://github.com/zianyan233/anonymous-charging-station-hardness/tree/9ff476e8fb83213f890a578526816db1c9762694) · [10.5281/zenodo.25136295](https://doi.org/10.5281/zenodo.25136295)

Yuanhongde Wang

Anonymous Charging Station Placement is W[1]-hard with range one and maximum degree four on connected bipartite graphs, answering the joint-parameter question in IJCAI 2026 article 9, §7. The construction gives a one-to-one correspondence with ordered cliques.

回答 IJCAI 2026 第 9 篇 §7：即使图连通二分、最大度 4、续航距离 1，仅约束站点预算依然 W[1]-hard。

**Reported checks** · 14 Lean 4.33.1 modules and 61 standard-only probes prove the physical graph construction and exact correspondence. Independent clean build and exact reachability-and-matching replay passed.

## Polynomial Last-Iterate Convergence in Harmonic Games

调和博弈中的末次迭代多项式收敛

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/harmonic-games-sublinear-ftrl-plus) · [Record](../data/records/harmonic-games-sublinear-ftrl-plus.json) · [PDF](https://github.com/zianyan233/harmonic-games-sublinear-ftrl-plus/blob/ae5b1cc4f2949a8f3fba19756a349f8ea7529857/paper/main.pdf) · [Tree · 2 Lean](https://github.com/zianyan233/harmonic-games-sublinear-ftrl-plus/tree/ae5b1cc4f2949a8f3fba19756a349f8ea7529857) · [10.5281/zenodo.25277085](https://doi.org/10.5281/zenodo.25277085)

Yuanhongde Wang

[NeurIPS 2024 · Legacci–Mertikopoulos–Papadimitriou–Piliouras–Pradelski, §5, p. 10](https://proceedings.neurips.cc/paper_files/paper/2024/file/df5a8051be8bf4eaaabceb67c6d48332-Paper-Conference.pdf#page=10). A six-player counterexample to the unrestricted linear-rate conjecture. Lean verifies the core counterexample and all-time distance bounds; the asymptotic rate and higher-order family are proved in the paper.

[NeurIPS 2024 · Legacci–Mertikopoulos–Papadimitriou–Piliouras–Pradelski, §5, p. 10](https://proceedings.neurips.cc/paper_files/paper/2024/file/df5a8051be8bf4eaaabceb67c6d48332-Paper-Conference.pdf#page=10). 给出无条件线性收敛猜想的六人反例。Lean 核验核心反例和全时距离界；渐近速率及高阶构造见正文。

**Reported checks** · Lean 4.33.1 verifies the six-player game and trajectory, all-time two-sided distance bounds and failure of geometric convergence. The asymptotic equivalent, gap estimates and higher-order family are proved in the manuscript, not in Lean.

[Source · NeurIPS 2024 · Legacci, Mertikopoulos, Papadimitriou, Piliouras and Pradelski, §5, p. 10, linear-rate conjecture](https://proceedings.neurips.cc/paper_files/paper/2024/file/df5a8051be8bf4eaaabceb67c6d48332-Paper-Conference.pdf#page=10)

## Price bands and threshold counts: another proof for common base values

价格带与阈值计数：共同基值拍卖常数近似的另一证明

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/focs-common-base-price-bands) · [Record](../data/records/focs-common-base-price-bands.json) · [PDF](https://github.com/zianyan233/focs-common-base-price-bands/blob/9f950acec124a64a24f09c6f71c6d0356d31c47a/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/focs-common-base-price-bands/tree/9f950acec124a64a24f09c6f71c6d0356d31c47a) · [10.5281/zenodo.25741941](https://doi.org/10.5281/zenodo.25741941)

Yuanhongde Wang

[FOCS 2014, Open Problem 3, pp. 23–24](https://ieee-focs.org/FOCS-2014-Papers/6517a021.pdf#page=3). Another proof of the known positive answer for one additive buyer with a common base value. Bateni et al. give factor 12. This proof gives the weaker factor 74 and extends to dependent factors with a same-threshold second-moment bound. It compares separate and bundle prices to all randomized truthful, individually rational mechanisms.

[FOCS 2014，开放问题 3，第 23–24 页](https://ieee-focs.org/FOCS-2014-Papers/6517a021.pdf#page=3)。单一加性买家共同基值问题已知肯定结论的另一证明。Bateni 等已有 12 倍保证。本证给出较弱的 74 倍保证，并扩展到满足同阈值计数二阶矩界的相关因子。比较单卖与整包定价中较优者和一切随机激励相容、个体理性机制。

**Reported checks** · Lean 4.36.0 + pinned Mathlib, sh verify.sh, 14 standard-axiom reports. PriceBands.menu_bound proves finite-event payment packing; common_base combines IC, IR, observed reserve tests and supplied finite Layers data. Deriving the layers from a law, the independence implication and unrestricted integration are paper arguments.

[Source · Babaioff, Immorlica, Lucier and Weinberg · FOCS 2014, 21–30, Open Problem 3 and footnote 7](https://ieee-focs.org/FOCS-2014-Papers/6517a021.pdf#page=3)

[Source · FOCS proceedings DOI](https://doi.org/10.1109/FOCS.2014.11)

[Source · Bateni, Dehghani, Hajiaghayi and Seddighin · ESA 2015, 95–105; known solution, full version Theorem 7.1](https://arxiv.org/pdf/1412.3187v2#page=12)

[Source · Cai and Oikonomou · conditional favorite benchmark, Lemma 4](https://www.cs.yale.edu/homes/cai/publication/simple-dependent/simple-dependent.pdf#page=11)

[Source · Rubinstein and Weinberg · discounted menu comparison, Lemma 3.4](https://people.csail.mit.edu/smweinberg/ec15subadditive.pdf)

## Recognizing priority-neutral matchings in quadratic time

优先级中立匹配的二次时间判定

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/priority-neutrality-recognition) · [Record](../data/records/priority-neutrality-recognition.json) · [PDF](https://github.com/zianyan233/priority-neutrality-recognition/blob/5007240b133dc6d0ebc92d4055120ad0871a9f84/paper/main.pdf) · [Tree · 13 Lean](https://github.com/zianyan233/priority-neutrality-recognition/tree/5007240b133dc6d0ebc92d4055120ad0871a9f84) · [10.5281/zenodo.25833990](https://doi.org/10.5281/zenodo.25833990)

Yuanhongde Wang

Given strict one-to-one school choice lists and a feasible matching, decide priority neutrality and return a priority-correcting assignment on failure in O(N²) time and space for N total participants. Partial lists and unequal sides are allowed. A matching quadratic probe lower bound holds on explicit ranking arrays.

在严格偏好的一对一择校模型中，给定原始列表和一个可行匹配，以双方总人数 N 计，可在 O(N²) 时间和空间内判定优先级中立性，否定时构造纠正匹配。允许部分列表和双方人数不同。对显式排序数组给出相应二次查询下界。

**Reported checks** · Lean 4.36.0: 13 modules and 31 axiom reports. Formal mathematical recognition criterion including partial lists, normalizing corrections, proposal invariant, capped sweep, both implications and sparse reachability. The RAM implementation, running time and probe lower bound are proved on paper, not formalized. Separate Python checks are finite.

[Source · Clayton Thomas, Characterization of Priority-Neutral Matching Lattices, IEEE FOCS 2025, pp. 445–454](https://doi.org/10.1109/FOCS63196.2025.00024)

[Source · Full version, arXiv:2404.02142v2, Definition 2.4 and p. 34, footnote 24](https://arxiv.org/pdf/2404.02142v2#page=36)

## Strong Nash Stability Under Shapley Sharing

Shapley 分配下的强纳什稳定性

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/shapley-strong-stability) · [Record](../data/records/shapley-strong-stability.json) · [PDF](https://github.com/zianyan233/shapley-strong-stability/blob/df15a9c4a26d7f54327f360dab25ecded0dd9e93/paper/main.pdf) · [Tree · 13 Lean](https://github.com/zianyan233/shapley-strong-stability/tree/df15a9c4a26d7f54327f360dab25ecded0dd9e93) · [10.5281/zenodo.25134905](https://doi.org/10.5281/zenodo.25134905)

Yuanhongde Wang

Answers IJCAI 2026 article 60 §6 computational tractability for compact signed pair representations: Σ₂P-complete existence, coNP-complete verification, and #·coNP-complete counting. Explicit tables are a different model.

回答 IJCAI 2026 第 60 篇 §6 的紧凑带符号二元输入问题：存在性 Σ₂P 完全，验证 coNP 完全，计数 #·coNP 完全。显式表是不同输入模型。

**Reported checks** · Thirteen Lean 4.33.1 modules and 38 standard-only probes check the exact reduction, including a bijection of assignments and solutions. Complexity translations are justified in the paper; four exact Python checks and cold hostile review passed.

## Sublinear Welfare Approximation for Truthful Auctions with Online Supply

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/record-surplus-auctions-online-supply-welfare) · [Record](../data/records/record-surplus-auctions-online-supply-welfare.json) · [PDF](https://github.com/zianyan233/record-surplus-auctions-online-supply-welfare/blob/0214ba9e520c7775950fae3cc814e10e71c3f18f/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/record-surplus-auctions-online-supply-welfare/tree/0214ba9e520c7775950fae3cc814e10e71c3f18f) · [10.5281/zenodo.25707042](https://doi.org/10.5281/zenodo.25707042)

Yuanhongde Wang

Independent preprint with partial Lean checks.

独立预印本，Lean 仅验证部分引理。

**Reported checks** · Lean 4.37.0 with Std proves the integer fixed-menu utility comparison, truthful score, DSIC and IR inequalities, a score gap bound and pairwise exclusion. Python checks deviations and welfare gaps on finite grids, truncated first-hit identities, target probabilities and small exact color mixtures. The general real-valued auction, sampling analysis, matching argument and asymptotic guarantee rely on the paper proof, not a full Lean formalization.

[Source · Nikhil R. Devanur, Balasubramanian Sivan and Vasilis Syrgkanis, SODA 2018, pp. 753-769, author version Section 4, p. 19, Randomized mechanisms](https://pages.cs.wisc.edu/~balu2901/papers/2018/impossibilities_online.pdf)

## The exact price of non-discrimination near a linear payment ratio

线性支付比例附近的非歧视合约代价

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/linear-payment-ratio-contracts) · [Record](../data/records/linear-payment-ratio-contracts.json) · [PDF](https://github.com/zianyan233/linear-payment-ratio-contracts/blob/87cc56d7f576cdf4804ab0e814438dff8329f24b/paper/main.pdf) · [Tree · 18 Lean](https://github.com/zianyan233/linear-payment-ratio-contracts/tree/87cc56d7f576cdf4804ab0e814438dff8329f24b) · [10.5281/zenodo.25136820](https://doi.org/10.5281/zenodo.25136820)

Yuanhongde Wang

The price of β-nondiscrimination in monotone submodular single-project contracts has an exact finite formula when β²≥(n−2)⌈(n−1)/2⌉. Every proportional regime β/n→ρ>0 has an explicit quartic limit. Answers the near-n question in IJCAI 2026 article 376, Section 6.

回答 IJCAI 2026 第 376 篇 §6：给出非歧视支付比例接近 n 时的精确有限公式；β/n→ρ 的极限由四次方程刻画，含 β=n。

**Reported checks** · 18 Lean 4.33.1 modules and 86 standard-only reports verify the finite price, lower-bound examples, and proportional limit. Two exact Python scripts and independent clean replay passed.

## Two pairs and one common object: Fair random assignment with short lists

两组申请人与一件公共物品：短名单下的公平随机匹配

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/jet-short-list-assignment-balance) · [Record](../data/records/jet-short-list-assignment-balance.json) · [PDF](https://github.com/zianyan233/jet-short-list-assignment-balance/blob/7250fe88c1ea9ffd1e99685191928b6fea506bbb/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/jet-short-list-assignment-balance/tree/7250fe88c1ea9ffd1e99685191928b6fea506bbb) · [10.5281/zenodo.25747949](https://doi.org/10.5281/zenodo.25747949)

Yuanhongde Wang

Another proof of Martini’s negative answer to [Erdil’s question](https://api.repository.cam.ac.uk/server/api/core/bitstreams/151b3b35-120d-4374-85c6-b9ee63924fe4/content#page=15), not a first solution. With individual rationality, even ex-ante weak non-wastefulness is incompatible with strategy-proofness and equal treatment for n ≥ 4 and m ≥ 3 unit objects. Two acceptable objects per agent suffice. This also addresses [Basteck–Ehlers, note 27](https://arxiv.org/pdf/2608.27261#page=15), distinguishing the test without individual rationality. The four-agent obstruction is formalized; the general reduction and positive boundary cases are on paper.

这是 Martini 对 [Erdil 原问](https://api.repository.cam.ac.uk/server/api/core/bitstreams/151b3b35-120d-4374-85c6-b9ee63924fe4/content#page=15) 否定结论的另一证明，不是首解。保留个体理性，至少四人三件单位供给物品时，即使每人至多接受两件，防操纵与同等者同等待遇仍和事前弱无浪费不相容。另辨析 [Basteck–Ehlers 注27](https://arxiv.org/pdf/2608.27261#page=15) 在有无个体理性下的答案。Lean 覆盖四人核心；一般规模归约和小规模正例见论文。

**Reported checks** · Lean 4.36.0 with Mathlib: Key.lean verifies the four-agent marginal obstruction, signed balance and double sum. Six standard-axiom checks. An exact random-priority control tests 49 cells. Larger markets, small positive cases and the no-IR comparison are on paper.

[Source · Aytek Erdil · Journal of Economic Theory 151 (2014), 146–162 · unnumbered closing question, author version p. 14](https://doi.org/10.1016/j.jet.2013.11.002)

[Source · Erdil · Cambridge author version, p. 14](https://api.repository.cam.ac.uk/server/api/core/bitstreams/151b3b35-120d-4374-85c6-b9ee63924fe4/content#page=15)

[Source · Giorgio Martini · Games and Economic Behavior 98 (2016), 172–179 · theorem and §§3–4](https://doi.org/10.1016/j.geb.2016.06.007)

[Source · Christian Basteck and Lars Ehlers · Strategy-Proof and Minimally Wasteful Random Assignment · §6, p. 15, note 27](https://arxiv.org/pdf/2608.27261v1#page=15)

## Verifying Nash equilibrium in multi-sender persuasion

多发送者说服中的纳什均衡验证

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/multi-sender-persuasion-conp-hardness) · [Record](../data/records/multi-sender-persuasion-conp-hardness.json) · [PDF](https://github.com/zianyan233/multi-sender-persuasion-conp-hardness/blob/5f49a2bb676937fd74b3bc76fb7e19a7891c1b66/paper/main.pdf) · [Tree · 2 Lean](https://github.com/zianyan233/multi-sender-persuasion-conp-hardness/tree/5f49a2bb676937fd74b3bc76fb7e19a7891c1b66) · [10.5281/zenodo.25226399](https://doi.org/10.5281/zenodo.25226399)

Yuanhongde Wang

[ICML 2024 · Hossain et al., §3.1, p. 5, equilibrium verification conjecture](https://raw.githubusercontent.com/mlresearch/v235/main/assets/hossain24c/hossain24c.pdf#page=5). Verifying a given profile is coNP-hard even for two senders and three actions; with fixed priority tie-breaking it is coNP-complete. Lean checks the exact-one reduction for a pure best-action selector.

[ICML 2024 · Hossain et al., §3.1, p. 5, equilibrium verification conjecture](https://raw.githubusercontent.com/mlresearch/v235/main/assets/hossain24c/hossain24c.pdf#page=5). 即使只有两个发送者、三个行动，验证给定策略组仍是 coNP-hard；固定优先级处理平局时达到 coNP-complete。Lean 核验核心归约。

**Reported checks** · Lean 4.33.1 checks the exact-one reduction and Nash equivalence over real policies for a pure best-action selector. Complexity, mixed ties, local deviations, the alternative construction and membership are proved on paper. Sixteen axiom reports use only standard axioms.

[Source · ICML 2024 · Hossain et al., §3.1, p. 5, equilibrium verification conjecture](https://raw.githubusercontent.com/mlresearch/v235/main/assets/hossain24c/hossain24c.pdf#page=5)
