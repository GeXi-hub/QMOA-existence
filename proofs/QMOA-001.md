# QMOA-001 · 一个可变局部维数的五体构造

来源：I39:th:single。

归属：部分重合／其余范围候选。

文献及内部重叠：部分重合：Shi 2022 的小维数；Chen 2026 的 m=q²、2q 及整除子族；Feng 2023 的整除域层；完整区间仍待逐参数核查。 V107边界：Chen: m=q²、2q以及m|q且q≥4,q≠6,10；五/六比特母态给q=2,m=2,4；Shi小参数；剩余：扣除列举的普通参数之后的连续区间；等模性质另计。

证明状态：V38 恢复必要性；当前 K(Q) 分支及母态存在性仍需独立全面核查。 V39 最新陈述与证明同步；改变条件的独立全证状态不自动升级。

[证明依赖](support-I39.md) · [本轮审查](../audit-v107.md) · [历史核查](../audit-v105.md)。

## 定理陈述

```latex
设 $q,m\ge2$ 为整数。参数为 $(m,q,q,q,q)$ 的 QMOA 存在当且仅当下列条件之一成立。条件成立时，相应二均匀态可取为等模态：
\begin{enumerate}[label=(\roman*)]
\item $q\ge3$ 且 $2\le m\le q^2$；
\item $q=2$ 且 $m=2$ 或 $4$。
\end{enumerate}
此外，当 $q\ge3$ 时，四个 $q$ 维子系统上亦存在等模二均匀纯态（对应 $m=1$）。
```

## 原有证明

