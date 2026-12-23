# QMOA-027 · 奇数体最高强度的局部维数条件

来源：III24:th:herm。

归属：部分重合／其余范围候选。

文献覆盖：部分重合：Hontarenko–Życzkowski 2026 V2 S5 给出奇素数幂 q、2k+2≤2q 的母 AME，合并两方直接覆盖 m=q²；全部测量结果及任意 m 的区间为从该文献母态进一步推导，非原文明确 QMOA。另有 Feng、已有 QMDS 等分支。

证明状态：三分支复核：CRT、自对偶扩展RS及其子码、Hontarenko–Życzkowski V2 S5 成对测量；全部测量结果局部 Weyl 等价与 k−1 交叉偏迹推导复读通过。文献母态证明不重复形式化。

[证明依赖](support-III24.md) · [第31、32号专项复核](../audit-31-32-v106.md) · [审查](../audit-v106.md)。

## 定理陈述

```latex
设 $R,k,q$ 为正整数，$k\ge2$，$q\ge2$。将 $q$ 分解为极大素数幂的乘积 $q=\prod_\lambda q_\lambda$。若对每个 $q_\lambda$，下列两个条件至少有一个成立：
\[
 q_\lambda\ge2k-1;\qquad
 q_\lambda\text{ 为奇数且 }k\le q_\lambda-1.
\]
则对整数 $m\ge2$，
\[
 \operatorname{QMOA}(R,2k+1,(m,q^{[2k]}),k)
 \text{ 存在}\quad\Longleftrightarrow\quad 2\le m\le q^2.
\]
```

## 原有证明

