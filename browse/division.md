[Proof Atlas](../README.md) · [中文](../README.zh-CN.md) · [CSV](catalog.csv) · [Map](claims.md) · [Topics](README.md)

# Fair division & allocation · 公平分配与资源配置

22 records · [Evidence labels / 核验口径](../docs/method.md) · DOI links follow the original entries.

## A multiplicative approximation for optimal bidding with arbitrary entitlements

任意权益下最优竞价策略的乘性近似

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/multiplicative-bidding-strategies) · [Record](../data/records/multiplicative-bidding-strategies.json) · [PDF](https://github.com/zianyan233/multiplicative-bidding-strategies/blob/ec99a0ad4ee3b2612b6248f7a851a3ca1f6884fa/paper/main.pdf) · [Tree · 16 Lean](https://github.com/zianyan233/multiplicative-bidding-strategies/tree/ec99a0ad4ee3b2612b6248f7a851a3ca1f6884fa) · [10.5281/zenodo.25839453](https://doi.org/10.5281/zenodo.25839453)

Yuanhongde Wang

For every ordered nonnegative additive valuation and every budget b in [0,1], an explicit strategy guarantees (1−ε)OPT against an adaptive opponent with budget 1−b who sees the bid and wins ties. Construction and play for rational data take 2^O(1/ε) times a polynomial in the input length, including the bit cost of exact bids. This is an efficient PTAS, not an FPTAS claim.

对非负加性估值和任意预算份额 b，面对持有其余预算、观察出价且平局获胜的对手，显式策略保证至少 (1−ε)OPT。对有理输入，构造及沿任一对局出价的位复杂度为 2^O(1/ε) 乘以输入长度的多项式。Lean 核验收益主定理和位长关键估计；完整复杂度、程序对应和自由选物的论证见论文。

**Reported checks** · Lean 4.36.0, mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842. All 16 modules exited 0 under warnings-as-errors. All 45 axiom reports use only propext, Classical.choice and Quot.sound. Lean proves the payoff theorem for an explicit strategy and the core arithmetic estimates. The full Turing cost, implementation correspondence and free-choice simulation are on paper. Both Python runs exited 0. Independent replay of all 16 unmodified modules on Lean 4.37 with warnings as errors and 45 standard-only axiom reports passed. The original Python replay passed after restoring the matching Z3 5.5.0 dependency and reproduced the archived output byte-for-byte.

[Source · M. Babaioff and U. Feige, Share-Based Fairness for Arbitrary Entitlements. STOC 2025, pp. 1544–1555](https://doi.org/10.1145/3717823.3718119)

[Source · Author publications, STOC 2025 entry linking the public full version](https://sites.google.com/view/babaioff/publications)

[Source · Public full version, arXiv:2405.14575v1, section 4.3.5, p. 25 immediately before Lemma 28](https://arxiv.org/pdf/2405.14575v1#page=26)

[Source · Ordered bidding model and opponent, section 4.3, printed p. 18](https://arxiv.org/pdf/2405.14575v1#page=19)

## A Polynomial-Time 5/6-EPMMS Algorithm and Improved Simultaneous PMMS–EFX Guarantees

**Lean module · 模块** · [Repository](https://github.com/zianyan233/epmms-fair-allocation) · [Record](../data/records/epmms-fair-allocation.json) · [PDF](https://github.com/zianyan233/epmms-fair-allocation/blob/74394b75387477a6dbdc4eb9727b6634d75142ad/paper/main.pdf) · [Tree · 2 Lean](https://github.com/zianyan233/epmms-fair-allocation/tree/74394b75387477a6dbdc4eb9727b6634d75142ad) · [10.5281/zenodo.24930288](https://doi.org/10.5281/zenodo.24930288)

Yuanhongde Wang

Formalizes finite additive instances, `PMMS`, `EPMMS`, `EpistemicEFX`, and the constructive allocation function, covering **all 7 numbered results**: Theorems 1–6 ($\frac{4}{2+3\beta}$-EPMMS and $\beta$-EEFX for $\beta \in [14/15, 1]$, including $5/6$-EPMMS) and Theorem 7 (13-good unique optimum $333691/334720$ and no-exact-PMMS pruning tree). Machine bit-complexity is outside the formalization.

从任意有限非负加性实例、`PMMS`、`EPMMS`、`EpistemicEFX` 及构造性分配函数出发，**覆盖全部 7 条编号结果**：Theorems 1–6（对任意 $\beta \in [14/15, 1]$ 同时保证 $\frac{4}{2+3\beta}$-EPMMS 与 $\beta$-EEFX，含 $5/6$-EPMMS）与 Theorem 7（13 物品唯一最优因子 $333691/334720$ 与无精确 PMMS 剪枝树）。图灵机比特复杂度未在 Lean 内形式化。

## A three-agent counterexample to the Even–Paz RAT-degree conjecture

Even–Paz RAT 次数猜想的三人反例

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/even-paz-rat-degree-counterexample) · [Record](../data/records/even-paz-rat-degree-counterexample.json) · [PDF](https://github.com/zianyan233/even-paz-rat-degree-counterexample/blob/4fb34eb56365d10ce93250916482aac4e615b4b4/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/even-paz-rat-degree-counterexample/tree/4fb34eb56365d10ce93250916482aac4e615b4b4) · [10.5281/zenodo.25554457](https://doi.org/10.5281/zenodo.25554457)

Yuanhongde Wang

Exact 3-agent counterexample refuting the Even–Paz RAT-degree conjecture (Hartman–Segal-Halevi–Tao, EC 2025, p. 1008), with Lean 4 + Mathlib proof and exact checks.

精确三人反例反驳 Even–Paz RAT 次数猜想（Hartman–Segal-Halevi–Tao，EC 2025，p. 1008），附 Lean 4 + Mathlib 证明与精确检验。

## Choosing the Positive Set in Maximum Nash Welfare: RAT-Degree Beyond One

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/mnw-positive-set-rat-degree) · [Record](../data/records/mnw-positive-set-rat-degree.json) · [PDF](https://github.com/zianyan233/mnw-positive-set-rat-degree/blob/7f25af92ff8942d2538e4fc77d272182753a67c8/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/mnw-positive-set-rat-degree/tree/7f25af92ff8942d2538e4fc77d272182753a67c8) · [10.5281/zenodo.25707330](https://doi.org/10.5281/zenodo.25707330)

Yuanhongde Wang

Independent preprint with partial Lean checks.

独立预印本，Lean 仅验证部分引理。

**Reported checks** · Lean 4.37.0 with Std checks six partial lemmas on conditional priority implications, row counts and integer product comparisons. Python enumerates allocations with exact arithmetic for 2086 loss witnesses and 416 upper-bound completions. The real-valued mechanism, exchange hypotheses, construction of completions, universal quantifiers and upper-bound proof rely on the paper. Neither the Lean file nor the finite checks certify the entire theorem.

[Source · Eden Hartman, Erel Segal-Halevi and Biaoshuai Tao, ACM EC 2025, extended version arXiv 2502.18805v3, Open Question 5.12 on page 14](https://arxiv.org/pdf/2502.18805v3)

## Connected Proportional Cake Cutting with RAT-Degree at Least Two

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/connected-cake-rat-degree-two) · [Record](../data/records/connected-cake-rat-degree-two.json) · [PDF](https://github.com/zianyan233/connected-cake-rat-degree-two/blob/b7c8c3302e6d365639241a949ad5c1fa10c45399/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/connected-cake-rat-degree-two/tree/b7c8c3302e6d365639241a949ad5c1fa10c45399) · [10.5281/zenodo.25707165](https://doi.org/10.5281/zenodo.25707165)

Yuanhongde Wang

Independent preprint with partial Lean checks.

独立预印本，Lean 仅验证部分引理。

**Reported checks** · Lean checks eight key lemmas on the common target, half-value bound, split, residual race, block coverage, averaging and safety logic, with arithmetic in integer units. Python checks rational fallback profiles, paired plans for three to six agents, six shared completions and a full-information gain. Quantile geometry, the existence of the shared completion, and the general theorem rely on the written proof, not a full Lean formalization.

[Source · Eden Hartman, Erel Segal-Halevi and Biaoshuai Tao, EC 2025, extended version v3, Open Question 6.1, page 17](https://arxiv.org/pdf/2502.18805v3)

## Doubled Logarithmic and Improved Five-Agent Inapproximability Bounds for Maximin Share Allocations

**Lean module · 模块** · [Repository](https://github.com/zianyan233/mms-inapproximability-bounds) · [Record](../data/records/mms-inapproximability-bounds.json) · [PDF](https://github.com/zianyan233/mms-inapproximability-bounds/blob/b467248ce5dc7ae6d70ce3f822028db34b2d4a79/paper/main.pdf) · [Tree · 2 Lean](https://github.com/zianyan233/mms-inapproximability-bounds/tree/b467248ce5dc7ae6d70ce3f822028db34b2d4a79) · [10.5281/zenodo.24934456](https://doi.org/10.5281/zenodo.24934456)

Yuanhongde Wang

Formalizes additive `Valuation`, `Allocation`, `goodsMMS`, and `choresMMS`, covering **all 6 numbered results**: Theorem 1 (all $n \ge 1026$ with $48\log_2 n$ denominator), Theorem 2 (exact 5-agent 18-item ratios $67/68$ and $74/73$), Lemmas 3–5, and Proposition 6 ($1/48$ ceiling).

从加性 `Valuation`、`Allocation`、`goodsMMS`、`choresMMS` 原始定义出发，**覆盖全部 6 条编号结果**：Theorem 1（对所有 $n \ge 1026$ 给出分母 $48\log_2 n$ 下界）、Theorem 2（5 人 18 物品精确紧界 $67/68$ 与 $74/73$）、Lemmas 3–5 与 Proposition 6（$1/48$ 上界）。

## Exact AnyPrice shares and optimal weighted maximin guarantees for matroid ranks

拟阵秩估值下的精确任意价格份额与最优加权最大最小份额保证

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/matroid-rank-fair-shares) · [Record](../data/records/matroid-rank-fair-shares.json) · [PDF](https://github.com/zianyan233/matroid-rank-fair-shares/blob/4620995865b74d994aefad87b1bf1c1e814d5cfb/paper/main.pdf) · [Tree · 7 Lean](https://github.com/zianyan233/matroid-rank-fair-shares/tree/4620995865b74d994aefad87b1bf1c1e814d5cfb) · [10.5281/zenodo.25833503](https://doi.org/10.5281/zenodo.25833503)

Yuanhongde Wang

For indivisible goods, positive entitlements and agent-specific matroid ranks, the optimal guarantees in separate allocations are 1 for APS and 2/(n+1) for WMMS. Both share vectors and allocations are computable in polynomial time with rational entitlements and value queries.

不可分物品、任意正权益和因人而异的拟阵秩估值下，分别分配时 APS 的最优保证为 1，WMMS 为 2/(n+1)。对有理权益，两种份额及相应分配均可通过价值查询在多项式时间内求得。

**Reported checks** · Lean 4.36.0: seven modules, 31 axiom reports. Both existence theorems, sharpness, separation and quota reductions are formalized. Exchange paths and polynomial running time are proved on paper. Exact Python checks are finite.

[Source · Chen, Li, Luo and Zhang, AAMAS 2026, Section 5, p. 854, second future direction](https://www.ifaamas.org/Proceedings/aamas2026/pdfs/BSDW5494.pdf#page=8)

[Source · Long version, Definitions 2–4 and Section 5, p. 13](https://arxiv.org/pdf/2601.09299v1#page=13)

## Exact Distortion and Query Complexity Bounds for Comparison-Based Fair Division

**Lean module · 模块** · [Repository](https://github.com/zianyan233/comparison-based-mms-distortion) · [Record](../data/records/comparison-based-mms-distortion.json) · [PDF](https://github.com/zianyan233/comparison-based-mms-distortion/blob/7824d3e16f98a887825f86d047250b7d8e3739dc/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/comparison-based-mms-distortion/tree/7824d3e16f98a887825f86d047250b7d8e3739dc) · [10.5281/zenodo.24963154](https://doi.org/10.5281/zenodo.24963154)

Yuanhongde Wang

Formalizes additive valuations, `goodsMMS`/`choresMMS`, bundle-ranking equivalence classes, and deterministic comparison trees: proves $n=2$ exactness, $(3,9)$ lower bounds ($44/43$ chores, $40/39$ goods, $4/1677$ separation), exact $31/30$ $(4,11)$ v2 distortion, finite reduction $D_{n,n^{2n}}$, and variable-$n$ PROP1/EF1 depth lower bounds. Exhaustive $(3,8)$/$(3,9)$ polyhedral upper bounds & $(4,11)$ grid checks are in `scripts/verify.py`.

从加性估值、`goodsMMS`/`choresMMS`、包比较等价类与确定性比较树出发，证明 $n=2$ 精确性、$(3,9)$ 下界（坏物 $44/43$、好物 $40/39$、严格分离 $4/1677$）、$(4,11)$ v2 精确扭曲度 $31/30$、有限约化 $D_{n,n^{2n}}$ 与变 $n$ PROP1/EF1 查询深度下界。$(3,8)$/$(3,9)$ 多面体上界枚举与 $(4,11)$ 网格搜索在 `scripts/verify.py` 复现。

## Existence of EFX Allocations for Three Agents and Nine Additive Chores: A Dual-Certified, Lean-Formalized Proof

**Conditional Lean · 有前提** · [Repository](https://github.com/zianyan233/chores-efx-3agent) · [Record](../data/records/chores-efx-3agent.json) · [PDF](https://github.com/zianyan233/chores-efx-3agent/blob/002d4b815d67694e421d211cd4503da9b6e6d097/paper/efx_3agents_9chores.pdf) · [Tree · 5 Lean](https://github.com/zianyan233/chores-efx-3agent/tree/002d4b815d67694e421d211cd4503da9b6e6d097) · [10.5281/zenodo.25028352](https://doi.org/10.5281/zenodo.25028352) · [Dependencies](claims.md#chores-efx-3agent)

Yuanhongde Wang

Formalizes additive chores `IsEFX`/`AllEFX`, Zero-Row Lemma, `efx_acyclic_envy`, 5-case `efx_insertion_shared_cheapest`, full canonical reduction `efx_of_canonical_alt`, `badUnpruned_iff_badPruned`, `SplitTree`/`tree_sound`, `zhang16_implies_alt_rev`, rational Farkas checker, and conditional `efx_3_9_from_verified_tree` (`0` sorry, standard axioms only). Base case $m=8$ and 16,740-leaf QF\_LRA refutations (`417.05s` 7-layer audit `ALL_PASSED: true`) are externally discharged by both `Z3` and `cvc5 --check-proofs`; `companion_studies/` holds separate $m \in \{9..12\}$ counterexample search, cubic lower bounds, and `<3`-EFX experiments.

形式化加性坏物 `IsEFX`/`AllEFX`、零行引理、`efx_acyclic_envy`、5 情况插入引理 `efx_insertion_shared_cheapest`、完整规范化归约 `efx_of_canonical_alt`、剪枝等价 `badUnpruned_iff_badPruned`、`SplitTree`/`tree_sound`、`zhang16_implies_alt_rev`、有理数 Farkas 检查器及条件主定理 `efx_3_9_from_verified_tree`（零 `sorry`，仅标准公理）。基础情况 $m=8$ 与 16,740 叶 QF\_LRA 树（`417.05s` 七层审计 `ALL_PASSED: true`）由 `Z3` 与 `cvc5 --check-proofs` 外部验证；`companion_studies/` 另附 $m \in \{9..12\}$ 搜寻、三次下界及 `<3`-EFX 实验分析。

## Non-Excludable Truthful Cake Sharing Beyond Position-Obliviousness

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/truthful-nonexcludable-cake-sharing) · [Record](../data/records/truthful-nonexcludable-cake-sharing.json) · [PDF](https://github.com/zianyan233/truthful-nonexcludable-cake-sharing/blob/ee376c81d95a791bd8df82cc329445e1956d3efc/paper/main.pdf) · [Tree · 2 Lean](https://github.com/zianyan233/truthful-nonexcludable-cake-sharing/tree/ee376c81d95a791bd8df82cc329445e1956d3efc) · [10.5281/zenodo.24920768](https://doi.org/10.5281/zenodo.24920768)

Yuanhongde Wang

Selected algebraic or finite checks only. The general argument is on paper.

局部代数引理或有限实例核验；一般论证依赖纸面证明。

## Polynomial player dependence for envy-free bandit allocation

无嫉妒多臂老虎机分配的多项式玩家遗憾界

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/polynomial-regret-envy-free-bandits) · [Record](../data/records/polynomial-regret-envy-free-bandits.json) · [PDF](https://github.com/zianyan233/polynomial-regret-envy-free-bandits/blob/5eefd8132050d655a52eb78fa8d8cf54440e851c/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/polynomial-regret-envy-free-bandits/tree/5eefd8132050d655a52eb78fa8d8cf54440e851c) · [10.5281/zenodo.25554447](https://doi.org/10.5281/zenodo.25554447)

Yuanhongde Wang

Affirmative answer to Procaccia–Schiffer–Zhang (NeurIPS 2024 §6): polynomial-in-$n$ regret $\tilde{O}(n^{5/3} m^{4/3} T^{2/3})$ under envy-freeness in expectation, with Lean 4 + Mathlib proof and exact checks.

肯定回答 Procaccia–Schiffer–Zhang（NeurIPS 2024 §6）：期望无嫉妒下多项式 $n$ 遗憾界 $\tilde{O}(n^{5/3} m^{4/3} T^{2/3})$，附 Lean 4 + Mathlib 证明与精确检验。

## Polynomial-Time EF1 Allocation with RAT-Degree n-1: Verifying a Proposal Instead of Optimizing

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/efone-proposal-verification-rat-degree) · [Record](../data/records/efone-proposal-verification-rat-degree.json) · [PDF](https://github.com/zianyan233/efone-proposal-verification-rat-degree/blob/1d95f94987e80b8b951ccd3e3db0c98927e14708/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/efone-proposal-verification-rat-degree/tree/1d95f94987e80b8b951ccd3e3db0c98927e14708) · [10.5281/zenodo.25707273](https://doi.org/10.5281/zenodo.25707273)

Yuanhongde Wang

Independent preprint with partial Lean checks.

独立预印本，Lean 仅验证部分引理。

**Reported checks** · Lean proves local row implications for the transfer and trimming rotation on natural utility tables, integer code lifting, integer-coordinate midpoint separation and a conditional safety contradiction. Python checks 21120 binary witnesses, 1200 seeded rational witnesses, 50 reverse gains, the paper example and fallbacks with exact arithmetic. The full mechanism, allocation repair and termination, general signal construction, exact degree and complexity rely on the paper proof.

[Source · Eden Hartman, Erel Segal-Halevi and Biaoshuai Tao, ACM EC 2025, extended version arXiv:2502.18805v3, Open Question 5.1, page 10](https://arxiv.org/pdf/2502.18805v3)

## Position Fairness and the Instability of Nash-Optimal Allocations

位置公平与纳什最优分配的不稳定性

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/aaai-position-fair-allocation) · [Record](../data/records/aaai-position-fair-allocation.json) · [PDF](https://github.com/zianyan233/aaai-position-fair-allocation/blob/88928bf2f5cae30b1b55bc8f669330d540596de7/paper/main.pdf) · [Tree · 6 Lean](https://github.com/zianyan233/aaai-position-fair-allocation/tree/88928bf2f5cae30b1b55bc8f669330d540596de7) · [10.5281/zenodo.25139864](https://doi.org/10.5281/zenodo.25139864)

Yuanhongde Wang

Answers both AAAI 2026 §7 questions. For three agents, the gap between Nash-optimal allocations may require arbitrarily many deletions. A scale-invariant PEF1 rule always produces an EF1 and integrally Pareto-optimal allocation. No polynomial-time claim.

回答 AAAI 2026 §7 两问：三人情形下，两份纳什最优分配的差距可能需要删任意多件才能消除；存在保持估值独立缩放不变的 PEF1 规则，始终给出 EF1 且帕累托最优的整数分配。不主张多项式时间。

**Reported checks** · An independent fresh-project replay verified six Lean 4.33.1 modules, 61 axiom reports using only standard axioms, and two exact Python suites. The result concerns integral allocations and does not claim polynomial-time running time.

## Rounding allocations of repeated goods with prescribed envy-free margins

带指定无嫉妒裕量的多副本物品分配舍入

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/envy-free-multiplicity-threshold) · [Record](../data/records/envy-free-multiplicity-threshold.json) · [PDF](https://github.com/zianyan233/envy-free-multiplicity-threshold/blob/709e53b486e68848f15b1b97c048ad94b34c5481/paper/main.pdf) · [Tree · 25 Lean](https://github.com/zianyan233/envy-free-multiplicity-threshold/tree/709e53b486e68848f15b1b97c048ad94b34c5481) · [10.5281/zenodo.25843057](https://doi.org/10.5281/zenodo.25843057)

Yuanhongde Wang

Repeated goods with nonnegative, nonzero additive type rows, identical bundles within groups and supplies divisible by the group-size gcd g. Write N=n/g and s=sin δ>0 for the minimum angle guarantee. For nonnegative prices of total at most Q, any prescribed feasible fractional target with every entry at least 80(N+Q)/s can be rounded within that radius while increasing each normalized directed gap by at least the two prices plus N times the chord distance. The worst-case supply per type is Θ(n(N+Q)/s), over group profiles, for every t≥2. Independent proof, not a priority claim: Peng already settled the EF order; see also his reference-margin lemma. The method here uses weighted cyclic transfers and a common shift.

非零非负可加估值，同组每人同束，各类物品供给为组人数最大公约数 g 的倍数。记 N=n/g，s=sin δ>0，各组预设非负裕量之和至多 Q。从每项不少于 80(N+Q)/s 的任意可行分数目标出发，可在该逐项误差内整数化，且有向效用差至少增加两端裕量之和及 N 倍单位估值向量距离。对任意类型数 t≥2，在组结构可变时最坏每类库存阈值为 Θ(n(N+Q)/s)。Peng 已给出普通无嫉妒情形的同阶解；本稿是加权环转移和公共平移的独立证明，不主张首解。Lean 覆盖存在性和上下界，位复杂度为纸证。

**Reported checks** · Lean 4.36.0 with mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842: 25 modules, 38 axiom reports using only propext, Classical.choice and Quot.sound. End-to-end proofs of the algebraic rounding, strict EF and matching uniform threshold statements. Trigonometric translation, rational bit complexity, implementation correctness and historical comparison are outside Lean. Two Python programs check 62 constructions and independently enumerate 351,991 profiles of 2,575 infeasible inventories, with positive controls. Independent replay with Lean 4.37: all 25 original modules pass with warnings as errors; all 38 reports use standard axioms, with Stocks.shortfall adding standard Classical.choice versus the original 4.36 report; two Python replays are byte-identical. Original Lean 4.36 archive remains intact.

[Source · Gagushin, Mertzanidis and Psomas, FOCS 2026, official session 3C](https://focs.computer.org/2026/main-program/)

[Source · Authors' full version, v3, §2, type vectors and group bundles](https://arxiv.org/pdf/2511.03810v3#page=8)

[Source · Authors' full version, v3, §3, open threshold question after Corollary 3, p. 13](https://arxiv.org/pdf/2511.03810v3#page=14)

[Source · Gorantla, Marwaha and Velusamy, SODA 2023, pp. 304–331](https://doi.org/10.1137/1.9781611977554.ch13)

[Source · Gorantla, Marwaha and Velusamy, §1.3, first question](https://arxiv.org/pdf/2202.05186v5#page=8)

[Source · Gorantla, Marwaha and Velusamy, Theorem 2.23, two-group lower bound](https://arxiv.org/pdf/2202.05186v5#page=17)

[Source · Peng, Which Goods Must Be Abundant to Guarantee Fair Division?, Hexagon 2612.00534v1, prior resolution, Theorem 1.1](https://hexagonmath.org/pdf/2612.00534v1#page=7)

[Source · Peng, Appendix D, Lemma D.2, reference-menu separation](https://hexagonmath.org/pdf/2612.00534v1#page=40)

## Sharp Guarantees for Layered Drafting, Penalized Nash Welfare, and Fixed-Agent Exact EF1 with EFkX

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/efkx-ef1-fair-allocation) · [Record](../data/records/efkx-ef1-fair-allocation.json) · [PDF](https://github.com/zianyan233/efkx-ef1-fair-allocation/blob/b07378612a57330d44ba5527dd98377c58545a5c/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/efkx-ef1-fair-allocation/tree/b07378612a57330d44ba5527dd98377c58545a5c) · [10.5281/zenodo.24931478](https://doi.org/10.5281/zenodo.24931478)

Yuanhongde Wang

Selected algebraic or finite checks only. The general argument is on paper.

局部代数引理或有限实例核验；一般论证依赖纸面证明。

## Sharper Impossibilities and Public-Ranking Mechanisms for Truthful Maximin Share Allocation

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/truthful-mms-approximation) · [Record](../data/records/truthful-mms-approximation.json) · [PDF](https://github.com/zianyan233/truthful-mms-approximation/blob/0e2c1973fcdd7190eca395b060b7705f1e322f8e/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/truthful-mms-approximation/tree/0e2c1973fcdd7190eca395b060b7705f1e322f8e) · [10.5281/zenodo.24927845](https://doi.org/10.5281/zenodo.24927845)

Yuanhongde Wang

Selected algebraic or finite checks only. The general argument is on paper.

局部代数引理或有限实例核验；一般论证依赖纸面证明。

## Six goods obstruct resource monotonicity; a finite horizon for population monotonicity

六件物品排除资源单调性：人口单调性的有限步归约

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/ef1-pareto-monotonicity) · [Record](../data/records/ef1-pareto-monotonicity.json) · [PDF](https://github.com/zianyan233/ef1-pareto-monotonicity/blob/24ce65cdec255cc07a29367e5616038ec1348a6a/paper/main.pdf) · [Tree · 8 Lean](https://github.com/zianyan233/ef1-pareto-monotonicity/tree/24ce65cdec255cc07a29367e5616038ec1348a6a) · [10.5281/zenodo.25835347](https://doi.org/10.5281/zenodo.25835347)

Yuanhongde Wang

The v1.0.1 repository/PDF is pinned here; the listed DOI archives v1.0.0 only. Three agents and at most six goods suffice to rule out EF1, PO and resource monotonicity; even fixed positive multiplicative slack on own utility while deleting one good does not suffice on all profiles. Both resource impossibilities are formalized. This work gives only a finite-depth reduction for population monotonicity at fixed goods. Kawase, Mahara, Suksompong and Sumita (2026, Theorems 1–3) separately rule out EFk, PO and RM for all n ≥ 3 and fixed integers k ≥ 1, and EFk, PO and PM for all fixed integers k ≥ 1; their positive result uses possible PO, not actual PO. Their three-agent RM construction uses seven goods at k=1. The relaxations differ, with no priority, minimality or strict generalization claimed.

此处仓库及 PDF 指向 v1.0.1，所列 DOI 仅对应 v1.0.0 的归档。三人、至多六件物品即可排除 EF1、帕累托最优性与资源单调性的兼容；即使将 EF1 左侧自身效用乘以任意固定实数 D>0、仍只删除一件物品，在所有估值配置中也不可能兼顾帕累托最优性和资源单调性。两项资源单调性不可能定理均有 Lean 证明；本文关于人口单调性的结果仅为固定物品数的有限步归约。Kawase、Mahara、Suksompong 和 Sumita（2026，定理 1–3）另行证明：对任意固定整数 k≥1 和人数 n≥3，EFk、帕累托最优性与资源单调性不兼容；对任意固定整数 k≥1，EFk、帕累托最优性与人口单调性不兼容。其正面结论使用可能帕累托最优性，而非实际估值下的帕累托最优性。其三人资源单调性构造在 k=1 时使用七件物品。松弛条件不同，本文不主张优先权、最小性或严格推广。

**Reported checks** · Reverified on pinned Lean 4.36.0: seven core files and one MathEconLib extension, 34 + 2 standard-only axiom reports, all warning-as-error checks passed. Both original verification transcripts reproduced byte-for-byte. Both resource impossibilities are formalized; the population horizon is a paper proof with formalized potential arithmetic only. Exact enumeration and 266,240 menu comparisons passed. The v1.0.1 related-work revision leaves mathematical proofs and Lean files unchanged.

[Source · Chakraborty, Schmidt-Kraepelin and Suksompong, Definition 2.2 and Section 7](https://arxiv.org/pdf/2104.14347#page=28)

[Source · Huang and Teh, related work on upgrade recourse](https://arxiv.org/abs/2610.16943)

[Source · Kawase, Mahara, Suksompong and Sumita, related work (Section 2 and Theorems 1–3: EFk impossibilities and possible PO)](https://arxiv.org/abs/2612.50046v1)

## Sublinear Reordering Buffers for Temporal Approximate EF1

时序近似 EF1 的次线性重排序缓冲区

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/sublinear-buffers-temporal-ef1) · [Record](../data/records/sublinear-buffers-temporal-ef1.json) · [PDF](https://github.com/zianyan233/sublinear-buffers-temporal-ef1/blob/f9446e891eb537738d5febae49d78d346853bacb/paper/general.pdf) · [Tree · 23 Lean](https://github.com/zianyan233/sublinear-buffers-temporal-ef1/tree/f9446e891eb537738d5febae49d78d346853bacb) · [10.5281/zenodo.25133661](https://doi.org/10.5281/zenodo.25133661)

Yuanhongde Wang

Answers the approximate smaller-buffer direction of NeurIPS 2026 §6 for fixed agent counts, pure goods and pure chores. It does not close the separate exact EF1 every-singleton-step gap.

回答 NeurIPS 2026 §6 的近似小缓冲区问题：固定人数，纯商品与纯杂务均适用。不解决单件逐步精确 EF1 的独立缺口。

**Reported checks** · 23 Lean 4.33.1 modules and 120 standard-only probes verify core contracts. The paper assembles the online algorithm. Exact tests for both signs and an independent cold replay passed.

## The RAT-Degree of Envy-Cycle Elimination

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/binary-safe-manipulation-of-envy-cycle-elimination) · [Record](../data/records/binary-safe-manipulation-of-envy-cycle-elimination.json) · [PDF](https://github.com/zianyan233/binary-safe-manipulation-of-envy-cycle-elimination/blob/0bad4bf698267750eb7b3b604176afabac20fa72/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/binary-safe-manipulation-of-envy-cycle-elimination/tree/0bad4bf698267750eb7b3b604176afabac20fa72) · [10.5281/zenodo.25707310](https://doi.org/10.5281/zenodo.25707310)

Yuanhongde Wang

Independent preprint with partial Lean checks.

独立预印本，Lean 仅验证部分引理。

**Reported checks** · Lean checks nine conditional lemmas on source sets, retention, acyclic priority, induction and safe gains. Python enumerates small additive profiles, all legal rotations, all stationary source maps for three agents with three goods, and two-good exceptions. The paper proves the allocation invariants, witness constructions, timing cases and general theorems. The mechanism and full results are not formalized in Lean.

[Source · Eden Hartman, Erel Segal-Halevi and Biaoshuai Tao, ACM EC 2025, extended version, Open Question 5.2, page 11](https://arxiv.org/pdf/2502.18805v3)

## The RAT-degree of maximum Nash welfare cake cutting

最大纳什福利切蛋糕的 RAT 次数

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/mnw-cake-rat-degree) · [Record](../data/records/mnw-cake-rat-degree.json) · [PDF](https://github.com/zianyan233/mnw-cake-rat-degree/blob/a80e5be6da5f88555c9ae4ad0aa8adc70801bca3/paper/main.pdf) · [Tree · 5 Lean](https://github.com/zianyan233/mnw-cake-rat-degree/tree/a80e5be6da5f88555c9ae4ad0aa8adc70801bca3) · [10.5281/zenodo.25554441](https://doi.org/10.5281/zenodo.25554441)

Yuanhongde Wang

Independent preprint on the RAT-degree of maximum Nash welfare cake cutting, with scoped Lean 4 proofs and exact verification.

关于最大纳什福利切蛋糕 RAT 次数的独立预印本，附限定范围的 Lean 4 证明与精确验证。

**Reported checks** · A finite-market core in Lean 4.33.1 with Mathlib derives the no-profit comparison given four market certificates and the exposure conditions. All 37 axiom reports contain only standard axioms. The manuscript supplies the optimality, limiting and strategy interfaces. Exact rational tests cover ties, prices, zero reports and the full-information example.

[Source · EC 2025 · Hartman, Segal-Halevi and Tao, §6, Open Question 6.3](https://arxiv.org/pdf/2502.18805v3#page=18)

## The RAT-degree of volatile priority round robin

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/volatile-priority-round-robin-rat-degree) · [Record](../data/records/volatile-priority-round-robin-rat-degree.json) · [PDF](https://github.com/zianyan233/volatile-priority-round-robin-rat-degree/blob/7304daadf5cbce5b8ce756fe798ce5e6850b9e7a/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/volatile-priority-round-robin-rat-degree/tree/7304daadf5cbce5b8ce756fe798ce5e6850b9e7a) · [10.5281/zenodo.25707240](https://doi.org/10.5281/zenodo.25707240)

Yuanhongde Wang

Independent preprint with partial Lean checks.

独立预印本，Lean 仅验证部分引理。

**Reported checks** · Lean proves the one-extra-good invariant through greedy turns, a survivor lemma and a natural number payoff inequality. Python checks integer drafts for adverse completions, the one-known-agent deviation and the single-good control example on finite grids. The general real-valued bounds, simultaneous realization of orders, safety quantifiers and nonuniqueness proof are on paper, not fully formalized.

[Source · Eden Hartman, Erel Segal-Halevi and Biaoshuai Tao, ACM EC 2025, extended version v3, Open Question 5.17, page 16](https://arxiv.org/pdf/2502.18805v3)

## Tightened Bounds for Online Maximin Share Allocations with Advice

**Lean module · 模块** · [Repository](https://github.com/zianyan233/online-mms-advice-bounds) · [Record](../data/records/online-mms-advice-bounds.json) · [PDF](https://github.com/zianyan233/online-mms-advice-bounds/blob/bb41df55ae8e36dda01b9aedf7a7aca0d874877d/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/online-mms-advice-bounds/tree/bb41df55ae8e36dda01b9aedf7a7aca0d874877d) · [10.5281/zenodo.24963161](https://doi.org/10.5281/zenodo.24963161)

Yuanhongde Wang

Formalizes online arrival trees, `goodsMMS`/`choresMMS`, interval advice, and randomized oblivious allocators: proves deterministic 2-agent goods upper bound $5/8 < 12/19$, oblivious expected full-MMS exact optima ($1$ at $n=2$, $2$ at $n=3$), universal queue-weighted interval bound $(1+(47/17)(n-1)\sqrt{Q})^{-1}$, and sharp chore removal threshold. Exact small-$n$ rational LPs are in `scripts/verify.py`.

从在线到达树、`goodsMMS`/`choresMMS`、区间建议与无知随机分配器出发，证明 2 人确定性上界 $5/8 < 12/19$、无知期望满 MMS 最优值（$n=2$ 为 $1$、$n=3$ 为 $2$）、全维度队列加权区间下界 $(1+(47/17)(n-1)\sqrt{Q})^{-1}$ 与坏物删除精确阈值。小 $n$ 精确有理 LP 在 `scripts/verify.py` 复现。
