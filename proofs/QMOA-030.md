# QMOA-030 · 一般强度二的局部维数组构造

来源：III24:th:tight。

归属：部分重合／其余范围候选。

文献覆盖：部分重合：h|q 且 q/h≠2 子族由既有四体态张量推出；Antipin 2024 已有等距构造框架，不据此宣称覆盖全部具体维数组。

证明状态：四种保留对分类复核：频率 u+a_i v 在 q≥a_i² 时互异，Bell 投影平均及母态单方交叉偏迹消去；母四体六维依公开二酉矩阵。

[证明依赖](support-III24.md) · [第31、32号专项复核](../audit-31-32-v106.md) · [审查](../audit-v106.md)。

## 定理陈述

```latex
设 $R,\ell,q$ 为正整数，$a_i\ge2$（$1\le i\le\ell$）为整数，令 $h=\prod_{i=1}^\ell a_i$。若 $q\ge\max_{1\le i\le\ell}a_i^2$，则存在
\[
 \operatorname{QMOA}(R,\ell+4,(a_1,\ldots,a_\ell,q,q,q,qh),2).
\]
```

## 原有证明

```latex
先取四体 $q$ 维二均匀态，四个子系统记为 $B,C,D,E$。此处 $q\ge4$。当 $q\ne6$ 时，由两张正交拉丁方 $L_1,L_2$（其存在性见\cite{bose}）构造
\[
 \Omega=q^{-1}\sum_{u,v=0}^{q-1}\ket{u,v,L_1(u,v),L_2(u,v)}.
\]
任取两列，所取有序对恰遍历所有 $q^2$ 种取值一次，补列亦然；故偏迹仅保留对角项且各为 $1/q^2$。当 $q=6$ 时，由文献\cite{bruzda}取阶 $36$ 的复 Hadamard 矩阵 $H$，使 $U=H/6$ 为二酉矩阵。令
\[
 |\Omega\rangle=\frac16\sum_{a,b,c,d=0}^{5}U_{ab,cd}|a,b,c,d\rangle .
\]
由于 $UU^\dagger=I_{36}$，有 $\langle\Omega|\Omega\rangle=\operatorname{Tr}(UU^\dagger)/36=1$。对任意两方集合 $T$，设 $U_T$ 为将 $U$ 的四个下标按 $T,T^c$ 排列后所得的 $36\times36$ 矩阵。由二酉性，$U_T$ 均为酉矩阵，故
\[
 \operatorname{Tr}_{T^c}\proj{\Omega}
 =\frac1{36}U_TU_T^\dagger=\frac1{36}I_{36}.
\]
因此 $|\Omega\rangle$ 为四体六维二均匀态。对 $B$ 的计算基值 $j$，在两个 $a_i$ 维张量因子 $A_i,A_i'$ 上取
\[
 |\beta_{i,j}\rangle
 =a_i^{-1}\sum_{u,v=0}^{a_i-1}\omega_{a_i}^{uv}\omega_q^{j(u+a_i v)}|u,v\rangle.
\]
由于 $\|\beta_{i,j}\|^2=a_i^{-2}a_i^2=1$，各向量均已归一化。对任意 $u,u'\in\{0,\ldots,a_i-1\}$，有
\[
\begin{aligned}
 \bigl(\Tr_{A_i'}\proj{\beta_{i,j}}\bigr)_{uu'}
 &=a_i^{-2}\omega_q^{j(u-u')}\sum_{v=0}^{a_i-1}\omega_{a_i}^{(u-u')v}
 =a_i^{-1}\delta_{uu'}.
\end{aligned}
\]
对 $v,v'$ 求偏迹时，用 $\sum_u\omega_{a_i}^{u(v-v')}=a_i\delta_{vv'}$ 得另一边缘亦为 $I_{a_i}/a_i$。又因 $0\le u+a_i v<a_i^2\le q$，任意不同的 $(u,v)$ 与 $(u',v')$ 给出不同的模 $q$ 剩余，故
\[
\begin{aligned}
 \frac1q\sum_{j=0}^{q-1}\proj{\beta_{i,j}}
 &=a_i^{-2}\sum_{u,v,u',v'}\omega_{a_i}^{uv-u'v'}
 \left(\frac1q\sum_{j=0}^{q-1}\omega_q^{j(u+a_i v-u'-a_i v')}\right)\dy{u,v}{u',v'}\\
 &=\frac1{a_i^2}\sum_{u,v}\proj{u,v}=\frac{I_{A_i A_i'}}{a_i^2}.
\end{aligned}
\]

设 $\Omega=q^{-1/2}\sum_{j=0}^{q-1}\ket j_B\ket{g_j}_{CDE}$。由 $\Omega$ 的二均匀性，对任意 $U\in\{C,D,E\}$，有
\begin{equation}\label{eq:tightblock}
 \Tr_{\{C,D,E\}\setminus\{U\}}(\dy{g_j}{g_{j'}})=\delta_{jj'}I_U/q .
\end{equation}
特别地，$\langle g_{j'}|g_j\rangle=\delta_{jj'}$。令
\[
 \Psi=q^{-1/2}\sum_{j=0}^{q-1}\ket j_B\ket{g_j}_{CDE}
 \bigotimes_{i=1}^{\ell}\ket{\beta_{i,j}} .
\]
不同的 $\ket j_B$ 正交，其余因子均已归一化，故 $\Psi$ 为单位向量。将 $C,A'_1,\ldots,A'_\ell$ 合为一个子系统 $C'$。以下计算任意两个子系统的约化态。若不保留 $B$，对 $B$ 取偏迹仅保留 $j=j'$；若保留 $B$，由式~\eqref{eq:tightblock} 或 $\langle g_{j'}|g_j\rangle=\delta_{jj'}$，也仅保留 $j=j'$。

\noindent\textbf{情形1.} 两个子系统均属于 $\{B,C',D,E\}$。由 $\Omega$ 的二均匀性及各 $\beta_{i,j}$ 的单方约化态为 $I_{a_i}/a_i$，不含 $C'$ 时约化态为 $I_{q^2}/q^2$；含 $C'$ 时约化态为 $I_{q^2h}/(q^2h)$。

\noindent\textbf{情形2.} 保留 $A_i$ 与 $U\in\{B,D,E\}$。若 $U=B$，对 $j$ 求和得到 $q^{-1}\sum_j\proj j\otimes I_{A_i}/a_i$；若 $U=D$ 或 $E$，由式~\eqref{eq:tightblock} 得 $q^{-1}\sum_j (I_U/q)\otimes(I_{A_i}/a_i)$。两者均为 $I_{qa_i}/(qa_i)$。

\noindent\textbf{情形3.} 保留 $A_i$ 与 $C'$。由式~\eqref{eq:tightblock} 及前面所得 $q^{-1}\sum_j\proj{\beta_{i,j}}=I_{A_i A_i'}/a_i^2$，
\[
 \rho_{A_iC'}=\frac{I_C}{q}\otimes
 \bigotimes_{l\ne i}\frac{I_{A_l'}}{a_l}\otimes
 \left(\frac1q\sum_j\proj{\beta_{i,j}}\right)
 =\frac{I_{A_i C'}}{a_iqh}.
\]

\noindent\textbf{情形4.} 保留 $A_i,A_l$，$i\ne l$。其约化态为
$ q^{-1}\sum_j (I_{A_i}/a_i)\otimes(I_{A_l}/a_l)=I_{a_i a_l}/(a_i a_l)$。

综上，$\Psi$ 为二均匀态，其局部维数经排列即为
$(a_1,\ldots,a_\ell,q,q,q,qh)$。由第二节的结论即得任意正整数 $R$ 的 QMOA。
```


## V1.0.7 归属边界

部分重合：h|q 且 q/h≠2 子族由既有四体态张量推出；Antipin 2024 已有等距构造框架，不据此宣称覆盖全部具体维数组。 V107边界：h|q且q/h≠2母态张量；Antipin等距工具；剩余：其余非整除q等具体参数，逐层障碍可作筛选。
