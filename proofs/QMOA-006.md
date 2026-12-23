# QMOA-006 · 五体公因子构造的两类充分条件

来源：I39:th:gcd。

归属：部分重合／其余范围候选。

文献及内部重叠：部分重合：V38 扩展 K(g) 范围；旧整除族仅能界定部分交集，其余待查。 V107边界：V39第(b) r=0时去掉额外假设；a|v时再对003/005/007检查；Feng逐层满足判据的子族；剩余：两类K(g)区间及非整除v的剩余。

证明状态：V38 参数采用 K(g)；本轮复算 g=2至10 的相关相位构造通过；一般条件待继续复核。 V38 的 K(Q) 扩张：若 Q=6v 或10v 且 v 为奇数，对应母向量逐方张量，交叉偏迹由至少一层不同标签消去；新分支依母态。 V39 最新陈述与证明同步；改变条件的独立全证状态不自动升级。

[证明依赖](support-I39.md) · [本轮审查](../audit-v107.md) · [历史核查](../audit-v105.md)。

## 定理陈述

```latex
设以下参数均为正整数，且 $g\ge3$。下列两类 QMOA 均存在，且相应二均匀态可取为等模态。
\begin{enumerate}[label=(\alph*)]
\item 在 $(h,gu,gv,gv,gv)$ 上，要求 $1\le u\le v$、$v\ge2$，且满足
\[
\begin{cases}
h\ge v,&v\ge3,\\
h\ge4,&v=2.
\end{cases}
\]
此外要求 $h\le K(g)$。
\item 在 $(a,ag,vg,vg,vg)$ 上，要求 $2\le a\le v$，且 $v=as+r$，其中 $0\le r<a$、$s+r\le a$。当 $r>0$ 时，另要求 $a\le g^2$ 且存在两张 $v$ 阶正交拉丁方。
\end{enumerate}
```

## 原有证明

```latex
(a) 由 $h\le K(g)$ 及引理\ref{lem:xi}，分别在 $(g,g,g,g)$ 和 $(u,v,v,v)$ 上取 $h$ 个向量 $G_j$ 和 $\xi_j$。由引理\ref{lem:combine}，式\eqref{eq:combine}给出所需等模二均匀态。

(b) 若 $r=0$，则 $v=as$ 且 $s\le a$，由定理\ref{th:int}(a)得结论。设 $r>0$。取两张 $v$ 阶正交拉丁方 $L,T$，将 $T$ 的符号分为 $s$ 个 $a$ 元组及 $r$ 个单元组。由于 $s+r\le a$，可为各组赋不同标号 $\ell\in\Z_a$，并将每个 $a$ 元组内的符号编号为 $k\in\Z_a$。记 $\ell_{xy}$ 为 $T(x,y)$ 的组号，令
\[
 h_{xy}=\frac1{\sqrt a}\sum_{u\in[a]}z_{u,xy}\ket{u,u+\ell_{xy}},\qquad
 \psi=\frac1v\sum_{x,y\in[v]}h_{xy}\ket{x,y,L(x,y)},
\]
其中第二个坐标按模 $a$ 计算，且
\[
 z_{u,xy}=\begin{cases}\omega_a^{ku},&T(x,y)\text{ 属于 }a\text{ 元组},\\
 \omega_v^{xu},&T(x,y)\text{ 属于单元组}.\end{cases}
\]
记前两方为 $A,B_0$。后三列中任意两列确定 $(x,y)$，且每列各符号恰出现 $v$ 次；各 $h_{xy}$ 均为最大纠缠态，故含 $A$ 或 $B_0$ 与后三方之一的六个约化均为最大混合态。若两项有一个相同的后三列坐标，则由正交性，它们的 $T$ 符号不同。不同组的 $h$ 向量支撑不交；同一 $a$ 元组中不同的 $h$ 向量由 Fourier 正交性相互正交。因此后三方的二体约化也均为最大混合态。

对 $\rho_{AB_0}=v^{-2}\sum_{x,y}\proj{h_{xy}}$，每个 $a$ 元组内按 $k$ 求和，每个单元组内按 $x$ 求和（固定 $T$ 符号在每行恰出现一次）。由特征标正交性，所有非对角元为零。再在 $B_0,E$ 上施加 Fourier 变换得 $\widetilde\psi$。固定 $u,x,y$ 唯一确定原来的 $B_0,E$ 坐标，故 $\widetilde\psi$ 等模。又因 $\rho_{AB_0}$ 对角且 $\rho_A=I_a/a$，有
\[
 (I\otimes\bra b)\widetilde\rho_{AB_0}(I\otimes\ket b)=\rho_A/a=I_a/a^2.
\]
其余九对约化仍为最大混合态。取 $P_b=\proj b$，由 $a\le g^2$ 及引理\ref{lem:pinch}（取 $s=g,n=a,c=v$），得所需二均匀态。该构造使用等模四体态、计算基投影及带相位的置换矩阵，故保持等模性。
```


## V1.1.0 专项复核

003(a)大部分比值族及003(b)g≥3,a≥3与006(a)重合；(b)r=0归003(a)。余非整除与K(g)分支仍需外部查新。

combine与xi全部边缘复读；六阶七符号表独立核验；(b)分组相位和计算基压缩、pinch全部偏迹复核。

[详细复核、证明补充及文献](../audit-foundations-v110.md) · [有限精确验证](../verify_foundations_v110.py)
