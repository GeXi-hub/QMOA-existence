# QMOA-031 · 奇数体多个辅助维数的充要条件

来源：III24:th:indep。

归属：部分重合／其余范围候选。

文献覆盖：与第10、13、32号有内部交集；Feng 2023 的逐素数层方法要求 M|m，且 m 的素因子均整除Q。Q=5904例全区间11619061个m中仅45个满足层平衡，AG及定理20充分条件均不通过；这不是排除其他文献方法。全区间定理是优先原创候选。

证明状态：V24 全证明链逐式复核通过：必要界、Cauchy同组相位、Gram偏迹、最小维因子边缘、Weyl差映射、匹配补偿和容量衔接。详见 audit-31-32-v106.md；未形式化、未外审。

[证明依赖](support-III24.md) · [第31、32号专项复核](../audit-31-32-v106.md) · [审查](../audit-v106.md)。

## 定理陈述

```latex
设 $k\ge2$、$s_1,\ldots,s_k\ge2$，记 $M=\prod_i s_i$、$s=\min_i s_i$。设正整数 $Q$ 满足：
\begin{enumerate}[label=(\roman*)]
\item $M^2\mid Q$；
\item $Q$ 的每个极大素数幂因子均不小于 $2k$；
\item
\begin{equation}
 Q^2\ge M^3 C(k,M)\left(1+12\left\lceil s^2/4\right\rceil(M^2-M)\right).
\end{equation}
\end{enumerate}
则对任意正整数 $R$ 和整数 $m\ge2$，
\[
 \operatorname{QMOA}(R,2k+1,(m,Q^{[k]},Qs_1,\ldots,Qs_k),k)
\]
存在当且仅当 $M\le m\le Q^2s^2/M$。
```

## 原有证明

