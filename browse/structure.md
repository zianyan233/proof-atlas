[Proof Atlas](../README.md) · [中文](../README.zh-CN.md) · [CSV](catalog.csv) · [Map](claims.md) · [Topics](README.md)

# Algebra, geometry & combinatorics · 代数、几何与组合数学

56 records · [Evidence labels / 核验口径](../docs/method.md) · DOI links follow the original entries.

## A bijective proof for marked permutation factorizations

带指定交集的置换分解双射

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/supported-permutation-bijection) · [Record](../data/records/supported-permutation-bijection.json) · [PDF](https://github.com/zianyan233/supported-permutation-bijection/blob/0357604ad1bb96b7ed7a5673d11599f28a9d3e60/paper/main.pdf) · [Tree · 16 Lean](https://github.com/zianyan233/supported-permutation-bijection/tree/0357604ad1bb96b7ed7a5673d11599f28a9d3e60) · [10.5281/zenodo.25151743](https://doi.org/10.5281/zenodo.25151743)

Yuanhongde Wang

Answers [Karp–Purbhoo, Problem 5.24](https://arxiv.org/pdf/2309.04645v2#page=67) ([JAMS, in press](https://doi.org/10.1090/jams/1087)) by swapping the two prescribed cycle types while preserving the product, full union and specified intersection. No efficiency claim.

解答 [Karp–Purbhoo 问题 5.24](https://arxiv.org/pdf/2309.04645v2#page=67)（[JAMS 待刊](https://doi.org/10.1090/jams/1087)）：交换两因子的指定循环型，保持乘积、支撑并集与指定交集；不主张高效。

**Reported checks** · The Lean 4 theorem checks the equivalence of the marked factorization sets. The reference map and its full-fiber search are separate; the claim does not require an efficient algorithm.

[Source · Karp–Purbhoo, Problem 5.24 (arXiv v2, p. 67)](https://arxiv.org/pdf/2309.04645v2#page=67)

[Source · Source article: Journal of the American Mathematical Society, in press](https://doi.org/10.1090/jams/1087)

## A cubic saddle at the 77-point M22 code

77 点 M22 球面码的三阶鞍点

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/m22-cubic-saddle) · [Record](../data/records/m22-cubic-saddle.json) · [PDF](https://github.com/zianyan233/m22-cubic-saddle/blob/017868b02aaef207d1da72dc6c76e632288d2b98/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/m22-cubic-saddle/tree/017868b02aaef207d1da72dc6c76e632288d2b98) · [10.5281/zenodo.25741925](https://doi.org/10.5281/zenodo.25741925)

Yuanhongde Wang

[Cohn–Kumar, JAMS 20 (2007), p. 107](https://arxiv.org/pdf/math/0607446#page=9). Another proof of the known negative answer for the 77-point Higman–Sims kissing configuration. For the cubic potential (4−r)³ in squared distance, the Hessian is positive semidefinite with nullity 385 modulo rotations, yet each negative-inner-product edge yields third-order descent. A separate rational code gives a global witness. Unlike the logarithmic comparison in [Cohn–de Laat–Leijenhorst, §1.4](https://arxiv.org/pdf/2403.16874v2#page=9), the local proof uses an extremal projection in edge space. No claim about the 105- or 336-point cases.

[Cohn–Kumar，JAMS 20 (2007)，第107页](https://arxiv.org/pdf/math/0607446#page=9)。Higman–Sims 码的 77 点接触层不具普适最优性，本文为已知否定结论的另一证明。平方弦距势 (4−r)³ 的 Hessian 半正定，除去旋转后核维数为 385，但每条负内积边都给出三阶下降。与 [Cohn–de Laat–Leijenhorst §1.4](https://arxiv.org/pdf/2403.16874v2#page=9) 的对数能比较不同，局部证明用边空间极值投影。另有有理坐标全局反例。不涉及 105 或 336 点情形。

**Reported checks** · Lean 4.36.0 and Mathlib, 13 axiom reports. M22.answer proves the rational energy counterexample for every unit configuration with the given two-shell profile, including complete monotonicity and distinctness. The profile identification uses published data. Only scalar steps of the local saddle proof are formalized. Run sh verify.sh with compiled dependencies on LEAN_PATH.

[Source · Cohn and Kumar · JAMS 20 (2007), 99–148, §1 p. 107, unnumbered 77-point question](https://arxiv.org/pdf/math/0607446#page=9)

[Source · Cohn and Kumar · original publication](https://doi.org/10.1090/S0894-0347-06-00546-7)

[Source · Cohn, de Laat and Leijenhorst · known negative answer, §1.4 p. 9](https://arxiv.org/pdf/2403.16874v2#page=9)

[Source · Bajnok · Constructions of spherical 3-designs](https://arxiv.org/abs/2404.15544)

## A cubic tiling that is not weakly periodic

一个非弱周期的立方体铺砌

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/greenfeld-tao-non-weakly-periodic-tiling) · [Record](../data/records/greenfeld-tao-non-weakly-periodic-tiling.json) · [PDF](https://github.com/zianyan233/greenfeld-tao-non-weakly-periodic-tiling/blob/b6b4a4a72fb440413c026d3bf437187229c71849/paper/main.pdf) · [Tree · 2 Lean](https://github.com/zianyan233/greenfeld-tao-non-weakly-periodic-tiling/tree/b6b4a4a72fb440413c026d3bf437187229c71849) · [10.5281/zenodo.25224782](https://doi.org/10.5281/zenodo.25224782)

Yuanhongde Wang

[Annals of Mathematics 2024 · Greenfeld and Tao, §10.5, Question 10.7](https://arxiv.org/pdf/2211.15847v3#page=48). A level-one cube tiling can fail to be weakly periodic. Lean verifies the dimension-three existence theorem; the extension to higher dimensions is proved in the paper. The same tile admits fully periodic tilings.

[Annals of Mathematics 2024 · Greenfeld and Tao, §10.5, Question 10.7](https://arxiv.org/pdf/2211.15847v3#page=48). 单位重数的立方体铺砌可以不是弱周期的；Lean 核验三维存在性，高维推广见论文。同一砖块也有完全周期的铺砌。

**Reported checks** · Lean 4.33.1 checks the dimension-three existence theorem with six standard-axiom probes. The all-dimensions extension is a paper proof; Python replays finite consistency checks.

[Source · Annals of Mathematics 2024 · Greenfeld and Tao, §10.5, Question 10.7](https://arxiv.org/pdf/2211.15847v3#page=48)

## A finite certificate for randomized star search

随机星形搜索最优性的有限证书异证

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/soda-smartcow-finite-repairs) · [Record](../data/records/soda-smartcow-finite-repairs.json) · [PDF](https://github.com/zianyan233/soda-smartcow-finite-repairs/blob/372e6ae410234d7368f479ec5ae3889ffdf129de/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/soda-smartcow-finite-repairs/tree/372e6ae410234d7368f479ec5ae3889ffdf129de) · [10.5281/zenodo.25835564](https://doi.org/10.5281/zenodo.25835564)

Yuanhongde Wang

An alternative proof of the known answer to [Kao–Reif–Tate, SODA 1993, Conjecture 4.1, p. 446](https://srtate.github.io/publications/1993-CowPath-SODA.pdf#page=6), proved in general by [Kao–Ma–Sipser–Yin, Theorem 3.3](https://arxiv.org/pdf/cs/0101028#page=9). For each integer w≥2, one searcher starts at the common origin and receives no feedback before detection. With arbitrary randomization, the least C allowing a single finite A with E T_j(d)≤Cd+A for all fixed rays j and distances d>0 is 1+(2/w) min_{r>1}(1+…+r^{w−1})/log r, attained by SmartCow. Temporary register overwrites allow exchange, deletion or promotion on a finite grid instead of an infinite optimizer and an advance test. Separately, for a uniform ray and independent distance of density proportional to h^(−α) on [1,D], α>0 and D>1, the minimum of E[T/h] is attained by a finite schedule and every reduced deterministic minimizer is cyclic. Compare [Ma–Yin, §7 Discussion, p. 9](https://arxiv.org/pdf/2610.10253#page=9). No priority claim.

[Kao–Reif–Tate，SODA 1993，第 446 页猜想 4.1](https://srtate.github.io/publications/1993-CowPath-SODA.pdf#page=6) 已知答案的另一证明。一般解见 [Kao–Ma–Sipser–Yin，定理 3.3](https://arxiv.org/pdf/cs/0101028#page=9)。对每个整数 w≥2，单人自共端点出发，发现前无反馈，允许任意随机化。对所有预先固定的射线 j 和距离 d>0，以同一有限常数 A 满足 E T_j(d)≤Cd+A 的最小 C 为 1+(2/w) min_{r>1}(1+…+r^{w−1})/log r，由 SmartCow 达到。用临时覆写和有限网格上的交换、删除或提升，替代无限最优解及推进倍数检验。另证射线均匀、独立距离在 [1,D] 上密度正比于 h^(−α)（α>0，D>1）时，E[T/h] 的最小值由有限扫描取得，且每个约化确定性最优扫描均循环。对照 [Ma–Yin，第 9 页 §7 Discussion](https://arxiv.org/pdf/2610.10253#page=9)。不主张首次。

**Reported checks** · Lean 4.36.0 with compiled Mathlib. With LEAN_PATH set and nonempty, sh verify.sh uses lean on PATH; otherwise it uses lake env lean. It then runs python3 check.py. The first branch was tested: 17 standard-axiom reports and exact rational regressions. TeX is built separately. Star.sortFamily assumes a nonempty finite family with Repairs closure. Star.existsRoot proves existence; Star.uniformCertificate gives one minimizing ratio for all competing coefficients admitting the finite grid witnesses. Repair comparisons, the strict gap, lag sums, phase integral and coefficient extraction are checked. Trajectories, expectations, witness construction, register closure, cyclic assignment, phase law, uniqueness, complexity and the full bounded-prior theorem remain on paper. Original pinned 4.36 source preserved. Literal 4.37 strict replay reports four deprecation warnings as errors; all 17 axiom reports are standard. An isolated fixture renaming only these four lemma identifiers, with identical theorem statements, passes strict 4.37 and all 17 standard-only axiom reports.

[Source · Kao, Reif and Tate · SODA 1993, 441–447, Conjecture 4.1](https://srtate.github.io/publications/1993-CowPath-SODA.pdf#page=6)

[Source · Duke · SODA proceedings record](https://scholars.duke.edu/publication/795361)

[Source · Kao, Reif and Tate · Information and Computation 131 (1996), 63–79](https://srtate.github.io/publications/1996-CowPath.pdf)

[Source · Kao, Ma, Sipser and Yin · SODA 1994, 372–381; Journal of Algorithms 29 (1998), 142–164 · arXiv numbering: Fact 4 and Thms 3.3–3.4](https://arxiv.org/pdf/cs/0101028#page=9)

[Source · Ma and Yin · On the Cyclic Assumption of the Cow-Path Search Algorithm, arXiv:2610.10253v1 · Propositions 1–3, §6 (unbounded prior), Appendix A](https://arxiv.org/pdf/2610.10253)

[Source · Ma and Yin · p. 9, §7 Discussion: bounded truncation question and the cyclic assumption in Schuierer’s argument](https://arxiv.org/pdf/2610.10253#page=9)

[Source · Schuierer · Freiburg TR 111, abstract on bounded distances](https://tr.informatik.uni-freiburg.de/1998/Report111/index.html)

[Source · Kao and Littman · Algorithms for Informed Cows](https://cdn.aaai.org/Workshops/1997/WS-97-10/WS97-10-009.pdf)

## A forbidden-suffix proof of the uniform fault-tolerant spanner bound

容错生成子图统一边数界的禁后缀证明

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/soda-ft-spanner-forbidden-suffix) · [Record](../data/records/soda-ft-spanner-forbidden-suffix.json) · [PDF](https://github.com/zianyan233/soda-ft-spanner-forbidden-suffix/blob/d44e6070d1a04ff8a851c7165caf64920b0b24f6/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/soda-ft-spanner-forbidden-suffix/tree/d44e6070d1a04ff8a851c7165caf64920b0b24f6) · [10.5281/zenodo.25835523](https://doi.org/10.5281/zenodo.25835523)

Yuanhongde Wang

Another proof of a known answer to [Bodwin–Dinitz–Parter–Vassilevska Williams, SODA 2018, p. 1885, after Theorem 1.1](https://groups.csail.mit.edu/tds/papers/Parter/SODA18.pdf#page=2). Exponential dependence on k is unnecessary, as shown by [Bodwin–Patel, Corollary 2](https://arxiv.org/pdf/1812.05778v2#page=2). For all integers k,f ≥ 1, in each of the vertex and edge fault models, every exact greedy run on a finite simple undirected real-weighted graph with no negative closed walk gives stretch 2k−1 after every set of at most f failures, with at most 48 f^(1−1/k) n^(1+1/k) edges. Skew set pairs and discounted forbidden suffixes replace high-girth sampling. Rooted path growth with prefix-dependent cancellations is additional. No priority, faster implementation or optimal edge-fault exponent is claimed.

[Bodwin、Dinitz、Parter、Vassilevska Williams，SODA 2018 第 1885 页定理 1.1 后未编号问题](https://groups.csail.mit.edu/tds/papers/Parter/SODA18.pdf#page=2)已知否定答案的另一证明。[Bodwin–Patel 推论 2](https://arxiv.org/pdf/1812.05778v2#page=2)已证明关于 k 的指数损失并非必需。任意整数 k,f≥1、任意无负闭游走的有限简单无向实权图，分别在点、边容错下，精确贪心的任意同权顺序都给出至多 48 f^(1−1/k)n^(1+1/k) 条边，至多 f 个故障后所有存活点对的伸长不超过 2k−1。以斜交集与禁后缀折现替代高围长抽样。逐前缀取消选择下的有根路径增长是附加结论。不主张首创、更快实现或边容错最优指数。

**Reported checks** · Lean 4.36.0 with precompiled Mathlib v4.36.0. Thirteen standard-axiom reports. Checked the skew set-pair bound by exterior algebra, numerical capacity, discounting, finite peeling with a reserve, normalized row and column sums, the conditional dense implication and final power estimate. Graph-to-set and graph-to-counting reductions, algorithm, adaptive interpretation and taking roots are on paper. Use a trusted installed toolchain, a trusted nonempty absolute LEAN_PATH and sh verify.sh. The PDF was built separately with cached Tectonic. Original pinned 4.36 source preserved. Literal 4.37 strict replay fails on a renamed and reordered exponential lemma API; an isolated fixture changing only that proof line, with identical theorem statements, passes strict 4.37 and all 13 standard-only axiom reports.

[Source · Bodwin, Dinitz, Parter and Vassilevska Williams · SODA 2018, 1884–1900 · Theorem 1.1 and question on p. 1885](https://groups.csail.mit.edu/tds/papers/Parter/SODA18.pdf#page=2)

[Source · SODA 2018 · proceedings record](https://doi.org/10.1137/1.9781611975031.123)

[Source · Bodwin and Patel · PODC 2019 · Corollary 2, Lemmas 3–4](https://arxiv.org/pdf/1812.05778v2#page=2)

[Source · Bodwin, Dinitz and Robelle · polynomial-time vertex construction, SODA 2021](https://doi.org/10.1137/1.9781611976465.174)

[Source · Bodwin, Dinitz and Robelle · edge-fault dispersion, Lemma 4.6](https://arxiv.org/pdf/2102.11360#page=12)

[Source · Scott and Wilmer · skew two families, Theorem 4.3](https://people.maths.ox.ac.uk/scott/Papers/twofamilies.pdf)

[Source · Bui and Rosenfeld · forbidden factors, Theorem 1](https://arxiv.org/pdf/2410.19654v2#page=2)

## A gap between linear and quadratic block growth for shifts of finite type in every dimension

任意维有限型子移位在线性与二次块增长之间的空档

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/inventiones-sft-linear-quadratic-gap) · [Record](../data/records/inventiones-sft-linear-quadratic-gap.json) · [PDF](https://github.com/zianyan233/inventiones-sft-linear-quadratic-gap/blob/2f7d557f670a8a699f6907203929927477c65f00/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/inventiones-sft-linear-quadratic-gap/tree/2f7d557f670a8a699f6907203929927477c65f00) · [10.5281/zenodo.25742086](https://doi.org/10.5281/zenodo.25742086)

Yuanhongde Wang

[Meyerovitch, §6.5, final paragraph](https://arxiv.org/pdf/0902.0223#page=16). Neither polynomial growth exponent of a nonempty finite-alphabet Z^d SFT lies strictly between one and two. The paper proves the full result; Lean verifies the finite-window cover implication for bounded layers.

[Meyerovitch 作者稿 §6.5 末段](https://arxiv.org/pdf/0902.0223#page=16)。任意维非空有限字母表有限型子移位的上下多项式增长指数均不能严格介于 1 和 2。纸面证明完整，Lean 验证有界层的有限窗口覆盖推论。

**Reported checks** · Lean 4.36.0: Key.lean, 11 standard-axiom checks including Gap.finiteWindowCover. The common layer construction, lattice data, scale selection, SFT coding and graph count, and final asymptotics are proved on paper. Six-page PDF built offline with Tectonic.

[Source · Inventiones mathematicae 184 (2011), 567–589 · Tom Meyerovitch](https://doi.org/10.1007/s00222-010-0296-1)

[Source · Author version §6.5, p. 16, unnumbered realization target](https://arxiv.org/pdf/0902.0223#page=16)

## A recognizable substitution for a Greenfeld–Tao tiling

Greenfeld–Tao 铺砌的可辨识替换结构

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/greenfeld-tao-recognizable-substitution) · [Record](../data/records/greenfeld-tao-recognizable-substitution.json) · [PDF](https://github.com/zianyan233/greenfeld-tao-recognizable-substitution/blob/d4e8a5e390a2cf4772d06d7a782c82a0468e37f3/paper/main.pdf) · [Tree · 3 Lean](https://github.com/zianyan233/greenfeld-tao-recognizable-substitution/tree/d4e8a5e390a2cf4772d06d7a782c82a0468e37f3) · [10.5281/zenodo.25202308](https://doi.org/10.5281/zenodo.25202308)

Yuanhongde Wang

Answers [Annals of Mathematics Question 10.9, §10.6](https://arxiv.org/pdf/2211.15847v3#page=48) in the cited substitutive sense: one actual tiling, primitive recognizable square blocks, and nested patches of whole original tiles. Lean checks finite carry arithmetic, not the full tiling argument. No geometric dilation claim.

解答[《数学年刊》原论文 §10.6 第 10.9 问](https://arxiv.org/pdf/2211.15847v3#page=48)：按所引用的替换铺砌意义，构造一个由原瓦片铺成且可辨识的分层实例。Lean 核对有限进位递推，不声称对原形状作几何膨胀。

**Reported checks** · Lean 4.33.1 verifies the finite child-carry and state arithmetic under stated digit laws; eight named independent-import checks. The encoding, recognizability and full hull argument are in the preprint.

[Source · Annals of Mathematics 200 (2024) · §10.6, Question 10.9, author PDF p. 48](https://arxiv.org/pdf/2211.15847v3#page=48)

[Source · Annals of Mathematics · Source paper](https://doi.org/10.4007/annals.2024.200.1.5)

## A safety separator for positive and qualitative acceptance on infinite trees

无限树上正概率接受与定性接受之间的安全自动机

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/tocl-single-cone-safety-separator) · [Record](../data/records/tocl-single-cone-safety-separator.json) · [PDF](https://github.com/zianyan233/tocl-single-cone-safety-separator/blob/3cfd680b6d3bcc2f61d145c5004a117ce2345864/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/tocl-single-cone-safety-separator/tree/3cfd680b6d3bcc2f61d145c5004a117ce2345864) · [10.5281/zenodo.25834296](https://doi.org/10.5281/zenodo.25834296)

Yuanhongde Wang

[Carayol–Haddad–Serre, Remark 28](https://monge.univ-eiffel.fr/~carayol/Papers/x67d93a85f7051da9.pdf#page=20). Yes, for arbitrary nondeterministic parity tree automata, including partial ones. The common languages are exactly nondeterministic safety languages. Under inclusion a safety separator uses twice the positive state count. Lean proves these statements with fair dyadic cylinder nullity. The Borel dictionary and prefix-closure identity are proved on paper. No priority claim.

[Carayol–Haddad–Serre，Remark 28](https://monge.univ-eiffel.fr/~carayol/Papers/x67d93a85f7051da9.pdf#page=20)。肯定回答，允许两台不同且不完整的非确定奇偶树自动机。两类的交恰为非确定安全树语言；单向包含时有状态数为正概率自动机两倍的安全分离器。Lean 以公平二进柱集零测定义证明这些结论。与 Borel 概率的对应及前缀拓扑闭包等式见纸面。不主张首次解决。

**Reported checks** · Lean 4.37.0, Std only. Ten axiom checks, including Spine.remark28, Spine.sandwich and Spine.classification. The finite marked state type is a product with Bool. No formalized Borel measure comparison, topological closure theorem or live-state decision procedure.

[Source · ACM TOCL 15(3), 24:1–24:33 (2014) · Carayol, Haddad and Serre](https://doi.org/10.1145/2629336)

[Source · Author manuscript §3.8, Remark 28, p. 20](https://monge.univ-eiffel.fr/~carayol/Papers/x67d93a85f7051da9.pdf#page=20)

[Source · LICS 2011, 13–22, §V · Qualitative Tree Languages](https://doi.org/10.1109/LICS.2011.28)

[Source · TOCL erratum 16(4), article 36 (2015)](https://doi.org/10.1145/2824254)

## A shared-row proof of the Lorentzian ball theorem

洛伦兹多项式球定理的共享行证明

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/lorentzian-ball-shared-row-transport) · [Record](../data/records/lorentzian-ball-shared-row-transport.json) · [PDF](https://github.com/zianyan233/lorentzian-ball-shared-row-transport/blob/a6df060e9a175b72476b393b5e21cf50d3edc11d/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/lorentzian-ball-shared-row-transport/tree/a6df060e9a175b72476b393b5e21cf50d3edc11d) · [10.5281/zenodo.25741808](https://doi.org/10.5281/zenodo.25741808)

Yuanhongde Wang

[Brändén–Huh, Annals 192 (2020), p. 846, Conjecture 2.29](https://annals.math.princeton.edu/wp-content/uploads/annals-v192-n3-p04-s.pdf#page=26). Alternative proof of the known ball theorem (Brändén, Theorem 3.4; also Dong–Shi, Theorem 1.1). For all n ≥ 1 and d ≥ 0 the full projective Lorentzian space is homeomorphic to the coefficient simplex, equivariantly under variable permutations. Directed transport and convex occupation costs give a strict flow by a shared-row kernel test. No arbitrary-cone or prescribed-support claim.

[Brändén–Huh，Annals 192 (2020)，第 846 页猜想 2.29](https://annals.math.princeton.edu/wp-content/uploads/annals-v192-n3-p04-s.pdf#page=26)。已知球定理的另一证明（Brändén 定理 3.4；另见 Dong–Shi 定理 1.1）。对每个 n≥1、d≥0，完整射影洛伦兹多项式空间与系数单纯形在变量置换作用下等变同胚。用定向迁移、占用数凸惩罚与共享行核检验建立严格演化。不推广到一般锥或指定支撑。

**Reported checks** · Lean 4.36.0 and Mathlib, ten standard-axiom checks. Occupation.tensor_contact excludes a nonzero kernel under the slot evolution and block tests. Entry continuity and the common compact quotient are checked separately. Polynomial translation, flow construction, global argument and ball theorem are on paper.

[Source · Petter Brändén and June Huh, Lorentzian polynomials, Annals of Mathematics 192 (2020), 821–891, Conjecture 2.29](https://annals.math.princeton.edu/wp-content/uploads/annals-v192-n3-p04-s.pdf#page=26)

[Source · Petter Brändén, Forum of Mathematics, Sigma 9 (2021), e73, Theorem 3.4](https://doi.org/10.1017/fms.2021.70)

[Source · Yuxian Dong and Wenle Shi, Some polynomial spaces are Euclidean balls, Theorem 1.1 and §3.3](https://arxiv.org/pdf/2611.08265#page=14)

[Source · Tracy Chin and Daniel Qin, Symmetric Lorentzian polynomials, §3.2](https://arxiv.org/pdf/2510.07819#page=10)

## A short mismatch separates long reflections: another proof of the linear bound for long-armed palindromes

短臂错配分离长反射：长臂回文线性界的另一证明

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/dagstuhl-11081-long-armed-reflections) · [Record](../data/records/dagstuhl-11081-long-armed-reflections.json) · [PDF](https://github.com/zianyan233/dagstuhl-11081-long-armed-reflections/blob/f0caa2d43c48cfe551ca65d73ceda87052dfb029/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/dagstuhl-11081-long-armed-reflections/tree/f0caa2d43c48cfe551ca65d73ceda87052dfb029) · [10.5281/zenodo.25834760](https://doi.org/10.5281/zenodo.25834760)

Yuanhongde Wang

Another proof of the known affirmative answer to [Gregory Kucherov, Dagstuhl 11081 §5.3, p. 62](https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume01/issue02/11081/DagRep.1.2.47/DagRep.1.2.47.pdf#page=16). For every word of length n over any alphabet we count all maximal occurrences with arm length m, gap 2 ≤ g ≤ m and both mismatch tests of [Kolpakov–Kucherov §2](https://doi.org/10.1016/j.tcs.2009.09.013). See [Gawrychowski et al. §2.4](https://d-nb.info/114270663X/34#page=11) and the stronger global bound of [I–Köppl, journal manuscript Theorem 4.9](https://koeppl.github.io/bin/paper/tcs19gapped.m.pdf#page=17) at α = 2. Instead of separating periodic arms and counting runs and planar points, we use a short inner mismatch to separate two longer reflections at one front position. Doubling the spacing yields a local reciprocal sum at most 146 and a count at most 292n. Ordinary centres are a separate extension. No priority or improved constant claimed.

[Gregory Kucherov，Dagstuhl 11081 §5.3，第 62 页](https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume01/issue02/11081/DagRep.1.2.47/DagRep.1.2.47.pdf#page=16)已知肯定答案的另一证明。任意字母表上每个长 n 的字，按[Kolpakov–Kucherov §2](https://doi.org/10.1016/j.tcs.2009.09.013)计臂长 m、间隙 2≤g≤m、内外均不可延长的全部出现。参见[Gawrychowski 等 §2.4](https://d-nb.info/114270663X/34#page=11)和[I–Köppl 期刊作者稿定理 4.9](https://koeppl.github.io/bin/paper/tcs19gapped.m.pdf#page=17)，后者取 α=2 已有更强总界。旧证区分周期类型并计极大周期段与平面点；本稿在共享的左臂前半位置，用短臂内错配分离另两条长反射，经间距倍增得逐点臂长倒数和至多 146，总数至多 292n。普通中心另计。不主张首创或改进常数。

**Reported checks** · Lean 4.36.0 with compatible precompiled Mathlib. Prepare a trusted native compiler and a nonempty LEAN_PATH of trusted absolute library directories separately. Check lean --version before lean -j1 Key.lean; run the independent regression with python3 -I -B check.py. Distribution wrappers may use Lake for an empty path; no offline isolation assumed. Fourteen standard-axiom reports cover exact output membership, separation, packing, rational prices, Hall's neighbourhood inequality, the full 292n bound and the 294n extension. Real prices, the general density corollary, Hall's matching step, examples and comparisons are paper arguments. Two exact enumerations agree on 8191 binary words and structured examples. PDF built separately with cached Tectonic.

[Source · Gregory Kucherov · Dagstuhl Reports 1(2) (2011), 47–66, Open Problems §5.3, p. 62](https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume01/issue02/11081/DagRep.1.2.47/DagRep.1.2.47.pdf#page=16)

[Source · Kolpakov–Kucherov · Theoretical Computer Science 410 (2009), 5365–5373, §§2–3](https://doi.org/10.1016/j.tcs.2009.09.013)

[Source · Kolpakov–Kucherov · definitions and maximal output, journal text](https://users.csc.calpoly.edu/~dekhtyar/570-Fall2011/papers/GappedPalindromes.pdf#page=2)

[Source · Gawrychowski–I–Inenaga–Köppl–Manea · Theory of Computing Systems 62 (2018), 162–191, §2.4](https://doi.org/10.1007/s00224-017-9794-5)

[Source · I–Köppl · Theoretical Computer Science 753 (2019), 1–15](https://doi.org/10.1016/j.tcs.2018.06.033)

[Source · I–Köppl · journal manuscript, Lemmas 4.1, 4.7, Theorem 4.9 and acknowledgements](https://koeppl.github.io/bin/paper/tcs19gapped.m.pdf#page=17)

## A signed drift for minimum weight in spread hypergraphs

分散超图最小权重的带符号漂移证明

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/annals-spread-signed-drift) · [Record](../data/records/annals-spread-signed-drift.json) · [PDF](https://github.com/zianyan233/annals-spread-signed-drift/blob/68642ae253292be70065e0c53176f56630f04adb/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/annals-spread-signed-drift/tree/68642ae253292be70065e0c53176f56630f04adb) · [10.5281/zenodo.25834937](https://doi.org/10.5281/zenodo.25834937)

Yuanhongde Wang

Another proof of the known [Frankston–Kahn–Narayanan–Park Theorem 1.7](https://sites.math.rutgers.edu/~narayanan/pdf/frac_thresh.pdf#page=4). For any finite nonempty ℓ-bounded multihypergraph, any κ>0 and any edge law μ with μ{H:T⊆H}≤κ^(−|T|) for every vertex subset T, under independent uniform [0,1] vertex costs the minimum Z satisfies E Z≤12 Eμ|H|/κ and P(Z>18ℓ/κ)≤(ℓ+m)2^(−m), m=floor(√ℓ). Uniform sampling of occurrences gives the original theorem, including high probability as ℓ grows with κ allowed to vary. We use the known conditional-copy iteration with an untruncated signed exponential moment on the terminal edge. No priority claim. Lean checks finite rational endpoint minima under explicit tree hypotheses, not the continuous theorem end to end.

已知定理的另一证明：[Frankston–Kahn–Narayanan–Park 定理 1.7](https://sites.math.rutgers.edu/~narayanan/pdf/frac_thresh.pdf#page=4)。任意非空有限超图允许重边，边大小至多 ℓ，κ>0。若边分布 μ 对每个顶点子集 T 满足 μ{H:T⊆H}≤κ^(−|T|)，在顶点费用独立均匀分布于 [0,1] 时，最小边费用 Z 满足 E Z≤12 Eμ|H|/κ，P(Z>18ℓ/κ)≤(ℓ+m)2^(−m)，m=⌊√ℓ⌋。均匀抽边实例即得原题两项，ℓ 趋于无穷时 κ 可变。沿用已有条件副本迭代，以非截断带符号指数矩在同一终边上计费。不主张首次解决。 Lean 在明确的树模型假设下核查有限有理端点价的最小值，非连续定理的端到端形式化。

**Reported checks** · Tested with Lean 4.36.0 (import Std) and Python 3.15.2. From a trusted source root with trusted PATH, Python environment and a nonempty LEAN_PATH pointing to the installed Lean library, run sh verify.sh. It prepends . to that path and runs lean --version, lean -j1 Key.lean and python3 -B check.py. It prints but does not enforce the version or authenticate paths or Std. -B is not isolated mode. Do not use an unset or empty LEAN_PATH: the source-only guard rejects it and the portable Lake wrapper instead uses lake env and re-enters the script; package dependencies including Git Mathlib may require fetching. No bare-environment offline guarantee. PDF separately: tectonic --only-cached --untrusted paper/main.tex. 36 standard-axiom reports. Rational averages: posterior square, inclusion expansion, mark and prefix laws, endpoint prices, noise projection and minimum over all labels. Tree.minimumMean and Tree.minimumTail require the supplied tree (pr=1, pκ=6), filter law and a covering enumeration. The tail also requires initial sizes at most integer ℓ and s²≤ℓ. Bernoulli instantiation, real costs and limits remain on paper.

[Source · Frankston, Kahn, Narayanan and Park · Annals of Mathematics 194(2) (2021), 475–495](https://doi.org/10.4007/annals.2021.194.2.2)

[Source · Annals of Mathematics · volume 194, issue 2, pp. 475–495](https://annals.math.princeton.edu/2021/194-2/p02)

[Source · Author manuscript · (4)–(5), Theorem 1.7, pp. 3–4; §4](https://sites.math.rutgers.edu/~narayanan/pdf/frac_thresh.pdf#page=4)

[Source · Tao · union coupling and author's 19 September 2022 reply on the gap in the entropy argument](https://terrytao.wordpress.com/2020/07/20/the-sunflower-lemma-via-shannon-entropy/)

[Source · Hu · Entropy estimation via two chains, Lemma 2 (fixed-size noise)](https://theorydish.blog/2021/05/19/entropy-estimation-via-two-chains-streamlining-the-proof-of-the-sunflower-lemma/)

[Source · Stoeckl · Lemma 7, following reduction of Lemma 5, and §3 (Bernoulli noise)](https://mstoeckl.com/notes/research/sunflower_notes.html)

[Source · Mossel, Niles-Weed, Sun and Zadik · A Bayesian proof of the spread lemma, Random Structures &amp; Algorithms 66 (2025), e70008, §2.3 (12)](https://doi.org/10.1002/rsa.70008)

[Source · A second moment proof of the spread lemma · preprint §§2.1–2.4](https://arxiv.org/pdf/2209.11347#page=2)

## A Strictly Better-Than-Two Approximation for Convex Triangulation Flip Distance

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/convex-flip-distance-subtwo) · [Record](../data/records/convex-flip-distance-subtwo.json) · [PDF](https://github.com/zianyan233/convex-flip-distance-subtwo/blob/248ddeb4609485ed2e0f8a9d70b587f91d84423c/paper/main.pdf) · [Tree · 4 Lean](https://github.com/zianyan233/convex-flip-distance-subtwo/tree/248ddeb4609485ed2e0f8a9d70b587f91d84423c) · [10.5281/zenodo.25215990](https://doi.org/10.5281/zenodo.25215990)

Yuanhongde Wang

[FOCS 2026 · Joseph Dorfer, §2, p. 5](https://arxiv.org/pdf/2602.22874v2#page=5). Deterministic approximation strictly below two for unrestricted convex triangulation flip distance. Lean checks six local gate and arithmetic facts; the full algorithm is proved in the paper.

[FOCS 2026 · Joseph Dorfer, §2, p. 5](https://arxiv.org/pdf/2602.22874v2#page=5). 给出无约束凸多边形三角剖分翻转距离严格小于 2 的确定性近似算法；Lean 核对六项局部门结构和算术。

**Reported checks** · Six Lean 4.33.1 standard-axiom checks cover cyclic gate-crossing compatibility and the final numerical ratio from the paper's route inequalities. Exact Python checks construct and replay actual flip paths. Correctness and complexity of the whole algorithm are paper proofs, not formalized.

[Source · FOCS 2026 · Joseph Dorfer, §2, p. 5](https://arxiv.org/pdf/2602.22874v2#page=5)

[Source · FOCS 2026 · Accepted-papers list](https://focs.computer.org/2026/accepted-papers/)

## A tight one-sample bound for online metric facility location with graphical dependencies

图依赖下在线度量设施选址的单样本紧界

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/stoc-mrf-metric-facility-location) · [Record](../data/records/stoc-mrf-metric-facility-location.json) · [PDF](https://github.com/zianyan233/stoc-mrf-metric-facility-location/blob/a2b68f17457636cbfadec3ff5ec34a8abb8a6bc6/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/stoc-mrf-metric-facility-location/tree/a2b68f17457636cbfadec3ff5ec34a8abb8a6bc6) · [10.5281/zenodo.25740787](https://doi.org/10.5281/zenodo.25740787)

Yuanhongde Wang

[Gao et al., STOC 2026, abstract and Corollaries 1.2, 5.5](https://arxiv.org/pdf/2507.16031#page=3). For u=min(log(2n),Δ), the paper proves a tight Θ(1+u/log(2+u)) ratio for online metric facility location under a degree-bounded MRF. One independent vector suffices. Lean checks finite accounting and split bounds, not the entire model.

[Gao 等，STOC 2026，摘要及推论 1.2、5.5](https://arxiv.org/pdf/2507.16031#page=3)。令 u=min(log(2n),Δ)，论文给出在线度量设施选址单样本紧竞争比 Θ(1+u/log(2+u))。Lean 核验有限加权取向与成本合并，非全模型机证。

**Reported checks** · Lean 4.36.0 with local Mathlib, 20 standard-axiom checks. Ledger.sample_bound proves the upper constant from explicit local inputs. Metric and MRF realizations, lower construction, bit complexity and asymptotics remain on paper. Exact Python checks passed; cached Tectonic PDF built.

[Source · STOC 2026 · Gao, Gergatsouli, Patton and Singla, 1200–1211](https://doi.org/10.1145/3798129.3800831)

[Source · Author version · Corollary 1.2, p. 3](https://arxiv.org/pdf/2507.16031#page=3)

[Source · Author version · Corollary 5.5, p. 21](https://arxiv.org/pdf/2507.16031#page=21)

[Source · Subsequent preprint · Hebbar et al., Corollary 1.3 and §3](https://arxiv.org/pdf/2609.21889#page=3)

## Abelian squares shared by Sturmian factors

Sturmian 词的不同因子共有的阿贝尔平方

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/dagstuhl-14111-sturmian-common-squares) · [Record](../data/records/dagstuhl-14111-sturmian-common-squares.json) · [PDF](https://github.com/zianyan233/dagstuhl-14111-sturmian-common-squares/blob/9af8c089da925caaec51d2fe43fd9425cc9cb728/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/dagstuhl-14111-sturmian-common-squares/tree/9af8c089da925caaec51d2fe43fd9425cc9cb728) · [10.5281/zenodo.25834875](https://doi.org/10.5281/zenodo.25834875)

Yuanhongde Wang

[Fici, Dagstuhl Seminar 14111, §3.5, Question 4, p. 35](https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume04/Issue03/DagRep.4.3/DagRep.4.3.pdf#page=37). Another proof of the known negative answer and uniform criterion [Fici–Mignosi–Shallit, Corollary 26](https://arxiv.org/pdf/1701.00948#page=17). Additional results: for every Sturmian word, at least floor(n/5) distinct length-n factors share a quadratic-size set of distinct abelian squares for all sufficiently large n. Thus the equal-weight mean is asymptotically quadratic, including the unbounded case asked about in §6 of that later paper. This does not assert a positive bound at n = 1. The frequency-weighted mean, like the minimum, is quadratic exactly for bounded partial quotients. Counts are of strings, not Parikh classes. No priority claim. For 1 ≤ q ≤ n the frequency of length-n windows with more than nq distinct nonempty substrings is at most (n−q+1) times the distance from qα to the nearest integer.

[Fici，Dagstuhl Seminar 14111，§3.5，问题 4，第 35 页](https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume04/Issue03/DagRep.4.3/DagRep.4.3.pdf#page=37)。已知否定答案及一致判据的另一证明，参见 [Fici–Mignosi–Shallit 推论 26](https://arxiv.org/pdf/1701.00948#page=17)。附加结论：每个 Sturmian 词对所有充分大的 n，至少 ⌊n/5⌋ 个不同长 n 因子共有二次量级的不同阿贝尔平方。按不同因子等权平均渐近为二次量级（不要求 n = 1 时有正下界），包括后续论文 §6 询问的部分商无界情形；按出现频率加权则与最小值一样，当且仅当部分商有界时为二次量级。按字串而非 Parikh 类计数，不主张首创。 对 1≤q≤n，含多于 nq 个不同非空子串的长 n 窗口，其频率至多为 (n−q+1) 乘以 qα 到最近整数的距离。

**Reported checks** · With trusted preinstalled native Lean 4.36.0 (bundled Std) and Python 3 first on PATH, from the source root: unset LEAN_PATH LEAN_SRC_PATH; lean --version; lean -j1 Key.lean; python3 -IB check.py. Confirm the version first. No Lake or Mathlib is required by these commands. Do not assume a repackaged wrapper works offline; a lake env fallback may resolve external dependencies. The 27 axiom reports use only propext, Classical.choice and Quot.sound. Lean covers block equality, periods, the explicit counterexample, Question 4, shared families, both directions of the bounded-exponent criterion and the deterministic substring bound and defect implication. Paper only: the cumulative-count interpretation, asymptotics, classical Sturmian characterizations, means, probabilities, rotation and continued fractions. Separate PDF build: tectonic --only-cached --untrusted paper/main.tex (0.17.0).

[Source · G. Fici · Dagstuhl Reports 4(3), 28–46 (2014), §3.5, Question 4, p. 35](https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume04/Issue03/DagRep.4.3/DagRep.4.3.pdf#page=37)

[Source · Dagstuhl Seminar 14111 · report record](https://doi.org/10.4230/DagRep.4.3.28)

[Source · G. Fici and F. Mignosi · WORDS 2015, pp. 122–134 · author version, Corollary 3 and conclusion](https://arxiv.org/pdf/1506.03562#page=11)

[Source · WORDS 2015 · conference chapter](https://doi.org/10.1007/978-3-319-23660-5_11)

[Source · G. Fici, F. Mignosi and J. Shallit · Theoretical Computer Science 684 (2017), 29–42](https://doi.org/10.1016/j.tcs.2017.02.012)

[Source · Author version · Corollary 26 and §6, p. 17](https://arxiv.org/pdf/1701.00948#page=17)

[Source · G. Fici and S. Puzynina · survey, Definitions 4–5](https://arxiv.org/pdf/2207.09937#page=11)

[Source · Š. Starosta · Isabelle/HOL background](https://arxiv.org/abs/2303.11445)

[Source · Fici, Mignosi and Shallit · Propositions 6–7, p. 5 (periodic compression and shared patterns)](https://arxiv.org/pdf/1701.00948#page=5)

[Source · Fici et al. · Abelian powers and repetitions in Sturmian words, Proposition 3.3](https://arxiv.org/pdf/1506.02797#page=8)

## Algebraic, Elliptic, and Lean 4 Obstructions for Five Boyer Magic-Square Enigmas

**Lean module · 模块** · [Repository](https://github.com/zianyan233/boyer-magic-squares-obstructions) · [Record](../data/records/boyer-magic-squares-obstructions.json) · [Tree · 5 Lean](https://github.com/zianyan233/boyer-magic-squares-obstructions/tree/e6fdb67b427b3de443ac717da67fb10951768aeb) · [10.5281/zenodo.25120755](https://doi.org/10.5281/zenodo.25120755)

Yuanhongde Wang

Elliptic descent ruling out all associative 5×5 bimagic squares, commuting symmetric 6×6 cube pairings, pair factorizations, and 3×3 conic-fibre ratio bounds (all five general enigmas remain open).

椭圆下降排除全部中心对称 5×5 双幻方、6×6 立方幻方对称配对、加乘幻方分解与 3×3 立方二次纤维比值界（五个原猜想仍开放）。

## An acyclic fan that is not upward 1-planar

一个不存在向上 1-平面绘图的无环定向扇图

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/dagstuhl-24062-upward-fan) · [Record](../data/records/dagstuhl-24062-upward-fan.json) · [PDF](https://github.com/zianyan233/dagstuhl-24062-upward-fan/blob/197c0f9ca5bb0a6672f8d08006203fa1bb543c6c/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/dagstuhl-24062-upward-fan/tree/197c0f9ca5bb0a6672f8d08006203fa1bb543c6c) · [10.5281/zenodo.25741050](https://doi.org/10.5281/zenodo.25741050)

Yuanhongde Wang

[Dagstuhl 24062, §4.6.2, Question 1](https://doi.org/10.4230/DagRep.14.2.71). A six-block acyclic fan forces upward local crossing number at least two, matching the known upper bound. The continuous sweep obstruction is formalized; the drawing-to-sweep reduction and graph construction are on paper.

[Dagstuhl 24062，§4.6.2 第 1 问](https://doi.org/10.4230/DagRep.14.2.71)。构造向上局部交叉数恰为二的无环定向扇图，达到已知上界。连续扫线障碍已形式化；图构造和从绘图抽取扫线数据在纸面完成。

**Reported checks** · Lean 4.36.0 with the existing local Mathlib, one module and 15 standard-axiom checks. Fan.noSweep rules out continuous traces with per-edge partner tags and global wire mates for the specified pattern. The graph, its orientation, the geometric normalization and extraction, and the literature upper bound are not formalized. Cached Tectonic compiled five pages.

[Source · Angelini et al., Dagstuhl Seminar 24062, Dagstuhl Reports 14(2), §4.6.2, Question 1, p. 93](https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume14/issue02/24062/DagRep.14.2.71/DagRep.14.2.71.pdf#page=23)

[Source · Angelini et al., The Price of Upwardness, DMTCS 27(3) #5 (2025), Theorem 4 and concluding question 1](https://doi.org/10.46298/dmtcs.15222)

[Source · Pupyrev, OOPS, JGAA 30(2) (2026), Problem 3, p. 193](https://jgaa.info/index.php/jgaa/article/download/3114/3041#page=19)

## Beyond two for online facility location with a known i.i.d. prior

已知独立同分布先验的在线设施选址：竞争比严格超过二

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/soda-iid-facility-location-beyond-two) · [Record](../data/records/soda-iid-facility-location-beyond-two.json) · [PDF](https://github.com/zianyan233/soda-iid-facility-location-beyond-two/blob/f5b5f4dcb673d4f2d497bbc9fdaf11bb50da01c9/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/soda-iid-facility-location-beyond-two/tree/f5b5f4dcb673d4f2d497bbc9fdaf11bb50da01c9) · [10.5281/zenodo.25741780](https://doi.org/10.5281/zenodo.25741780)

Yuanhongde Wang

[Kaplan–Naori–Raz, SODA 2023, §7, final question](https://arxiv.org/pdf/2207.08783v2#page=23). No randomized algorithm attains two in expected cost even with the prior and horizon known, uniform fees and every point available. Lean proves a strict finite gap for mixtures of causal policies. The family-specific limiting ratio above 2.00009 and the transfer to random order are paper results. The optimal universal ratio is not determined.

[Kaplan–Naori–Raz，SODA 2023，§7 末问](https://arxiv.org/pdf/2207.08783v2#page=23)。已知先验及轮数、统一开费、全空间可开设时，随机算法也无法达到二倍期望成本保证。Lean 证明因果策略有限混合的严格间隔；该实例族极限比超过 2.00009 及向随机序的转移为纸面证明。未确定全模型最优比。

**Reported checks** · Lean 4.36.0 + Mathlib, 14 standard-axiom reports. Atlas.metric, online, frequent, feasible, offlineTotal, optimal and randomized cover the finite construction, stream counting and strict comparison with the offline minimum. The random-tape interpretation, asymptotic evaluation and random-order corollary are on paper. Independent finite metric checks and rational arithmetic in check.py.

[Source · Haim Kaplan, David Naori and Danny Raz, SODA 2023, pp. 1523–1544](https://doi.org/10.1137/1.9781611977554.ch56)

[Source · Author version §7, p. 23, final question](https://arxiv.org/pdf/2207.08783v2#page=23)

[Source · Model and Theorem 5.1, p. 19](https://arxiv.org/pdf/2207.08783v2#page=19)

[Source · Huang and Jiang, random-order upper bound and restricted lower bounds](https://arxiv.org/abs/2607.10564)

[Source · Peng and Tang, different candidate-set and opening-cost models](https://arxiv.org/abs/2607.22496)

## Binary Continued Fraction, 2-Mahler Structure, and Lean 4 Verification for Shallit's Morphic Hankel Determinants

**Lean module · 模块** · [Repository](https://github.com/zianyan233/shallit-morphic-hankel) · [Record](../data/records/shallit-morphic-hankel.json) · [Tree · 2 Lean](https://github.com/zianyan233/shallit-morphic-hankel/tree/5e8dd1c38440b2087cac57c7d196bf213902084c) · [10.5281/zenodo.25120761](https://doi.org/10.5281/zenodo.25120761)

Yuanhongde Wang

2,511 lines of zero-`sorry` Lean 4 (38 standard-axiom checks): exact mod-2 Laurent continued fraction, scale-invariant adjacent odd Hankel pairs, 2-Mahler order 3, transcendence over $\mathbb{Q}(x)$ & odd $\mathbb{F}_p(x)$, modular verification through 131,072.

2,511 行零 `sorry` Lean 4（38 条标准公理）：精确模 2 Laurent 连分数、尺度不变相邻奇 Hankel 对、3 阶 2-Mahler 与超越性定理、模算术验算至 131,072。

## Complementing a single fixed-gap pattern: a direct proof of the double-exponential lower bound

单个固定间距模式的补集：双指数下界的直接证明

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/tocl-fixed-gap-complement) · [Record](../data/records/tocl-fixed-gap-complement.json) · [PDF](https://github.com/zianyan233/tocl-fixed-gap-complement/blob/cd3c950ebde87d1697f69c6e25e36af50fe1a799/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/tocl-fixed-gap-complement/tree/cd3c950ebde87d1697f69c6e25e36af50fe1a799) · [10.5281/zenodo.25834627](https://doi.org/10.5281/zenodo.25834627)

Yuanhongde Wang

An alternative proof of the known [Gelade–Neven Theorem 12(2)](https://www.cs.utexas.edu/~tocl/a/401neven.pdf#page=12). For every positive n, a four-letter expression of size 96n+591 testing for two ones exactly 12n+72 positions apart has no ordinary complement expression of size at most 2^(2^n). The proof also gives a separation theorem for a family of test prefixes. No priority claim. The same paper's §6 is a different question, indexed as tocl-block-width-regex-intersection.

已知定理 [Gelade–Neven 第 12(2) 定理](https://www.cs.utexas.edu/~tocl/a/401neven.pdf#page=12) 的另一证明。任意正整数 n，四字母表上大小 96n+591 的表达式检测恰相距 12n+72 位的两个 1；任何等价于其补集的普通正则式大小严格大于 2^(2^n)。另证测试前缀族的分离下界。不主张首创。库内 tocl-block-width-regex-intersection 是同文 §6 的另一问题。

**Reported checks** · Lean 4.37.0, Std only, Key.lean. Thirteen axiom reports use only propext, Classical.choice and Quot.sound. Gap.separation, Gap.fixedGap, Gap.inputSize and Gap.tocl12_2 cover the separation argument, exact input size and full lower bound on Fin 4. Bijective renaming and literature comparisons are on paper. Tectonic 0.17.0 produced five pages.

[Source · Gelade and Neven · ACM TOCL 13(1), 4:1–4:19 (2012)](https://doi.org/10.1145/2071368.2071372)

[Source · Public journal manuscript · §4 Theorem 12(2), p. 12](https://www.cs.utexas.edu/~tocl/a/401neven.pdf#page=12)

[Source · STACS 2008 · Theorem 4.1(2), p. 332](https://arxiv.org/pdf/0802.2869#page=8)

[Source · Gruber and Holzer · IFIG Report 0901, Theorem 8](https://www.informatik.uni-giessen.de/reports/Report0901.pdf#page=8)

[Source · Gruber and Holzer · DLT 2009, 276–287](https://doi.org/10.1007/978-3-642-02737-6_22)

## Computing the minimax load of online fractional edge coloring

在线分数边着色最优负载的可计算刻画

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/focs-edge-coloring-cohort-lp) · [Record](../data/records/focs-edge-coloring-cohort-lp.json) · [PDF](https://github.com/zianyan233/focs-edge-coloring-cohort-lp/blob/ad441dd72f6dc02274cfed2dfcd975bed679c69e/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/focs-edge-coloring-cohort-lp/tree/ad441dd72f6dc02274cfed2dfcd975bed679c69e) · [10.5281/zenodo.25834976](https://doi.org/10.5281/zenodo.25834976)

Yuanhongde Wang

[Cohen–Peng–Wajc, FOCS 2019, §2.1](https://arxiv.org/pdf/1904.09222#page=6), general-graph objective bounded in Theorem 1.5, not a separately numbered conjecture. Under arbitrary vertex arrivals with final maximum degree unknown, irrevocably split each edge over the current maximum degree many colors, minimizing worst vertex/color load. For every integer m≥2 a finite rational LP gives a_m ≤ α_forest ≤ α_all ≤ (1+1/m)(1+2/m)²a_m ≤ a_m+20/m. Thus forests suffice and the optimum is computable to arbitrary precision. The upper policy is deterministic. Separately, the same infimum holds for high-probability integral coloring of simple graphs with Δ/ log n → ∞ against oblivious vertex orders, with n known, using [Blikstad et al., Theorem B.1](https://arxiv.org/pdf/2402.18339#page=32). Fixed-precision policies, not a closed form, numerical improvement, or priority claim.

[Cohen–Peng–Wajc，FOCS 2019，§2.1](https://arxiv.org/pdf/1904.09222#page=6) 明列的优化目标，定理 1.5 给出一般图上下界，并非单独编号猜想。任意顶点到达、最终最大度未知，每条边须即时不可撤销地在当前最大度个颜色间分配单位质量，最小化最坏顶点单色负载。每个整数 m≥2 对应有限有理 LP，a_m ≤ α_森林 ≤ α_一般图 ≤ (1+1/m)(1+2/m)²a_m ≤ a_m+20/m。因此森林与一般图的值相同，最优值可按任意精度计算，分数上界为确定性策略。另借 [Blikstad 等，定理 B.1](https://arxiv.org/pdf/2402.18339#page=32) 证明已知 n、Δ/log n→∞、输入预先固定的一般简单图随机整数着色高概率系数下确界也相同。按固定精度给算法，非闭式或新数值界，不主张首创。

**Reported checks** · Lean 4.36.0, precompiled Mathlib; sh verify.sh with LEAN_PATH set, 17 standard-axiom reports. Relay.cohortFeasible assumes an abstract cohort experiment. Relay.star checks one heterogeneous update; epoch and pack check load and transport arithmetic. Relay.squeeze takes the LP bounds as hypotheses. Forest construction, full policy induction, interval layout, LP complexity, compactness and large-degree results are on paper. Build the PDF separately with Tectonic.

[Source · Cohen, Peng and Wajc · FOCS 2019, 1–25](https://doi.org/10.1109/FOCS.2019.00010)

[Source · Author version · §2.1, p. 5, An LP Formulation](https://www.cs.cmu.edu/~dwajc/pdfs/cohen19.pdf#page=6)

[Source · Theorem 1.5, general graphs and unknown maximum degree](https://arxiv.org/pdf/1904.09222#page=3)

[Source · Appendix E, one-switch lower bound](https://arxiv.org/pdf/1904.09222#page=31)

[Source · Blikstad, Svensson, Vintan and Wajc · Theorems B.1 and B.11](https://arxiv.org/pdf/2402.18339#page=32)

[Source · Günther, Maurer, Megow and Wiese · Definition 1.1, competitive-ratio approximation scheme](https://arxiv.org/pdf/1204.0897#page=2)

## Counting along a unique heavy path in graded computation tree logic

分级计算树逻辑中沿唯一重路径的计数

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/tocl-gctl-heavy-spine) · [Record](../data/records/tocl-gctl-heavy-spine.json) · [PDF](https://github.com/zianyan233/tocl-gctl-heavy-spine/blob/4084816d01239783527184648d3bda84794bdb6f/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/tocl-gctl-heavy-spine/tree/4084816d01239783527184648d3bda84794bdb6f) · [10.5281/zenodo.25835237](https://doi.org/10.5281/zenodo.25835237)

Yuanhongde Wang

[Bianco, Mogavero and Murano, TOCL 13(3), article 25 (2012), §5.2, p. 25:32](https://www.fabiomogavero.com/publications/jarticles/2012/bmm%28tocl12%29.pdf#page=32). Negative answer to the unnumbered double-exponential tightness conjecture following Lemma 5.1. Every finite-grade binary GCTL formula of size n under prefix equivalence has a pointwise equivalent scalar graded μ-calculus formula of unshared tree size 2^{O(n²)}, on all source structures with the same relation. Dead ends and infinite paths are included; an end marker also gives the total-target variant. Theorem 5.4 itself states equisatisfiability. The construction follows the sole heavy successor and counts the light contributions by level. No optimal exponent or priority claim. Not the GCTL* versus Counting-CTL* comparison in §9 (tocl-graded-path-threshold-spectrum).

[Bianco、Mogavero、Murano，TOCL 13(3)，第 25 篇（2012），§5.2，第 25:32 页](https://www.fabiomogavero.com/publications/jarticles/2012/bmm%28tocl12%29.pdf#page=32)。否定引理 5.1 证明后无编号的双指数紧性猜想。前缀等价下，每个二进制大小 n、等级均有限的 GCTL 公式，在全部源结构上都有逐点等价的标量分级 μ 演算公式，无共享树大小至多 2^{O(n²)}。覆盖死端与无限路径；另给有终点标记的全关系目标版本。原定理 5.4 本身陈述的是等可满足性。构造沿唯一重后继前进，分层统计轻后继贡献。不声称指数最优或首创。区别于 §9 的 GCTL* 对 Counting-CTL*（tocl-graded-path-threshold-spectrum）。

**Reported checks** · Lean 4.37.0, Std only. sh verify.sh checks the abstract profile threshold, layer sums, scalar reachability, finite and nonterminating spines, and numerical size envelopes. 17 axiom queries; only standard axioms. Python regression: 1,002,384 world/grade comparisons. Source-to-profile semantics, unbounded branching interface, Boolean construction, syntax costs and full translation theorem are on paper. Cached Tectonic build passed.

[Source · Bianco–Mogavero–Murano · TOCL, §5.2, conjecture on p. 25:32](https://www.fabiomogavero.com/publications/jarticles/2012/bmm%28tocl12%29.pdf#page=32)

[Source · Journal DOI · Graded Computation Tree Logic](https://doi.org/10.1145/2287718.2287725)

[Source · Journal manuscript, §5.2, p. 34](https://www.cs.utexas.edu/~tocl/a/tocl-2010-0006-mogavero.pdf#page=34)

[Source · Bianco–Mogavero–Murano · LICS 2009](https://people.na.infn.it/~murano/pubblicazioni/LICS-bmm09.pdf)

[Source · Bianco–Mogavero–Murano · CSL 2010, Theorem 2](https://people.na.infn.it/~murano/pubblicazioni/bmm10.pdf#page=8)

[Source · Bárcenas–Lavalle · Global Numerical Constraints on Trees, Theorem 5.7](https://lmcs.episciences.org/985/pdf#page=15)

[Source · Aminof–Murano–Rubin · preprint, Proposition 8](https://arxiv.org/pdf/1410.7551#page=7)

[Source · Aminof–Murano–Rubin · Information and Computation 262, 1–21 (2018)](https://www.sciencedirect.com/science/article/pii/S0890540118300737)

## Counting complete mappings between perturbed random subsets of a group

群的扰动随机子集之间的完全映射计数

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/random-hall-paige-counting) · [Record](../data/records/random-hall-paige-counting.json) · [PDF](https://github.com/zianyan233/random-hall-paige-counting/blob/4dd3e69bccdaa530e134ff0cb313d5a697eba5e0/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/random-hall-paige-counting/tree/4dd3e69bccdaa530e134ff0cb313d5a697eba5e0) · [10.5281/zenodo.25264334](https://doi.org/10.5281/zenodo.25264334)

Yuanhongde Wang

[Inventiones mathematicae 240 (2025) · Müyesser–Pokrovskiy, §7.2, Counting aspect, p. 862 (first sentence)](https://discovery.ucl.ac.uk/id/eprint/10205648/1/Pokrovskiy_s00222-025-01328-x.pdf#page=84). Proves a uniform logarithmic count for admissible perturbations, not numbered Conjecture 7.2. Lean checks finite implications; the probability estimates and asymptotic count are on paper.

[Inventiones mathematicae 240 (2025) · Müyesser–Pokrovskiy, §7.2, Counting aspect, p. 862 (first sentence)](https://discovery.ucl.ac.uk/id/eprint/10205648/1/Pokrovskiy_s00222-025-01328-x.pdf#page=84). 对允许的扰动给出一致的对数计数渐近式，不是编号为 7.2 的猜想。Lean 核验有限推论，概率估计与渐近计数见正文。

**Reported checks** · Lean 4.33.1 checks the finite implications under explicit hypotheses, not the independent-centre construction, probability estimates or asymptotic count. All 10 axiom reports use standard axioms only; Python verifies finite examples and scales.

[Source · Inventiones mathematicae 240 (2025) · Müyesser–Pokrovskiy, §7.2, Counting aspect, p. 862 (first sentence)](https://discovery.ucl.ac.uk/id/eprint/10205648/1/Pokrovskiy_s00222-025-01328-x.pdf#page=84)

## Counting full pressing sequences on paths by forbidden visibility

用禁可见对计数路径上的全长按压序列

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/dagstuhl-23121-pressing-visibility-clocks) · [Record](../data/records/dagstuhl-23121-pressing-visibility-clocks.json) · [PDF](https://github.com/zianyan233/dagstuhl-23121-pressing-visibility-clocks/blob/9046a2020e6812e4c99aa980eb37de4087571cec/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/dagstuhl-23121-pressing-visibility-clocks/tree/9046a2020e6812e4c99aa980eb37de4087571cec) · [10.5281/zenodo.25834086](https://doi.org/10.5281/zenodo.25834086)

Yuanhongde Wang

Another proof of the known polynomial-time answer to [István Miklós, Dagstuhl Seminar 23121, §4.8, p. 71, first question](https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume13/issue03/23121/DagRep.13.3.49/DagRep.13.3.49.pdf#page=23). Count all permutations that legally press every site of an arbitrary black-and-white path, including the final singleton. [Ferudun, Proposition 4](https://eulersolve.org/papers/amr-030-0046/paper.pdf?v=dc3ebc75fe08#page=3) uses a determinant test, a last vertex and shuffles. Here tied heights, subtraction at the first forbidden visible pair and global cancellation give O(n^5) arithmetic operations also for arbitrary forbidden pairs. The three-color endpoint test alone is equivalent to the old determinant gate. No speedup, priority, shorter-sequence, cycle or mixing claim.

[István Miklós，Dagstuhl 23121 §4.8 第71页第一问](https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume13/issue03/23121/DagRep.13.3.49/DagRep.13.3.49.pdf#page=23)已知多项式时间答案的另一证明。对任意黑白路径精确计数每个顶点都能合法按压的排列，包括最后的单点。[Ferudun 命题4](https://eulersolve.org/papers/amr-030-0046/paper.pdf?v=dc3ebc75fe08#page=3)用行列式、末点和交织计数。三色端点判据本身与行列式等价；这里改为允许同刻、按首条违规可见边扣除失败、全局消去未用时刻。任意禁对的扩展也只需 O(n^5) 次整数运算。不主张加速或首创，不包括非全长、环或混合时间。

**Reported checks** · Lean 4.36.0, Mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842. 24 axiom checks. Clocks.play, fullCount, recurrence, gate, consistent, correct and algorithm verify the full input-to-count identity and finite table specification. Loop implementation, complexity and determinant comparison are on paper. Independent direct-deletion and tied-clock regressions; separate cached TeX build.

[Source · I. Miklós · Dagstuhl Reports 13(3) (2023), 49–73 · §4.8, p. 71](https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume13/issue03/23121/DagRep.13.3.49/DagRep.13.3.49.pdf#page=23)

[Source · Seminar 23121 · report record](https://doi.org/10.4230/DagRep.13.3.49)

[Source · A. Ferudun · known solution, preprint, §§2–3](https://eulersolve.org/papers/amr-030-0046/)

[Source · Bixby–Flint–Miklós · earlier stopping convention](https://doi.org/10.2140/involve.2016.9.41)

[Source · Gutin–Mansour–Severini · horizontal visibility, Corollary 5](https://arxiv.org/pdf/1010.1850#page=2)

[Source · Holroyd–Liggett · proper buildings before Lemma 9](https://arxiv.org/pdf/1403.2448#page=11)

[Source · Cooper–Davis · binary matrix characterizations](https://arxiv.org/abs/1502.07450)

[Source · Cooper–Liming–Whitlatch · prescribed sequences and colorings](https://arxiv.org/abs/2612.12450)

[Source · Ziegler · connectivity, not enumeration](https://hexagonmath.org/2612.09924v1)

## Counting line-stabbable triples of circles by cyclic interval graphs

用循环区间图计数有公共截线的圆三元组

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/dagstuhl-23221-cyclic-interval-triples) · [Record](../data/records/dagstuhl-23221-cyclic-interval-triples.json) · [PDF](https://github.com/zianyan233/dagstuhl-23221-cyclic-interval-triples/blob/2d7c7becf014342962e39061e72cfde6071ec249/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/dagstuhl-23221-cyclic-interval-triples/tree/2d7c7becf014342962e39061e72cfde6071ec249) · [10.5281/zenodo.25835181](https://doi.org/10.5281/zenodo.25835181)

Yuanhongde Wang

[P. Afshani, Dagstuhl 23221, §4.1, p. 176, Open questions 1 and 2](https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume13/issue05/23221/DagRep.13.5.165/DagRep.13.5.165.pdf#page=12). Another proof of the known fractional-Helly order bound and selection improvement. At line depth at most k=min(n,ℓ)≥3 one can keep at least (1/2)√(n/(k−2)) circles with no three on a line. For question 2 use k=min(n,ℓ−1): the exact maximum of unordered stabbable triples for arbitrary planar circles is the integer logarithm of an explicit matrix trace (Theorem 1; n^O(n) rational operations, not a simple general closed form). For k=3 it is min(C(n,3),C(n,2)); for k≥3⌊n/5⌋+min(3,n mod 5) it is C(n,3). The five-position base is the known Eckhoff (2008), Theorem 1, Case 1, k=2 witness; the dense range uses balanced copies of it. The disjoint-disk counting coefficient already follows from Garcia–Lidický–Zerbib (Hexagon v1, Lemma 11.1); the cyclic proof handles overlapping disks. Their Proposition 13.1 gives an all-triples family at depth ≤⌊(n−1)/2⌋+2, stronger for many n. The balanced-copy range is not claimed optimal. Below depth three all feasible counts are zero. No priority, optimal selection or question 3 claim.

[Afshani，Dagstuhl 23221，§4.1，p.176，第 1–2 问](https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume13/issue05/23221/DagRep.13.5.165/DagRep.13.5.165.pdf#page=12)。已知分数 Helly 量级上界和选取改进的另一证明。第 1 问 k=min(n,ℓ)≥3 时可保留至少 (1/2)√(n/(k−2)) 个圆使每线至多截两个。第 2 问 k=min(n,ℓ−1)，对任意平面圆族，可截无序三元组数的有限最大值由显式矩阵迹的整数对数给出（定理 1，n^O(n) 次有理运算，并非一般简短闭式）。k=3 时为 min(C(n,3),C(n,2))；k≥3⌊n/5⌋+min(3,n mod 5) 时为 C(n,3)。五位置基础构造已见 Eckhoff（2008）定理 1，情形 1，k=2；高深度范围使用其均衡复制。不相交圆盘的相同计数系数已由 Garcia–Lidický–Zerbib（Hexagon v1，引理 11.1）的双切线计数推出；本文循环区间证明适用于重叠圆盘。前述 Hexagon v1 命题 13.1 也给出深度至多 ⌊(n−1)/2⌋+2 的全三元组构造，对许多 n 更强，本文均衡复制范围不主张最优。深度不足三的可行实例计数为零。不主张首创、最优选取或回答第 3 问。

**Reported checks** · Lean 4.36.0 and prebuilt compatible Mathlib, Key.lean, 17 checks using only standard axioms. Run sh verify.sh in a prepared Lean/Mathlib environment with Python 3. Build the PDF separately with tectonic --only-cached --untrusted paper/main.tex. Formal: cyclic interval bound; parabola construction; support witness, normal identities, radical test, compact peak, diagonal-sum readout under sample hypotheses, semicircle equality. Paper: passage to cyclic data, regular polygon and copies, sampling, existence of a complete algebraic sample, trace forms, Gram compression, matrix evaluation and complexity. Independent integer checks include six disks and a tilted quintic. No full formalization or general matrix implementation. Attribution-only revision: original Key.lean and check.py byte-identical; author Lean 4.36.0 log retained. Independent Lean 4.37.0 version-guard-only fixture passed 17 reports with warnings treated as errors; isolated Python rerun passed. Revised PDF also verified with two local pdfLaTeX passes.

[Source · Peyman Afshani · Dagstuhl Reports 13(5), §4.1, p. 176, Open questions 1 and 2](https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume13/issue05/23221/DagRep.13.5.165/DagRep.13.5.165.pdf#page=12)

[Source · Eckhoff · European J. Combin. 29(8) (2008), 1872–1880 · Theorem 1, Case 1, k=2 (known five-disk witness)](https://doi.org/10.1016/j.ejc.2008.01.020)

[Source · Garcia–Lidický–Zerbib · Hexagon preprint 2612.00253v1, Lemma 11.1, Corollary 11.2, Proposition 13.1 (related prior work; superseded by v2)](https://hexagonmath.org/pdf/2612.00253v1)

[Source · Garcia–Lidický–Zerbib · Hexagon preprint 2612.00253v2, Lemma 5.2, Corollary 5.3, Proposition 1.4 and §6 (retained results)](https://hexagonmath.org/pdf/2612.00253v2)

[Source · Holmsen · Mathematika 56(1), 86–92 (2010), related prior work](https://doi.org/10.1112/S0025579309000588)

[Source · Alon and Kalai · Proposition 4.1 and Lemmas 4.2–4.3](https://www.tau.ac.il/~nogaa/PDFS/pierce4.pdf#page=10)

[Source · Suk · Theorem 2 and Lemma 5, author version](https://mathweb.ucsd.edu/~asuk/segments121009.pdf#page=3)

[Source · Payne and Wood · point comparison, Lemma 1](https://arxiv.org/pdf/1208.5289)

[Source · Suk · Order 27 (2010), 63–68](https://doi.org/10.1007/s11083-010-9138-4)

[Source · S. Basu · critical points and sign determination](https://arxiv.org/pdf/1409.1534)

[Source · H. P. Le and M. Safey El Din · parametric Hermite matrices, Proposition 10 and Corollary 11](https://arxiv.org/pdf/2011.14136#page=12)

## Counting strict small cuts by capped mass refinement

用截断质量细分计数严格小割

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/stoc-strict-cuts-capped-mass) · [Record](../data/records/stoc-strict-cuts-capped-mass.json) · [PDF](https://github.com/zianyan233/stoc-strict-cuts-capped-mass/blob/94eecda21bbc46efc610a0274caeb19b1a502f8f/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/stoc-strict-cuts-capped-mass/tree/94eecda21bbc46efc610a0274caeb19b1a502f8f) · [10.5281/zenodo.25834814](https://doi.org/10.5281/zenodo.25834814)

Yuanhongde Wang

Another proof of the known two-way strict cut bound, addressing [Karger, §3.2, last paragraph](https://arxiv.org/pdf/cs/9812007#page=7). In every undirected multigraph on n≥2 vertices with nonnegative real costs and minimum cut λ, for every real α>1 put s=ceil(2α). At most 2^(50s) binom(n,s−1) nonempty proper shores have cost < αλ when n≥s−1; otherwise use 2^n. Thus the sharp fixed-α exponent is s−1, including integral 2α. We retain the projection reduction of Xu–Yang and Cong–Xu, but replace the endpoint sampling or packed-tree arguments by a common partition with capped terminal mass and a separate joint contraction count. Deterministic counting, not a running-time bound or a proof for general k. No priority claim.

已知严格小割二分割定理的另一证明，对应 [Karger 作者稿 §3.2 末段](https://arxiv.org/pdf/cs/9812007#page=7)。对任意 n≥2 的非负实权无向多重图，设全局最小割值为 λ。任取实数 α>1，令 s=ceil(2α)。若 n≥s−1，割值严格小于 αλ 的非空真子集至多 2^(50s) binom(n,s−1) 个；否则用 2^n。固定 α 的最优指数为 s−1，含 2α 为整数的端点。沿用 Xu–Yang 与 Cong–Xu 的投影归约，以全族共用的截断质量分区及分块联合收缩计数替代终端抽样或树打包论证。确定性数量界，非枚举时间保证，不推广到一般 k，不主张首次解决。

**Reported checks** · Lean 4.37.0 + Std, one file, 11 standard-axiom reports. Integer-scaled split gains, stopping and potential bounds, pair separation, injection, contraction and Pascal recurrences, and conditional strictCount given projection and terminal certificates. Graph reduction and certificate construction, rationalization, analytic estimates and sharpness are on paper.

[Source · David R. Karger · STOC 1996, 56–63](https://doi.org/10.1145/237814.237829)

[Source · Karger · long version, §3.2, p. 7, final unnumbered question](https://arxiv.org/pdf/cs/9812007#page=7)

[Source · Karger · JACM 47 (2000), 46–76, §3.2](https://doi.org/10.1145/331605.331608)

[Source · Henzinger and Williamson · Information Processing Letters 59 (1996), 41–44](https://doi.org/10.1016/0020-0190%2896%2900079-8)

[Source · Chao Xu and Mingdong Yang · v1, Theorem 2 and pp. 3–4](https://arxiv.org/pdf/2609.10255v1)

[Source · Yu Cong and Chao Xu · v2, Theorems 1 and 3, §3 and Corollary 1](https://arxiv.org/pdf/2609.10255v2)

[Source · Chao Xu · Conjecture 4 and update](https://chaoxu.prof/posts/2019-11-27-bounds-on-cuts.html)

## Covering by Double Disks: Approximation and Parameterized Complexity

双半径圆盘覆盖：近似算法与参数复杂度

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/double-disks-ptas-parameterized-hardness) · [Record](../data/records/double-disks-ptas-parameterized-hardness.json) · [PDF](https://github.com/zianyan233/double-disks-ptas-parameterized-hardness/blob/b421c6dad5a4bc89917ee14919094c58c0747da2/paper/main.pdf) · [Tree · 28 Lean](https://github.com/zianyan233/double-disks-ptas-parameterized-hardness/tree/b421c6dad5a4bc89917ee14919094c58c0747da2) · [10.5281/zenodo.25125895](https://doi.org/10.5281/zenodo.25125895)

Yuanhongde Wang

Addresses both questions in Dagstuhl 25201 §5.1. Q1: PTAS, but no FPTAS or exact polynomial-time algorithm unless P=NP. Q2: without a supplied bound on optimal small-disk support, exact FPT would imply FPT=W[1]. Lean checks core arguments; geometry and complexity bridges are spelled out in the paper.

回答 Dagstuhl 25201 §5.1 两问：有 PTAS，除非 P=NP 否则没有 FPTAS 或精确多项式算法；不给最优解的小圆盘数量上界时，精确 FPT 将推出 FPT=W[1]。Lean 核验核心论证，几何与复杂度衔接见论文。

**Reported checks** · Lean 4.33.1 checks core approximation and reduction arguments (26 modules, 181 standard-axiom reports) and eight exact Python suites reproduce finite checks. The manuscripts supply the remaining geometric and complexity arguments; this is not an end-to-end formalization of executable algorithms.

## Deterministic Sampling for Generalized Monotone Local Search

广义单调局部搜索的确定性采样

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/derandomized-monotone-local-search) · [Record](../data/records/derandomized-monotone-local-search.json) · [PDF](https://github.com/zianyan233/derandomized-monotone-local-search/blob/128dcdd74bc82d7ca706861c45875f28cae183eb/paper/main.pdf) · [Tree · 5 Lean](https://github.com/zianyan233/derandomized-monotone-local-search/tree/128dcdd74bc82d7ca706861c45875f28cae183eb) · [10.5281/zenodo.25224543](https://doi.org/10.5281/zenodo.25224543)

Yuanhongde Wang

[SODA 2026 · Doron-Arad, Kulik and Shachnai, full version §6, “Monotone Local Search”, p. 31 (PDF p. 33)](https://arxiv.org/pdf/2412.02217v2#page=33). An exponential-space deterministic sampler preserves the generalized monotone local search time, including preprocessing. The entire algorithm is deterministic when the extension routine is. Lean verifies six finite results.

[SODA 2026 · Doron-Arad, Kulik and Shachnai, full version §6, “Monotone Local Search”, p. 31 (PDF p. 33)](https://arxiv.org/pdf/2412.02217v2#page=33). 用指数空间保留原时间界（含预处理）；扩展过程也确定时，才得到完全确定的算法。Lean 核验六项有限结论。

**Reported checks** · Lean 4.33.1 checks six finite results on split selection, local and combined covers, the layer bound and hidden witnesses. Machine costs, extension success and adaptive query indistinguishability are proved in the paper.

[Source · SODA 2026 · Doron-Arad, Kulik and Shachnai, full version §6, “Monotone Local Search”, p. 31 (PDF p. 33)](https://arxiv.org/pdf/2412.02217v2#page=33)

## Dimension gaps beyond self-affine sponges

自仿射海绵之外的维数间隙

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/dimension-gaps-beyond-self-affine-sponges) · [Record](../data/records/dimension-gaps-beyond-self-affine-sponges.json) · [PDF](https://github.com/zianyan233/dimension-gaps-beyond-self-affine-sponges/blob/6c0331f8d31ac1463e8ff4f98ad3fdcff40e4a34/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/dimension-gaps-beyond-self-affine-sponges/tree/6c0331f8d31ac1463e8ff4f98ad3fdcff40e4a34) · [10.5281/zenodo.25741494](https://doi.org/10.5281/zenodo.25741494)

Yuanhongde Wang

[Das–Simmons, Questions 9.4, p. 131](https://d-nb.info/1132306523/34#page=47). In every dimension at least three there are real-analytic expanding repellers that are not finite self-affine attractors, with a log-periodic law of dimension strictly above the supremum over invariant probabilities. The gap survives sparse couplings and small triangular perturbations preserving symbolic projections. No general variational formula is claimed.

[Das–Simmons，Questions 9.4，第131页](https://d-nb.info/1132306523/34#page=47)。在每一维 d≥3 构造实解析膨胀排斥子，其集合不是任何有限自仿射吸引子。对数周期乘积律的维数严格超过所有不变概率测度的维数上确界。稀疏耦合和保持符号投影的小三角扰动均保留间隙；不声称一般变分公式。

**Reported checks** · Lean 4.36.0 with Mathlib; sh verify.sh with compiled dependencies on LEAN_PATH. Twelve standard axiom reports. Chord.compare proves a finite comparison from increment and terminal data. Coding.gap and Coding.residualGap prove Hausdorff-dimension transfer and density given compatible Hölder maps, a reference margin and open observation tests. Constructing these inputs, sparse coupling and the exclusions of affine models are paper proofs. Seven-page offline TeX build.

[Source · Das and Simmons, Invent. Math. 210 (2017), 85–134, §9 Questions 9.4, p. 131](https://d-nb.info/1132306523/34#page=47)

[Source · Original article](https://doi.org/10.1007/s00222-017-0725-5)

[Source · Correction: scope of Theorems 2.7–2.11 and 2.15](https://doi.org/10.1007/s00222-025-01395-0)

[Source · Barral and Brunet, related inhomogeneous measures in fractal percolation](https://arxiv.org/abs/2505.11721v3)

## Disjoint descents and the online matching upper bound

不交下降对与在线匹配上界

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/stoc-kvv-disjoint-descents) · [Record](../data/records/stoc-kvv-disjoint-descents.json) · [PDF](https://github.com/zianyan233/stoc-kvv-disjoint-descents/blob/decdf26cbc54dbe7b62522b13c2b0f78acb481b7/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/stoc-kvv-disjoint-descents/tree/decdf26cbc54dbe7b62522b13c2b0f78acb481b7) · [10.5281/zenodo.25834386](https://doi.org/10.5281/zenodo.25834386)

Yuanhongde Wang

Another proof of the known [KVV upper bound, §3, Theorem 2 and Lemmas 13, 14, 16](https://ics.uci.edu/~vazirani/KVV.pdf#page=6). For each n and every randomized one-sided irrevocable integral matcher on n+n vertices promised a perfect matching, some fixed input bounds its expected size by RANDOM's on the complete triangle. Post-decision ranks and reversible deletion identify the greedy deficit under uniform row relabeling with the maximum number of disjoint adjacent descents. The paper recovers Feige's mean and derives a renewal law and a threshold limit. Not a solution to §4 Question 1.

已知定理的另一证明：[KVV 第 3 节定理 2 和引理 13、14、16](https://ics.uci.edu/~vazirani/KVV.pdf#page=6)。每个 n 下，对任一使用独立私有随机性的单侧在线不可撤回整数匹配算法，在两侧各 n 点且有完美匹配的输入中，存在固定图和顺序，使期望匹配数不超过 RANDOM 在完整三角图上的期望。用决策后秩与可逆删字，把均匀重排行的三角图上贪心缺额的分布等同于最大不交相邻下降数的分布，恢复 Feige 精确均值，给出更新过程表示及阈值极限。不解答第 4 节问题 1。

**Reported checks** · Lean 4.37.0, Std, eleven axiom reports using only propext, Classical.choice and Quot.sound. All-score bijection, residual identity, packing optimum, common-digit domination, fixed-priority realization and inverse rank codes for prefix-dependent listings. Policy interpretation and its link to the priority rank formula, probability, averaging, minimax, series, limits and cost bounds are on paper. Independent exact checks through n=8 and residual sizes through 7.

[Source · Karp–Vazirani–Vazirani, STOC 1990, 352–358](https://doi.org/10.1145/100216.100262)

[Source · KVV §3, p. 357, Theorem 2 and Lemmas 13, 14, 16](https://ics.uci.edu/~vazirani/KVV.pdf#page=6)

[Source · Feige, Building Bridges II, 235–255](https://doi.org/10.1007/978-3-662-59204-5_7)

[Source · Feige, preprint Theorem 6; also §3 and Appendix B](https://arxiv.org/pdf/1812.11774#page=5)

[Source · Kitaev, FPSAC 2002 version, Theorem 32 and Example 33](https://igm.univ-mlv.fr/~fpsac/FPSAC02/ARTICLES/Kitaev.pdf#page=14)

[Source · Mohammad Abdulaziz and Christoph Madlener, A Formal Analysis of RANKING, ITP 2023, LIPIcs 268, 3:1–3:18](https://doi.org/10.4230/LIPIcs.ITP.2023.3)

## Disjoint partitions do not detect a triangle obstruction to volume

不交分割无法检出的体积多项式三角覆盖障碍

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/annals-lorentzian-triangle-cover) · [Record](../data/records/annals-lorentzian-triangle-cover.json) · [PDF](https://github.com/zianyan233/annals-lorentzian-triangle-cover/blob/8eea77b1c077b3429fe42588b7a329ac417db77a/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/annals-lorentzian-triangle-cover/tree/8eea77b1c077b3429fe42588b7a329ac417db77a) · [10.5281/zenodo.25834845](https://doi.org/10.5281/zenodo.25834845)

Yuanhongde Wang

Another proof of the known affirmative answers to [Brändén–Huh, Question 4.9(1)–(4), pp. 873–874](https://annals.math.princeton.edu/wp-content/uploads/annals-v192-n3-p04-s.pdf#page=53). An integer Lorentzian sextic in four variables lies outside the closure of the union of projective volume polynomials over all algebraically closed fields. The [authors’ cubic](https://arxiv.org/pdf/1902.03719v8#page=47) fails a bipartition and the [Huh–Michałek–Wang–Xiao quartic](https://arxiv.org/pdf/2610.34562#page=29) fails a three-block partition. Here a block contraction certificate proves all partitions of six labelled nonnegative directions coefficientwise; an overlapping two-cover from their Theorem 1.2 excludes the form. Openness and unbounded ratios on independent products are additional results. No assertion about all coalesced multiset tests, minimum degree or priority.

[Brändén–Huh 问题 4.9(1)–(4)，第 873–874 页](https://annals.math.princeton.edu/wp-content/uploads/annals-v192-n3-p04-s.pdf#page=53)四个已知肯定答案的另一证明。同一个四元整系数 Lorentzian 六次式不在所有代数闭域上射影体积多项式之并的闭包内。[原作者三次式](https://arxiv.org/pdf/1902.03719v8#page=47)违反二分割，[Huh–Michałek–Wang–Xiao 四次式](https://arxiv.org/pdf/2610.34562#page=29)违反三块分割。本稿通过块合并逐系数证明所有六标签非负方向的分割检验成立，改以该文定理 1.2 的重叠二重覆盖排除体积实现。开集和独立乘积比值无界是附加结果。不声称通过合并重复标签后的全部多重集检验，不主张次数最小或方法首创。

**Reported checks** · Lean 4.36.0 and precompiled Mathlib, 13 standard-axiom reports. Checked: index enumeration, positive support, 35 pivot tests, quadratic signs, nondecomposition of the three-block cover, normalization, closedness, exact gap, four exclusions conditional on the common cover inequality and the numerical power bound. Geometry, derivative interpretation, inertia, Lorentzian criterion, partition argument, openness and products are on paper. Standard-library Python checks all leading determinants and 262442 strict coefficient comparisons. Use a trusted package, Python 3.9+ and a preconfigured nonempty LEAN_PATH of trusted absolute dependency directories. Inspect the Lean version and path yourself. The source script refuses an empty path; the distributor wrapper prepends the package directory and can invoke lake env on an empty or unset path, potentially fetching dependencies. TeX is built separately.

[Source · Petter Brändén and June Huh · Lorentzian polynomials · Annals of Mathematics 192 (2020), 821–891 · Question 4.9, pp. 873–874](https://annals.math.princeton.edu/wp-content/uploads/annals-v192-n3-p04-s.pdf#page=53)

[Source · Brändén–Huh · journal record · DOI 10.4007/annals.2020.192.3.4](https://annals.math.princeton.edu/2020/192-3/p04)

[Source · Brändén–Huh · revised manuscript v8 · footnote 15, p. 47](https://arxiv.org/pdf/1902.03719v8#page=47)

[Source · June Huh, Mateusz Michałek, Botong Wang and Jian Xiao · Correlation inequalities for volume polynomials · Theorem 1.2 and Corollary 1.3](https://arxiv.org/pdf/2610.34562#page=4)

[Source · Huh–Michałek–Wang–Xiao · Examples 5.3–5.4](https://arxiv.org/pdf/2610.34562#page=29)

## Distortion of Heisenberg word balls

海森堡字度量球的失真

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/acta-a5-heisenberg-word-balls) · [Record](../data/records/acta-a5-heisenberg-word-balls.json) · [PDF](https://github.com/zianyan233/acta-a5-heisenberg-word-balls/blob/15e0cd8f48d860cd6852ca3f86815ae61982d847/paper/main.pdf) · [Tree · 6 Lean](https://github.com/zianyan233/acta-a5-heisenberg-word-balls/tree/15e0cd8f48d860cd6852ca3f86815ae61982d847) · [10.5281/zenodo.25445277](https://doi.org/10.5281/zenodo.25445277)

Yuanhongde Wang

[Naor–Young, Question A.5](https://intlpress.com/site/pub/files/_fulltext/journals/acta/2022/0229/0001/ACTA-2022-0229-0001-a002.pdf#page=141). Six modules and 17 standard-axiom checks verify the exact negative answer at q = 2. The general-q proof is on paper.

[Naor–Young 问题 A.5](https://intlpress.com/site/pub/files/_fulltext/journals/acta/2022/0229/0001/ACTA-2022-0229-0001-a002.pdf#page=141)。六个模块与 17 项公理检查验证 q = 2 的否定答案；一般 q 在论文中证明。

**Reported checks** · Lean 4.33.1 and pinned Mathlib: six source modules, the literal q = 2 finite-infimum endpoint on the original four-generator word metric, and 17 checks using only standard axioms. The general-q estimates, exact block constants and fixed-target refinement are proved in the manuscript rather than formalized. An independent exact Python regression passed.

[Source · Acta Mathematica 229 (2022) · Naor–Young, Appendix A, Question A.5, p. 195](https://intlpress.com/site/pub/files/_fulltext/journals/acta/2022/0229/0001/ACTA-2022-0229-0001-a002.pdf#page=141)

## Editing to a biclique and isolates: another proof via an exact cut identity

编辑为完全二部图与孤点：用精确割恒等式给出的另一证明

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/dagstuhl-biclique-isolates-exact-cut) · [Record](../data/records/dagstuhl-biclique-isolates-exact-cut.json) · [PDF](https://github.com/zianyan233/dagstuhl-biclique-isolates-exact-cut/blob/4e3b9c12147275fb4928e7504d6cb268801234c2/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/dagstuhl-biclique-isolates-exact-cut/tree/4e3b9c12147275fb4928e7504d6cb268801234c2) · [10.5281/zenodo.25741685](https://doi.org/10.5281/zenodo.25741685)

Yuanhongde Wang

[Fernau, Dagstuhl 14071 §4.2, p. 54, second problem](https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume04/Issue02/14071/DagRep.4.2.38/DagRep.4.2.38.pdf#page=17). Another proof of the [known NP-completeness theorem](https://www.uni-marburg.de/de/fb12/arbeitsgruppen/algorith/paper/clique-edit-wads15.pdf#page=7) for editing to one biclique plus isolates, with both shores free. On connected bipartite inputs of diameter four the reduction gives an affine edit formula and two optimal target edge sets per maximum labelled cut.

[Fernau，Dagstuhl 14071 §4.2 第54页第二问](https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume04/Issue02/14071/DagRep.4.2.38/DagRep.4.2.38.pdf#page=17)。[已知 NP 完全性定理](https://www.uni-marburg.de/de/fb12/arbeitsgruppen/algorith/paper/clique-edit-wads15.pdf#page=7)的另一证明：增删边得到一个完全二部图和若干孤点，两部均不预先指定。归约产生直径四的连通二分图，最优编辑数是最大割值的仿射函数，每个最大带标号割对应两个最优目标边集。

**Reported checks** · Lean 4.36.0 and pinned Mathlib, one module, 18 standard-axiom checks. Islands.reduction constructs the design and proves the integer threshold equivalence including disjoint nonempty shores and edit costs. The bit complexity, NP classification, diameter and full optimizer bijection are proved on paper. Separate finite regression passed.

[Source · Henning Fernau · Edit into Biclique &amp; Isolates · Dagstuhl Reports 4(2), §4.2, p. 54 (2014)](https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume04/Issue02/14071/DagRep.4.2.38/DagRep.4.2.38.pdf#page=17)

[Source · Hüffner, Komusiewicz &amp; Nichterlein · WADS 2015, Theorem 5 (complementary problem)](https://www.uni-marburg.de/de/fb12/arbeitsgruppen/algorith/paper/clique-edit-wads15.pdf#page=7)

[Source · Damaschke &amp; Mogren · Editing the Simplest Graphs · WALCOM 2014](https://www.cse.chalmers.se/~ptr/esg.pdf)

[Source · Gillis &amp; Vavasis · Mathematics of Operations Research 43(4), Theorem 1](https://doi.org/10.1287/moor.2017.0895)

[Source · Dan et al. · MFCS 2018, Theorem 7](https://doi.org/10.4230/LIPIcs.MFCS.2018.41)

## Escaping perfect sumsets in locally compact abelian groups

局部紧阿贝尔群中两个非紧完美集的和

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/annals-escaping-perfect-sumsets) · [Record](../data/records/annals-escaping-perfect-sumsets.json) · [PDF](https://github.com/zianyan233/annals-escaping-perfect-sumsets/blob/ba37565fd4caa962fe3f4ea8884d7d359c31ff40/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/annals-escaping-perfect-sumsets/tree/ba37565fd4caa962fe3f4ea8884d7d359c31ff40) · [10.5281/zenodo.25835690](https://doi.org/10.5281/zenodo.25835690)

Yuanhongde Wang

[Moreira–Richter–Robertson, Annals of Mathematics 189 (2019), §6, p. 648, Question 6.5 (Chaika)](https://annals.math.princeton.edu/wp-content/uploads/annals-v189-n2-p04-s.pdf#page=44). A real-line version and a locally compact abelian extension, with another proof of the known discrete result. In every noncompact second-countable locally compact Hausdorff abelian group, each Haar measurable set of positive upper density along some Følner sequence contains B+C for two closed noncompact sets. In the nondiscrete case both can additionally be perfect; on the line both are unbounded. Perfectness is an added conclusion. No assertion for all nonabelian groups or of priority. The full argument is on paper; Lean verifies extraction and closure from the stated sampling and block assumptions.

[Moreira–Richter–Robertson，Annals of Mathematics 189 (2019)，§6，第 648 页问题 6.5（Chaika）](https://annals.math.princeton.edu/wp-content/uploads/annals-v189-n2-p04-s.pdf#page=44)。给出实线版本及局部紧阿贝尔群推广；离散部分为已知定理的另一证明。在任意非紧第二可数局部紧 Hausdorff 阿贝尔群中，沿某个 Følner 序列上密度为正的每个 Haar 可测集都逐点包含两个闭非紧集之和。非离散时还可使两者均无孤立点，实线上即两个无界完美集。完美性为附加结论。不涵盖任意非交换群，不主张首创。全文纸证，Lean 从取样与块回归条件推出抽取及闭包结论。

**Reported checks** · Lean 4.36.0, Mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842, precompiled imports on LEAN_PATH. sh verify.sh: exit 0, ten standard-axiom reports. Escaping.fromSample proves simultaneous escape and construction from a nonzero symmetric dominated sampling law, convergence on cylinder tests, compact escape, and, for perfectness, small stable blocks and almost sure returns. Escaping.fusion verifies the deterministic extension and both perfect noncompact closures. The production of the hypotheses (Haar sampling, ergodic model, opposite-shift symmetry, convergence and block recurrence), translation back and line corollary are paper proofs. Independent literal Lean 4.37 warning-as-error replay passed all 10 standard-only axiom reports.

[Source · J. Moreira, F. K. Richter and D. Robertson · Annals of Mathematics 189 (2019), 605–652 · Question 6.5, p. 648](https://annals.math.princeton.edu/wp-content/uploads/annals-v189-n2-p04-s.pdf#page=44)

[Source · A proof of a sumset conjecture of Erdős · Theorems 1.2 and 1.3, pp. 606–607](https://doi.org/10.4007/annals.2019.189.2.4)

[Source · Host · Discrete Analysis 2019:19, §3](https://doi.org/10.19086/da.11129)

[Source · Kra–Moreira–Richter–Robertson · A short proof of Erdős's B+C conjecture, §4](https://arxiv.org/pdf/2603.27258v2#page=5)

[Source · Li–Su · Theorem 2.1 and §2.9, countable abelian groups](https://arxiv.org/pdf/2610.39637v1#page=5)

[Source · Hernández–Kousek–Radić · Corollary C, initial sums in the integers](https://arxiv.org/pdf/2510.18788#page=3)

[Source · Gazor–Yu–Gazor · Cantor sets in locally compact groups, §3](https://www.jams.jp/scm/contents/e-2006-9/2006-88.pdf)

## Exactly d trees for constant stretch in Euclidean d-space

欧氏 d 维空间常数伸长树覆盖的精确树数为 d

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/soda-euclidean-tree-cover-d) · [Record](../data/records/soda-euclidean-tree-cover-d.json) · [PDF](https://github.com/zianyan233/soda-euclidean-tree-cover-d/blob/d8351fe846d01e1d33415df9769d4633a9b963c9/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/soda-euclidean-tree-cover-d/tree/d8351fe846d01e1d33415df9769d4633a9b963c9) · [10.5281/zenodo.25736617](https://doi.org/10.5281/zenodo.25736617)

Yuanhongde Wang

[Bikeev–Kupavskii–Turevskii, SODA 2026, §5](https://arxiv.org/pdf/2508.16875#page=10). A paper proof of the exact minimum d for ordinary constant-stretch covers of finite Euclidean sets. Lean checks selected scan and four-point lemmas, not the end-to-end theorem.

[SODA 2026 原题，作者版 §5](https://arxiv.org/pdf/2508.16875#page=10)。纸面证明普通常数伸长覆盖恰需 d 棵树。Lean 核验部分扫描和四点引理，不是主定理的整体形式化。

**Reported checks** · Lean 4.36.0 with local Mathlib, one file, 11 standard-axiom reports. Checks scan accounting and descent, quiet windows under stated observations, two scalar margins, and four-point gate inequalities. The construction, scale selection, topology, limiting argument and terminal reduction are on paper. Independent finite grid regression and cached TeX compilation passed.

[Source · SODA 2026 · Bikeev–Kupavskii–Turevskii, pp. 3459–3471](https://doi.org/10.1137/1.9781611978971.125)

[Source · Author version, unnumbered question following Theorem 1, p. 2](https://arxiv.org/pdf/2508.16875#page=2)

[Source · Author version, §5, p. 10](https://arxiv.org/pdf/2508.16875#page=10)

## First hits in regular graphs: another proof of the independent-set bound

正则图中首个入选邻点：独立集极值定理的另一证明

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/inventiones-first-hit-independent-sets) · [Record](../data/records/inventiones-first-hit-independent-sets.json) · [PDF](https://github.com/zianyan233/inventiones-first-hit-independent-sets/blob/237e0cc5b59ad9db09f6ba294c53e0cd9e7783db/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/inventiones-first-hit-independent-sets/tree/237e0cc5b59ad9db09f6ba294c53e0cd9e7783db) · [10.5281/zenodo.25835452](https://doi.org/10.5281/zenodo.25835452)

Yuanhongde Wang

Another proof of the known Kahn–Zhao answer to [Sah–Sawhney–Stoner–Zhao, Question 1.1](https://arxiv.org/pdf/1809.09462v3#page=1). Among all nonempty finite simple d-regular graphs, for each integer d ≥ 1 the geometric per-vertex independent-set count is maximized exactly by disjoint unions of K_{d,d}; at d = 0 every nonempty edgeless graph gives 2. The positive common activity extension, including equality, is also known [from the irregular theorem, 1.5](https://arxiv.org/pdf/1805.04021v3#page=3). [Perkins’s second proof in Zhao, Theorem 7.2, (11)–(12)](https://yufeizhao.com/research/extremal-regular-graphs.pdf#page=12) already avoids the free graph. Its one-neighbor layer comparison gives the same scalar inequality and even the coefficientwise sign. Here a marked site and its specified prefix give an exact missing-label identity before aggregation. A sorted order separates the marginal spread from these losses; the unequal-activity inequalities give a conditional marginal hull. We retain the occupancy-to-partition-function step of [Davies et al.](https://arxiv.org/pdf/1508.04675). No priority or new fixed-size claim. FirstHit.allMaximizers compares the normalized count across all nonempty finite orders.

[Sah、Sawhney、Stoner、Zhao 第 1.1 题](https://arxiv.org/pdf/1809.09462v3#page=1)已知 Kahn–Zhao 答案的另一证明。对每个整数 d≥1，在所有非空有限简单 d 正则图中，独立集数的 n 次方根（n 为顶点数）恰由若干 K_{d,d} 的不交并最大化；正共同活度的配分函数界及等号刻画也是[非正则图定理 1.5](https://arxiv.org/pdf/1805.04021v3#page=3)的已知推论。零度时任一非空无边图的归一化值均为 2。[Zhao 综述定理 7.2 的 Perkins 第二证，式 (11)–(12)](https://yufeizhao.com/research/extremal-regular-graphs.pdf#page=12) 已不需自由图，其单邻点删除的相邻层比较还可推出同一标量界及逐系数非负性。本稿保留标记点和指定前缀，先给出缺失标签恒等式，再按边缘排序把边缘差项与缺失项分开；异权时刻画条件边缘凸包。沿用 [Davies 等](https://arxiv.org/pdf/1508.04675) 从占据率到配分函数的步骤。不主张首创或新的固定大小界。FirstHit.allMaximizers 直接比较同度数、任意非空有限阶图的归一化计数。

**Reported checks** · Local replay: sh verify.sh from a trusted root with native Lean 4.36.0 and Python 3.15.2 on PATH and an exported, nonempty LEAN_PATH of trusted precompiled dependencies (Mathlib manifest fc4f59e577feb1a4956671bc04ac18aaaf8cd842). The local script requires this path. The publisher wrapper prepends . when nonempty, without checking empty or relative components, directories or direct imports. With the path empty or unset it uses lake env; Git dependencies in lakefile.toml may trigger resolution or downloads. That branch was not run. TOOLBIN is not used; lean --version reports but does not enforce a version. python3 -B check.py suppresses bytecode writes, not import paths or startup hooks. No isolation or offline guarantee: enforce network restrictions externally. TeX is a separate cached build. 35 standard-axiom reports; exact regression passed. FirstHit.question11, realizes and allMaximizers cover normalization, attainment and equality across orders, including degree zero. weightedMaximizers addresses positive activity. labelIdentity and markedStrict certify marked losses. Sorting, the marginal hull, polynomial recursion and layer bridge remain paper proofs. Independent literal Lean 4.37 warning-as-error replay passed all 35 standard-only axiom reports.

[Source · Sah–Sawhney–Stoner–Zhao · Inventiones mathematicae 221 (2020), 665–711](https://doi.org/10.1007/s00222-020-00956-9)

[Source · Author version v3, §1.1, Question 1.1, pp. 1–2](https://arxiv.org/pdf/1809.09462v3#page=1)

[Source · J. Kahn · bipartite entropy bound, Combin. Probab. Comput. 10 (2001), 219–237](https://doi.org/10.1017/S0963548301004631)

[Source · Zhao · Combinatorics, Probability and Computing 19 (2010), 315–320, including Kahn's bipartite bound](https://arxiv.org/pdf/0909.3354)

[Source · Y. Zhao · American Mathematical Monthly 124 (2017), 827–843, §7 pp. 838–839, second proof of Theorem 7.2 (Perkins), (11)–(12)](https://yufeizhao.com/research/extremal-regular-graphs.pdf#page=12)

[Source · Davies–Jenssen–Perkins–Roberts · Theorem 1 and equation (6)](https://arxiv.org/pdf/1508.04675)

[Source · Sah–Sawhney–Stoner–Zhao · irregular graph extension, Theorems 1.2 and 1.5, pp. 2–3](https://arxiv.org/pdf/1805.04021v3#page=2)

[Source · Davies–Jenssen–Perkins–Roberts · stability via occupancy](https://arxiv.org/pdf/1704.07784)

[Source · Mani–Mittal · fixed-size comparison, Hexagon 2612.02552v1](https://hexagonmath.org/pdf/2612.02552v1)

[Source · Fixed-size comparison · separate public formalization](https://github.com/cosecantai/kahns-conjecture)

[Source · Bach · Lovász extension, Chapter 3](https://arxiv.org/abs/1111.6453)

## How block width controls regular expression intersection

块宽如何决定正则表达式求交的代价

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/tocl-block-width-regex-intersection) · [Record](../data/records/tocl-block-width-regex-intersection.json) · [PDF](https://github.com/zianyan233/tocl-block-width-regex-intersection/blob/fbfdb5945cbb108604c8a2360c22d7ccd7d62ceb/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/tocl-block-width-regex-intersection/tree/fbfdb5945cbb108604c8a2360c22d7ccd7d62ceb) · [10.5281/zenodo.25834453](https://doi.org/10.5281/zenodo.25834453)

Yuanhongde Wang

[Gelade and Neven, TOCL 13(1), §6, public manuscript p. 19](https://www.cs.utexas.edu/~tocl/a/401neven.pdf#page=19). Alternative proof of polynomial compilability, not a claim of first resolution. Over a fixed finite alphabet, products of bounded-width explicit dictionaries (one word length per table) allow deterministic polynomial-time complement and arbitrary finite intersection into ordinary unshared regular expressions. Row boundaries may differ; delimited record files are included. Instead of converting a layered automaton we condition on a strip of at most w−⌈w/r⌉ letters for r positive-length rows of width at most w. Additional results: over at least two letters, polynomial output even for all pairs of rows under an arbitrary width allowance W(n) holds iff W is bounded. Uniform rectangular interval fibers give exact minima and unambiguous normalized optima. No classification of all tractable inputs or sharp degree for every fixed width.

[Gelade 与 Neven，TOCL 13(1) §6，公开稿第 19 页末句](https://www.cs.utexas.edu/~tocl/a/401neven.pdf#page=19)。已知多项式可编译性的另一证明，不主张首解。固定有限字母表，输入为常数宽显式词表块的串联，每块内等长，不同行的块界可错开。取补及任意有限行求交都能在确定性多项式时间输出无共享普通正则表达式；也允许分隔记录文件。区别于分层自动机转换，r 行宽至多 w 的正长度行只需对至多 w−⌈w/r⌉ 个中间字母作条件分解。自加结论：至少两字母时，任意宽度上限 W(n) 下连两行交总有多项式大小输出也当且仅当 W 有界。一致矩形区间纤维给出精确最优代价及归一化最优式无歧义性。非全部可解类分类，不断言每一宽度的最优次数。

**Reported checks** · Preinstall Lean 4.37.0 (Std) and Python 3. From a trusted root run LEAN_PATH=. sh verify.sh; keep LEAN_PATH nonempty to avoid Lake resolution in a portable wrapper. Tested with -j1, 24 axiom reports, Python 3.15.2. Full row semantics for the history compiler, height and node bounds, local strip assembly and spacing inequalities, and conditional leaf accounting are checked. The refined strip recursion, time analysis, files, normalization, fiber and rigidity theorems, and lower-bound families are paper proofs. Independent finite regression only. Build separately with tectonic --only-cached --untrusted paper/main.tex (tested 0.17.0).

[Source · W. Gelade and F. Neven · TOCL 13(1), 4:1–4:19 (2012), §6](https://doi.org/10.1145/2071368.2071372)

[Source · Public journal manuscript · p. 19, last sentence of §6](https://www.cs.utexas.edu/~tocl/a/401neven.pdf#page=19)

[Source · Gelade and Neven · STACS 2008, 325–336, §6](https://doi.org/10.4230/LIPIcs.STACS.2008.1354)

[Source · Cseresnyes and Seiwert · Prop. 3.2, Thm. 5.4 and §5.3](https://arxiv.org/pdf/2012.15617)

[Source · Molina Lovett and Shallit · ICALP 2019, Lemma 2](https://doi.org/10.4230/LIPIcs.ICALP.2019.121)

[Source · Gruber and Johannsen · FoSSaCS 2008, 273–286](https://www.ifi.lmu.de/institut/personen/jjohannsen/jj_papers/regex.pdf)

[Source · Gruber and Holzer · MFCS 2021, Article 52](https://doi.org/10.4230/LIPIcs.MFCS.2021.52)

[Source · Mousavi · Lower Bounds on Regular Expression Size](https://arxiv.org/abs/1712.00811)

[Source · Snir · ICALP 1980, 621–631](https://doi.org/10.1007/3-540-10003-2_103)

[Source · Dörfler and Rogovskyy · §7, monotone formula framework](https://arxiv.org/pdf/2611.06608)

## Johnson packings and the 8/7-Rayleigh conjecture

约翰逊图装填与 8/7-Rayleigh 猜想

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/annals-rayleigh-johnson-packings) · [Record](../data/records/annals-rayleigh-johnson-packings.json) · [PDF](https://github.com/zianyan233/annals-rayleigh-johnson-packings/blob/d34bc549f88ea6cfa0fa26735266140e4fc8e0d4/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/annals-rayleigh-johnson-packings/tree/d34bc549f88ea6cfa0fa26735266140e4fc8e0d4) · [10.5281/zenodo.25835412](https://doi.org/10.5281/zenodo.25835412)

Yuanhongde Wang

An alternative construction for the known negative answer to [Brändén–Huh, Conjecture 3.12](https://annals.math.princeton.edu/wp-content/uploads/annals-v192-n3-p04-s.pdf#page=37). A rank-seven matroid on fourteen elements gives 100/87 > 8/7. Lean checks basis exchange, four counts, failure of the quantified condition and the ratio via Mathlib formal partial derivatives. The converse is cited. Nonrepresentability, exclusion of free extensions and coextensions, reweighting, the general deletion criterion and counting are paper results.

[Brändén–Huh 猜想 3.12](https://annals.math.princeton.edu/wp-content/uploads/annals-v192-n3-p04-s.pdf#page=37) 已知否定答案的另一构造。14 元秩 7 拟阵给出 100/87 > 8/7。Lean 验证基交换、四格计数、全称条件失败，并用 Mathlib 形式偏导直接验证比值。逆向引用原定理。不可表示性、排除自由扩张和余扩张、改权上界、一般删基判据及计数为纸面证明。

**Reported checks** · Lean 4.36.0 with Mathlib, one file, 17 standard-axiom checks. Packing.counterexample uses the basis exchange definition; Packing.polynomial_ratio uses MvPolynomial.pderiv and eval. No bundled Matroid or analytic calculus bridge. Independent Python regression checks all 2695 ridges against 2383 bases, contraction ranks, circuit covers and negative controls. TeX built separately. Independent literal Lean 4.37 warning-as-error replay passed all 17 standard-only axiom reports.

[Source · Brändén–Huh, Annals of Mathematics 192 (2020), 821–891, Conjecture 3.12, p. 857](https://annals.math.princeton.edu/wp-content/uploads/annals-v192-n3-p04-s.pdf#page=37)

[Source · Definition 2.18, p. 840](https://annals.math.princeton.edu/wp-content/uploads/annals-v192-n3-p04-s.pdf#page=20)

[Source · Brändén–Huh, Theorem 3.10 (6) ⇒ (8), p. 856](https://annals.math.princeton.edu/wp-content/uploads/annals-v192-n3-p04-s.pdf#page=36)

[Source · ICARM · ternary witness, Divoux–Wang Family 1 and Eur Family 4](https://raw.githubusercontent.com/icarm/matroid-correlation-constants/main/src/mathematics.ts)

[Source · McBee, Exchange inequalities and the correlation constants of fields, §§5–7, including Divoux–Wang's free construction](https://hexagonmath.org/pdf/2612.01434v1#page=6)

[Source · Graham–Sloane · Lower bounds for constant weight codes](https://doi.org/10.1109/TIT.1980.1056141)

[Source · Bansal–Pendavingh–van der Pol · Theorem 7](https://arxiv.org/pdf/1206.6270v5#page=4)

[Source · Nelson–van der Pol · Doubly exponentially many Ingleton matroids, Lemma 4.2](https://arxiv.org/pdf/1710.01924#page=10)

## Left and right turns in path compression: a top-down proof of the inverse-Ackermann bound

路径压缩中的左右转：逆 Ackermann 界的自顶向下证明

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/dagstuhl-25191-path-compression-turns) · [Record](../data/records/dagstuhl-25191-path-compression-turns.json) · [PDF](https://github.com/zianyan233/dagstuhl-25191-path-compression-turns/blob/def666288953f81cae0d982710949e20e737866c/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/dagstuhl-25191-path-compression-turns/tree/def666288953f81cae0d982710949e20e737866c) · [10.5281/zenodo.25833692](https://doi.org/10.5281/zenodo.25833692)

Yuanhongde Wang

[Tarjan, Dagstuhl Seminar 25191, §5.3, p. 17](https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume15/issue05/25191/DagRep.15.5.1/DagRep.15.5.1.pdf#page=17). An alternative proof of the known O(n + m α(m,n)) bound for full compression with rank or size linking, not a first solution. The rank bound already follows directly from the inequalities posed in [the 2013 exercise attributed to Seidel](https://www.cs.princeton.edu/courses/archive/spring13/cos528/COS528ProblemSet1.pdf#page=2). This proof builds an ordered cut tree before counting vertices. It controls each vertex by the square root of its height plus the column parameter, without requiring an exponential tail in the cut argument. The matching obstruction concerns turn caps of these trees only, not algorithmic time.

[Tarjan，Dagstuhl 研讨会 25191，§5.3 第 17 页](https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume15/issue05/25191/DagRep.15.5.1/DagRep.15.5.1.pdf#page=17)。按秩或大小链接、完全路径压缩的已知 O(n + m α(m,n)) 界的另一证明，不是首次解题。按秩的界已可从[2013 年归于 Seidel 的习题](https://www.cs.princeton.edu/courses/archive/spring13/cos528/COS528ProblemSet1.pdf#page=2)所列待证不等式直接推出。本文先构造有序切割树，再按各顶点高度的平方根与列参数计费；切割论证无需指数尾界。额外转向次数的必要性只针对这种树证书，不是算法时间下界。

**Reported checks** · Lean 4.37.0: one user module (Key.lean), one direct import (Std), no Mathlib. All 18 axiom reports use only standard axioms. Atlas.build and Packing.splitCost, evaluate and moment verify the square trees, dissection and pointwise charging estimate. History.balanced derives both numerical inverse bounds from local records, target membership and layer counts. Concrete forest semantics, runtime, general powers and the certificate obstruction are paper proofs. Independent standard-library regressions and separate cached PDF build passed.

[Source · R. E. Tarjan, Dagstuhl Reports 15(5) (2025), §5.3, p. 17](https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume15/issue05/25191/DagRep.15.5.1/DagRep.15.5.1.pdf#page=17)

[Source · Seidel and Sharir, SIAM J. Comput. 34(3), 515–525 (2005), Main Lemma](https://doi.org/10.1137/S0097539703439088)

[Source · Seidel and Sharir, author version, §§2, 4–5](https://www.cs.tau.ac.il/~michas/ufind.pdf)

[Source · Tarjan, J. ACM 22(2), 215–225 (1975), pp. 219, 221](https://doi.org/10.1145/321879.321884)

[Source · Princeton COS 528, Spring 2013, Problem Set 1, Problem 3, from Seidel](https://www.cs.princeton.edu/courses/archive/spring13/cos528/COS528ProblemSet1.pdf#page=2)

[Source · Seidel, Path Compression and Making the Inverse Ackermann Function Appear Natural(ly), slides](https://www.cs.princeton.edu/courses/archive/spring13/cos528/PathCompressionAnalysis1.pdf)

[Source · Figueira et al., LICS 2011, §VI, controlled lexicographic descent](https://doi.org/10.1109/LICS.2011.39)

[Source · Huang, Lambert, Nie and Peng · Simpler Analyses of Union-Find, §6](https://arxiv.org/pdf/2308.09021#page=9)

[Source · CslibFrontier · DisjointSet.Tarjan, rank-shifted potential](https://www.cslib.io/cslib-frontier/CslibFrontier/DataStructure/DisjointSet/Tarjan.html)

## Noncongruence of the Nielsen components of PSL₂

PSL₂ 的 Nielsen 分支非同余性

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/psl2-nielsen-noncongruence) · [Record](../data/records/psl2-nielsen-noncongruence.json) · [PDF](https://github.com/zianyan233/psl2-nielsen-noncongruence/blob/7080da8781138ff95de1485a72cd53032072f5ee/paper/nielsen.pdf) · [Tree · 12 Lean](https://github.com/zianyan233/psl2-nielsen-noncongruence/tree/7080da8781138ff95de1485a72cd53032072f5ee) · [10.5281/zenodo.25146443](https://doi.org/10.5281/zenodo.25146443)

Yuanhongde Wang

Answers Chen’s Annals 2024 all-components question (§5.6, p. 422) for q≥4, modulo simultaneous inner conjugacy. The q=2,3 cases are congruence; absolute Nielsen classes are distinct.

解答 Chen 在 Annals 2024 §5.6 第 422 页提出的所有分支问题：q≥4 的每个内共轭 Nielsen 分支都非同余；q=2,3 则同余。不涉及绝对 Nielsen 类。

**Reported checks** · 12 Lean 4.33.1 modules and 19 standard-only probes; independent exact finite-field and projective group checks. The geometric interpretation is cited, not re-formalized.

[Source · Annals of Mathematics 199 (2024) · Chen, §5.6, p. 422](https://static1.squarespace.com/static/60d92f4398f4bb6a7b5a99c6/t/65dcfcb3b69a510efa7037dd/1708981427968/Chen%2B-%2BNonabelian%2Blevel%2Bstructures%2C%2BNielsen%2Bequivalence%2C%2Band%2BMarkoff%2Btriples.pdf#page=122)

## One below Gallai–Milgram in subcubic acyclic digraphs

最大总度三的有向无环图中低于 Gallai–Milgram 界一条路径的判定

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/stoc-directed-one-below-gallai-milgram) · [Record](../data/records/stoc-directed-one-below-gallai-milgram.json) · [PDF](https://github.com/zianyan233/stoc-directed-one-below-gallai-milgram/blob/6f5a7e17c14a2d10f99b823158b2875aa77c6289/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/stoc-directed-one-below-gallai-milgram/tree/6f5a7e17c14a2d10f99b823158b2875aa77c6289) · [10.5281/zenodo.25741468](https://doi.org/10.5281/zenodo.25741468)

Yuanhongde Wang

[Fomin et al., final question of §5, p. 32](https://arxiv.org/pdf/2403.05943v4#page=32). Deciding whether a digraph alone has an exact (α−1)-path partition is NP-complete even for weakly connected subcubic DAGs of height three. This does not address the alternative-output task of Theorem 1.

[Fomin 等，§5 第 32 页最后一问](https://arxiv.org/pdf/2403.05943v4#page=32)。仅输入有向图，判定能否用恰好 α−1 条点不交路径覆盖全部顶点为 NP 完全，即使限于高度三、最大总度三的弱连通 DAG。不同于定理 1 的二选一输出任务。

**Reported checks** · Lean 4.36.0, one module, 14 standard-axiom checks. The exact cover decision, both optimum values and increasing levels are verified for the occurrence-cycle reduction. Complexity, encoding, degree, connectivity, shortcut and boundary results are proved on paper. Independent exact regression: 2147 instances.

[Source · STOC 2026 · Fomin, Golovach, Jedličková, Kratochvíl, Sagunov and Simonov, pp. 276–285](https://doi.org/10.1145/3798129.3800747)

[Source · STOC full version v4 · §5, p. 32, last unnumbered decision question](https://arxiv.org/pdf/2403.05943v4#page=32)

## One sequence of infinite sets for all initial sums

一列无限集同时实现所有初段和集

**Conditional Lean · 有前提** · [Repository](https://github.com/zianyan233/jams-infinite-initial-sumsets) · [Record](../data/records/jams-infinite-initial-sumsets.json) · [PDF](https://github.com/zianyan233/jams-infinite-initial-sumsets/blob/00eb81efc05460835156b3bfd64b6cd98fd9fa10/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/jams-infinite-initial-sumsets/tree/00eb81efc05460835156b3bfd64b6cd98fd9fa10) · [10.5281/zenodo.25738402](https://doi.org/10.5281/zenodo.25738402) · [10.5281/zenodo.25736614](https://doi.org/10.5281/zenodo.25736614)

Yuanhongde Wang

[Kra–Moreira–Richter–Robertson, Question 8.1](https://wrap.warwick.ac.uk/id/eprint/178133/1/WRAP-Infinite-sumsets-sets-positive-density-23.pdf#page=46), already answered by [Hernández–Kousek–Radić, Corollary C](https://arxiv.org/abs/2510.18788). Alternative finite-cube paper proof, including countably infinite abelian groups and positive density of common translates of finite initial rectangles. Lean proves the positive-integer conclusion from explicit local dynamical inputs. No priority claim. [Citation-corrected v1.0.1](https://github.com/zianyan233/jams-infinite-initial-sumsets/releases/tag/v1.0.1); DOI 10.5281/zenodo.25736614 is the earlier v1.0.0 record.

[Kra 等，问题 8.1](https://wrap.warwick.ac.uk/id/eprint/178133/1/WRAP-Infinite-sumsets-sets-positive-density-23.pdf#page=46) 已由 [Hernández–Kousek–Radić，Corollary C](https://arxiv.org/abs/2510.18788) 肯定解决。本文为另一种有限维立方体证明，兼及可数无限交换群与有限矩形公共平移正密度；Lean 仅从显式动力系统输入推出正整数结论。不主张优先权。[v1.0.1 引用修订版](https://github.com/zianyan233/jams-infinite-initial-sumsets/releases/tag/v1.0.1)，DOI 10.5281/zenodo.25736614 属于原 v1.0.0。

**Reported checks** · Lean 4.36.0, one module, 18 standard-axiom checks. InitialSums.question81 takes AnalyticInput explicitly. The shift construction, ergodic lifting and simultaneous return, general groups and common-translate density are paper-only. Original cached untrusted Tectonic build passed. Citation correction rebuilt with pdfLaTeX; Lean source and pinned dependencies unchanged.

[Source · JAMS 37 (2024), 637–682 · §8.1, Question 8.1, accepted manuscript p. 45](https://wrap.warwick.ac.uk/id/eprint/178133/1/WRAP-Infinite-sumsets-sets-positive-density-23.pdf#page=46)

[Source · Journal of the American Mathematical Society · Source article](https://doi.org/10.1090/jams/1030)

[Source · Kra et al., survey · Conjecture 2.10](https://arxiv.org/pdf/2311.06197#page=6)

[Source · Hernández–Kousek–Radić · prior affirmative solution, Corollary C and proof in §3.2 (arXiv:2510.18788v1)](https://arxiv.org/abs/2510.18788)

[Source · Li–Su · local cube operations, proofs of Propositions 2.22–2.23](https://arxiv.org/pdf/2610.39637#page=17)

## Ordered rounding for the nearest-neighbor metric: another proof of Sheehy’s conjecture

最近邻度量的有序舍入：Sheehy 猜想的另一证明

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/dagstuhl-15111-ordered-nearest-neighbor-rounding) · [Record](../data/records/dagstuhl-15111-ordered-nearest-neighbor-rounding.json) · [PDF](https://github.com/zianyan233/dagstuhl-15111-ordered-nearest-neighbor-rounding/blob/f77cc227d73bfa677c52a27e4e73e473dc58661c/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/dagstuhl-15111-ordered-nearest-neighbor-rounding/tree/f77cc227d73bfa677c52a27e4e73e473dc58661c) · [10.5281/zenodo.25741795](https://doi.org/10.5281/zenodo.25741795)

Yuanhongde Wang

Another proof of the known [Chu–Miller–Sheehy theorem](https://donsheehy.net/research/chu20exact.pdf#page=8) answering [Sheehy’s Problem 1](https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume05/issue03/15111/DagRep.5.3.41/DagRep.5.3.41.pdf#page=19). For any finite Euclidean site set and any two of its sites, the nearest-site arclength infimum equals the shortest walk cost with squared edge lengths divided by four. A two-choice rounding inequality preserves the order of offered sites, without an orthogonal lift or Kirszbraun extension. The equality of infima extends to arbitrary subsets of real inner product spaces.

[Sheehy 第 1 题](https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume05/issue03/15111/DagRep.5.3.41/DagRep.5.3.41.pdf#page=19)的已知答案（[Chu–Miller–Sheehy 定理 3.1](https://donsheehy.net/research/chu20exact.pdf#page=8)）的另一证明。任意有限欧氏站点集内任意两站间，到最近站距离的弧长积分下确界等于平方边长四分之一的最短路费。用逐步跳过或追加站点的有序舍入替代正交提升与 Kirszbraun 延拓。下确界等式推广到实内积空间任意子集。

**Reported checks** · Lean 4.36.0, one file, nine standard-axiom checks. Rounding.ordered proves the finite ordered inequality. Rounding.equality proves equality of infima for all site sets and site endpoints with interval-integral costs over concatenated 1-Lipschitz pieces. Arclength reparametrization, the infinite-length discussion and extraction of a simple path for a prescribed nearest-site selector are on paper.

[Source · Don Sheehy · Dagstuhl Seminar 15111, §4, Problem 1, p. 59](https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume05/issue03/15111/DagRep.5.3.41/DagRep.5.3.41.pdf#page=19)

[Source · Computational Geometry · Dagstuhl Reports 5(3), 41–62 (2015)](https://doi.org/10.4230/DagRep.5.3.41)

[Source · T. Chu, G. L. Miller and D. R. Sheehy · SODA 2020, pp. 411–425, Theorem 3.1](https://donsheehy.net/research/chu20exact.pdf#page=8)

[Source · SODA proceedings](https://doi.org/10.1137/1.9781611975994.25)

[Source · M. B. Cohen et al. · WADS 2015, §3](https://donsheehy.net/research/cohen15approximating.pdf#page=5)

## Planar squared-distance cuts: another counterexample and bounds from the sphere

平面平方距离割：另一个反例与球面方法给出的界

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/dagstuhl-11111-spherical-squared-cuts) · [Record](../data/records/dagstuhl-11111-spherical-squared-cuts.json) · [PDF](https://github.com/zianyan233/dagstuhl-11111-spherical-squared-cuts/blob/240f5611de225b7b20eb558fb14f9b845879558d/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/dagstuhl-11111-spherical-squared-cuts/tree/240f5611de225b7b20eb558fb14f9b845879558d) · [10.5281/zenodo.25750667](https://doi.org/10.5281/zenodo.25750667)

Yuanhongde Wang

Another proof of [Peter Shor’s known negative answer](https://cstheory.stackexchange.com/questions/5468/euclidean-squared-max-cut-in-low-dimensions/5501) to [S. Venkatasubramanian, Dagstuhl 11111, Problem 5](https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume01/issue03/11111/DagRep.1.3.19/DagRep.1.3.19.pdf#page=21). Eight distinct planar points with squared Euclidean edge weights admit no cut taking two thirds of the total. A weighted spherical lift and a strict squared-residual certificate replace perturbation of concentric triangles. For the infimum ρ of the best cut fractions, the paper also proves 1/2 + 17/(54π) ≤ ρ < 5/8 via a variational formula. It does not determine ρ exactly.

[Venkatasubramanian，Dagstuhl 11111 第 5 题](https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume01/issue03/11111/DagRep.1.3.19/DagRep.1.3.19.pdf#page=21)的[已知否定答案（Peter Shor）](https://cstheory.stackexchange.com/questions/5468/euclidean-squared-max-cut-in-low-dimensions/5501)的另一证明。构造八个互异平面点，欧氏距离平方加权的完全图没有任何割达到总权的三分之二。用球面提升和严格平方残差替代同心三角形扰动。另在纸面上以变分式证明最大割比例的全局下确界 ρ 满足 1/2 + 17/(54π) ≤ ρ < 5/8，未定出精确值。

**Reported checks** · Lean 4.36.0 with Mathlib. One file, thirteen standard-axiom checks. PlaneCut.counterexample proves the full negative answer with an injective real planar configuration, positive total and every Boolean cut. Three scalar steps for the additional bounds are formalized; the spherical variational formula, approximation by ordinary finite sets, integration and the universal bounds as a whole are paper proofs.

[Source · Suresh Venkatasubramanian · Computational Geometry, Dagstuhl Seminar 11111, §4, Problem 5, p. 39](https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume01/issue03/11111/DagRep.1.3.19/DagRep.1.3.19.pdf#page=21)

[Source · Dagstuhl Reports 1(3) (2011), 19–41](https://doi.org/10.4230/DagRep.1.3.19)

[Source · Milos Hasan · TCS Stack Exchange, question 5468 (14 March 2011)](https://cstheory.stackexchange.com/questions/5468/euclidean-squared-max-cut-in-low-dimensions)

[Source · Peter Shor · counterexample (19 March 2011, edited 20 March)](https://cstheory.stackexchange.com/questions/5468/euclidean-squared-max-cut-in-low-dimensions/5501)

[Source · Etscheid–Röglin · ESA 2015, 509–520](https://www.roeglin.org/publications/ESA15a.pdf)

[Source · Manthey–Morawietz–van Rhijn–Sommer · ISAAC 2024, 48:1–48:16](https://doi.org/10.4230/LIPIcs.ISAAC.2024.48)

[Source · Goemans–Williamson · J. ACM 42(6) (1995), 1115–1145](https://math.mit.edu/~goemans/PAPERS/maxcut-jacm.pdf)

## Quadratic Plücker inequalities for the Wronski map

Wronski 映射的二次 Plücker 不等式

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/wronski-plucker-inequalities) · [Record](../data/records/wronski-plucker-inequalities.json) · [PDF](https://github.com/zianyan233/wronski-plucker-inequalities/blob/b1ce721e0e4ea1a90940ed5e87579c1287b561e3/paper/main.pdf) · [Tree · 2 Lean](https://github.com/zianyan233/wronski-plucker-inequalities/tree/b1ce721e0e4ea1a90940ed5e87579c1287b561e3) · [10.5281/zenodo.25236224](https://doi.org/10.5281/zenodo.25236224)

Yuanhongde Wang

[JAMS Early View · Karp–Purbhoo, §5.6, Problem 5.28 (authors’ v2, p. 69)](https://arxiv.org/pdf/2309.04645v2#page=69). Answers Problem 5.28, not 5.26. Lean checks scalar and coordinate lemmas; the representation, PSD and Toeplitz arguments are in the paper.

[JAMS Early View · Karp–Purbhoo, §5.6, Problem 5.28 (authors’ v2, p. 69)](https://arxiv.org/pdf/2309.04645v2#page=69). 解答问题 5.28，不涉及 5.26；Lean 核验标量和坐标引理，表示论、半正定和 Toeplitz 判据是纸面证明。

**Reported checks** · Lean 4.33.1 checks the nonzero scalar two-point criterion, its weighted coordinate pullback, and the conditional refined bound and converse. The proof of complex splitting is included. The Specht-module construction of the splitting data, the positive-semidefinite and Toeplitz criteria, and sharpness remain paper proofs. Five axiom reports use only standard axioms; exact checks include 4,007 rational planes.

[Source · JAMS Early View · Karp–Purbhoo, §5.6, Problem 5.28 (authors’ v2, p. 69)](https://arxiv.org/pdf/2309.04645v2#page=69)

## Quaternionic volumes of uniform matroids

均匀拟阵的四元数体积

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/acta-quaternionic-uniform-matroids) · [Record](../data/records/acta-quaternionic-uniform-matroids.json) · [PDF](https://github.com/zianyan233/acta-quaternionic-uniform-matroids/blob/065267240757ce46a11d90d8835b2d048511511c/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/acta-quaternionic-uniform-matroids/tree/065267240757ce46a11d90d8835b2d048511511c) · [10.5281/zenodo.25835083](https://doi.org/10.5281/zenodo.25835083)

Yuanhongde Wang

[Scott–Sokal, Acta Math. 213 (2014), §1.2, remark after Corollary 1.8, p. 332](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6797-11511_2014_Article_121.pdf#page=10). For every 0 ≤ r ≤ n, the uniform matroid U(r,n) has a quaternionic representation with all basis volumes one exactly when r ≤ 1, n−r ≤ 1 or n ≤ 6. Two simultaneous pivot equations give the rank-three obstruction. We identify the coefficient and QU chain definitions and give an alternative proof of known duality and minor closure by complementary volumes. The rank-two simplex is known. Additionally, U(3,6) has six classes with labels fixed, modulo invertible left row operations and nonzero right column scalings. Lean proves the all-square pivot criterion for normalized arrays, including a pointwise equivalence in zero dimensions and a size bound independent of the construction parameter. Determinants, normalization, matroid arguments and orbit counting are on paper. No general excluded-minor classification or claim of priority.

[Scott–Sokal，Acta Math. 213 (2014)，§1.2，推论 1.8 后无编号问题，p.332](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6797-11511_2014_Article_121.pdf#page=10)。对所有 0 ≤ r ≤ n，均匀拟阵 U(r,n) 有全体基体积为一的四元数表示，当且仅当 r ≤ 1、n−r ≤ 1 或 n ≤ 6。两条消元等式给出秩三障碍。证明系数定义与 QU 链群定义等价，以补基体积另证已知的对偶和子式封闭性。秩二单纯形构造已知。另证 U(3,6) 有六个带标号的射影等价类（可逆左行变换及独立非零右列伸缩，不模置换）。Lean 证明规范化数组的全方块主元判据，包括零维的逐数组等价以及不依赖构造参数的大小界。行列式、规范化、拟阵论证、轨道计数在纸面。不声称解决一般排除子式分类或首次解题。

**Reported checks** · Use a clean, reviewed source tree with PATH selecting preinstalled native Lean 4.36.0 (bundled Std) and Python 3.10+ (tested: 3.15.2). From the root: export LEAN_PATH="$(lean --print-prefix)/lib/lean"; then run lean -j1 Key.lean &amp;&amp; python3 -B check.py. The shell shortcut /bin/sh verify.sh is for the same nonempty LEAN_PATH only; it can prepend the working directory. Do not use a packaging wrapper with empty or unset LEAN_PATH: a lake env fallback can resolve dependencies. No Lake or Mathlib needed for the direct commands. The guard is in Key.lean. Not an isolation guarantee. 28 axiom reports: propext, Classical.choice, Quot.sound. BasisVolume.normalizedCriterion covers all r ≤ n for the normalized unit-pivot problem over a characteristic-zero field given t²=t+1. The Moore determinant bridge, reduction to charts, chain equivalence, closure and orbit count are paper proofs. Exact complex block regression: 15 rank-two and 120 rank-three basis checks, two single-test counterexamples and four overlap determinants. Separate PDF build: tectonic --only-cached --untrusted paper/main.tex.

[Source · A. D. Scott and A. D. Sokal · Acta Mathematica 213 (2014), 323–392](https://doi.org/10.1007/s11511-014-0121-6)

[Source · Journal text · §1.2, p.332, unnumbered questions](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6797-11511_2014_Article_121.pdf#page=10)

[Source · Scott–Sokal · expanded version, p. 11, questions](https://people.maths.ox.ac.uk/scott/Papers/compmono.pdf#page=11)

[Source · Scott–Sokal · expanded version, Proposition A.3](https://people.maths.ox.ac.uk/scott/Papers/compmono.pdf#page=65)

[Source · Pendavingh–van Zwam · Adv. Appl. Math. 50 (2013), 201–227, §§3, 5–6](https://doi.org/10.1016/j.aam.2011.08.003)

[Source · Pendavingh–van Zwam · author manuscript, Theorems 3.12 and 3.17, §5 and Question 6.6](https://www.matroidunion.org/stefan/pdf/skewpfV5.pdf)

[Source · Pendavingh · rank-two observation (2017)](https://mathoverflow.net/questions/254316/matroids-representable-over-root-of-unity-partial-fields-that-are-not-the-6th-ro)

[Source · Kummer–Sawall · Algebraic Combinatorics 8 (2025), 1–15, §5](https://doi.org/10.5802/alco.399)

[Source · Kummer–Sawall · Definitions 5.1 and 5.3, Lemma 5.7 and Theorem 5.8](https://alco.centre-mersenne.org/item/10.5802/alco.399.pdf#page=13)

## Sharing edges across reflected blocks: sparse emulators for two sides of a square

反射分块与共享边：正方形两条对边的稀疏距离模拟图

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/dagstuhl-25212-reflected-block-emulator) · [Record](../data/records/dagstuhl-25212-reflected-block-emulator.json) · [PDF](https://github.com/zianyan233/dagstuhl-25212-reflected-block-emulator/blob/30cecd820be6cd65b443d3f9ee3359aa652af9df/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/dagstuhl-25212-reflected-block-emulator/tree/30cecd820be6cd65b443d3f9ee3359aa652af9df) · [10.5281/zenodo.25741480](https://doi.org/10.5281/zenodo.25741480)

Yuanhongde Wang

[Hung Le, Seminar 25212, §5.7, final question](https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume15/issue05/25212/DagRep.15.5.134/DagRep.15.5.134.pdf#page=17). On opposite sides of the unit square, with n terminals per side spaced √ε apart and arbitrary starting positions, a positive undirected graph with abstract auxiliary vertices uses O(n^(7/4)) edges. It preserves same-side distances exactly and incurs between zero and ε additive error across sides. No bound of this order for arbitrary planar inputs or optimality claim.

[Hung Le，25212 §5.7 末问](https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume15/issue05/25212/DagRep.15.5.134/DagRep.15.5.134.pdf#page=17)。单位正方形两对边各 n 个间距 √ε 的点，两排起点无须对齐。正权无向图允许非几何辅助点，O(n^(7/4)) 条边即足够；同侧距离准确，跨侧加性误差在 [0,ε] 内。不主张任意平面点集上同阶或最优。

**Reported checks** · Lean 4.36.0 and local Mathlib: 13 axiom reports for the midpoint and crossing estimates, detour inequalities, safe concatenation and conditional edge accounting. Batching, finite graph construction, walk decomposition and Theorem 1 as a whole are on paper. Rational regression tests include a parity-deletion control.

[Source · Hung Le · Dagstuhl Reports 15(5), Seminar 25212, §5.7 p. 150, final unnumbered question](https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume15/issue05/25212/DagRep.15.5.134/DagRep.15.5.134.pdf#page=17)

[Source · Le and Solomon · Truly optimal Euclidean spanners, SIAM J. Comput. 54(4)](https://doi.org/10.1137/20M1317906)

[Source · Fung and Tóth · Bichromatic geometric spanners, §4.1 (different terminal metric)](https://arxiv.org/pdf/2607.10062)

## Sharp lightness between stretch three and five

伸长率从三到五之间的最优轻度

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/soda-sharp-lightness-three-to-five) · [Record](../data/records/soda-sharp-lightness-three-to-five.json) · [PDF](https://github.com/zianyan233/soda-sharp-lightness-three-to-five/blob/868814c5d7ecc95fe8ff4b4bc0e7a106c07d2273/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/soda-sharp-lightness-three-to-five/tree/868814c5d7ecc95fe8ff4b4bc0e7a106c07d2273) · [10.5281/zenodo.25834125](https://doi.org/10.5281/zenodo.25834125)

Yuanhongde Wang

[Bodwin–Flics, SODA 2025, p. 4327, abstract](https://doi.org/10.1137/1.9781611978322.146): no single o(1/ε) factor can replace 1/ε in the general O_k(n^(1/k)/ε) guarantee for (2k−1)(1+ε)-spanners. Nonremovability was known. For every n≥2 and 0≤δ<2, worst-case optimal lightness at stretch 3+δ is Θ(min{n^(3/4), √n/δ}), with the first term at zero. The construction uses complementary projections of point-line incidences. The paper also proves an O_k(n^(1/k+1/k²)) bound at stretch 2k−1. Not a sharp characterization for each k≥3, a solution of the exact weighted girth conjecture or a priority claim.

[Bodwin–Flics，SODA 2025，第4327页摘要](https://doi.org/10.1137/1.9781611978322.146)：对伸长率 (2k−1)(1+ε) 的一般 O_k(n^(1/k)/ε) 保证，不能把 1/ε 统一改成 o(1/ε)。完全去掉依赖不可能已知。由点线关联的互补投影，对所有 n≥2、0≤δ<2，伸长率 3+δ 的最坏情形最优轻度为 Θ(min{n^(3/4), √n/δ})，δ=0 取第一项。另证伸长率 2k−1 的 O_k(n^(1/k+1/k²)) 上界。不声称逐一求出 k≥3 的最优界、解决恰为整数的加权围长猜想或享有首创权。

**Reported checks** · Lean 4.36.0; Mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842. Fourteen standard-axiom reports. The prime family, cheap connector, forced edges, mass lower bound and integer-sequence obstruction are proved in Key.lean. Real-parameter translation, padding, MST and all-pairs interpretation, upper bounds and running times are on paper. Run sh verify.sh with the prebuilt olean paths on LEAN_PATH. PDF built separately using cached Tectonic 0.17.0.

[Source · Bodwin and Flics · SODA 2025, 4327–4337 · unnumbered question in abstract](https://doi.org/10.1137/1.9781611978322.146)

[Source · Author version v3 · Table 1, Theorems 4 and 9 and technical overview](https://arxiv.org/pdf/2406.04459v3#page=3)

[Source · Le and Solomon · STOC 2023, 295–308 · general upper bound](https://doi.org/10.1145/3564246.3585185)

[Source · Bodwin · TheoretiCS 2025 · Table 1 and §1.1](https://doi.org/10.46298/theoretics.25.2)

## Single-Exponential Algorithms for Ulam k-Median

Ulam k-Median 的单指数算法

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/ulam-k-median-single-exponential) · [Record](../data/records/ulam-k-median-single-exponential.json) · [PDF](https://github.com/zianyan233/ulam-k-median-single-exponential/blob/c7b22c0e4f4373f258d4e5670980dc24d2965526/paper/main.pdf) · [Tree · 9 Lean](https://github.com/zianyan233/ulam-k-median-single-exponential/tree/c7b22c0e4f4373f258d4e5670980dc24d2965526) · [10.5281/zenodo.25135874](https://doi.org/10.5281/zenodo.25135874)

Yuanhongde Wang

An exact Ulam k-Median algorithm with running time 2^{O(d)}(1+k/d)^d times a polynomial in input length, plus a one-median subexponential obstruction under ETH. Median, not center.

回答 ICALP 2026 第 19 篇 §5 的 Ulam k-Median 运行时间问题：联合参数单指数，单中心在 ETH 下不可次指数。不涉及 k-Center。

**Reported checks** · Nine Lean 4.33.1 modules and 70 standard-only probes verify the exact algorithmic core. Independent direct and Lake builds plus three exact Python checks passed. The ETH lower bound uses cited results and is not formalized.

## Super atoms by intersection of marked affine words

**Lean module · 模块** · [Repository](https://github.com/zianyan233/superatom-tableaux-intersection) · [Record](../data/records/superatom-tableaux-intersection.json) · [PDF](https://github.com/zianyan233/superatom-tableaux-intersection/blob/c56db222d83cafe831941222ae4c934079b5bde1/paper/main.pdf) · [Tree · 58 Lean](https://github.com/zianyan233/superatom-tableaux-intersection/tree/c56db222d83cafe831941222ae4c934079b5bde1) · [10.5281/zenodo.25192584](https://doi.org/10.5281/zenodo.25192584)

Yuanhongde Wang

Resolves [Blasiak–Morse–Pun, Inventiones mathematicae 236 (2024), Conjecture 2.22, p. 494](https://link.springer.com/content/pdf/10.1007/s00222-024-01237-5.pdf#page=12). Lean 4.33.1 proves the original tableau-set equality, using exactly the three standard axioms. The separate affine argument is proved in the preprint, not certified by Lean.

[Inventiones mathematicae 236 (2024)，猜想 2.22，第 494 页](https://link.springer.com/content/pdf/10.1007/s00222-024-01237-5.pdf#page=12)。Lean 4.33.1 直接证明原题的杨表集合相等，复核仅含三项标准公理。论文另给仿射证明；该独立论证不在 Lean 验证范围内。

**Reported checks** · Lean 4.33.1 proves the original tableau-set equality directly. Fresh import confirms exactly the three standard axioms. The preprint's separate affine-rank argument is not certified by this Lean development.

[Source · Inventiones mathematicae 236 (2024) · Conjecture 2.22, p. 494](https://link.springer.com/content/pdf/10.1007/s00222-024-01237-5.pdf#page=12)

## Testing Minkowski sums by endpoint interpolation

用端点插值判定闵可夫斯基和相等

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/dagstuhl-19181-minkowski-endpoint-interpolation) · [Record](../data/records/dagstuhl-19181-minkowski-endpoint-interpolation.json) · [PDF](https://github.com/zianyan233/dagstuhl-19181-minkowski-endpoint-interpolation/blob/5e461ce51e0e0aeac25b872bb068b82bdd6fbfb2/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/dagstuhl-19181-minkowski-endpoint-interpolation/tree/5e461ce51e0e0aeac25b872bb068b82bdd6fbfb2) · [10.5281/zenodo.25834584](https://doi.org/10.5281/zenodo.25834584)

Yuanhongde Wang

[Tiwary, Dagstuhl 19181, Problem 9](https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume09/issue04/19181/DagRep.9.4.107/DagRep.9.4.107.pdf#page=14). Another proof of a known consequence of Higashitani–Padrol–Sanyal: equality of the Minkowski sum with the given target is decidable in polynomial time from rational inequalities. Only the target needs binary vertices. Separate extensions treat fixed exceptional coordinates and sharp explicit projection size. Lean verifies the row criterion and the residual containment equivalence, not running times or the facet bound.

[Tiwary，Dagstuhl 19181 第 9 题](https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume09/issue04/19181/DagRep.9.4.107/DagRep.9.4.107.pdf#page=14)。Higashitani–Padrol–Sanyal 结构定理已知推论的另一证明：从有理不等式可在多项式时间判定闵可夫斯基和与所给目标相等，只需目标顶点二元。固定例外坐标与显式投影规模紧界为另行扩展。Lean 验证逐行判据与残余投影包含等价，不含运行时间或面数界。

**Reported checks** · Lean 4.36.0 with Mathlib, one module, six standard-axiom reports. Endpoint.problem9 proves the equivalence for arbitrary finite real linear row systems given a binary convex-hull target. Endpoint.partial_test proves the common-coordinate reduction. Rational LP complexity, the product proof, hidden affine coordinates, elimination counts and facet family are proved on paper. Independent exact planar and facet-rank regressions.

[Source · Hans Raj Tiwary · Dagstuhl Reports 9(4), Seminar 19181, §4.9, Problem 9, p. 120](https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume09/issue04/19181/DagRep.9.4.107/DagRep.9.4.107.pdf#page=14)

[Source · Tiwary · Discrete &amp; Computational Geometry 40, 469–479 (2008), Theorem 1](https://doi.org/10.1007/s00454-008-9097-3)

[Source · Higashitani, Padrol and Sanyal · Indecomposability of 0/1-polytopes, Theorems 1.1 and 3.2](https://arxiv.org/pdf/2605.22594v2)

[Source · Sadraddini and Tedrake · Linear Encodings for Polytope Containment Problems, Theorem 1](https://arxiv.org/pdf/1903.05214#page=4)

## The cost of remembering a point in a subset: Büchi to co-Büchi in Θ(n2ⁿ) states

记住子集中一个点的代价：Büchi 到 co-Büchi 转换的 Θ(n2ⁿ) 状态界

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/tocl-pointed-subset-packing) · [Record](../data/records/tocl-pointed-subset-packing.json) · [PDF](https://github.com/zianyan233/tocl-pointed-subset-packing/blob/e713ee83b7b1b4b4c07bf617c53b0ab53a76f951/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/tocl-pointed-subset-packing/tree/e713ee83b7b1b4b4c07bf617c53b0ab53a76f951) · [10.5281/zenodo.25833621](https://doi.org/10.5281/zenodo.25833621)

Yuanhongde Wang

Another proof of the known exponential-order theorem [Boker–Kupferman, Theorem 3.11](https://www.cs.utexas.edu/~tocl/a/tocl-2011-0009-boker.pdf#page=13) and a refinement: for n ≥ 5 the worst-case minimum NCW size for an NCW-recognizable n-state NBW lies between (n−4)2^(n−5) and n2^(n−1). Finite alphabets may vary; no sharper fixed-alphabet claim. Lean verifies the infinite-word lower-bound criterion and the source deadline separately. The full application and upper bound are on paper.

已知指数阶定理 [Boker–Kupferman 定理 3.11](https://www.cs.utexas.edu/~tocl/a/tocl-2011-0009-boker.pdf#page=13) 的另一证明及精细化：n ≥ 5 时，在语言可由 NCW 识别的 n 状态 NBW 中，最小等价 NCW 的最坏状态数介于 (n−4)2^(n−5) 与 n2^(n−1)。允许有限字母表变化，不主张固定字母表的加强。Lean 分别验证无限词下界判据和源机时限；完整应用与上界见论文。

**Reported checks** · Lean 4.36.0 with Mathlib. Ten standard-axiom checks, including Layers.ncw_bound and Source.deadline. The witness language tests, co-Büchi recognizability and general upper bound are proved on paper. Independent finite regressions for m = 1, 2, 3.

[Source · Boker and Kupferman · ACM TOCL 13(4), 29:1–29:26 (2012)](https://doi.org/10.1145/2362355.2362357)

[Source · Public journal manuscript · §3, Theorems 3.10–3.11 and footnote 5, A:13](https://www.cs.utexas.edu/~tocl/a/tocl-2011-0009-boker.pdf#page=13)

[Source · Upper construction · Theorem 3.6, A:8](https://www.cs.utexas.edu/~tocl/a/tocl-2011-0009-boker.pdf#page=8)

[Source · Boker and Kupferman · LICS 2009, 245–254](https://faculty.runi.ac.il/udiboker/files/coingbuchi.pdf)

## Two determinant transversals for progression-free sets modulo four

模四无三项等差数列集的双重行列式配对证明

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/annals-clp-parity-pivot-pairing) · [Record](../data/records/annals-clp-parity-pivot-pairing.json) · [PDF](https://github.com/zianyan233/annals-clp-parity-pivot-pairing/blob/47a680db535c82e959b178038bf72e1b81729a85/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/annals-clp-parity-pivot-pairing/tree/47a680db535c82e959b178038bf72e1b81729a85) · [10.5281/zenodo.25834540](https://doi.org/10.5281/zenodo.25834540)

Yuanhongde Wang

Another proof of the known [Croot–Lev–Pach Theorem 1, p. 332](https://annals.math.princeton.edu/wp-content/uploads/annals-v185-n1-p07-p.pdf#page=2). For every n ≥ 1 and every subset of (ℤ/4ℤ)ⁿ with no pairwise distinct a,b,c satisfying a+b=2c, the exact original entropy bound holds. Two determinant transversals assign distinct parity pivots and pair fibre pivots, without regularization or Cartesian powers. The ordered version and finite coefficient estimate are additional paper results. No claim of optimality or priority.

已知定理的另一证明：[Croot–Lev–Pach 定理 1，第 332 页](https://annals.math.princeton.edu/wp-content/uploads/annals-v185-n1-p07-p.pdf#page=2)。对每个 n≥1，凡 (ℤ/4ℤ)ⁿ 中无两两互异 a,b,c 满足 a+b=2c 的子集，均得原文精确熵上界。先给各奇偶类分配互异主元，再配对类内主元，不需等大化或取笛卡尔幂。不同列序推广和有限系数界为纸面附加结论。不声称最优或首次证明。

**Reported checks** · Lean 4.36.0 with Mathlib, eleven standard-axiom reports. Budget.clp_theorem_1 proves the original bound and attainment of its entropy maximum, including n=0. Ordered tails for independent orders, the finite coefficient corollary and its asymptotic estimate are on paper. Python checks every subset through n=2.

[Source · Croot–Lev–Pach, Annals of Mathematics 185 (2017), 331–337, Theorem 1](https://doi.org/10.4007/annals.2017.185.1.7)

[Source · Definition and Theorem 1, pp. 331–332](https://annals.math.princeton.edu/wp-content/uploads/annals-v185-n1-p07-p.pdf#page=2)

[Source · Petrov–Pohoata, Israel Journal of Mathematics 236 (2020), 345–363, group ring proof](https://doi.org/10.1007/s11856-020-1977-0)

[Source · Petrov–Pohoata, preprint Section 4, Theorem 4.1](https://arxiv.org/pdf/1805.05549#page=6)

[Source · CslibFrontier, CrootLevPach module](https://www.cslib.io/cslib-frontier/CslibFrontier/Foundations/Combinatorics/Additive/EllenbergGijswijtCapSetAndNaslundSawin/CrootLevPach.html)

## Two Rare Distances for Fifteen and Sixteen Points in the Plane (Erdős Problem #132)

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/erdos-132-planar-distances) · [Record](../data/records/erdos-132-planar-distances.json) · [PDF](https://github.com/zianyan233/erdos-132-planar-distances/blob/c721675412490f4c77738ff68a89e35e29b78e5d/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/erdos-132-planar-distances/tree/c721675412490f4c77738ff68a89e35e29b78e5d) · [10.5281/zenodo.24934468](https://doi.org/10.5281/zenodo.24934468)

Yuanhongde Wang

Selected algebraic or finite checks only. The general argument is on paper.

局部代数引理或有限实例核验；一般论证依赖纸面证明。

## Unbounded isometric Ramsey numbers for ℓ₁

ℓ₁ 等距 Ramsey 保证无界

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/annals-isometric-ramsey-l1) · [Record](../data/records/annals-isometric-ramsey-l1.json) · [PDF](https://github.com/zianyan233/annals-isometric-ramsey-l1/blob/5579400960d49d59591a32e656d7e99ea0caf07b/paper/main.pdf) · [Tree · 5 Lean](https://github.com/zianyan233/annals-isometric-ramsey-l1/tree/5579400960d49d59591a32e656d7e99ea0caf07b) · [10.5281/zenodo.25740629](https://doi.org/10.5281/zenodo.25740629)

Yuanhongde Wang

[Bartal–Linial–Mendel–Naor, p. 648, after Theorem 1.8](https://annals.math.princeton.edu/wp-content/uploads/annals-v162-n2-p02.pdf#page=6). Every sufficiently large finite metric has an isometric ℓ₁ subset of any prescribed size. The paper gives a lower bound of order (log log log n)^(1/8); the sharp growth rate is not determined.

[原文第 648 页定理 1.8 后](https://annals.math.princeton.edu/wp-content/uploads/annals-v162-n2-p02.pdf#page=6)的等距 Ramsey 界。任意有限度量均有随规模发散的 ℓ₁ 等距子集保证。纸面给出三重对数的 1/8 次幂下界；未确定最优阶。

**Reported checks** · Lean 4.36.0: Atlas.isometric_ramsey proves the full unboundedness statement by a separate finite Ramsey argument. Five modules and six standard-axiom checks. The rate, dimension estimate and comparison upper bound are on paper only.

[Source · Annals of Mathematics 162 (2005), 643–709 · §1.1, p. 648, unnumbered question after Theorem 1.8](https://annals.math.princeton.edu/wp-content/uploads/annals-v162-n2-p02.pdf#page=6)

[Source · Publication record · On metric Ramsey-type phenomena](https://doi.org/10.4007/annals.2005.162.643)

## Visibility by chord moments: another proof of the linear Beer bound

从弦长矩估计可见性：Beer 线性界的另一证明

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/dagstuhl-13101-beer-chord-moments) · [Record](../data/records/dagstuhl-13101-beer-chord-moments.json) · [PDF](https://github.com/zianyan233/dagstuhl-13101-beer-chord-moments/blob/1b43732394ebd3638e1d20c0977727c9cbff28a9/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/dagstuhl-13101-beer-chord-moments/tree/1b43732394ebd3638e1d20c0977727c9cbff28a9) · [10.5281/zenodo.25835624](https://doi.org/10.5281/zenodo.25835624)

Yuanhongde Wang

[Cabello–Saumell, presented by Rote, Problem 6](https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume03/issue03/13101/DagRep.3.3.1/DagRep.3.3.1.pdf#page=22). Another proof of the known linear bound of Balko–Jelínek–Valtr–Walczak for every simple polygon. We use their geometric partition, not their pair-assignment lemma. Chord integration and horizontal sections give b(P) ≤ 36 log(27/4) T(P)/area(P), with T the maximum triangle area. A directional distance comparison is separate from the original question. Polygon geometry and the finite-hole counterexample are on paper.

[Cabello–Saumell 原题，Rote 提出，第 6 题](https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume03/issue03/13101/DagRep.3.3.1/DagRep.3.3.1.pdf#page=22)。Balko–Jelínek–Valtr–Walczak 已知线性定理在全部简单多边形上的另一证明。沿用几何分割而不依赖其点对指派引理，用弦积分和水平截面得到 b(P) ≤ 36 log(27/4) T(P)/面积(P)，T 为最大内接三角形面积。带方向及距离阈值的比较是另行推导，非原题要求。多边形几何和有限孔反例为纸面证明。

**Reported checks** · Lean 4.36.0 with local Mathlib, one file, eight standard-axiom checks. The chord kernel, three-piece transfer inequality, section-width and crossing estimates, logarithmic integration and conditional unit-area integral bound are checked. The partition, geometric hypotheses, change of variables and identification of the integrals with visibility are not formalized. Independent literal Lean 4.37 warning-as-error replay passed all 8 standard-only axiom reports.

[Source · Rote for Cabello–Saumell · Dagstuhl Reports 3(3) (2013), §4 Problem 6, p. 22](https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume03/issue03/13101/DagRep.3.3.1/DagRep.3.3.1.pdf#page=22)

[Source · Cheong, Mehlhorn, Teillaud · Computational Geometry, Seminar 13101](https://doi.org/10.4230/DagRep.3.3.1)

[Source · Cabello et al. · SIAM J. Comput. 46 (2017), 1574–1602, §3](https://doi.org/10.1137/16M1079695)

[Source · Balko et al. · Discrete Comput. Geom. 57 (2017), 179–214, Corollary 1.4, Lemmas 2.5–2.7](https://doi.org/10.1007/s00454-016-9821-3)

[Source · Nakano · Sibley's terminology, §6](https://arxiv.org/pdf/2606.05052v2#page=8)

## When propagation cannot be represented by flat rules

何时不能用平坦规则表示传播

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/tocl-flat-propagation-hidden-arity) · [Record](../data/records/tocl-flat-propagation-hidden-arity.json) · [PDF](https://github.com/zianyan233/tocl-flat-propagation-hidden-arity/blob/6dd69a7064e00c778371e075a6518cbd7b5e77f9/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/tocl-flat-propagation-hidden-arity/tree/6dd69a7064e00c778371e075a6518cbd7b5e77f9) · [10.5281/zenodo.25835032](https://doi.org/10.5281/zenodo.25835032)

Yuanhongde Wang

[Wittocx, Denecker and Bruynooghe, TOCL 14(3), §6.2.2, A:32](https://www.cs.utexas.edu/~tocl/a/466.pdf#page=32). Negative for uniform finite rule sets under the same-signature least-model equality of §4.2, Proposition 4.7. One positive recursion and one INF sentence defeat every finite first-order theory on the original signs, even on finite three-valued seeds. For each rule list without built-ins, all endpoints of at least one parity beyond an explicit threshold fail. At fixed size N, allowing size-specific rules, the optimal quantifier rank for this example is log₂ N + O(1) without built-ins. A separate circuit proof rules out uniform finite theories even with input-independent numerical relations. On arbitrary unordered domains, even projection fails under the transfinite extension. On finite unordered three-valued inputs, with updates monotone in all signs, binary hidden relations are necessary and sufficient for this example. Other systems require exactly arity k for each k ≥ 2, varying the visible signature. No exclusion of unrestricted system-dependent hidden arity on finite domains, infinite schemes on finite inputs or nested fixed points. The underlying step-two parity graph is known (CslibFrontier); the argument tests the seed via least-model equality. No priority claim.

[Wittocx、Denecker、Bruynooghe，TOCL 14(3)，§6.2.2，A:32](https://www.cs.utexas.edu/~tocl/a/466.pdf#page=32)。按 §4.2 命题 4.7 同签名最小模型等式，统一有限规则集不能表示全部混合系统。一个正递归定义和一条 INF 句足以排除原签名上一切有限一阶理论，有限三值种子即足够。对每张无内建关系的规则表，从显式阈值起至少有一整类奇数或偶数端点全部失败。另证在无内建关系时，若允许按域大小 N 另选规则，此例的最优量词秩为 log₂ N + O(1)。另一电路证明排除带有输入无关数值关系的统一有限理论。无序一般域的超限延伸下，允许投影仍不行。另证有限无序域的三值输入上对全体符号单调更新时，此例恰需二元辅助关系；每个 k≥2 另有恰需 k 元的系统，可见签名随 k 改变。不排除在有限域按系统任取辅助元数、在有限输入上使用无限规则模式或使用嵌套不动点。步二奇偶图已有公开形式化（CslibFrontier）；本稿通过最小模型等式检验种子。不主张首创。

**Reported checks** · From a trusted source tree and environment run sh verify.sh. Preinstall Lean 4.36.0 and Python 3 on PATH. Tested with nonempty LEAN_PATH set to the installed Lean library directory containing Std. The wrapper prepends the project directory to LEAN_PATH, runs lean --version, lean -j1 Key.lean and python3 -B check.py via PATH. The Lean source checks the version. If LEAN_PATH is unset or empty, the wrapper invokes lake env and requires a nonempty path before re-entry. This untested branch requires a configured Lake project; the portable lakefile.toml declares a Mathlib Git dependency despite the Std-only import. Pre-provision the toolchain, dependencies and build products; resolution or downloads may otherwise occur. No environment clearing, Python isolation or offline guarantee. 40 axiom reports, standard axioms only. Lean covers positive-edge seeds, batch semantics, closure, finite FO and rule-list nonrepresentation, failureTail, formulaSizeBound and rankLower. Paper only: source interpretation, transfinite extension, general three-valued upper bounds, circuit proof, compactness and projected arity results. Regression: 19,767 edge seeds, 6,588 full inputs, 27 singleton least-model checks, 1,326 reset targets and 510 bit strings, with overlap. Separate PDF build: tectonic --only-cached --untrusted paper/main.tex.

[Source · J. Wittocx, M. Denecker and M. Bruynooghe · TOCL 14(3), 17:1–17:45 (2013)](https://doi.org/10.1145/2499937.2499938)

[Source · Public journal manuscript · §6.2.2, A:32, unnumbered question](https://www.cs.utexas.edu/~tocl/a/466.pdf#page=32)

[Source · Representation convention · §4.2, Proposition 4.7](https://www.cs.utexas.edu/~tocl/a/466.pdf#page=17)

[Source · Extended preprint · p. 28](https://arxiv.org/pdf/1008.2121#page=28)

[Source · Wittocx, Mariën and Denecker · KR 2008](https://cdn.aaai.org/KR/2008/KR08-011.pdf)

[Source · H. Vlaeminck, J. Wittocx, J. Vennekens, M. Denecker and M. Bruynooghe · An Approximative Inference Method for Solving ∃∀SO Satisfiability Problems · JELIA 2010, LNCS 6341, 326–338](https://doi.org/10.1007/978-3-642-15675-5_28)

[Source · JELIA author manuscript · Definition 6, p. 10](https://lirias.kuleuven.be/retrieve/edeb04d3-f7d9-4ca4-a2f1-2b4c96326d93#page=10)

[Source · H. Vlaeminck, J. Vennekens, M. Denecker and M. Bruynooghe · An Approximative Inference Method for Solving ∃∀SO Satisfiability Problems · JAIR 45 (2012), 79–124](https://doi.org/10.1613/jair.3658)

[Source · JAIR author manuscript · §5.2](https://lirias.kuleuven.be/retrieve/0130f363-b65e-4e5b-bdbc-87e4a7fbac1a#page=22)

[Source · Grädel · Algorithmic Model Theory, Theorems 5.15–5.16](https://logic.rwth-aachen.de/files/AMT-WS13/script.pdf#page=84)

[Source · Grohe · Arity hierarchies, Ann. Pure Appl. Logic 82 (1996)](https://doi.org/10.1016/0168-0072%2895%2900072-0)

[Source · Furst, Saxe and Sipser · Parity, circuits, and the polynomial-time hierarchy · Mathematical Systems Theory 17 (1984), 13–27, Theorem 3.3](https://wiki.epfl.ch/edicpublic/documents/Candidacy%20exam/Furst%20Saxe%20Sipser%20-%201984%20-%20Parity%20circuits%20and%20the%20polynomial-time%20hierarchy.pdf)

[Source · Extended preprint · finite rule-set syntax, §4.2, p. 14](https://arxiv.org/pdf/1008.2121#page=14)

[Source · Fagin, Lenchner, Vyas and Williams · MFCS 2022, Art. 48](https://doi.org/10.4230/LIPIcs.MFCS.2022.48)

[Source · CslibFrontier · Hanf locality and acyclicity](https://www.cslib.io/cslib-frontier/CslibFrontier/Logics/FirstOrder/Locality/GraphProperties.html)

[Source · CslibFrontier · Ehrenfeucht–Fraïssé, stepTwoTopBotArcFormula](https://www.cslib.io/cslib-frontier/CslibFrontier/Logics/FirstOrder/EhrenfeuchtFraisse/GraphProperties.html)
