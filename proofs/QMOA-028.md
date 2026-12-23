# QMOA-028 · 含公共素数幂因子的局部维数

来源：III24:th:overlap。

归属：部分重合／其余范围候选。

文献覆盖：部分重合：s_i=1 来自第26号；Feng 逐素数指数平衡且位点足够子族可交叉覆盖；对跨域扩展非齐次因子一般族未发现完全相同明确定理（非全面优先权证明）。

证明状态：跨域 Cauchy 核约束、同组平移不变、互不相交平移及两种偏迹分组逐式复核；548个模素数线性约束满秩验证。特征2二次相位由原稿解析公式支持。

[证明依赖](support-III24.md) · [第31、32号专项复核](../audit-31-32-v106.md) · [审查](../audit-v106.md)。

## 定理陈述

```latex
设 $R,n,k$ 为正整数，$n\ge2k$、$k\ge2$。设 $I_\lambda\subseteq[n]$，$q_\lambda$ 为素数幂，且 $2k\le|I_\lambda|\le q_\lambda$。令 $\nu_\lambda=|I_\lambda|-2k$，置
\[
 V=\prod_\lambda V_\lambda,\qquad
 V_\lambda=
 \begin{cases}\F_{q_\lambda},&\nu_\lambda=0,\\
 \F_{q_\lambda}^{\nu_\lambda},&\nu_\lambda>0,\end{cases}
 \qquad
 G=\prod_{\nu_\lambda=0}q_\lambda\prod_{\nu_\lambda>0}q_\lambda^2 .
\]
设 $s_i\ge1$，$d_i=s_i\prod_{\lambda:i\in I_\lambda} q_\lambda\ge2$，记
$\mathcal A=\prod_i\{0,\ldots,s_i-1\}$。设有两个映射
\[
 \alpha:\mathcal A\to\{0,\ldots,P-1\},\qquad
 \beta:\mathcal A\to\{0,\ldots,M-1\},
\]
满足下列两个条件（$d_H$ 表示两个向量不同坐标的个数）：
\[
\begin{array}{ll}
\alpha(u)\ne\alpha(u'),&1\le d_H(u,u')\le k-1,\\
\beta(u)\ne\beta(u'),&1\le d_H(u,u')\le k.
\end{array}
\]若 $V$ 中某 $P$ 元集合有 $B$ 个互不相交的平移集合，则对任意满足
\begin{equation}
 gM\le m\le gB,\qquad m\ge2,\qquad 1\le g\le G
\end{equation}
的整数 $g,m$，均存在
\[
 \operatorname{QMOA}(R,n+1,(m,d_1,\ldots,d_n),k).
\]
这里 $m,g,P,M,B$ 均为正整数。特别地，若 $B\ge2M-1$，则对 $[M,GB]$ 中的每个整数 $m\ge2$，上述 QMOA 均存在。
```

## 原有证明

