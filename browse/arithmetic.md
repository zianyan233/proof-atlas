[Proof Atlas](../README.md) · [中文](../README.zh-CN.md) · [CSV](catalog.csv) · [Map](claims.md) · [Topics](README.md)

# Number theory & discrete structures · 数论与离散结构

5 records · [Evidence labels / 核验口径](../docs/method.md) · DOI links follow the original entries.

## Infinitely many finite deficient places for a fixed modular multiplier

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/modular-deficient-places) · [Record](../data/records/modular-deficient-places.json) · [PDF](https://github.com/zianyan233/modular-deficient-places/blob/eabcd49959f47d51b9e85a25e4c7708585a7f862/paper/main.pdf) · [Tree · 5 Lean](https://github.com/zianyan233/modular-deficient-places/tree/eabcd49959f47d51b9e85a25e4c7708585a7f862) · [10.5281/zenodo.25215986](https://doi.org/10.5281/zenodo.25215986)

Yuanhongde Wang

[JAMS · Calegari–Dimitrov–Tang, §7.4.8, p. 695](https://math.uchicago.edu/~fcale/papers/UDC.pdf#page=69). A fixed modular multiplier has infinitely many finite deficient places. Lean checks 33 coefficient-arithmetic probes; the analytic lift is a paper proof.

[JAMS · Calegari–Dimitrov–Tang, §7.4.8, p. 695](https://math.uchicago.edu/~fcale/papers/UDC.pdf#page=69). 构造一个有无穷多个有限缺陷位置的固定模乘子；33 项 Lean 检查覆盖系数算术，解析提升见正文。

**Reported checks** · Thirty-three Lean 4.33.1 standard-only probes verify the exact coefficient valuation on the prime progression and the arbitrary-index estimate. Analytic lift, modular transport, and cofinite appendix use the paper proof.

[Source · JAMS · Calegari–Dimitrov–Tang, §7.4.8, p. 695](https://math.uchicago.edu/~fcale/papers/UDC.pdf#page=69)

[Source · Journal of the American Mathematical Society · Source paper](https://doi.org/10.1090/jams/1053)

## Least prime factors in growing windows: separating two and three prime factors under RH

增长窗口中的最小素因子：黎曼假设下的两因子与三因子分离

**Scoped Lean · 局部** · [Repository](https://github.com/zianyan233/erdos462-growing-windows) · [Record](../data/records/erdos462-growing-windows.json) · [PDF](https://github.com/zianyan233/erdos462-growing-windows/blob/8ce78d72a9cd556e4dc94e04c2455799eda6f65b/paper/main.pdf) · [Tree · 1 Lean](https://github.com/zianyan233/erdos462-growing-windows/tree/8ce78d72a9cd556e4dc94e04c2455799eda6f65b) · [10.5281/zenodo.25835320](https://doi.org/10.5281/zenodo.25835320)

Yuanhongde Wang

Uniform moving-window estimates and a three-factor asymptotic under RH. Not an unconditional solution of Erdős 462 or a fixed-coefficient limit theorem.

黎曼假设下的增长窗口一致估计和三因子渐近式；未无条件解决 Erdős #462，也未证明固定系数极限结论。

**Reported checks** · Lean 4.36.0 and Mathlib: abstract sharp-window transfer from triangle estimates, weight identity, algebraic remainders and coefficient scaling. Six axiom checks. Python rational regressions. The analytic results under RH are paper proofs, not formalized.

[Source · Erdős 462](https://www.erdosproblems.com/462)

[Source · Xu Zhang, Conjecture 1.8](https://arxiv.org/abs/2608.24930v2)

[Source · Adam Henriksson, fixed-coefficient Fourier estimate](https://doi.org/10.5281/zenodo.24516704)

[Source · Pedro Martins, RH estimates](https://doi.org/10.5281/zenodo.24431352)

## Structural Reductions and Drift Obstructions for Althöfer's $3n \pm 1$ Game and Stochastic $\pm$ Collatz

**Lean module · 模块** · [Repository](https://github.com/zianyan233/althofer-3npm1-collatz) · [Record](../data/records/althofer-3npm1-collatz.json) · [Tree · 4 Lean](https://github.com/zianyan233/althofer-3npm1-collatz/tree/92a700c49f526cce079de9ab25729fe87b246720) · [10.5281/zenodo.25120759](https://doi.org/10.5281/zenodo.25120759)

Yuanhongde Wang

6,284 lines of zero-`sorry` Lean 4 (78 standard-axiom checks): 22-move contraction, 416/1,152 odd classes mod 2,304 excluded, and obstructions ruling out fixed-horizon/stopping-time power/log Foster–Lyapunov functions.

6,284 行零 `sorry` Lean 4（78 条标准公理）：22 步收缩定理、排除模 2,304 下 416/1,152 奇数类，并排除全部定长/停时幂函数与对数 Foster–Lyapunov 函数。

## The Exact Waring Number for $p$-adic Cantor Sets

**Lean module · 模块** · [Repository](https://github.com/zianyan233/cui-ma-padic-cantor-waring) · [Record](../data/records/cui-ma-padic-cantor-waring.json) · [PDF](https://github.com/zianyan233/cui-ma-padic-cantor-waring/blob/5603c27e4134ad9ca095824ad7631388c5b14208/paper/main.pdf) · [Tree · 6 Lean](https://github.com/zianyan233/cui-ma-padic-cantor-waring/tree/5603c27e4134ad9ca095824ad7631388c5b14208) · [10.5281/zenodo.25554439](https://doi.org/10.5281/zenodo.25554439)

Yuanhongde Wang

Resolves Cui & Ma (*Sci. China Math.* 65 (2022), 2035–2060; `arXiv:2111.05489v1`), Problem 7.1: $\mathcal{G}_\gamma(m) = P + q - 2$ for $(p,m) \neq (2,2)$ and $2q + q/2 - 2$ for $(p,m) = (2,2)$, plus $\gamma = 0$ degeneracy. Complete zero-`sorry` Lean `v4.37.0-rc2` + Mathlib formalization over `PadicInt p` (`exact_waring_number`, `gamma_zero_no_finite_k`; standard axioms only) and exact Python BFS/lifting verifier.

解决 Cui & Ma（*Sci. China Math.* 65 (2022), 2035–2060；`arXiv:2111.05489v1`）Problem 7.1：$(p,m) \neq (2,2)$ 时 $\mathcal{G}_\gamma(m) = P + q - 2$，$(p,m) = (2,2)$ 时为 $2q + q/2 - 2$，以及 $\gamma = 0$ 退化结论。完整零 `sorry` Lean `v4.37.0-rc2` + Mathlib 形式化（`PadicInt p` 上 `exact_waring_number` 与 `gamma_zero_no_finite_k`，仅标准公理）及独立精确 Python BFS/提升验证。

## Weighted Coset Packing and Zhi-Wei Sun's Disjoint Left Cosets Conjecture through $k \le 6$

**Lean module · 模块** · [Repository](https://github.com/zianyan233/sun-disjoint-cosets-k6) · [Record](../data/records/sun-disjoint-cosets-k6.json) · [Tree · 2 Lean](https://github.com/zianyan233/sun-disjoint-cosets-k6/tree/84eec6ed2391696d49057358afc625817e523d5f) · [10.5281/zenodo.25120763](https://doi.org/10.5281/zenodo.25120763)

Yuanhongde Wang

658 lines of zero-`sorry` Lean 4 (8 standard-axiom checks): weighted coset packing with half-index prime threshold resolving $k \le 6$ plus infinite family and 497 finite-group patterns.

658 行零 `sorry` Lean 4（8 条标准公理）：加权陪集装箱与半指数素数阈值解决 $k \le 6$（推进此前 $k \le 5$）并附无穷族与 497 有限群模式检验。
