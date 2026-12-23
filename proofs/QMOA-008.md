# QMOA-008 · 五体局部维数乘积构造

来源：I39:th:product。

归属：部分重合／其余范围候选。

文献及内部重叠：部分重合：V38 采用 K(Q)；x=y=z=1 来自第1号，与第9、10、35号有内部交集；外部待查。 V107边界：z=1全部归001；Q=2,z=2,m=4三种组合归002；剩余：其余z≥2,Q≥3,m≤K(Q)且z²≤m。

证明状态：V38 采用 K(Q) 并补充必要性；一般证明待独立复核。 V38 的 K(Q) 扩张：若 Q=6v 或10v 且 v 为奇数，对应母向量逐方张量，交叉偏迹由至少一层不同标签消去；新分支依母态。 V39 最新陈述与证明同步；改变条件的独立全证状态不自动升级。

[证明依赖](support-I39.md) · [本轮审查](../audit-v107.md) · [历史核查](../audit-v105.md)。

## 定理陈述

```latex
设 $Q,x,y,z,m$ 为正整数，$Q\ge2$，$1\le x\le y\le z$，$m\ge2$。考虑参数为
\[
(m,Qx,Qy,Qz,Qxyz)
\]
的 QMOA，其存在的必要条件为 $z^2\le m\le Q^2$。在此条件下，若满足下列条件之一，则存在，且相应二均匀态可取为等模态：
\begin{enumerate}[label=(\roman*)]
\item $Q\ge3$，且 $m\le K(Q)$ 或 $z=1$；
\item $Q=2$，且 $m\in\{2,4\}$。
\end{enumerate}
当 $Q\ge3$ 时，若 $K(Q)=Q^2$ 或 $z=1$，则上述必要条件也是充分条件。若 $Q=2$，上述必要条件与 $m\in\{2,4\}$ 合在一起即为充要条件。
```

## 原有证明

```latex
必要性由分别保留维数为 $Qz,Qxyz$ 和 $m,Qxyz$ 的两方得到。若 $z=1$，则 $x=y=1$，直接应用定理\ref{th:single}，其中 $Q=2,m=3$ 不存在。若 $Q=2,z\ge2$，必要条件给出 $z=2,m=4$，且 $x,y\in\{1,2\}$；三种水平数组均满足定理\ref{th:powers}的指数条件。

以下设 $Q\ge3,z\ge2$。由 $m\le K(Q)$，取 $m$ 个满足式\eqref{eq:cross}的等模四体二均匀态 $G_j$，$j\in[m]$。对 $u=x,y,z$，令
\[
 B_{u,j}=\frac1u\sum_{r,t\in[u]}\omega_u^{rt}\omega_m^{j(r+ut)}\ket{r,t},
 \qquad j\in[m].
\]
各 $B_{u,j}$ 均为等模最大纠缠态，其系数矩阵为归一化 Fourier 矩阵乘左右对角酉矩阵再除以 $\sqrt u$。由 $m\ge u^2$ 及特征标正交性，
\[
 \frac1m\sum_{j\in[m]}\proj{B_{u,j}}=\frac{I_{u^2}}{u^2}.
\]
将 $B_{x,j}\otimes B_{y,j}\otimes B_{z,j}$ 的三个第二因子合为一方 $L$，得到 $(x,y,z,xyz)$ 上的态 $\xi_j$。由各 $B_{u,j}$ 的单体约化，$\xi_j$ 的任意单方及前三方的任意两方约化均为最大混合态。保留 $u$ 维方和 $L$，设其余两方维数为 $v,w$，则
\[
 \frac1m\sum_j(\proj{\xi_j})_{uL}
 =\frac{I_{u^2}}{u^2}\otimes\frac{I_{vw}}{vw}=\frac{I_{uL}}{u^2vw}.
\]
故由引理\ref{lem:combine}及式\eqref{eq:combine}，得到所需等模二均匀态。
```


## V1.1.0 专项复核

z=1归001；Q=2,z=2,m=4归002；其余Q≥3,z≥2以K(Q)和原参数界为准，扣除009/010/035重合；外部待查。

必要界、三个Bell因子的单体与平均二体约化、combine及Q=2三种指数分支复读通过。

[详细复核、证明补充及文献](../audit-foundations-v110.md) · [有限精确验证](../verify_foundations_v110.py)
