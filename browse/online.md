[Proof Atlas](../README.md) · [中文](../README.zh-CN.md) · [CSV](catalog.csv) · [Map](claims.md) · [Topics](README.md)

# Online algorithms & optimal stopping · 在线算法与最优停止

24 records · [Evidence labels / 核验口径](../docs/method.md) · DOI links follow the original entries.

## A Certified 1.8883 Lower Bound and Small-Machine Trees for Online Parallel Machine Scheduling

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/online-parallel-scheduling) · [Record](../data/records/online-parallel-scheduling.json) · [PDF](https://github.com/zianyan233/online-parallel-scheduling/blob/78c788c8234574d242fcb7b2665348f12c2e0857/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/online-parallel-scheduling/tree/78c788c8234574d242fcb7b2665348f12c2e0857) · [10.5281/zenodo.24930282](https://doi.org/10.5281/zenodo.24930282)

Yuanhongde Wang

Selected algebraic or finite checks only. The general argument is on paper.

局部代数引理或有限实例核验；一般论证依赖纸面证明。

## A dyadic series and polynomial-cost randomized approximation for the Robbins minimum rank constant

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/robbins-rank-dyadic-decision-series) · [Record](../data/records/robbins-rank-dyadic-decision-series.json) · [PDF](https://github.com/zianyan233/robbins-rank-dyadic-decision-series/blob/562538ed3f6c4659069415dfbe5ae6939f0bca1c/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/robbins-rank-dyadic-decision-series/tree/562538ed3f6c4659069415dfbe5ae6939f0bca1c) · [10.5281/zenodo.25707492](https://doi.org/10.5281/zenodo.25707492) · [Dependencies](claims.md#robbins-rank-dyadic-decision-series)

Yuanhongde Wang

Independent preprint with partial Lean checks.

独立预印本，Lean 仅验证部分引理。

**Reported checks** · Lean checks the scaled cutoff, telescoping, geometric sums, the error majorant for all depths, one-step loss and nesting. Python checks exact small grid trees against jump recursion and realized ranks, a finite multilevel law with bias, two histories with opposite decisions, and sample parameter inequalities. The horizon comparison, probabilistic compression, multilevel error analysis, bit complexity and limit identity are paper proofs. This is not a full Lean formalization.

[Source · Herbert Robbins at Amherst in 1990, recorded by F. Thomas Bruss and Thomas S. Ferguson in Journal of Applied Probability 30 (1993), pages 616-626, author version pages 1-2, equations (1.1) and (1.2)](https://www.math.ucla.edu/~tom/papers/exprank.pdf)

## A hidden chain defeats the disjoint-chain bound in the unknown-poset secretary problem

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/hidden-cap-unknown-poset-secretary-gap) · [Record](../data/records/hidden-cap-unknown-poset-secretary-gap.json) · [PDF](https://github.com/zianyan233/hidden-cap-unknown-poset-secretary-gap/blob/d7e742c126a63a1e93e5d171dd592044368ca3e5/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/hidden-cap-unknown-poset-secretary-gap/tree/d7e742c126a63a1e93e5d171dd592044368ca3e5) · [10.5281/zenodo.25707200](https://doi.org/10.5281/zenodo.25707200)

Yuanhongde Wang

Independent preprint with partial Lean checks.

独立预印本，Lean 仅验证部分引理。

**Reported checks** · Lean checks a rational finite-tree residual bound, a cleared drift identity, an offer perturbation estimate, a first-cap window implication and scalar separation. Python uses exact arithmetic for posterior coefficients, finite relative histories, coupling examples and numerical envelopes. The stochastic drift argument, uniform estimates and transfer to a common finite size rely on the paper proof, not a full formalization.

[Source · Bryn Garrod and Robert Morris, The secretary problem on an unknown poset, Random Structures and Algorithms 43 (2013), Conjecture 1.3, preprint page 2](https://arxiv.org/pdf/1107.1379v2)

## A Strict Gap in the Quantile Bound for Multiple-Selection IID Prophet Inequalities

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/iid-prophet-quantile-gap-two-windows) · [Record](../data/records/iid-prophet-quantile-gap-two-windows.json) · [PDF](https://github.com/zianyan233/iid-prophet-quantile-gap-two-windows/blob/481cf0fd52a202d2c17685318b806e2330e94122/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/iid-prophet-quantile-gap-two-windows/tree/481cf0fd52a202d2c17685318b806e2330e94122) · [10.5281/zenodo.25707177](https://doi.org/10.5281/zenodo.25707177)

Yuanhongde Wang

Independent preprint with partial Lean checks.

独立预印本，Lean 仅验证部分引理。

**Reported checks** · Lean checks rational Bellman residual identities, the algebraic implication of the skipping bound and the weighted two-window inequality. Python uses exact arithmetic on 16 finite laws to compare rank integrals with enumeration and test dynamic programming, loss telescoping and rational window examples. The ODE, probability flow, uniform approximation over changing laws, and the asymptotic strict gap rely on paper proofs, not a full formalization.

[Source · Mathieu Molina, Nicolas Gast, Patrick Loiseau and Vianney Perchet, SODA 2025, arXiv 2408.07616v2, Section 5.2, page 15, first conjecture on Equation (5.7).](https://arxiv.org/pdf/2408.07616v2)

## Descending-Optimal Free-Order Prophet Inequalities for Scale Families (Dagstuhl 25471 §4.1)

Descending-Optimal Free-Order Prophet Inequalities for Scale Families（Dagstuhl 25471 §4.1）

**Lean module · 模块** · [Repository](https://github.com/zianyan233/descending-optimal-prophet) · [Record](../data/records/descending-optimal-prophet.json) · [Tree · 6 Lean](https://github.com/zianyan233/descending-optimal-prophet/tree/732c78305cd524c3232fe4d820060e164f9803d7) · [10.5281/zenodo.25120745](https://doi.org/10.5281/zenodo.25120745)

Yuanhongde Wang

Resolves Dagstuhl 25471 §4.1: exact DP, fixed-threshold, and optimized single-threshold characterizations; explicit 3-point law $(0,1,3)$ with $(4,3,1)/8$ separating $n=2$ from $n=3$ for both objectives; DP vs. ST incomparability; Gamma/Weibull/Power/Pareto classification.

完整解决 Dagstuhl 25471 §4.1：给出 DP、固定阈值与最优单阈值的精确刻画；显式三点分布 $(0,1,3)$（权重 $(4,3,1)/8$）在两目标下同时分离 $n=2$ 与 $n=3$；严格区分 DP 与单阈值，完整分类 Gamma/Weibull/幂律/Pareto。

## Deterministic Order-Agnostic Optimality and Finite-Horizon Bounds for Prophet Inequalities with Cancellation Costs

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/deterministic-buyback-prophet) · [Record](../data/records/deterministic-buyback-prophet.json) · [PDF](https://github.com/zianyan233/deterministic-buyback-prophet/blob/aeae0ba036d445170fc8a54b36a652c4c8bb165e/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/deterministic-buyback-prophet/tree/aeae0ba036d445170fc8a54b36a652c4c8bb165e) · [10.5281/zenodo.24940171](https://doi.org/10.5281/zenodo.24940171)

Yuanhongde Wang

Selected algebraic or finite checks only. The general argument is on paper.

局部代数引理或有限实例核验；一般论证依赖纸面证明。

## Elasticity and curvature in online allocation with diminishing returns

边际递减在线分配的弹性与曲率

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/elasticity-online-allocation) · [Record](../data/records/elasticity-online-allocation.json) · [PDF](https://github.com/zianyan233/elasticity-online-allocation/blob/063e44368f00dd94c22899775af3a5327cdbe9a3/paper/main.pdf) · [Tree · 27 Lean](https://github.com/zianyan233/elasticity-online-allocation/tree/063e44368f00dd94c22899775af3a5327cdbe9a3) · [10.5281/zenodo.25845189](https://doi.org/10.5281/zenodo.25845189)

Yuanhongde Wang

Patton’s SODA 2026 question on special objectives in adversarial online divisible allocation. For monotone concave diminishing-returns objectives on revealed options, a radial elasticity floor p gives 1−(1−p)exp(p−1), strictly above 1−1/e for p>0, without buyer separability. Under a separate marginal retention floor 1−c the exact optimum is 1−c/e, even against randomized allocators on fixed inputs. Both guarantees admit finite value-query implementations with ε loss. No claim of an optimal elasticity-only constant or an improvement for unrestricted objectives.

回答 Patton 在 SODA 2026 提出的特殊目标函数问题。面对任意到达次序与逐步揭示的可分物品分配选项，目标单调、凹且边际递减。径向弹性下界 p 给出竞争比 1−(1−p)exp(p−1)，p>0 时严格改进 1−1/e，不要求按买家可分。另在各边际保留初始值至少 1−c 倍时，最优比为 1−c/e，固定输入亦可排除更好的随机算法。有限值查询损失至多 ε。未声称仅给定弹性时常数最优。

**Reported checks** · Lean 4.36.0, mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842: 27 modules, 59 axiom reports using only propext, Classical.choice and Quot.sound. Proves both online guarantees, finite ray and reserve rules, simplex and prefix lemmas, and the fixed-input obstruction for integrable random policies. Item-coordinate identification, the general algorithm-to-policy reduction, query counting and code correspondence are paper arguments. Rational checks: 228 runs, 1707 arrangement vertices, and 32 deletion inputs at five curvatures. Independent Lean 4.37 compatibility replay passes all 27 modules with warnings as errors and all 59 matching standard-only axiom reports after three proof-only changes (deprecated alias twice and definitionally equal rewrite goal); the original tagged 4.36 source is unchanged, fails literal 4.37 compilation, and the 4.36 results are archival reports. Both original Python checks passed; only the interpreter-version line differs.

[Source · Kalen Patton, SODA 2026, 6727–6741](https://doi.org/10.1137/1.9781611978971.241)

[Source · Patton, author version v1, Definition 1.1 and upward derivatives](https://arxiv.org/pdf/2510.11266v1#page=3)

[Source · Patton, §1.2, p. 5, question on special objectives](https://arxiv.org/pdf/2510.11266v1#page=5)

[Source · Patton, §3, Definition 3.4 and Theorem 3.5 on balance](https://arxiv.org/pdf/2510.11266v1#page=10)

[Source · Patton, 2026 dissertation, §3.1.2](https://bpb-us-e1.wpmucdn.com/sites.gatech.edu/dist/8/2186/files/2026/04/Kalen_Patton_Thesis-2.pdf#page=77)

[Source · Karp, Vazirani and Vazirani, STOC 1990, decreasing eligibility sets](https://doi.org/10.1145/100216.100262)

[Source · Devanur and Jain, STOC 2012, concave returns per buyer](https://doi.org/10.1145/2213977.2213992)

[Source · Sviridenko, Vondrák and Ward, SODA 2015, offline curvature precedent](https://doi.org/10.1137/1.9781611973730.76)

[Source · Sadeghi and Fazel, continuous offline curvature results](https://arxiv.org/abs/2111.07990v2)

[Source · Kesselheim, Molinaro, Patton and Singla, FOCS 2026, posterior matching, Theorem 3.9](https://arxiv.org/abs/2608.01616v1)

## Exact cutoffs for the best-or-worst secretary problem with a Poisson horizon

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/poisson-best-or-worst-cutoffs) · [Record](../data/records/poisson-best-or-worst-cutoffs.json) · [PDF](https://github.com/zianyan233/poisson-best-or-worst-cutoffs/blob/c4b71a28037da5d44b56a4e9c46130242d51e162/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/poisson-best-or-worst-cutoffs/tree/c4b71a28037da5d44b56a4e9c46130242d51e162) · [10.5281/zenodo.25707292](https://doi.org/10.5281/zenodo.25707292)

Yuanhongde Wang

Independent preprint with partial Lean checks.

独立预印本，Lean 仅验证部分引理。

**Reported checks** · Lean checks 28 cleared integer endpoint comparisons, the base comparison and growth inequality for the central term. Python checks small permutations, exact rational endpoints with tail bounds, shift and ratio samples, and all optimal cutoffs for integer means 2 through 60. The stopping argument, reduction to those inequalities, infinite sums, error bounds and asymptotics rely on the written proof. This is not full Lean verification.

[Source · L. Bayon, P. Fortuny, J. Grau, A. M. Oller-Marcen and M. M. Ruiz, Journal of Combinatorial Optimization 38 (2019), Section 5, Conjecture 1, page 109, preprint page 20](https://arxiv.org/pdf/1809.06390)

## Finite Pinwheel Scheduling with Distinct Deadlines and Four or More Visits

互异截止期下的固定四次及以上访问

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/fixed-visits-distinct-deadlines) · [Record](../data/records/fixed-visits-distinct-deadlines.json) · [PDF](https://github.com/zianyan233/fixed-visits-distinct-deadlines/blob/5278894dd105c6c5e1d2c97439a187346abc6b53/paper/main.pdf) · [Tree · 17 Lean](https://github.com/zianyan233/fixed-visits-distinct-deadlines/tree/5278894dd105c6c5e1d2c97439a187346abc6b53) · [10.5281/zenodo.25132532](https://doi.org/10.5281/zenodo.25132532)

Yuanhongde Wang

Strong NP-completeness for every fixed k≥4 with distinct deadlines d and N/(2k)<d<12N/5. Does not address infinite scheduling.

每个固定的 k≥4，截止期互异且 N/(2k)<d<12N/5 时，有限 k 次访问仍强 NP 完全。不涉及无限版。

**Reported checks** · 17 Lean 4.33.1 modules and 44 standard-only probes verify the complete reduction and output bounds. The source hardness and complexity argument are given in the paper. Independent exact Python verification and cold replay passed.

## Greedy Online Matching on the Line with Sublinear Excess Supply

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/greedy-online-matching-with-sublinear-excess) · [Record](../data/records/greedy-online-matching-with-sublinear-excess.json) · [PDF](https://github.com/zianyan233/greedy-online-matching-with-sublinear-excess/blob/e371d6c5d9079d3ec3be2f2b5f003126358f4e89/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/greedy-online-matching-with-sublinear-excess/tree/e371d6c5d9079d3ec3be2f2b5f003126358f4e89) · [10.5281/zenodo.25707430](https://doi.org/10.5281/zenodo.25707430)

Yuanhongde Wang

Independent preprint with partial Lean checks.

独立预印本，Lean 仅验证部分引理。

**Reported checks** · Lean checks the shuffle identity, interior merge cancellation, marking polynomial and a geometric product bound. Python compares the exact formula and prefix sums with forward Dirichlet mixtures using rational arithmetic for all 78 ranks with one to twelve servers. The probability model, integrals, generating functions, asymptotics, offline lower bound and competitive ratio rely on the written proof.

[Source · Eric Balkanski, Yuri Faenza and Noemie Perivier, ACM EC 2023, full version arXiv:2210.03166v3, Appendix A.4, page 28](https://arxiv.org/pdf/2210.03166v3#page=30)

## Linear-Period Schedules for Matroid Bamboo Trimming

拟阵竹园调度的线性周期算法

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/matroid-bamboo-linear-period) · [Record](../data/records/matroid-bamboo-linear-period.json) · [PDF](https://github.com/zianyan233/matroid-bamboo-linear-period/blob/820712a5203d7afbabdab899f1cfd07ecb66b955/paper/main.pdf) · [Tree · 21 Lean](https://github.com/zianyan233/matroid-bamboo-linear-period/tree/820712a5203d7afbabdab899f1cfd07ecb66b955) · [10.5281/zenodo.25135860](https://doi.org/10.5281/zenodo.25135860)

Yuanhongde Wang

A polynomial-time independence-oracle algorithm computes a legal period of at most 200n+1 and height strictly below two for promised rational matroid bamboo instances. This answers ICALP 2026 article 142, section 5, Open Problem 1.

回答 ICALP 2026 第 142 篇 §5 第一问：任意拟阵在独立性 oracle 下可多项式时间构造周期不超过 200n+1、高度严格小于 2 的竹园调度。不主张前缀偏差小于 1。

**Reported checks** · 21 Lean 4.33.1 modules and 103 standard-only probes verify the oracle construction and height estimate. Independent clean replay and three exact scripts passed; polynomial oracle complexity is justified in the manuscript.

## Online fractional hedonic games with random arrival and free dissolution

随机到达与自由解散下的在线分数享乐博弈

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/random-arrival-free-dissolution) · [Record](../data/records/random-arrival-free-dissolution.json) · [PDF](https://github.com/zianyan233/random-arrival-free-dissolution/blob/028aed88851848f52a5dd7b454a73ec180d6a5bd/paper/main.pdf) · [Tree · 14 Lean](https://github.com/zianyan233/random-arrival-free-dissolution/tree/028aed88851848f52a5dd7b454a73ec180d6a5bd) · [10.5281/zenodo.25838323](https://doi.org/10.5281/zenodo.25838323)

Yuanhongde Wang

For unknown population size, uniform random vertex arrival and one optional dissolution at each step, a randomized algorithm using only pairs and singletons guarantees 10007/30007 of the optimal welfare over all partitions in expectation. Valuations may be signed and asymmetric. No optimality assertion.

在人数未知、到达顺序均匀随机、每步可解散至多一个已有联盟的模型下，只形成二人组和单人的随机算法，其期望社会福利至少为任意分区最优福利的 10007/30007，严格超过三分之一。允许不对称、有正有负的有理数估值。不主张该常数最优。Lean 核验有限概率与优化证书下的比值推导，证书构造和算法实现由论文说明。

**Reported checks** · Lean 4.36.0, mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842. All 14 modules exited 0 under warnings-as-errors. All 37 axiom reports use only propext, Classical.choice and Quot.sound. Lean derives the combined ratio from finite probability and optimization certificates. Constructing the laws and certificates from the online process, the partition interpretation and complexity are paper arguments. Both exact Python checks exited 0. Independent replay of all 14 unmodified original modules on Lean 4.37 with warnings as errors passed, with all 37 standard-only axiom reports. Exact Python replay output matched the archival log byte-for-byte.

[Source · M. Bullinger, R. Romen and A. Schlenga, The Power of Matching for Online Fractional Hedonic Games, SODA 2026, pp. 2163–2194](https://doi.org/10.1137/1.9781611978971.79)

[Source · Public SODA manuscript, section 7, page 13, last direction](https://pub.dss.in.tum.de/brandt-research/online_fhg.pdf#page=13)

[Source · Public full version, arXiv:2505.06163v2, Section 7, page 13, combined model](https://arxiv.org/pdf/2505.06163v2#page=13)

[Source · Model and definitions, Sections 3.1 to 3.3, pages 4 to 6](https://arxiv.org/pdf/2505.06163v2#page=4)

## Online graph balancing with an unknown base graph

底图未知时的在线图平衡

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/unknown-base-iid-graph-balancing) · [Record](../data/records/unknown-base-iid-graph-balancing.json) · [PDF](https://github.com/zianyan233/unknown-base-iid-graph-balancing/blob/e8e1f5924bafbba7e40a3c1da4c2237f77800bb4/paper/main.pdf) · [Tree · 2 Lean](https://github.com/zianyan233/unknown-base-iid-graph-balancing/tree/e8e1f5924bafbba7e40a3c1da4c2237f77800bb4) · [10.5281/zenodo.25142424](https://doi.org/10.5281/zenodo.25142424) · [10.5281/zenodo.25142002](https://doi.org/10.5281/zenodo.25142002)

Yuanhongde Wang

FOCS 2026 §6, Direction 2: rules out an O(log log n) guarantee in the unknown-base i.i.d. model by an Ω(√log n) lower bound. The sample-based AOS branch and the special T = n model remain outside scope. The revision documents three failed AOS transfers in Section 6.

FOCS 2026 §6 方向 2：对底图未知的独立同分布模型给出 Ω(√log n) 的竞争比下界，排除 O(log log n) 保证。未解基于样本的 AOS 分支，也不处理 T = n 的特例。修订版 §6 记录三种 AOS 尝试及其卡点。

**Reported checks** · Lean 4.33.1 + Mathlib: finite gap and asymptotic separation. 15 standard-only axiom reports, 168 additional independent probes, and exact conditioning, comparator and finite-parameter checks. The new AOS discussion includes exact finite checks but is not part of the Lean result.

[Source · FOCS 2026 · §6, Direction 2, p. 19](https://arxiv.org/pdf/2604.04159v1#page=19)

## Prophet Inequalities with Conservative Predictions of Unknown Quality

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/prophet-conservative-prediction) · [Record](../data/records/prophet-conservative-prediction.json) · [PDF](https://github.com/zianyan233/prophet-conservative-prediction/blob/598866fb1eda5018dab8066bc5344879f39763b7/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/prophet-conservative-prediction/tree/598866fb1eda5018dab8066bc5344879f39763b7) · [10.5281/zenodo.24922336](https://doi.org/10.5281/zenodo.24922336)

Yuanhongde Wang

Selected algebraic or finite checks only. The general argument is on paper.

局部代数引理或有限实例核验；一般论证依赖纸面证明。

## Refuting Conjecture 21 and Separating Policy Classes in Pandora's Box with Disappearing Boxes

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/pandora-disappearing-boxes) · [Record](../data/records/pandora-disappearing-boxes.json) · [PDF](https://github.com/zianyan233/pandora-disappearing-boxes/blob/52f3ea33ea11a8408cfca18c11bbaf693adb37f1/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/pandora-disappearing-boxes/tree/52f3ea33ea11a8408cfca18c11bbaf693adb37f1) · [10.5281/zenodo.24934463](https://doi.org/10.5281/zenodo.24934463)

Yuanhongde Wang

Selected algebraic or finite checks only. The general argument is on paper.

局部代数引理或有限实例核验；一般论证依赖纸面证明。

## Separating Arrival-Time Incentive Compatibility from Position-Server Fairness in Online Bipartite Matching

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/online-ic-matching) · [Record](../data/records/online-ic-matching.json) · [PDF](https://github.com/zianyan233/online-ic-matching/blob/cd25780090d416b1a25d355dd521dfe408963030/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/online-ic-matching/tree/cd25780090d416b1a25d355dd521dfe408963030) · [10.5281/zenodo.24931469](https://doi.org/10.5281/zenodo.24931469)

Yuanhongde Wang

Selected algebraic or finite checks only. The general argument is on paper.

局部代数引理或有限实例核验；一般论证依赖纸面证明。

## Sharper Bounds for Pairwise-Independent Prophet Inequalities

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/pairwise-independent-prophet) · [Record](../data/records/pairwise-independent-prophet.json) · [PDF](https://github.com/zianyan233/pairwise-independent-prophet/blob/1555ef17f75f0e602ed3e276a5af22c83d6da9ff/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/pairwise-independent-prophet/tree/1555ef17f75f0e602ed3e276a5af22c83d6da9ff) · [10.5281/zenodo.24927837](https://doi.org/10.5281/zenodo.24927837)

Yuanhongde Wang

Selected algebraic or finite checks only. The general argument is on paper.

局部代数引理或有限实例核验；一般论证依赖纸面证明。

## Static Thresholds for the Prophet Secretary Problem with Unequal Budgets

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/static-prophet-unequal-budgets) · [Record](../data/records/static-prophet-unequal-budgets.json) · [PDF](https://github.com/zianyan233/static-prophet-unequal-budgets/blob/3cc78185c28139a88a1cc89f9e52d2ffa6e00bc3/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/static-prophet-unequal-budgets/tree/3cc78185c28139a88a1cc89f9e52d2ffa6e00bc3) · [10.5281/zenodo.25707322](https://doi.org/10.5281/zenodo.25707322)

Yuanhongde Wang

Independent preprint with partial Lean checks.

独立预印本，Lean 仅验证部分引理。

**Reported checks** · Lean proves a rational prefix crossing implication under sign and tail hypotheses and a rational payoff transfer under stated bounds. Python checks 766 Poisson calibration enclosures, 954 fixed-demand grid comparisons, 306 finite formula identities and a three-item counterexample with exact arithmetic. The probability model, log-concavity argument, sharpness, limits and demand characterization including termination rely on the paper proof. This is not a full Lean formalization.

[Source · Mathieu Molina, Nicolas Gast, Patrick Loiseau and Vianney Perchet, SODA 2025, extended version arXiv 2408.07616v2, Section 6, page 18, unnumbered open question](https://arxiv.org/pdf/2408.07616v2#page=18)

## The price of extra cells in stochastic online sorting

随机在线排序中额外格数与最优成本的精确量级

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/soda-stochastic-online-sorting-slack) · [Record](../data/records/soda-stochastic-online-sorting-slack.json) · [PDF](https://github.com/zianyan233/soda-stochastic-online-sorting-slack/blob/732f9ee579309248edf961096fa83b1fb7dafd20/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/soda-stochastic-online-sorting-slack/tree/732f9ee579309248edf961096fa83b1fb7dafd20) · [10.5281/zenodo.25740675](https://doi.org/10.5281/zenodo.25740675)

Yuanhongde Wang

[Hu, SODA 2026, Section 8, second question](https://arxiv.org/pdf/2508.07823#page=25). For n independent uniform items and n+s cells the optimal expected cost is Θ(1+ln(1+n/(s+1))). The randomized lower bound matches Hermansen's deterministic upper bound.

[Hu，SODA 2026，§8 第二问](https://arxiv.org/pdf/2508.07823#page=25)。n 个独立均匀输入与 n+s 个格的最优期望成本为 Θ(1+ln(1+n/(s+1)))。随机化下界匹配 Hermansen 的确定性上界。

**Reported checks** · Lean 4.36.0, one file, eight standard-axiom checks. Slack.randomized proves 1+ln((n+s+1)/(s+1)) ≤ 40 E C for n≥2 and s≥0 using continuous uniform decision trees with independent random seeds. The translation by Fubini, ratio comparison, tail inequality and matching upper bound are on paper.

[Source · Yang Hu, SODA 2026, pp. 4969–4995, Nearly Optimal Bounds for Stochastic Online Sorting](https://doi.org/10.1137/1.9781611978971.180)

[Source · Hu, author version, Section 8, second unnumbered question, p. 25](https://arxiv.org/pdf/2508.07823#page=25)

[Source · Daniel Anker Hermansen, ESA 2026, Theorems 1–2 and Section 7 (matching upper bound and follow-up)](https://doi.org/10.4230/LIPIcs.ESA.2026.142)

## Three Visits with Distinct Deadlines Are Strongly NP-Complete

互异截止期下的三次访问强 NP 完全

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/three-visits-distinct-deadlines) · [Record](../data/records/three-visits-distinct-deadlines.json) · [PDF](https://github.com/zianyan233/three-visits-distinct-deadlines/blob/0be55d9cec1e7b9ed20f0199a97276ad8ed8ed57/paper/main.pdf) · [Tree · 7 Lean](https://github.com/zianyan233/three-visits-distinct-deadlines/tree/0be55d9cec1e7b9ed20f0199a97276ad8ed8ed57) · [10.5281/zenodo.25132530](https://doi.org/10.5281/zenodo.25132530)

Yuanhongde Wang

Proves ICALP 2026 Conjecture 62: strong NP-completeness with distinct deadlines and three visits per job. This is finite, not infinite, pinwheel scheduling.

证明 ICALP 2026 猜想 62：截止期互异、每项任务恰好访问三次时，有限调度判定为强 NP 完全。不涉及无限版。

**Reported checks** · Seven Lean 4.33.1 modules formalize the balanced matching reduction, its output bounds, and both correctness directions. The source hardness theorem and membership in NP are justified in the manuscript. An independent exact checker replays the finite tests.

## Threshold convergence in the multi-returning secretary problem

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/returning-secretary-threshold-convergence) · [Record](../data/records/returning-secretary-threshold-convergence.json) · [PDF](https://github.com/zianyan233/returning-secretary-threshold-convergence/blob/1e8f00dc6184bca89205392ae7e63876867ce557/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/returning-secretary-threshold-convergence/tree/1e8f00dc6184bca89205392ae7e63876867ce557) · [10.5281/zenodo.25707408](https://doi.org/10.5281/zenodo.25707408)

Yuanhongde Wang

Independent preprint with partial Lean checks.

独立预印本，Lean 仅验证部分引理。

**Reported checks** · Lean checks scaled integer error absorption, propagation over the finite recurrence and the coefficient majorant induction. Python enumerates ten small instances, compares discovery counts and all threshold payoffs, optimizes full observation trees for at most nine arrivals, and certifies rational root brackets for m from two through five using series tails. Probability, differential equations, consistency estimates and limiting arguments rely on the paper proof, not full Lean verification.

[Source · L. Bayon, P. Fortuny Ayuso, J. M. Grau, A. M. Oller-Marcen and M. M. Ruiz, The multi-returning secretary problem, Discrete Applied Mathematics 320 (2022), page 34, problem (2) of Garrod.](https://www.unioviedo.es/bayon/inves/81.pdf)

## Two Clocks Separate Chosen and Random Order in the Secretary Problem with Predictions

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/two-clock-secretary-separation) · [Record](../data/records/two-clock-secretary-separation.json) · [PDF](https://github.com/zianyan233/two-clock-secretary-separation/blob/04dde20f08bad0b91f63d87d3d51d58868fdd7a7/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/two-clock-secretary-separation/tree/04dde20f08bad0b91f63d87d3d51d58868fdd7a7) · [10.5281/zenodo.25707060](https://doi.org/10.5281/zenodo.25707060)

Yuanhongde Wang

Independent preprint with partial Lean checks.

独立预印本，Lean 仅验证部分引理。

**Reported checks** · Lean checks 250 cleared integer inequalities for the finite large stream cases and an induction for the ordinary tail. Python uses exact fractions and integers for the finite minima, tail constants, 28 independent small order checks and a Bellman upper sum. The probability model, survival identities, reduction to integer tests, analytic tail arguments, ordinal reduction and coupling are proved on paper. This is not a full Lean formalization.

[Source · Helia Karisani, Mohammadreza Daneshvaramoli, Hedyeh Beyhaghi, Mohammad Hajiesmaili and Cameron Musco, ITCS 2026, Section 1.3, page 86:7, unnumbered separation question.](https://drops.dagstuhl.de/storage/00lipics/lipics-vol362-itcs2026/LIPIcs.ITCS.2026.86/LIPIcs.ITCS.2026.86.pdf)

## Unbounded Backup Identities and Logarithmic Inspection Menus in Multi-Selection Pandora Search

**Lean module · 模块** · [Repository](https://github.com/zianyan233/multi-selection-pandora-orders) · [Record](../data/records/multi-selection-pandora-orders.json) · [PDF](https://github.com/zianyan233/multi-selection-pandora-orders/blob/8c000cf7d6557c56f9f047de9afae031bf780a86/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/multi-selection-pandora-orders/tree/8c000cf7d6557c56f9f047de9afae031bf780a86) · [10.5281/zenodo.24963619](https://doi.org/10.5281/zenodo.24963619)

Yuanhongde Wang

Formalizes finite-support multi-selection Pandora's box instances, Bellman optima ($V_h, O_1, O_2$, menus, committing, fixed-sample), sharp $r/h$ closed-claim budget and reserve ratios, $0$ fixed-sample infimum, universal $[1-2e^{-2}, 30/31]$ ($O_1$) and $[1-2e^{-2}, 8/9]$ (committing) bounds. The 4-box minimax DP ($509633437/513515137$) and unbounded $m \in \{1,3,4,6\}$ checks are in `scripts/verify.py`.

从有限支集多选 Pandora 盒子与策略树出发，形式化 Bellman 最优值（$V_h, O_1, O_2$、菜单、committing、固定样本）、精确 $r/h$ 闭盒预算与预留比值、固定非自适应下确界 $0$ 及 $[1-2e^{-2}, 30/31]$（$O_1$）与 $[1-2e^{-2}, 8/9]$（committing）界。4 盒极大极小 DP（$509633437/513515137$）与无界族有限检验在 `scripts/verify.py` 复现。

## Unbounded Bamboo Heights in 2-Systems

2-系统中的竹子高度无界

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/unbounded-bamboo-heights-two-systems) · [Record](../data/records/unbounded-bamboo-heights-two-systems.json) · [PDF](https://github.com/zianyan233/unbounded-bamboo-heights-two-systems/blob/8f03713939e1afe272f293257e7ff35078f1632e/paper/main.pdf) · [Tree · 7 Lean](https://github.com/zianyan233/unbounded-bamboo-heights-two-systems/tree/8f03713939e1afe272f293257e7ff35078f1632e) · [10.5281/zenodo.25133659](https://doi.org/10.5281/zenodo.25133659)

Yuanhongde Wang

Negative answer to ICALP 2026 article 142 OP2. Uniform feasible rates of 1/2 do not bound the optimum in 2-systems under either timing convention. OP1 is separate.

否定 ICALP 2026 第 142 篇开放问题 2：即使共同可行增长率为 1/2，两种计时口径下的最优高度仍无界。未涉及问题 1。

**Reported checks** · Seven Lean 4.33.1 modules and 22 standard-only probes prove the recursive construction and its exact height. Independently cold replayed with both exact Python checks.
