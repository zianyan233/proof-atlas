[Proof Atlas](../README.md) · [中文](../README.zh-CN.md) · [CSV](catalog.csv) · [Map](claims.md) · [Topics](README.md)

# Social choice & matching · 社会选择与匹配

20 records · [Evidence labels / 核验口径](../docs/method.md) · DOI links follow the original entries.

## A cumulative-state obstruction to unbiased online apportionment

在线席位分配中累计状态规则的无偏性障碍

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/online-apportionment-obstruction) · [Record](../data/records/online-apportionment-obstruction.json) · [PDF](https://github.com/zianyan233/online-apportionment-obstruction/blob/f26190b7fbad6999876b4c1afb6d63b7ebe0c937/paper/main.pdf) · [Tree · 11 Lean](https://github.com/zianyan233/online-apportionment-obstruction/tree/f26190b7fbad6999876b4c1afb6d63b7ebe0c937) · [10.5281/zenodo.25836120](https://doi.org/10.5281/zenodo.25836120)

Yuanhongde Wang

Under the cumulative-state transition definition, four parties preclude exact ex-ante shares with discrepancy at most 3/2. A fixed family of 536 inputs uses at most nine one-seat, two-positive-share elections; allowing a two-seat opener reduces this to eight. On pair inputs, a rule with persistent edge offsets attains 3/2. No impossibility with unrestricted memory is claimed.

四党在线席位分配中，若每轮的分配概率只依赖轮次、累计票数、累计席位和本轮票数，则逐轮事前无偏与任一路径偏差至多 3/2 席不可兼得。536 个固定输入均不超过九轮，每轮只有两党得票、分配一席。允许首轮分配两席时八轮即可。若可另存记忆，对每轮只有两党得票的情形给出正面构造；不主张一般记忆模型下的不可能性。

**Reported checks** · Lean 4.36.0, mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842. All 11 modules exited 0. The 36 axiom reports use only subsets of propext, Classical.choice and Quot.sound. Lean proves the qualitative impossibility and quantitative expectation estimates under explicit hypotheses. The finite-horizon reduction and the construction with extra memory are paper arguments. All three exact Python checks exited 0. Independent replay of all 11 unmodified original modules on Lean 4.37 with warnings as errors passed, with 36 standard-axiom reports; all three exact Python checks reproduced the archived output byte-for-byte.

[Source · J. Cembrano, J. Correa, S. M. Griesbach and V. Verdugo, Online Proportional Apportionment, SODA 2026, pp. 4846–4860](https://doi.org/10.1137/1.9781611978971.174)

[Source · Public full version arXiv:2510.14752v1, Section 4, printed p. 10, cumulative-state kernel and equation (1)](https://arxiv.org/pdf/2510.14752v1#page=11)

[Source · Section 6, printed p. 18, first future direction on Theorems 1 and 2](https://arxiv.org/pdf/2510.14752v1#page=19)

[Source · Journal version, Mathematical Programming, September 2026](https://doi.org/10.1007/s10107-026-02422-5)

## An 11/8-Approximation and Exact Certificates for Strategyproof Facility Location on a Circle

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/circle-facility-location) · [Record](../data/records/circle-facility-location.json) · [PDF](https://github.com/zianyan233/circle-facility-location/blob/0e5d99daed93eb974e3927a2573b4b2b42668c33/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/circle-facility-location/tree/0e5d99daed93eb974e3927a2573b4b2b42668c33) · [10.5281/zenodo.24922314](https://doi.org/10.5281/zenodo.24922314)

Yuanhongde Wang

Selected algebraic or finite checks only. The general argument is on paper.

局部代数引理或有限实例核验；一般论证依赖纸面证明。

## Constant RAT-Degree Bounds for Stable Matching

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/stable-matching-cycle-rat-bounds) · [Record](../data/records/stable-matching-cycle-rat-bounds.json) · [PDF](https://github.com/zianyan233/stable-matching-cycle-rat-bounds/blob/e5ce15edb5f458574fee6a6a942eed7a220f4f36/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/stable-matching-cycle-rat-bounds/tree/e5ce15edb5f458574fee6a6a942eed7a220f4f36) · [10.5281/zenodo.25707190](https://doi.org/10.5281/zenodo.25707190)

Yuanhongde Wang

Independent preprint with partial Lean checks.

独立预印本，Lean 仅验证部分引理。

**Reported checks** · Lean proves the two possible partners on a local cycle, forcing the first choice by truncation or insertion, and a safe profitable witness from a common reference outcome and two forcing guarantees. Python enumerates partial matchings and completions for fixed cycle lists up to three by four and four by three, checks deferred acceptance, and tests all deviations on complete two by three profiles. The general embedding, knowledge counts, deferred acceptance invariant and small-side classification rely on the paper proof. This is not a full Lean formalization.

[Source · Eden Hartman, Erel Segal-Halevi and Biaoshuai Tao, ACM EC 2025, extended version arXiv:2502.18805v3, Open Question 8.1, page 28](https://arxiv.org/pdf/2502.18805v3)

## Credit Fairness Without Anonymity

不要求匿名性的信用公平

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/credit-fairness-without-anonymity) · [Record](../data/records/credit-fairness-without-anonymity.json) · [PDF](https://github.com/zianyan233/credit-fairness-without-anonymity/blob/f4d2517a81116a58f352f9af61a053566c8c4d7c/paper/credit.pdf) · [Tree · 7 Lean](https://github.com/zianyan233/credit-fairness-without-anonymity/tree/f4d2517a81116a58f352f9af61a053566c8c4d7c) · [10.5281/zenodo.25132526](https://doi.org/10.5281/zenodo.25132526)

Yuanhongde Wang

Answers the anonymity question in IJCAI 2026 §4.2. Every online Pareto-efficient credit-fair rule for three agents admits a beneficial unilateral deviation; the gain grows linearly in the horizon.

回答 IJCAI 2026 §4.2：对三人，满足帕累托效率与信用公平的在线机制即使不匿名，也可被单方操纵，且获益随轮数线性增长。

**Reported checks** · Seven Lean 4.33.1 modules with 37 standard-only axiom probes, exact real arithmetic checks, and independent cold replay.

## Exact Four-Candidate and Fixed-Electorate Distortion in Online Voting

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/online-voting-distortion) · [Record](../data/records/online-voting-distortion.json) · [PDF](https://github.com/zianyan233/online-voting-distortion/blob/b662c732ba7396e605502cd7d852dbaa9c3d5875/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/online-voting-distortion/tree/b662c732ba7396e605502cd7d852dbaa9c3d5875) · [10.5281/zenodo.24927843](https://doi.org/10.5281/zenodo.24927843)

Yuanhongde Wang

Selected algebraic or finite checks only. The general argument is on paper.

局部代数引理或有限实例核验；一般论证依赖纸面证明。

## Exact RAT-Degrees of Nine Condorcet Voting Rules

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/exact-rat-degrees-condorcet-voting) · [Record](../data/records/exact-rat-degrees-condorcet-voting.json) · [PDF](https://github.com/zianyan233/exact-rat-degrees-condorcet-voting/blob/7a7261c1230fa20928c132a22482cbb8e6e0c4ca/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/exact-rat-degrees-condorcet-voting/tree/7a7261c1230fa20928c132a22482cbb8e6e0c4ca) · [10.5281/zenodo.25707457](https://doi.org/10.5281/zenodo.25707457)

Yuanhongde Wang

Independent preprint with partial Lean checks.

独立预印本，Lean 仅验证部分引理。

**Reported checks** · Lean proves the two-completion margin comparison under first-difference and residual matrix hypotheses, count identities and conditional safety implications. Python checks all smaller knowledge sizes for three candidates with two to seven voters and all witness completions there and for four candidates with two to five voters. Profile construction, the nine rule-specific arguments and the general tournament theorem rely on the paper proofs.

[Source · Eden Hartman, Erel Segal-Halevi and Biaoshuai Tao, ACM EC 2025, extended version v3, Open Question 7.2, page 22](https://arxiv.org/pdf/2502.18805v3)

## Finding Pareto Partitions with Large Ties

含大并列偏好的联盟帕累托分组

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/hedonic-pareto-large-ties) · [Record](../data/records/hedonic-pareto-large-ties.json) · [PDF](https://github.com/zianyan233/hedonic-pareto-large-ties/blob/e1ca1f4bf5f9c7623e21a057cb602155ef15dfab/paper/main.pdf) · [Tree · 15 Lean](https://github.com/zianyan233/hedonic-pareto-large-ties/tree/e1ca1f4bf5f9c7623e21a057cb602155ef15dfab) · [10.5281/zenodo.25136822](https://doi.org/10.5281/zenodo.25136822)

Yuanhongde Wang

Pareto-optimal individually rational coalition partitions can be constructed in 2^k polynomial time when k exceptional agents and coalitions cover all ties of size ≥3. This answers the three indifference parameters in IJCAI 2026 article 5, Section 4. Width-three hardness is a credited consequence of earlier work.

回答 IJCAI 2026 第 5 篇 §4 的三个无差别偏好参数：标记少量例外代理和联盟即可固定参数求解帕累托最优分组；并列宽度三的困难性注明已有出处。

**Reported checks** · 14 Lean 4.33.1 modules and 84 standard-only reports verify prefix feasibility, exact counting and Pareto optimality. Independent clean Lean and exact Python replay passed; computation and source hardness are justified in the paper.

## How many item counts certify bundle choice? Another proof of transitive rationalizability

物品联合计数能否检验组合选择？传递可理性化的另一证明

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/jet-bundle-counts-interaction-degree) · [Record](../data/records/jet-bundle-counts-interaction-degree.json) · [PDF](https://github.com/zianyan233/jet-bundle-counts-interaction-degree/blob/a030f175e802a2485a448dc97516096d42cf710c/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/jet-bundle-counts-interaction-degree/tree/a030f175e802a2485a448dc97516096d42cf710c) · [10.5281/zenodo.25753820](https://doi.org/10.5281/zenodo.25753820)

Yuanhongde Wang

Another proof for the known [Alva question, author p. 3](https://samsonalva.com/WARP.pdf#page=3), not a first solution. For single-valued choice on every subset of any nonempty item set, unique-greatest transitive rationalization is equivalent to this test for every finite list of menus and every integer k ≥ 0: if fewer than 2^k distinct bundles win, any feasible replacements preserving joint counts through order k must leave each row unchanged. Unlike [jet-private-bundles-crown-width](https://github.com/zianyan233/jet-private-bundles-crown-width), the proof uses signed frequencies and binary marginal support. For n,D ≥ 1, among transitively rationalizable rules on n items with at most D different winning bundles, the sharp worst-case interaction degree is min(n, 1 + floor(log₂ D)).

对已知的 [Alva 问题，作者稿第3页](https://samsonalva.com/WARP.pdf#page=3) 给出另一证明，并非首解。任意非空物品集的所有子菜单上，单值选择具有唯一最大元意义下的传递理性化，当且仅当对每个整数 k≥0 和任何有限记录，若不同赢家少于 2^k 种，保持至 k 阶物品联合计数的逐行可行替换必不改变任何行。区别于 [jet-private-bundles-crown-width](https://github.com/zianyan233/jet-private-bundles-crown-width)，本稿使用带符号频数与二元边际支撑。对 n,D≥1，在 n 项、至多 D 种赢家的传递可理性化规则中，最坏情形所需交互次数恰为 min(n, 1 + floor(log₂ D))。

**Reported checks** · Lean 4.36.0, Std only, eight axiom reports. Theorem 1 in both directions for arbitrary item types, integer recovery, and reflexivity and antisymmetry of the constructed relation. Real weights, linear extension and the sharp interaction degree (Theorem 3) are paper arguments. Independent exact checks on three-item rules and 36 parity examples. TeX is built separately.

[Source · Samson Alva · Journal of Economic Theory 173 (2018), 320–333](https://doi.org/10.1016/j.jet.2017.11.007)

[Source · Alva, author version p. 3, unnumbered question before Related Literature; model pp. 5 and 7](https://samsonalva.com/WARP.pdf#page=3)

[Source · Yi-You Yang · Rationalizable choice functions · Games and Economic Behavior 123 (2020), 120–126](https://doi.org/10.1016/j.geb.2020.07.003)

[Source · Same question, different proof · jet-private-bundles-crown-width](https://github.com/zianyan233/jet-private-bundles-crown-width)

[Source · Thomas Kahle · Neighborliness of Marginal Polytopes, Lemma 9](https://arxiv.org/pdf/0809.0786#page=4)

[Source · Gonczarowski, Kominers &amp; Shorrer · Theoretical Economics 20 (2025), §3, Theorem 3](https://doi.org/10.3982/TE5878)

[Source · Kahle · Erratum to Neighborliness of marginal polytopes (2012)](https://doi.org/10.1007/s13366-011-0020-3)

## Identifying Voting Winners from Improvement Feedback

改进反馈下的选举胜者识别

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/identifying-improvement-voting) · [Record](../data/records/identifying-improvement-voting.json) · [PDF](https://github.com/zianyan233/identifying-improvement-voting/blob/a3365a66a336b4cddcd25be916e891338d081cab/paper/main.pdf) · [Tree · 13 Lean](https://github.com/zianyan233/identifying-improvement-voting/tree/a3365a66a336b4cddcd25be916e891338d081cab) · [10.5281/zenodo.25155142](https://doi.org/10.5281/zenodo.25155142)

Yuanhongde Wang

[Micha–Varsamis, ICML 2025, §7 first question.](https://raw.githubusercontent.com/mlresearch/v267/main/assets/micha25a/micha25a.pdf#page=9) For the exact, fixed known-kernel experiment, classifies positional and strict Condorcet winner identification. Some admissible bandwidth-t kernel preserves Borda exactly iff m≤4t−1 (m≥3).

[Micha–Varsamis，ICML 2025，§7 第一问。](https://raw.githubusercontent.com/mlresearch/v267/main/assets/micha25a/micha25a.pdf#page=9) 给定固定已知反馈核和精确反馈，刻画位置计分与严格 Condorcet 胜者的可识别性；当 m≥3 时，存在能恢复 Borda 的带宽 t 核，当且仅当 m≤4t−1。

**Reported checks** · Lean 4 checks the identifiability theorems in the abstract ballot model and the bandwidth threshold in rank coordinates. The interface and finite-electorate interpretation are described in the manuscript.

[Source · Micha–Varsamis, ICML 2025, §7 first question (p. 9)](https://raw.githubusercontent.com/mlresearch/v267/main/assets/micha25a/micha25a.pdf#page=9)

[Source · Source paper in PMLR](https://proceedings.mlr.press/v267/micha25a.html)

## Participation and maximal RAT-degree in single-winner voting

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/consent-voting-participation-maximal-rat-degree) · [Record](../data/records/consent-voting-participation-maximal-rat-degree.json) · [PDF](https://github.com/zianyan233/consent-voting-participation-maximal-rat-degree/blob/a4e6b7a5de9b27211d36e7381d0a50e712cfb568/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/consent-voting-participation-maximal-rat-degree/tree/a4e6b7a5de9b27211d36e7381d0a50e712cfb568) · [10.5281/zenodo.25707183](https://doi.org/10.5281/zenodo.25707183)

Yuanhongde Wang

Independent preprint with partial Lean checks.

独立预印本，Lean 仅验证部分引理。

**Reported checks** · Lean checks the chair incentive bound, veto implication, entry with an existing electorate, isolation of a ballot, conditional reversal of a gain and the threshold arithmetic. Python exhausts profiles for both rules with three candidates and two to six voters and for the chair rule with four candidates and two to four voters. It checks participation and tests deviations with one hidden ballot up to symmetry. Profile assembly, exact degree, anonymous rule and maximality for onto non-dictatorial rules rely on paper proofs.

[Source · Eden Hartman, Erel Segal-Halevi and Biaoshuai Tao, ACM EC 2025, extended version arXiv 2502.18805v3, Open Question 7.1 on page 22](https://arxiv.org/pdf/2502.18805v3)

## PDF

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/typed-smti-bottom-exception-hardness) · [Record](../data/records/typed-smti-bottom-exception-hardness.json) · [PDF](https://github.com/zianyan233/typed-smti-bottom-exception-hardness/blob/1a64a6e55812724f24c6758a85fb447665fde9c9/paper/main.pdf) · [Tree · 10 Lean](https://github.com/zianyan233/typed-smti-bottom-exception-hardness/tree/1a64a6e55812724f24c6758a85fb447665fde9c9) · [10.5281/zenodo.25122947](https://doi.org/10.5281/zenodo.25122947)

Yuanhongde Wang

Addresses the bottom-of-list branch of Dagstuhl 25342 §4.6. A verified reduction proves W[1]-hardness in the total number of types, even with women-only demotions. This is not a classification of other exception models.

解决 Dagstuhl 25342 §4.6 的末位例外分支：即使只有女方可把至多一名原本可接受的对象降至末位，按两侧类型总数参数化仍是 W[1]-hard。未分类其他例外模型。

## Private bundles on incomparable menus: Another proof of transitive rationalizability and the size of a refutation

不可比菜单中的私有束：传递理性化的另一证明与反证规模

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/jet-private-bundles-crown-width) · [Record](../data/records/jet-private-bundles-crown-width.json) · [PDF](https://github.com/zianyan233/jet-private-bundles-crown-width/blob/0d65a6e8c9d45296789fd21665551e29e5be3e3e/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/jet-private-bundles-crown-width/tree/0d65a6e8c9d45296789fd21665551e29e5be3e3e) · [10.5281/zenodo.25742192](https://doi.org/10.5281/zenodo.25742192)

Yuanhongde Wang

[Alva, author version, p. 3](https://samsonalva.com/WARP.pdf#page=3). Alternative proof of a known rationalizability result, not a first solution. For arbitrary item sets, contraction and privacy on finite menu antichains characterize transitive greatest-bundle choice. Under contraction and at most one rejection per menu, the worst minimum refutation size equals the longest adjacent-level crown half-length and reaches 2^(n-O(log n)).

[Alva 作者稿第 3 页](https://samsonalva.com/WARP.pdf#page=3)。已知理性化结论的另一证明，非首次解题。任意物品集上，拒绝项无关性与有限菜单反链私有性等价于传递关系下的唯一最优束选择。在拒绝项无关且每行至多拒一件时，最坏最短反证规模等于相邻层最长诱导冠的半长，可达 2^(n-O(log n))。

**Reported checks** · Lean 4.36.0 and Mathlib v4.36.0, one standalone module with 12 axiom checks. Covers the equivalence, thin permutation test, and abstract crown feasibility, consistency, failure and repair. The single-orbit refinement, cardinal reduction, Gray construction, asymptotic estimate and query bound are paper proofs. Separate Python checks cover all three-item rules and base dimensions 3 through 13.

[Source · Samson Alva, Journal of Economic Theory 173 (2018), 320–333, unnumbered question, author PDF p. 3](https://samsonalva.com/WARP.pdf#page=3)

[Source · Alva, WARP and combinatorial choice](https://doi.org/10.1016/j.jet.2017.11.007)

[Source · Yi-You Yang, Games and Economic Behavior 123 (2020), 120–126, Theorems 1 and 3](https://doi.org/10.1016/j.geb.2020.07.003)

[Source · Gonczarowski, Kominers and Shorrer, Theoretical Economics 20 (2025), 511–542, §3](https://doi.org/10.3982/TE5878)

## Sharp Query Complexity and Voter-Supported Regret in the Hotelling-Downs Model

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/hotelling-downs-query-complexity) · [Record](../data/records/hotelling-downs-query-complexity.json) · [PDF](https://github.com/zianyan233/hotelling-downs-query-complexity/blob/151e55bcd52f9346de31ca4d47f3078aea99f6e7/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/hotelling-downs-query-complexity/tree/151e55bcd52f9346de31ca4d47f3078aea99f6e7) · [10.5281/zenodo.24940187](https://doi.org/10.5281/zenodo.24940187)

Yuanhongde Wang

Selected algebraic or finite checks only. The general argument is on paper.

局部代数引理或有限实例核验；一般论证依赖纸面证明。

## The Complexity of Borda Policy Aggregation

Borda 策略聚合的复杂度

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/borda-policy-aggregation) · [Record](../data/records/borda-policy-aggregation.json) · [PDF](https://github.com/zianyan233/borda-policy-aggregation/blob/ed2a0f50967a34f94a001a45069f7dc14f6df213/paper/main.pdf) · [Tree · 5 Lean](https://github.com/zianyan233/borda-policy-aggregation/tree/ed2a0f50967a34f94a001a45069f7dc14f6df213) · [10.5281/zenodo.25153933](https://doi.org/10.5281/zenodo.25153933)

Yuanhongde Wang

Answers the exact maximization question in [Alamdari–Ebadian–Procaccia, NeurIPS 2024, §6, footnote 5](https://proceedings.neurips.cc/paper_files/paper/2024/file/7e670825a578392891ad40e93931b1e3-Paper-Conference.pdf#page=8): maximum Borda score is NP-hard even with two actions and uniform transitions. Lean checks the algebraic core.

解答 [Alamdari–Ebadian–Procaccia，NeurIPS 2024，§6 脚注 5](https://proceedings.neurips.cc/paper_files/paper/2024/file/7e670825a578392891ad40e93931b1e3-Paper-Conference.pdf#page=8)：即使只有两个动作且转移均匀，精确最大化 Borda 评分仍是 NP-hard。Lean 核对归约的代数核心。

**Reported checks** · Lean 4 checks the algebraic core, including the rank identities and cut threshold. Exact Python checks complement, but do not replace, the continuous-distribution and complexity arguments in the manuscript.

[Source · Alamdari–Ebadian–Procaccia, Policy Aggregation (NeurIPS 2024), §6 p. 8, footnote 5](https://proceedings.neurips.cc/paper_files/paper/2024/file/7e670825a578392891ad40e93931b1e3-Paper-Conference.pdf#page=8)

## The Exact Quota Threshold for Proportionally Fair Clustering

比例公平聚类的精确配额阈值

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/ac-pfc-quota-threshold) · [Record](../data/records/ac-pfc-quota-threshold.json) · [PDF](https://github.com/zianyan233/ac-pfc-quota-threshold/blob/720c359249baddc525dac90942528874e8bbda1c/paper/main.pdf) · [Tree · 2 Lean](https://github.com/zianyan233/ac-pfc-quota-threshold/tree/720c359249baddc525dac90942528874e8bbda1c) · [10.5281/zenodo.25222842](https://doi.org/10.5281/zenodo.25222842)

Yuanhongde Wang

[AAMAS 2026 · Kalayci–Kempe, §5, p. 789](https://ifaamas.org/Proceedings/aamas2026/pdfs/VKHN5660.pdf#page=8). The approximate core gives no finite PFC approximation for a coalition-size multiplier strictly between one and two. At fixed sizes the two rounded quotas characterize the existence of a finite guarantee.

[AAMAS 2026 · Kalayci–Kempe, §5, p. 789](https://ifaamas.org/Proceedings/aamas2026/pdfs/VKHN5660.pdf#page=8). 联盟规模乘子介于 1 和 2 时，近似核心不能保证任意有限的比例公平聚类因子；固定规模时，两种向上取整的配额相同当且仅当存在有限保证。

**Reported checks** · Lean 4.33.1 checks the finite quota, separation and sharpness theorems. The extension from co-located sharpness witnesses to distinct points is a paper proof.

[Source · AAMAS 2026 · Kalayci–Kempe, §5, p. 789](https://ifaamas.org/Proceedings/aamas2026/pdfs/VKHN5660.pdf#page=8)

## The welfare threshold for approximate stability in two-sided matching

近似稳定匹配的福利优化阈值

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/alpha-stable-welfare-threshold) · [Record](../data/records/alpha-stable-welfare-threshold.json) · [PDF](https://github.com/zianyan233/alpha-stable-welfare-threshold/blob/fdcccfacc5f349b68782a5f6681130155d11e492/paper/main.pdf) · [Tree · 11 Lean](https://github.com/zianyan233/alpha-stable-welfare-threshold/tree/fdcccfacc5f349b68782a5f6681130155d11e492) · [10.5281/zenodo.25135865](https://doi.org/10.5281/zenodo.25135865)

Yuanhongde Wang

For fixed rational parameters above the IJCAI 2026 welfare threshold and below ordinary stability, exact welfare decision is strongly NP-complete and optimization is APX-complete, even with strict complete preferences. No claim of an optimal approximation constant.

回答 IJCAI 2026 第 379 篇 §6 的固定参数福利复杂度问题：阈值判定强 NP 完全，优化 APX 完全，完整严格偏好下仍成立。不主张最优近似常数。

**Reported checks** · 11 Lean 4.33.1 modules and 34 standard-only probes verify the rational matching reduction. Independent clean replay and three exact scripts passed; the complexity translation and fixed-parameter scaling are explained in the manuscript.

## Two orders for auditing the core in non-centroid clustering

非质心聚类的两种顺序核心审计法

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/noncentroid-core-auditing) · [Record](../data/records/noncentroid-core-auditing.json) · [PDF](https://github.com/zianyan233/noncentroid-core-auditing/blob/b7a11c56a620c89e587f65522408e3ba9532b864/paper/main.pdf) · [Tree · 4 Lean](https://github.com/zianyan233/noncentroid-core-auditing/tree/b7a11c56a620c89e587f65522408e3ba9532b864) · [10.5281/zenodo.25151803](https://doi.org/10.5281/zenodo.25151803)

Yuanhongde Wang

Answers [Caragiannis–Micha–Shah, NeurIPS 2024, Open Question 5](https://proceedings.neurips.cc/paper_files/paper/2024/file/220cbc7435d6a56205c87d73d15d9eda-Paper-Conference.pdf#page=9): for a given partition in a metric space, audits the best core factor within 3 for mean loss and 2 for maximum loss; not a construction of the partition.

解答 [Caragiannis–Micha–Shah，NeurIPS 2024 开放问题 5](https://proceedings.neurips.cc/paper_files/paper/2024/file/220cbc7435d6a56205c87d73d15d9eda-Paper-Conference.pdf#page=9)：给定划分，度量损失下分别以 3 倍、2 倍近似审计平均和最大损失的核心参数，不构造初始划分。

**Reported checks** · Lean 4 checks the mathematical scan for given metric partitions. The executable heap and running-time analysis are separate. This work does not construct a partition.

[Source · Caragiannis–Micha–Shah, NeurIPS 2024, Open Question 5 (p. 9)](https://proceedings.neurips.cc/paper_files/paper/2024/file/220cbc7435d6a56205c87d73d15d9eda-Paper-Conference.pdf#page=9)

## Unrestricted Randomized Bounds for Euclidean Facility Location under $L_p$ Social Cost

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/euclidean-lp-facility-location) · [Record](../data/records/euclidean-lp-facility-location.json) · [PDF](https://github.com/zianyan233/euclidean-lp-facility-location/blob/698de64b56f9a4eceeb704355924aa1e1bb9fd9d/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/euclidean-lp-facility-location/tree/698de64b56f9a4eceeb704355924aa1e1bb9fd9d) · [10.5281/zenodo.24922330](https://doi.org/10.5281/zenodo.24922330)

Yuanhongde Wang

Selected algebraic or finite checks only. The general argument is on paper.

局部代数引理或有限实例核验；一般论证依赖纸面证明。

## When Fair Greedy Capture Has Higher Distortion than Uniform Sortition

公平贪心捕获法的失真何时高于均匀抽签

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/sortition-fair-greedy-distortion-separation) · [Record](../data/records/sortition-fair-greedy-distortion-separation.json) · [PDF](https://github.com/zianyan233/sortition-fair-greedy-distortion-separation/blob/98c7aecf4cdcf0eea27af62e4efe3830922059d5/paper/main.pdf) · [Tree · 3 Lean](https://github.com/zianyan233/sortition-fair-greedy-distortion-separation/tree/98c7aecf4cdcf0eea27af62e4efe3830922059d5) · [10.5281/zenodo.25265346](https://doi.org/10.5281/zenodo.25265346)

Yuanhongde Wang

[ICML 2024 · Ioannis Caragiannis, Evi Micha and Jannik Peters, §8, p. 9, ex-ante comparison](https://raw.githubusercontent.com/mlresearch/v235/main/assets/caragiannis24a/caragiannis24a.pdf#page=9). Separates the methods for 6 agents, 3 seats and 9 alternatives. Lean checks the witness and a uniform bound of 1919/960; the sharper 126/65 is proved on paper.

[ICML 2024 · Ioannis Caragiannis, Evi Micha and Jannik Peters, §8, p. 9, ex-ante comparison](https://raw.githubusercontent.com/mlresearch/v235/main/assets/caragiannis24a/caragiannis24a.pdf#page=9). 用 6 人、3 席、9 选项的实例分离两种方法。Lean 核验见证与均匀抽签上界 1919/960；更强的 126/65 见正文。

**Reported checks** · Lean 4.33.1 checks the 6/3/9 witness, all eligible panels and a separating uniform ceiling of 1919/960. The sharper 126/65 and general thresholds are proved on paper.

[Source · ICML 2024 · Ioannis Caragiannis, Evi Micha and Jannik Peters, §8, p. 9, ex-ante comparison](https://raw.githubusercontent.com/mlresearch/v235/main/assets/caragiannis24a/caragiannis24a.pdf#page=9)

## Which utilities implement quotas and reserves? Indispensable comparisons and sharp marginal rewards

哪些效用实现配额与预留规则？不可删的比较与精确边际奖励

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/ec-quota-reserve-cutoffs) · [Record](../data/records/ec-quota-reserve-cutoffs.json) · [PDF](https://github.com/zianyan233/ec-quota-reserve-cutoffs/blob/b0de9691b87e803bc09d916502e25e550625c212/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/ec-quota-reserve-cutoffs/tree/b0de9691b87e803bc09d916502e25e550625c212) · [10.5281/zenodo.25741911](https://doi.org/10.5281/zenodo.25741911)

Yuanhongde Wang

[Yokote et al., EC 2025, full version §5, p. 23](https://arxiv.org/pdf/2303.00892v2#page=23). For the cited deterministic type ceilings and reserves-first rules, including their combination, the paper characterizes all real-valued rationalizers on all menus, gives an irredundant comparison system, recovers compatible priorities and provides sharp cutoffs for signed protected-seat rewards. Existence was known. Strict common priority and disjoint types; not a characterization of multivalued choice.

[Yokote 等，EC 2025 作者稿 §5 第23页](https://arxiv.org/pdf/2303.00892v2#page=23) 点名的确定性按类上限和预留优先规则及其组合。全菜单上刻画所有实值理性化效用，给出不可删比较、相容优先序识别及可正可负的保护席位奖励阈值。存在性已有结果。共同严格优先序、类型分割；不主张刻画多值对应。

**Reported checks** · Lean 4.36.0, one module, nine standard-axiom checks. The path-independent comparison equivalence, single-test tie witnesses, insertion-table reduction and outside-count lemma are formalized. The policy specialization, order-statistic proof, comparison count and priority graph argument are on paper. Exact small-instance regressions and cached Tectonic build passed.

[Source · ACM EC 2025, p. 1019 · Yokote, Hafalir, Kojima and Yenmez](https://doi.org/10.1145/3736252.3742661)

[Source · Full version, §5, p. 23 (unnumbered question); rationalization on p. 10](https://arxiv.org/pdf/2303.00892v2#page=23)

[Source · Bando, Imamura and Kawase, ACM EC 2025, p. 4 · full version pp. 24–25](https://arxiv.org/pdf/2502.09265#page=24)
