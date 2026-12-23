# QMOA-019 · 五体 (2,8s,9s,12s,12s)

来源：I39:th:289s。

归属：部分重合／其余范围候选。

文献及内部重叠：部分重合：s=1 为第16号；对精确族名检索未找到独立明确相同结果，未穷尽全文及仓库。 V107边界：s=1归016；s≥2若满足其他内部充分条件则扣除；剩余：s≥2的族，精确文献参数未检索命中。

证明状态：十种二体约化分组复核；九 Bell 紧框架精确重算通过，母态条件依第1号及第16号。 V39 最新陈述与证明同步；改变条件的独立全证状态不自动升级。

[证明依赖](support-I39.md) · [本轮审查](../audit-v107.md) · [历史核查](../audit-v105.md)。

## 定理陈述

```latex
设 $s\ge1$ 为整数，则存在参数为 $(2,8s,9s,12s,12s)$ 的 QMOA。
```

## 原有证明

```latex
$s=1$ 时由定理\ref{th:cases}得结论。设 $s\ge2$。由定理\ref{th:single}，取四体 $2s$ 维二均匀态 $\Omega$。将其中一方分为维数分别为 $2,s$ 的 $A,C_0$ 两个因子，其余三方记为 $B_0,D_0,E_0$。

沿用附录\ref{app:2891212-detail}中的酉矩阵 $P_{g_i},U_i$（$i\in[9]$），定义
\[
 \beta_i=(I_2\otimes U_i)(\ket{00}+\ket{11})/\sqrt2.
\]
由式\eqref{eq:abcqq-twirl}及同组向量的正交性，有
\begin{equation}\label{eq:nine-bells}
 \frac19\sum_{i=0}^{8}\proj{\beta_i}=\frac14 I_4,
 \qquad \langle\beta_j|\beta_i\rangle=0
 \quad(i\ne j,\ g_i=g_j).
\end{equation}
每个 $\beta_i$ 的两个单体约化均为 $I_2/2$。另取两个三维子系统上的最大纠缠正交规范基 $\{\Gamma_i:i\in[9]\}$，例如
\[
 \Gamma_{3u+v}=\frac1{\sqrt3}\sum_{x\in\Z_3}\omega_3^{vx}\ket{x,x+u},
 \qquad u,v\in[3].
\]
令 $\Omega_i=P_{g_i}^{(A)}\Omega$，其中上标表示算子仅作用于 $A$。构造
\begin{equation}\label{eq:289s-state}
 \Psi_s=\frac13\sum_{i=0}^8
 \Omega_i\otimes(\beta_i)_{B_1D_1}\otimes(\beta_i)_{B_2E_2}
 \otimes\ket i_{C_9}\otimes(\Gamma_i)_{D_3E_3}.
\end{equation}
合并 $B=B_0B_1B_2$、$C=C_0C_9$、$D=D_0D_1D_3$、$E=E_0E_2E_3$，所得五方的维数分别为 $2,8s,9s,12s,12s$。由 $C_9$ 上基向量的正交性，$\Psi_s$ 归一化。

记 $\mu_T=I_T/d_T$（$T$ 可由若干因子组成），各张量积按对应因子排列。

(1) 保留 $ABC$ 时，迹去 $D_3E_3$ 使不同 $i$ 的交叉项为零。由 $AC_0,B_0$ 在原态 $\Omega$ 中为两整方，$\rho_{AC_0B_0}(\Omega_i)=\mu_{AC_0B_0}$。故
\[
 \rho_{ABC}=\frac19\sum_i\mu_{AC_0B_0}\otimes
 \mu_{B_1B_2}\otimes(\proj i)_{C_9}=\mu_{ABC}.
\]
又 $d_{ABC}=d_{DE}=144s^2$，故 $\rho_{DE}=\mu_{DE}$，且 $AB,AC,BC$ 的约化均为最大混合态。

(2) 保留 $AD,AE,BD,BE$ 时，迹去 $C_9$，只需对 $i$ 的对角项求平均。对 $AD,AE$，原态的 $AD_0,AE_0$ 约化为最大混合态，其余保留因子均为最大纠缠态的单体约化。对 $BD$，有
\[
 \rho_{BD}=\mu_{B_0D_0}\otimes\mu_{B_2D_3}
 \otimes\frac19\sum_i(\proj{\beta_i})_{B_1D_1}=\mu_{BD}.
\]
交换 $D,E$ 及相应的二元因子同理得到 $BE$ 的约化态，故这四对均为最大混合态。

(3) 保留 $CD$，若 $g_i\ne g_j$，则
\[
 \Tr_{AB_0E_0}\dy{\Omega_i}{\Omega_j}
 =\frac{\Tr(P_{g_j}^{\dagger}P_{g_i})}{4s^2}I_{C_0D_0}=0.
\]
若 $g_i=g_j$ 且 $i\ne j$，则迹去 $B_2E_2$ 两个因子，由式\eqref{eq:nine-bells}同样得零。各对角项在 $C_0D_0D_1D_3$ 上均为最大混合态，九个 $C_9$ 基向量等权，故 $\rho_{CD}=\mu_{CD}$。保留 $CE$ 时，分别利用 $AC_0E_0$ 上的最大混合态及 $B_1D_1$ 上向量的正交性，得到 $\rho_{CE}=\mu_{CE}$。

故 $\Psi_s$ 为二均匀态。由命题\ref{pr:equiv}得结论。
```
