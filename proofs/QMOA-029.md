# QMOA-029 · 长阵列参数的充分条件

来源：III24:th:long。

归属：部分重合／其余范围候选。

文献覆盖：部分重合：第28号相关框架，Feng 方法的位点条件子族；两种编号法扩大到 m≥2，非平凡范围仍待查。

证明状态：两种编号构造逐式复核，组内消去与整数区间衔接通过；依赖第28号 Cauchy 引理。

[证明依赖](support-III24.md) · [第31、32号专项复核](../audit-31-32-v106.md) · [审查](../audit-v106.md)。

## 定理陈述

```latex
设 $R,k,\nu,n$ 为正整数，$k\ge2$、$\nu\ge1$、$n\ge2k+\nu$。设 $I\subseteq[n]$，$|I|=2k+\nu$。设 $s_i\ge1$，$d_i=q^{\mathbf1_{i\in I}}s_i\ge2$。若素数幂 $r\ge\max(n,s_1,\ldots,s_n)$，素数 $q\ge r^k+r^{k-1}$，则对满足下式的每个整数 $m$，均存在
$\operatorname{QMOA}(R,n+1,(m,d_1,\ldots,d_n),k)$：
\begin{equation}
 2\le m\le q^{\nu+1}\left\lfloor q/r^{k-1}\right\rfloor .
\end{equation}
```

## 原有证明