```latex
若所述 QMOA 存在，则由第二节，保留第一子系统及任意 $k-1$ 个 $q$ 维方，有 $mq^{k-1}\le q^{k+1}$，故 $m\le q^2$。下证充分性。

先设 $q$ 为素数幂。只需构造 $q^2$ 个单位向量 $g_j$，$j\in[q^2]$，使得对 $T\subseteq[2k]$ 有
\[
 (\proj{g_j})_T=I_T/q^k\quad(|T|=k),
 \qquad
 (\dy{g_j}{g_l})_T=\delta_{jl}I_T/q^{|T|}\quad(|T|\le k-1).
\]
根据 $q$ 与 $k$ 的关系，分以下三种情形进行证明。

\smallskip
\noindent\textbf{情形1. $q\ge2k$。}
在引理~\ref{lem:mds} 中取 $Q=q$，$n=2k$，以 $2k$ 个互异域元素 $a_i$ 构造 $P_i=X-a_i$，取 $L=2k$、$s=k$、$t=k-1$。引理直接给出 $q^{2k-2(k-1)}=q^2$ 个所需向量。

\smallskip
\noindent\textbf{情形2. $q=2k-1$。}
令 $E=\F_{q^2}$。取 $\F_q$ 的全部元素及无穷远点为求值点，令
\[
 C=\left\{\big((f(a))_{a\in\F_q},f_{k-1}\big):
 f\in E[X],\ \deg f\le k-1\right\},
\]
其中 $f_{k-1}$ 为 $f$ 的 $X^{k-1}$ 项系数。
对任意 $f,g$，设 $\overline g(X)$ 为将 $g$ 的系数逐项取 $q$ 次幂得到的多项式。
由于 $a^q=a$ 对 $a\in\F_q$ 成立，且
\[
 \sum_{a\in\F_q}a^j=
 \begin{cases}0,&0\le j\le q-2,\\-1,&j=q-1,\end{cases}
\]
其中 $j=0$ 时求和为 $q=0$，故由 $2k-2=q-1$ 得
\[
 \sum_{a\in\F_q}f(a)g(a)^q+f_{k-1}g_{k-1}^{q}=0.
\]
因此 $C$ Hermitian 自正交。任取 $k$ 个有限求值点，若 $f$ 在这些点均为零，则 $f=0$；若所取 $k$ 点含无穷远点，则 $f_{k-1}=0$ 且 $f$ 有 $k-1$ 个有限根，仍有 $f=0$。因此任意 $k$ 个坐标均为信息集，且 $\dim_E C=k$。由码长为 $2k$，知 $C$ Hermitian 自对偶。

固定 $\beta\in E\setminus\F_q$，令 $S$ 为对应 $f(\beta)=0$ 的子码。写 $f=(X-\beta)g$，其中 $\deg g\le k-2$，故 $\dim_E S=k-1$。任取 $k-1$ 个坐标，考察 $S$ 到这些坐标的投影。若所取坐标均为有限求值点，则投影为零时，$f$ 连同 $\beta$ 至少有 $k$ 个互异根，故 $f=0$。若其中含无穷远点，则 $f_{k-1}=0$，从而 $\deg f\le k-2$；其余 $k-2$ 个有限求值点与 $\beta$ 给出 $k-1$ 个互异根，仍有 $f=0$。因此投影单射，由定义域与值域的维数均为 $k-1$，知投影满射。若 $S$ 的 Hermitian 对偶中有重量至多 $k-1$ 的非零向量，其支撑可包含于某组 $k-1$ 个坐标中；利用投影满射性，在该组坐标上任选与其 Hermitian 内积非零的值，便与对偶条件矛盾。故 $S$ 的 Hermitian 对偶没有重量至多 $k-1$ 的非零字。写 $q=p^e$（$p$ 为素数）。将 $E$ 的每个坐标视为一个 $q$ 维方的 Weyl 标号空间。取 $\nu^q=-\nu\ne0$，以
$\Tr_{\F_q/\F_p}((H(u,v)-H(u,v)^q)/\nu)$
为辛形式，其中 $H(u,v)=\sum_i u_i v_i^q$。由于码对 $E$ 线性，所需的辛正交补与 Hermitian 正交补相同。具体地，若 $H(u,v)\ne0$ 对某个码字 $v$ 成立，则随着 $c\in E$ 变化，$H(u,cv)=c^qH(u,v)$ 遍历 $E$。映射 $z\mapsto(z-z^q)/\nu$ 从 $E$ 到 $\F_q$ 是非零的 $\F_q$ 线性映射，故满射，再复合非零的域迹映射，可取 $c$ 使辛配对非零。这证明辛正交必然蕴含 Hermitian 正交，反向蕴含由定义立即得到。

$C$ 作为最大交换标号空间，给出一组共同本征基。为说明维数及偏迹，可对 $C$ 的一组 $\F_p$ 基的 Weyl 算子调整相位，使它们分别具有阶 $p$；它们彼此交换，乘积给出 $C$ 的加法群的酉表示 $W(c)$。对其任一特征标 $\eta$，共同本征投影为
\[
 \Pi_\eta=|C|^{-1}\sum_{c\in C}\overline{\eta(c)}W(c).
\]
由非恒等 Weyl 算子的迹为零及 $|C|=q^{2k}$，有 $\Tr\Pi_\eta=1$；每个投影因此给出一个纯态。特征标在加法子群 $S$ 上的任一固定限制有 $|C|/|S|=q^2$ 个延拓，故固定限制后恰有 $q^2$ 个共同本征态。任取 $T\subseteq[2k]$，$|T|=k$。由 $C$ 的最小重量 $k+1$，若 $c\ne0$，则在 $T^c$ 中至少有一个非零坐标，其 Weyl 算子的迹为零。于是
\[
 (\Pi_\eta)_T=|C|^{-1}\Tr_{T^c} I_{q^{2k}}
 =q^{-2k}q^k I_T=I_T/q^k.
\]
任一重量至多 $k-1$ 的非恒等 Weyl 算子 $W(u)$ 与 $S$ 中某算子 $W(v)$ 有非平凡交换相位 $\zeta$。对该共同本征子空间里的任意两个本征态 $g_j,g_l$，由两者在 $W(v)$ 上具有相同本征值可得
\[
 \langle g_l|W(u)|g_j\rangle
 =\zeta\langle g_l|W(u)|g_j\rangle=0.
\]
恒等算子的对应矩阵元是 $\delta_{jl}$。Weyl 算子构成每组保留方上算子空间的一组正交基，所以
$(\dy{g_j}{g_l})_T=\delta_{jl}I_T/q^{|T|}$ 对所有 $|T|\le k-1$ 成立。因而所选本征态满足引理~\ref{lem:conditional}。由此得到本情形所需的 $q^2$ 个单位向量。

\smallskip
\noindent\textbf{情形3. $q<2k-1$ 且 $q$ 为奇数。}
此时由假设有 $(q+1)/2<k\le q-1$。Hontarenko 和 {\fontspec{Latin Modern Roman}Życzkowski} 的按相反次序进行的成对测量，从 $2q$ 体稳定子态测去 $q-k$ 对后得到 $2k$ 体绝对最大纠缠态\cite[补充材料定理 S5]{hont}。 先测量其中 $q-k-1$ 对，留下一组 $2k+2$ 体绝对最大纠缠态，再对最后一对取该构造使用的两个 Weyl 本征基的所有 $q^2$ 个测量结果。下面说明全部测量结果为何都能使用，而不只使用文献中选取的零结果。记最后一对待测方为 $B$，其余 $2k$ 方为 $A$。测量前的稳定子标号空间记为 $L$，它是相应 Weyl 标号空间的极大辛自正交子空间，故 $L=L^{\perp}$。以下证明所有测量结果的测量后的量子态局部酉等价。

记 $\pi_B$ 为向待测两方 Weyl 标号空间的投影。因待测两方的边缘是 $I_B/q^2$，$L$ 不含仅支撑在 $B$ 上的非零标号：否则相应非恒等 Weyl 算子在该态的期望具有模一，却在 $I_B/q^2$ 上的期望为零。由辛配对的非退化性，
\[
 (\pi_B L)^\perp
 =\{w:(0,w)\in L^\perp\}
 =\{w:(0,w)\in L\}=\{0\}.
\]
故 $\pi_B L$ 为整个待测 Weyl 标号空间。

每个测量基是一个最大交换 Weyl 子群的本征基。由非退化辛配对，Weyl 算子共轭能够在该子群的全部本征标之间作传递作用：任一本征标之商是子群上的一个加法特征标，可延拓到整个标号空间，再由辛配对表示为某个 Weyl 标号的共轭作用给出的特征标。因此对任意两组测量结果 $e,e'$，可取 $B$ 上的局部 Weyl 酉算子 $V_B$ 将 $|e\rangle$ 映成 $|e'\rangle$ 的相位倍数。由 $\pi_B L$ 满射，存在稳定子算子 $V_A\otimes V_B$，其中 $V_A$ 为未测量各方的 Weyl 酉算子之张量积（整体相位可吸收入 $V_A$）。设测量前态为 $\Omega$，则
\[
 (V_A\otimes V_B)|\Omega\rangle=|\Omega\rangle,
 \qquad
 (I_A\otimes\langle e'|)|\Omega\rangle
  =\zeta V_A(I_A\otimes\langle e|)|\Omega\rangle
\]
其中 $|\zeta|=1$。各测量结果概率均为 $q^{-2}$，故归一化测量后的量子态由局部酉相互变换。文献中选定结果是 $k$ 均匀态，所以全部测量后的量子态均为 $k$ 均匀态。

设两测量方的乘积基按 $e\in[q^2]$ 编号，将测量前的归一化态写为 $q^{-1}\sum_e\ket e g_e$。对任意保留的 $k-1$ 个未测量方 $J$，测量前的 $(k+1)$ 方约化态是 $I_{q^2}\otimes I_J/q^{k+1}$，故
\[
 \frac1{q^2}\sum_{e,e'}\dy{e}{e'}\otimes
 (\dy{g_e}{g_{e'}})_J
 =\frac{I_{q^2}\otimes I_J}{q^{k+1}}.
\]
比较矩阵块得到 $(\dy{g_e}{g_{e'}})_J=\delta_{ee'}I_J/q^{k-1}$。更少方的公式再取偏迹即可。这就验证了引理~\ref{lem:conditional} 的全部假设。

现设 $q=\prod_\lambda q_\lambda$。由上述三个情形，对于每个 $q_\lambda$，均有 $q_\lambda^2$ 个满足所述偏迹条件的单位向量 $g_{\lambda,j}$。令
\[
 g_{\boldsymbol j}=\bigotimes_\lambda g_{\lambda,j_\lambda},
 \qquad \boldsymbol j\in\prod_\lambda[q_\lambda^2],
\]
并将各层对应的物理方合并。对 $|T|=k$，
$(\proj{g_{\boldsymbol j}})_T=\bigotimes_\lambda I_{q_\lambda^k}/q_\lambda^k=I_T/q^k$；
对 $|T|\le k-1$，
\[
 (\dy{g_{\boldsymbol j}}{g_{\boldsymbol l}})_T
 =\bigotimes_\lambda\left(\delta_{j_\lambda,l_\lambda}
 \frac{I_{q_\lambda^{|T|}}}{q_\lambda^{|T|}}\right)
 =\delta_{\boldsymbol j,\boldsymbol l}I_T/q^{|T|}.
\]
当 $2\le m\le q^2$ 时，任取其中 $m$ 个不同的标号，将相应向量记为 $g_1,\ldots,g_m$。由引理~\ref{lem:conditional}，$\{\ket j g_j:1\le j\le m\}$ 构成所需的 $m$ 行 QMOA。由第二节得任意 $R$ 行的结论，故充分性成立。
```


## V1.0.7 归属边界

部分重合：Hontarenko–Życzkowski 2026 V2 S5 给出奇素数幂 q、2k+2≤2q 的母 AME，合并两方直接覆盖 m=q²；全部测量结果及任意 m 的区间为从该文献母态进一步推导，非原文明确 QMOA。另有 Feng、已有 QMDS 等分支。 V107边界：Hermitian母AME可合并两方给m=q²，Feng例3亦给端点；旧QMDS及同质m=q已知；剩余：内部连续首维中未明确外部给出的区间；母态推导单列。