```latex
对每个 $I_\lambda$ 应用引理~\ref{lem:cauchy}。逐列取各层向量的张量积，记所得向量为 $g_{\gamma,h}$，其中 $1\le\gamma\le G$，$h\in V$。令 $c_i=\prod_{\lambda:i\in I_\lambda}q_\lambda$，$c_T=\prod_{i\in T}c_i$，$s_T=\prod_{i\in T}s_i$。
对 $|T|\le k-1$，有
\[
 (\dy{g_{\gamma,h}}{g_{\gamma',h'}})_T
 =\delta_{\gamma,\gamma'}\delta_{h,h'}I_{c_T}/c_T.
\]
对 $|T|=k$，同组偏迹记为 $K_{\gamma,T}(h-h')$，其中 $K_{\gamma,T}(0)=I_{c_T}/c_T$。若在某个 $\nu_\lambda>0$ 的层上 $h_\lambda\ne h'_\lambda$，则此偏迹为零。

设 $gM\le m\le gB$。由 $0\le m-gM\le g(B-M)$，可将 $m-gM$ 写成 $g$ 个属于 $[0,B-M]$ 的整数之和（依次取剩余量与 $B-M$ 的较小值）。将这些整数各加 $M$，得 $r_1,\ldots,r_g$，其中 $M\le r_\gamma\le B$，$\sum_\gamma r_\gamma=m$。设 $A=\{a_0,\ldots,a_{P-1}\}\subseteq V$，$v_0+A,\ldots,v_{B-1}+A$ 两两不交。定义
\[
 \phi_{\gamma j}=\frac1{\sqrt{|\mathcal A|}}\sum_{u\in\mathcal A}
 \omega_{r_\gamma}^{j\beta(u)}\ket{\gamma,j}
 g_{\gamma,v_j+a_{\alpha(u)}}\ket u,
 \quad 1\le\gamma\le g,\quad 0\le j<r_\gamma .
\]
将第 $i$ 个 $s_i$ 维因子并入原第 $i$ 列。对于固定的 $(\gamma,j)$，各 $\ket u$ 两两正交，且 $\|g_{\gamma,v_j+a_{\alpha(u)}}\|=1$，故 $\|\phi_{\gamma j}\|^2=|\mathcal A|^{-1}\sum_u1=1$。以上 $m$ 个向量的归一化和为
\begin{equation}\label{eq:overlap-state}
 \Psi=\frac1{\sqrt{m|\mathcal A|}}\sum_{\gamma,j,u}
 \omega_{r_\gamma}^{j\beta(u)}\ket{\gamma,j}
 g_{\gamma,v_j+a_{\alpha(u)}}\ket u .
\end{equation}

任取 $k$ 列的下标集 $S$，其中第一列下标为 $0$。令
$T_{e,e'}=\Tr_{S^c}(\dy{\phi_e}{\phi_{e'}})$，$e=(\gamma,j)$，$e'=(\gamma',j')$。

\noindent\textbf{情形1.} 若 $0\in S$，记 $T=S\setminus\{0\}$。
由取迹条件，只有 $u_{T^c}=u'_{T^c}$ 的项可能非零。其余张量积的交叉偏迹给出
$\gamma=\gamma'$ 及 $v_j+a_{\alpha(u)}=v_{j'}+a_{\alpha(u')}$。
由平移集合两两不交得 $j=j'$、$\alpha(u)=\alpha(u')$，再由 $\alpha$ 的性质得 $u=u'$。故
\begin{align*}
 T_{e,e'}&=\frac{\delta_{e,e'}}{|\mathcal A|c_T}
 \proj{e}\otimes I_{c_T}\otimes
 \sum_{u\in\mathcal A}\proj{u_T}\\
 &=\delta_{e,e'}\proj{e}\otimes
 \frac{I_{c_T}\otimes I_{s_T}}{c_Ts_T},\\
 d_S\sum_{e,e'}T_{e,e'}&=mI_S .
\end{align*}

\noindent\textbf{情形2.} 若 $0\notin S$，记 $T=S$。此时 $T_{e,e'}=0$ 对 $e\ne e'$ 成立。对 $u_{T^c}=u'_{T^c}$，固定 $\gamma$ 后，系数和为
\[
 \sum_{j=0}^{r_\gamma-1}
 \omega_{r_\gamma}^{j(\beta(u)-\beta(u'))}
 K_{\gamma,T}(a_{\alpha(u)}-a_{\alpha(u')}).
\]
若 $u\ne u'$，由于 $u_{T^c}=u'_{T^c}$ 且 $|T|=k$，有 $1\le d_H(u,u')\le k$。由 $\beta$ 的条件及 $r_\gamma\ge M$，得 $0<|\beta(u)-\beta(u')|<r_\gamma$。从而
\[
 \sum_{j=0}^{r_\gamma-1}\omega_{r_\gamma}^{j(\beta(u)-\beta(u'))}
 =r_\gamma\delta_{u,u'}
 \quad (u_{T^c}=u'_{T^c}).
\]
若 $u=u'$，第一个因子为 $K_{\gamma,T}(0)=I_{c_T}/c_T$。将上述结果代入偏迹和，有
\begin{align*}
 \sum_e T_{e,e}
 &=\frac{\sum_\gamma r_\gamma}{|\mathcal A|c_T}
 I_{c_T}\otimes\sum_{u\in\mathcal A}\proj{u_T}
 =\frac{m I_S}{c_Ts_T},\\
 d_S\sum_{e,e'}T_{e,e'}&=mI_S.
\end{align*}
因此构造的阵列为 $\operatorname{QMOA}(m,n+1,(m,d_1,\ldots,d_n),k)$，由第二节可得任意 $R$ 的结论。又 $B\ge2M-1$ 时，对于 $1\le g<G$ 有 $gB+1\ge(g+1)M$，故各区间 $[gM,gB]$ 的并为 $[M,GB]$。
```


## V1.0.7 归属边界

部分重合：s_i=1 来自第26号；Feng 逐素数指数平衡且位点足够子族可交叉覆盖；对跨域扩展非齐次因子一般族未发现完全相同明确定理（非全面优先权证明）。 V107边界：s_i=1时与026在相应层条件交集；Feng逐素数测试通过者；剩余：有额外辅助因子及具体编号、非平衡层的其余。
