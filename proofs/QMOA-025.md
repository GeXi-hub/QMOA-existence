# QMOA-025 · 七体 (m,d,d,q,q,q,q) 充要条件

来源：I39:th:seven。

归属：部分重合／其余范围候选。

文献及内部重叠：部分重合：I38 含 Seven8 奇数阶普通族；Seven8 等模陪集、整除完整基性质为额外强化，独立归属待核；Chen、Pang、Feng 整除交集仍按既有记录。 V107边界：d=q的同维及m=2,m=4q文献子族；m≤q²且d<q可由024拆分；Chen md²|q、Pang及Feng整除；剩余：主要q²<m≤d²q²,d<q及尚未覆盖分支；S7强化分开。

证明状态：普通存在性使用 I38 较广范围。Seven8 另有奇数阶直接陪集等模及完整基强化证书，本轮核对 q=5,9,d=4 共30个二体约化与48个单体交叉偏迹；强化范围单独附证，不增加普通条目。 V39 最新陈述与证明同步；改变条件的独立全证状态不自动升级。 Seven8五项强化另经逐式复核，见专项报告。

[证明依赖](support-I39.md) · [本轮审查](../audit-v107.md) · [历史核查](../audit-v105.md)。

## 定理陈述

```latex
设 $q,d,m,R$ 为整数，$q\ge3$、$q\not\equiv2\pmod4$、$2\le d\le q$、$m\ge2$ 且 $R\ge1$。则
\[
 \operatorname{QMOA}(R,7;(m,d,d,q,q,q,q),2)
\]
存在的充要条件为 $2\le m\le d^2q^2$。
```

## 原有证明

```latex
记第一方为 $M$，其余六方为 $A,B,X_1,\ldots,X_4$，其中 $A,B$ 的维数均为 $d$。若存在二均匀态，则由 $MX_i$ 上的最大混合态及 Schmidt 秩不等式，得 $mq\le d^2q^3$，即 $m\le d^2q^2$。

下面证明充分性。由引理\ref{lem:sixseven-graph}，在四个 $q$ 维子系统上取二均匀正交规范基 $\{G_{u+v}:u\in U,v\in V\}$。因 $d^2\le q^2=|U|$，可取 $U$ 中 $d^2$ 个互异元素 $a_0,\ldots,a_{d^2-1}$。在 $A,B$ 上取下列最大纠缠正交规范基：
\[
 \beta_{r,t}=\frac1d\sum_{x,y\in\Z_d}\omega_d^{xy+rx+ty}\ket{x,y},
 \qquad r,t\in\Z_d.
\]
将 $\beta_{r,t}$ 编号为 $\beta_{rd+t}$。由特征标正交性，这些向量构成正交规范基，且各向量的两个单体约化均为 $I_d/d$。

对于 $\ell\in[d^2]$、$v\in V$，定义
\begin{equation}\label{eq:seven-phi}
 \phi_{\ell,v}=\frac1d\sum_{j\in[d^2]}\omega_{d^2}^{\ell j}
 \beta_j\otimes G_{a_j+v}.
\end{equation}
记 $f_{j,v}=\beta_j\otimes G_{a_j+v}$。对六方中任意一方 $T$，有
\[
 \Tr_{T^c}\dy{f_{j,v}}{f_{j',v'}}=\delta_{jj'}\delta_{vv'}\frac{I_T}{d_T}.
\]
保留 $A$ 或 $B$ 时利用图态的正交性；保留 $X_s$ 时先利用 $\beta_j$ 的正交性，再利用 $V$ 中不同指标的单方交叉偏迹为零。由 Fourier 正交性代入式\eqref{eq:seven-phi}得
\[
 \Tr_{T^c}\dy{\phi_{\ell,v}}{\phi_{\ell',v'}}=
 \delta_{\ell\ell'}\delta_{vv'}\frac{I_T}{d_T}.
\]
取迹可知这 $d^2q^2$ 个向量构成正交规范族。

固定 $\ell,v$。保留 $AB$ 时，由图态正交性得
\[
 \rho_{AB}(\phi_{\ell,v})=\frac1{d^2}\sum_j\proj{\beta_j}=\frac{I_{AB}}{d^2}.
\]
保留 $AX_s$ 或 $BX_s$ 时，$U$ 中不同指标的单方交叉偏迹为零；保留 $X_sX_t$ 时，$\beta_j$ 的正交性消去交叉项。各对角项均为相应的最大混合态，故 $\phi_{\ell,v}$ 二均匀。

从中任取 $m$ 个向量，记为 $\varphi_i$（$i\in[m]$），令
\[
 \Omega=\frac1{\sqrt m}\sum_{i\in[m]}\ket i_M\varphi_i.
\]
保留 $M$ 与任一方 $T$ 时，由上述单方交叉偏迹公式得 $\rho_{MT}=I_{MT}/(md_T)$；迹去 $M$ 后，其余任意二体约化均为各 $\varphi_i$ 对应约化态的平均，亦为最大混合态。故 $\Omega$ 二均匀，由命题\ref{pr:equiv}得结论。
```