```latex
由第一方与任一 $q$ 维方的 Schmidt 秩界，必有 $mq\le q^3$，即 $m\le q^2$。若 $q=2,m=3$，其余三个比特的约化须为 $P/6$，其中 $P$ 为秩6的正交投影。令 $\sigma=(I_8-P)/2$，则其单体、二体约化均为最大混合态，且 $\Tr(\sigma^2)=1/2$。以 $F_j$ 表示交换两个副本的第 $j$ 个比特的算子，由三个 $I-F_j$ 两两对易且半正定，以及交换算子的迹恒等式，得
\[
0\le\Tr\left(\sigma^{\otimes2}\prod_{j=1}^3(I-F_j)\right)=1-\frac32+\frac34-\frac12=-\frac14,
\]
矛盾。

情形 1. $q=2$。当 $m=2$ 时取引理\ref{lem:wheel}的五体圈图态；$m=4$ 时取六体轮图态并合并任意两个因子。任意两个新因子至多包含原三个因子，故所得态二均匀且等模。

情形 2. $q\ge3$。先给出构造所需的两个条件。若四个 $q$ 维方上的 $m$ 个单位向量 $G_j$ 在同一组乘积基下等模，且满足
\begin{equation}\label{eq:single-frame}
\begin{aligned}
\Tr_{R^c}\dy{G_j}{G_k}&=\delta_{jk}I_q/q &&(|R|=1),\\
\frac1m\sum_j(\proj{G_j})_T&=I_{q^2}/q^2 &&(|T|=2),
\end{aligned}
\end{equation}
令 $\psi_m=m^{-1/2}\sum_{j\in[m]}\ket j G_j$，第一方记为 $A$。对任一原来的因子 $R$ 及任意两个不同的原因子 $S,T$，由式\eqref{eq:single-frame}，
\begin{align*}
\rho_{AR}
&=\frac1m\sum_{j,k\in[m]}\dy jk\otimes(\dy{G_j}{G_k})_R
=\frac{I_{AR}}{mq},\\
\rho_{ST}
&=\frac1m\sum_{j,k\in[m]}\delta_{jk}(\dy{G_j}{G_k})_{ST}
=\frac{I_{ST}}{q^2}.
\end{align*}
故只须构造满足式\eqref{eq:single-frame}的向量族。

(i) 若 $K(q)=q^2$，由上述向量族任取 $m$ 个即可。

(ii) $q=2r$，其中 $r\ge7$ 为奇数。先构造 $m\ne q^2-1$ 时所需的向量族，再处理余下的情形。

令 $N=r^2$。由引理\ref{lem:g}，四个 $r$ 维因子上有 $N$ 个等模二均匀纯态 $T_\ell$，$1\le\ell\le N$，且满足式\eqref{eq:cross}。另外在四个比特上取彼此对易的 Pauli 算子
\[
S_1=ZXXZ,\qquad S_2=XZZX,\qquad L=ZYZI.
\]
其中 $X,Y,Z$ 为 Pauli 矩阵，串写表示张量积。令 $P=(I+S_1)(I+S_2)/4$、$Q_u=P(I+(-1)^uL)/2$（$u=0,1$）。由两两对易及非空乘积无迹知，$P,Q_u$ 分别为秩4、秩2的正交投影。任一非恒等单比特 Pauli 算子 $H$ 至少与一个 $S_i$ 反对易，故对 $v,w\in\operatorname{im}P$，有 $\langle w,Hv\rangle=\langle w,S_iHS_i v\rangle=-\langle w,Hv\rangle=0$。因此对任一比特 $J$，
\[
\Tr_{J^c}\dy vw=\langle w,v\rangle\,I_J/2.
\]
展开 $Q_u$ 时，$S_1,S_2,S_1S_2$ 的 Pauli 重量为四，含 $L$ 的四项的重量为三。因此 $\Tr_{T^c}(Q_u/2)=I_T/4$ 对任意两个比特 $T$ 成立。

算子 $S_1,S_2,L$ 的二元翻转向量分别为 $0110,1001,0100$。它们张成 $\{x\in\F_2^4:x_1+x_4=0\}$。将 $\ket{000v}$ 投影到 $\operatorname{im}Q_u$ 并归一化，得 $\sigma_{u,v}$，其中 $v=0,1$。由于三个翻转向量线性无关，$\sigma_{u,v}$ 在 $x_1+x_4=v$ 的八个坐标上具有相同的模 $1/\sqrt 8$。于是
\[
\eta_u(\theta)=\frac{\sigma_{u,0}+e^{\mathrm i\theta}\sigma_{u,1}}{\sqrt2}
\]
在四比特计算基下各坐标等模，且 $\eta_u(\theta)$ 与 $\eta_u(\theta+\pi)$ 正交。对 $n\ge2$，取 $\theta=2\pi j/n$，$j\in[n]$，这些向量的投影平均为 $Q_u/2$。

令 $\mathcal A=\{0,2,3,\ldots,2N-2,2N\}$。固定 $u$，对 $h\in\mathcal A$，在 $N$ 个组中选取 $h$ 个 $\eta_u(\theta)$，使每组至多含两个正交向量且投影和为 $hQ_u/2$：若 $2\le h\le N$，在不同组各取一个，相位为 $2\pi j/h$（$j\in[h]$）；若 $N<h\le2N-2$，先使每组含一对正交向量，再从 $2N-h$ 个不同组各删一个，所删向量相位为 $2\pi j/(2N-h)$。$h=0,2N$ 时分别不选和全选。

$\mathcal A+\mathcal A$ 包含 $\{2,3,\ldots,4N-2\}\cup\{4N\}$。事实上，$\{2,\ldots,2N-2\}$ 可与零相加，$2N-1=(2N-3)+2$，$2N=2N+0$，其余由 $\mathcal A+\mathcal A$ 关于 $2N$ 对称得到。给定 $m=h_0+h_1$，分别对 $u=0,1$ 作上述选择，再将第 $\ell$ 组中每个选出的四比特向量与 $T_\ell$ 逐个因子取张量积，得到 $m$ 个四体向量 $G_j$。对来自不同 $\ell$ 的向量，式\eqref{eq:cross}由 $T_\ell$ 的交叉偏迹保证；同一组内来自不同 $u$ 的向量正交，同一 $u$ 的两个向量也正交，故由 $\operatorname{im}P$ 上的单体偏迹公式得到同一结论。对任意两个因子，$T_\ell$ 的约化态均为 $I_{r^2}/r^2$，而四比特部分的投影平均为 $(h_0Q_0+h_1Q_1)/(2m)$，其二体约化为 $I_4/4$。故式\eqref{eq:single-frame}成立，仅余 $m=q^2-1$。

\medskip\noindent\textit{余下的情形 $m=q^2-1$.}
取三张两两正交的 $q$ 阶拉丁方 $L_1,L_2,L_3$；$q=14$ 见\cite{todorov}，$q>14$ 见\cite[命题4]{brouwer}。对 $s,t\in\Z_q$ 定义
\[
 B_{s,t}=q^{-1/2}\sum_j\omega_q^{tj}\ket{j,L_1(s,j)},\qquad
 C_{s,t}=q^{-1/2}\sum_j\omega_q^{-tj}\ket{L_2(s,j),L_3(s,j)} .
\]
两族均为最大纠缠的正交规范基。不同的 $s$ 对应不交的支撑；同一 $s$ 中的正交性由 Fourier 特征标给出。因此 $B_{s,t}\otimes C_{s,t}$ 满足式\eqref{eq:cross}。对任一二体子系统，其投影和的偏迹是 $I_{q^2}$：保留同一对因子时用正交基的完备性，保留异对的两个因子时用各最大纠缠态的单体约化。

对指标 $(s,t)$ 作二维 Fourier 换基，得
\[
G_{u,v}=q^{-1}\sum_{s,j}\omega_q^{us}
\ket{j,L_1(s,j),L_2(s,j+v),L_3(s,j+v)}.
\]
换基保持式\eqref{eq:cross}，也保持所有投影之和。取 $u=v=0$ 时，三张拉丁方两两正交，故四个坐标中的任意两个恰遍历全部有序数对，且其余两个唯一确定 $(s,j)$。因此 $G_{0,0}$ 是二均匀纯态。删去该向量后，其余 $q^2-1$ 个向量的投影平均仍有二体约化 $I_{q^2}/q^2$。映射 $(s,j)\mapsto(j,L_2(s,j+v))$ 为双射，故在第二、第四因子上施行 Fourier 变换后，各 $G_{u,v}$ 在同一乘积基下各坐标等模。

四个 $q$ 维因子的结论也可直接取引理\ref{lem:g}中的一个向量。由命题\ref{pr:equiv}，结论成立。
```


## V1.1.0 专项复核

Chen 2026明确m=q²、2q及m|q(q≥4,q≠6,10)；m=q同维已知；q²亦由六体母态合并。q奇或4|q的普通存在性全归027(k=2)交集。独立素数层方法在本材料中恰要求m|q²且排除q≡2 mod4,m奇。其余截断候选继续查新，不把已知母态称原创。

必要界、二元反对称交换不等式、K(q)六/十维母族、Pauli分组及三MOLS删项全证链复读；72个六维直方图及30个十维行对精确复算。

[详细复核、证明补充及文献](../audit-foundations-v110.md) · [有限精确验证](../verify_foundations_v110.py)