```latex
必要性已由式~\eqref{eq:exact} 给出。下面证明充分性。设 $D_p=v_p(M)$，$e_p=v_p(Q)$，$d_p=\lceil\log_p(2k)\rceil$。由条件 (i)、(ii)，有 $e_p\ge\max(2D_p,d_p)$。
在引理~\ref{lem:tracephase} 中取 $h_p=D_p$，得到 $|H|=M$，选一个同构 $\iota:A\to H$。记
\[
 B=Q/M,\quad B_0=\frac{Q^2}{M^2C(k,M)},\quad
 N_0=12\lceil s^2/4\rceil(M^2-M).
\]
由引理~\ref{lem:tracephase}，$|U|B\ge B_0$，且 $|U|\le B$（因 $1\in W_p$）。条件 (iii) 即 $B_0\ge M(N_0+1)$，所以
\[
 B^2\ge B_0\ge M(N_0+1),\qquad B\ge2M-1,\qquad Q\ge2s^2.
\]
后两式由 $M\ge s^2$ 及 $N_0\ge12(M^2-M)$ 得到。
在每个 $A_i\times\widehat A_i$ 中任取 $s^2$ 个互异的 Weyl 标号，并将它们依次编号为 $1,\ldots,s^2$。对于每个 $(\gamma,b)$，取各方编号相同的标号组成 $W_\ell$，$1\le\ell\le s^2$。由 $|A_i\times\widehat A_i|=s_i^2\ge s^2$，这种取法满足引理~\ref{lem:gram} 的单射条件。下证可以选取相应的 $m$ 个等模向量 $w_e$，使式~\eqref{eq:gramcriterion} 成立，其中 $m$ 遍历式~\eqref{eq:exact} 中的所有整数。

\smallskip
\noindent\textbf{(1) 第一子系统的局部维数较小时的构造。}
固定 $\gamma$，任取 $r$ 个不同的 $H$ 陪集，其中 $M\le r\le B$。令 $\beta:A\to\{0,\ldots,M-1\}$ 为双射，在第 $j$ 个陪集取一个标号（$0\le j<r$），并令
\[
 (w_j)_v=M^{-1/2}\omega_r^{j\beta(v)},\qquad v\in A.
\]
对每个 $v,v'\in A$，
\[
 (G_\gamma)_{vv'}=\frac1M\sum_{j=0}^{r-1}\omega_r^{j(\beta(v)-\beta(v'))}
 =\frac rM\delta_{vv'},
\]
其中最后一个等号由 $|\beta(v)-\beta(v')|<r$ 得到。故式~\eqref{eq:gramcriterion} 成立，每组可取 $M$ 至 $B$ 个第一子系统标号。

另一方面，由 $M^2\mid Q$，$B$ 个陪集可分为 $B/M$ 向量组，每个向量组恰含 $M$ 个陪集。取任一等模单位向量 $w\in\C^A$。在一个向量组的各个陪集中分别以
$w^\chi=Z_\chi w$（$\chi\in\widehat A$）为施加 Weyl 变换前的向量，且均取上述同一组 $s^2$ 个 Weyl 变换。由单位根求和公式，
\[
 \left(\sum_{\chi\in\widehat A}\proj{w^\chi}\right)_{vv'}
 =w_v\overline{w_{v'}}\sum_{\chi\in\widehat A}\chi(v-v')
 =\delta_{vv'}.
\]
于是每个向量组 $Ms^2$ 个向量的投影和为
\[
 \sum_{\ell=1}^{s^2}\sum_{\chi\in\widehat A}\proj{W_\ell w^\chi}
 =\sum_{\ell=1}^{s^2}W_\ell I_M W_\ell^*=s^2 I_M.
\]
记每个完整的向量组的标号数为 $P=Ms^2$，每个组取全部向量时的向量数为 $F_0=s^2B$。
每个块、每个向量组及每个组中所取陪集数与第一子系统标号数如下：
\[
\begin{array}{c|c|c}
\text{单位}&\text{陪集数}&\text{第一子系统编号数（填满时）}\\\hline
\text{块}&1&s^2\\
\text{向量组}&M&Ms^2\\
\text{组}&B=Q/M&s^2B
\end{array}
\]
共有 $Q$ 组，故向量组数恰为 $Q(B/M)=Q^2/M^2$。每个完整的向量组的投影和为 $s^2 I_M$。

由 $B\ge2M-1$，若从其余 $Q-g$ 个组中选 $h$ 个非空组，每组取 $M$ 至 $B$ 个标号，所得标号总数遍历 $[hM,hB]$。当 $1\le h<Q-g$ 时，$hB+1\ge(h+1)M$，故这些整数区间相接，其并为 $[M,(Q-g)B]$。若另取 $g$ 个组并在各组中取全部向量，则所得标号数包括
\[
 [gF_0+M,\ gF_0+(Q-g)B]\qquad(0\le g\le Q-s^2)
\]
逐一衔接，因 $g<Q-s^2$ 时 $(Q-g)B\ge(s^2+1)B\ge F_0+M-1$。至少得到 $[M,(Q-s^2)F_0]$。

\smallskip
\noindent\textbf{(2) 删去部分向量后的投影和。}
在 $\gamma=0$ 选一个完整的向量组，删去 $0\le r\le P$ 个编号。选其初始等模向量 $w$ 在每个维数恰为 $s$ 的 $s_i$ 维张量因子上的边缘均为 $I_s/s$。若最小维数方的下标集 $I_s=\{i:s_i=s\}$ 至少含两个元素，对每个 $i\in I_s$ 任取双射 $\tau_i:A_i\to\mathbb Z_s$，令
\[
 w_v=M^{-1/2}\omega_s^{\sum_{i<j,\ i,j\in I_s}\tau_i(v_i)\tau_j(v_j)}
 \qquad (v\in A).
\]
固定 $i\in I_s$，当 $v_i\ne v_i'$ 时，在任意 $j\in I_s\setminus\{i\}$ 的坐标上求和，所得因子为
\[
 \sum_{u\in A_j}\omega_s^{(\tau_i(v_i)-\tau_i(v_i'))\tau_j(u)}=0.
\]
对角元由等模性等于 $1/s$，故第 $i$ 方的约化态为 $I_s/s$。若只有一个最小维数方 $i$，取 $j\ne i$，用 $\tau_i,\tau_j$ 分别将两个因子编号为 $0,\ldots,s-1$ 与 $0,\ldots,s_j-1$。令
$w_v=M^{-1/2}\omega_{s_j}^{\tau_i(v_i)\tau_j(v_j)}$。
固定 $v_i,v_i'$，对其余坐标求和，所得单方约化矩阵元为
\[
 \frac1{s s_j}\sum_{u=0}^{s_j-1}\omega_{s_j}^{(\tau_i(v_i)-\tau_i(v_i'))u}
 =\frac1s\delta_{v_i,v_i'}.
\]
这里使用了 $s\le s_j$，故不同的 $\tau_i(v_i)$ 在模 $s_j$ 下仍不同。所有 Weyl 酉像以及局部对角调制仍有同一最小维数方的边缘。令
\[
 E=\sum_{\text{删去的 }e}\proj{w_e}-\frac rM I_M .
\]
则 $E$ 是 Hermitian 的零对角矩阵，且在每个最小维数方上的单方偏迹为零。对任一非平凡 Weyl 算子 $W_\mu$，其系数为 $c_\mu=M^{-1}\Tr(W_\mu^*E)$。完整的向量组的和为 $s^2I_M$，用删去的项或未删的项估计，均有
\[
 |c_\mu|\le \frac{\min(r,P-r)}{M}\le s^2/2 .
\]
因此只需考虑平移向量非零且不只作用于一个最小维数子系统的 Weyl 算子。事实上，Weyl 正交算子基中的纯调制算子是对角矩阵，故其系数由 $E$ 的零对角性质消去；若某一 Weyl 算子仅在第 $i$ 个最小维数方非平凡，则其系数是
\[
 M^{-1}\Tr\bigl(W_{\mu,i}^*\Tr_{[k]\setminus\{i\}} E\bigr)=0.
\]
其余算子至多 $M^2-M$ 个。

\smallskip
\noindent\textbf{(3) 投影算子之和。}
对一组 Weyl 注入 $\mathcal F$，记
$\mathcal T_{\mathcal F}(X)=\sum_{\ell}\Ad(W_\ell)(X)$，其中 $X$ 表示 $\C^A$ 上的任意算子。
对每个 Weyl 算子 $W_\mu$，记 $W_\ell W_\mu W_\ell^*=\zeta_{\ell,\mu}W_\mu$，其中 $\zeta_{\ell,\mu}$ 为交换相位。故 $W_\mu$ 是此映射的本征向量，相应本征值为 $\sum_\ell\zeta_{\ell,\mu}$。对 $E$ 的每个可能非零的算子，可取两组注入 $\mathcal F,\mathcal F'$，使该算子在差映射上的本征值 $\Delta_\mu$ 满足以下界。

若算子只在一个 $s_i$ 维张量因子非平凡，则该方的维数严格大于 $s$。在该方为同一标号位置选两个不同 Weyl 指标，其余 $s^2-1$ 个标号位置选取共同指标并避开此二者。可选取两个交换相位，使其距离至少为 $\sqrt3$，因为其像是非平凡循环群；若其阶为 $d\ge2$，可在其像中选 $1$ 和 $\exp(2\pi i\lfloor d/2\rfloor/d)$，两者距离不小于 $\sqrt3$。所需共同指标有 $s^2-1$ 个，而该方还有至少 $s_i^2-2\ge s^2-1$ 个可选指标。若该算子的平移向量非零且为二阶，则这个特征标的阶为偶数，可以选到相距 $2$。此时分别得到 $|\Delta_\mu|\ge\sqrt3$ 和 $|\Delta_\mu|=2$。

若算子至少在两个 $s_i$ 维张量因子非平凡，则在这两方各选两个指标，使各自的交换相位值相距至少 $\sqrt3$。将这两对指标分别置于两个标号位置，在 $\mathcal F'$ 中交换其中一方的两个标号位置。其余各方的这两个标号位置取不同指标而取相同交换相位。这可以做到：第 $i$ 方的 Weyl 指标群为 $A_i\times\widehat A_i$，其阶为 $s_i^2$，指数不超过 $s_i$；交换相位的像是指数不超过 $s_i$ 的循环群。因此核至少有 $s_i$ 个元素，任选其中两个不同指标，即可保证交换相位值相同。在各方独立补足其余标号位置，且使两次注入在这些标号位置一致。更具体地，设两方在两个标号位置的交换相位分别取值 $u_1,u_2$ 和 $v_1,v_2$，其余各方在这两标号位置上的交换相位的乘积为 $\zeta$。则交换第二方的标号位置使差本征值为
\[
 \zeta(u_1v_1+u_2v_2-u_1v_2-u_2v_1)
 =\zeta(u_1-u_2)(v_1-v_2).
\]
因此其模至少为 $3$。剩余标号位置取相同注入，不贡献差值。

将互为伴随的算子合成一个 Hermitian 项。非自伴随对可写为 $c_\mu W_\mu+\overline{c_\mu}W_\mu^*$。把其系数改成 $c_\mu/\Delta_\mu$ 及共轭，记所得 Hermitian 矩阵为 $\mathcal R$。自伴随的算子先乘相位使 Weyl 算子为 Hermitian，再用同一实线性式。这样 $(\mathcal T_{\mathcal F}-\mathcal T_{\mathcal F'})(\mathcal R)$ 正好等于所需的矩阵项。$\mathcal R$ 的边支撑包含在平移差为 $\pm a$ 的无向图中，其中 $a\ne0$ 是算子的平移。在 $a\ne -a$ 时两个方向的非零位置不重叠，故 $|\mathcal R_{vv'}|\le s^2/(2\sqrt3)$。在 $a=-a$ 时由 $|\Delta_\mu|\ge2$ 得 $|\mathcal R_{vv'}|\le s^2/2$。图中每个连通分量是一个圈或一条边，边可分成至多三组匹配。

令 $b_*=\lceil s^2/4\rceil$。上面的边支撑可分为至多三个匹配，且 $|\mathcal R_{vv'}|\le s^2/2\le2b_*$。由引理~\ref{lem:matching}，分别得到 $6Mb_*$ 个等模单位向量，其投影和为 $6b_*I_M+\mathcal R$ 及 $6b_*I_M-\mathcal R$。

在 $6Mb_*$ 个陪集中分别取第一组等模向量，各使用注入 $\mathcal F$；在另 $6Mb_*$ 个陪集中分别取第二组向量，各使用注入 $\mathcal F'$。共取 $12Mb_*$ 个不同的陪集，即 $12b_*$ 向量组，每个陪集产生 $s^2$ 个向量。所得投影和为
\[
\begin{aligned}
 &\mathcal T_{\mathcal F}(6b_*I_M+\mathcal R)
 +\mathcal T_{\mathcal F'}(6b_*I_M-\mathcal R)\\
 &\qquad=12b_*s^2 I_M+
 (\mathcal T_{\mathcal F}-\mathcal T_{\mathcal F'})(\mathcal R).
\end{aligned}
\]
由引理~\ref{lem:tracephase}，当这些陪集所属的指标均在 $U$ 中时，式~\eqref{eq:ind-gram} 中对应的偏迹因子相同。故所得除单位矩阵项外的部分恰为所需的矩阵项。记所有实际使用的所添加的向量组的投影和为 $G_{\rm c}$，向量组数为 $N_1$。由上述构造，其除单位矩阵项外的部分为 $E$。各向量组含 $Ms^2$ 个单位向量，且 $\Tr E=0$，故 $\Tr G_{\rm c}=N_1Ms^2$，即
$G_{\rm c}=N_1s^2I_M+E$。
删项后的投影和记为 $G_{\rm d}$，则
\begin{align*}
 G_{\rm d}+G_{\rm c}
 &=s^2I_M-\left(\frac rM I_M+E\right)+(N_1s^2I_M+E)\\
 &=\left((N_1+1)s^2-\frac rM\right)I_M .
\end{align*}由于所有这些指标均属 $U$，式~\eqref{eq:ind-gram} 中对每个 $v\ne v'$ 的公共因子为 $K_{0,T}(\iota(v-v'))$，故非对角矩阵块确实为零。至多有 $M^2-M$ 个非对角算子，故可预留
$N_0=12b_*(M^2-M)$
个向量组用于构造相应的矩阵项，空余的预留向量组取相应的全部向量。由式~\eqref{eq:cap}，在 $U$ 中有至少 $N_0+1$ 个向量组：每一组的 $B$ 个标号位置整除为 $B/M$ 个向量组，故总数为 $|U|B/M\ge B_0/M\ge N_0+1$。其中组零属于 $U$，先固定该组的一个向量组用来删项，剩余向量组数仍不少于 $N_0$。各矩阵项使用互不重叠的标号位置，且每个所添加的向量组都具有 $P$ 个编号。

\smallskip
\noindent\textbf{(4) 所得第一子系统的局部维数范围。}
全体组共有 $N_*=Q^2/M^2$ 个向量组。预留 $N_0$ 个所添加的向量组，并在另一个完整的向量组删去任意 $r\in[0,P]$ 个编号，再任取 $j\in[0,N_*-N_0-1]$ 个其他完整的向量组，得到
\[
 m=(N_0+j)P+(P-r).
\]
故覆盖从 $N_0 P$ 至 $N_*P=Q^2s^2/M$ 的所有整数。由 $B_0\le |U|B\le Q^2/M^2=N_*$ 和式~\eqref{eq:cap}，有 $N_0\le N_*/M$，以及
$B=\sqrt{N_*}\ge\sqrt{1+12b_*(M^2-M)}\ge2M-1$。
又有 $Q\ge 2Ms\ge 2s^2$，从而
\[
 (Q-s^2)F_0\ge \frac12 N_*P\ge N_0P.
\]
因此两个区间相接，对任意 $M\le m\le Q^2s^2/M$ 都可按以上方法选取 $m$ 个标号。对这些标号，式~\eqref{eq:gramcriterion} 已证成立。由引理~\ref{lem:gram}，所构造的 $m$ 个量子态满足
$d_S\sum_{e,e'}\Tr_{S^c}(\dy{\phi_e}{\phi_{e'}})=mI_S$（$|S|=k$）。
由第二节即得任意正整数 $R$ 的结论。
```


## V1.0.7 归属边界

与第10、13、32号有内部交集；Feng 2023 的逐素数层方法要求 M|m，且 m 的素因子均整除Q。Q=5904例全区间11619061个m中仅45个满足层平衡，AG及定理20充分条件均不通过；这不是排除其他文献方法。全区间定理是优先原创候选。 V107边界：M|m且m素因子均整除Q是素数层必要条件；与010/013/032交集；剩余：优先M∤m或m有Q外素因子；其余未命中AG/Feng20的参数。