```latex
取引理~\ref{lem:cauchy} 中 $\nu>0$ 的情形，在 $I$ 上构造向量
$g_{\gamma,h}$，其中 $1\le\gamma\le q^2$，$h\in\F_q^\nu$；在 $I$ 外补入一维因子。
令 $\mathcal A=\prod_i\{0,\ldots,s_i-1\}$，$c_i=q^{\mathbf1_{i\in I}}$。对 $T\subseteq[n]$，记 $c_T=\prod_{i\in T}c_i$、$d_T=\prod_{i\in T}d_i$。设
\[
 K_{\gamma,T}(h-h')=\Tr_{[n]\setminus T}
  (\dy{g_{\gamma,h}}{g_{\gamma,h'}}),\qquad |T|\le k.
\]
由引理~\ref{lem:cauchy}，它仅依赖于 $h-h'$；其值在 $h=h'$ 时为 $I_{c_T}/c_T$，在 $h\ne h'$ 时为零（在 $I$ 外的因子为一维）。在 $\F_q^\nu$ 的第一坐标取连续的 $P$ 个元素组成集合 $A=\{a_0,\ldots,a_{P-1}\}$，其中其余坐标均为零。将第一坐标划分为长度 $P$ 的互不相交的区间，再令其余 $\nu-1$ 个坐标任意取值，得到 $B=q^{\nu-1}\lfloor q/P\rfloor$ 个互不相交的平移集合 $v_j+A$。
选取若干组 $\gamma$，第 $\gamma$ 组取 $r_\gamma\le B$ 个第一列符号，$\sum_\gamma r_\gamma=m$。
令 $e=(\gamma,j)$，构造
\[
 \phi_e=|\mathcal A|^{-1/2}\sum_{u\in\mathcal A}
 \omega_{r_\gamma}^{j\beta(u)}
 \ket e\,g_{\gamma,v_j+a_{\alpha(u)}}\ket u .
\]
由于 $\ket u$ 两两正交且 $g_{\gamma,h}$ 为单位向量，$\phi_e$ 为单位向量。将各 $s_i$ 维因子与相应的 $c_i$ 维因子合并。任取 $k$ 列组成集合 $S$（第一列下标为 $0$），记
$T_{ee'}=\Tr_{S^c}(\dy{\phi_e}{\phi_{e'}})$。

\noindent\textbf{情形1.} $0\in S$。设 $T=S\setminus\{0\}$。
只有 $u_{T^c}=u'_{T^c}$ 的项可能非零。由引理~\ref{lem:cauchy}，这些项还须满足
$\gamma=\gamma'$、$v_j+a_{\alpha(u)}=v_{j'}+a_{\alpha(u')}$。
平移集合互不相交，故 $j=j'$ 且 $\alpha(u)=\alpha(u')$。
下文使用的两种 $\alpha$ 都能区分相差至多 $k-1$ 个位置的不同向量，因而 $u=u'$。
记 $d_T=\prod_{i\in T}c_i s_i$，有
\[
 T_{ee'}=\delta_{ee'}\proj{e}\otimes I_T/d_T,
 \qquad d_S\sum_{e,e'}T_{ee'}=mI_S.
\]

\noindent\textbf{情形2.} $0\notin S$。此时 $e\ne e'$ 的项因第一列取迹而消失。
令 $T=S$。当 $u_{T^c}=u'_{T^c}$ 时，固定组 $\gamma$ 后的矩阵系数之和为
\[
 K_{\gamma,T}(a_{\alpha(u)}-a_{\alpha(u')})
 \sum_{j=0}^{r_\gamma-1}\omega_{r_\gamma}^{j(\beta(u)-\beta(u'))}.
\]
若 $\alpha(u)\ne\alpha(u')$，因 $\nu>0$，由引理~\ref{lem:cauchy} 得第一个因子为零。
若 $u\ne u'$ 而 $\alpha(u)=\alpha(u')$，只须使 $\beta(u)-\beta(u')$ 不为 $r_\gamma$ 的倍数，即可由第二个因子消去。
在下列两种取法中均满足此条件。当 $u=u'$ 时，该矩阵系数为 $r_\gamma I_{c_T}/c_T$，其中 $c_T=\prod_{i\in T}c_i$。
从而
\[
 \sum_{e,e'}T_{ee'}=\frac{m}{|\mathcal A|c_T}I_{c_T}
 \otimes\sum_{u\in\mathcal A}\proj{u_T}
 =\frac m{d_T} I_T .
\]
故 $d_S\sum_{e,e'}T_{ee'}=mI_S$。

\noindent\textbf{取法1.} 取 $\alpha$ 为 $L_k$ 的编号，$\beta=0$，此时不同的 $u,u'$ 相差至多 $k$ 个位置即有 $\alpha(u)\ne\alpha(u')$。
因此每组可以取 $1\le r_\gamma\le B_0$，其中 $B_0=q^{\nu-1}\lfloor q/r^k\rfloor$。允许组不使用，所得 $m$ 遍历 $[1,q^2B_0]$。

\noindent\textbf{取法2.} 取 $\alpha$ 为 $L_{k-1}$ 的编号，$\beta$ 为 $L_k$ 最后一分量的编号。
若 $u\ne u'$、$u_{T^c}=u'_{T^c}$ 且 $\alpha(u)=\alpha(u')$，则由 $L_k$ 的性质得 $\beta(u)\ne\beta(u')$。
每组取 $r\le r_\gamma\le B_1$，其中 $B_1=q^{\nu-1}\lfloor q/r^{k-1}\rfloor$，于是 $0<|\beta(u)-\beta(u')|<r_\gamma$。
选 $g$ 个组所得的 $m$ 遍历区间 $[gr,gB_1]$。
由假设 $B_1\ge r+1$，当 $r-1\le g<q^2$ 时，
$g B_1+1\ge (g+1)r$，故这些区间的并为 $[r(r-1),q^2B_1]$。
又有 $B_0\ge1$，$q^2B_0\ge r(r-1)$，两种取法所得区间相接。
由第二节的结论及 $m\ge2$，得到所述任意 $R$ 行的 QMOA。
```


## V1.0.7 归属边界

部分重合：第28号相关框架，Feng 方法的位点条件子族；两种编号法扩大到 m≥2，非平凡范围仍待查。 V107边界：与028编号层及Feng位点子族相交；剩余：低m及非平衡层；严格扣除用028达到的同一范围。
