# QMOA-026 · 利用线性码的一般参数构造

来源：III24:th:mds。

归属：部分重合／其余范围候选。

文献覆盖：部分重合：Feng 2023 的 AG 码及矩阵构造子族；Bajalan等2026定理6.9提供 IrMOA 距离判据，但未明确覆盖全部 CRT 陪集任意 m 范围；其余待查。

证明状态：本轮逐式复核：CRT 投影维数、两种交叉偏迹、局部 Fourier 等模化、多域张量积、Schmidt 必要界；理论推导通过，非 Lean 形式化。

[证明依赖](support-III24.md) · [第31、32号专项复核](../audit-31-32-v106.md) · [审查](../audit-v106.md)。

## 定理陈述

```latex
设 $R,k,n$ 为正整数，$k\ge2$，$n\ge2k$。设
$d_i=\prod_{\lambda}Q_\lambda^{e_{\lambda i}}\ge2$，$1\le i\le n$，
其中 $Q_\lambda$ 为素数幂，$e_{\lambda i}$ 为非负整数。略去全零的层，并记
\[
 L_\lambda=\sum_i e_{\lambda i},\qquad
 s_\lambda=\sum_{j=1}^{k}e_{\lambda,(j)},\qquad
 t_\lambda=\sum_{j=1}^{k-1}e_{\lambda,(j)},
\]
其中 $e_{\lambda,(1)}\ge\cdots\ge e_{\lambda,(n)}$ 是该层指数从大到小的排列。若对每个 $\lambda$ 均满足下列条件：
\begin{enumerate}[label=(\roman*)]
 \item $2s_\lambda\le L_\lambda$；
 \item 存在两两互素的首一多项式 $P_{\lambda i}\in\F_{Q_\lambda}[X]$，$\deg P_{\lambda i}=e_{\lambda i}$，其中 $i$ 遍历 $e_{\lambda i}>0$ 的下标，
\end{enumerate}
则对任意
\[
 2\le m\le K:=\prod_\lambda Q_\lambda^{L_\lambda-2t_\lambda},
\]
均存在
\[
 \operatorname{QMOA}(R,n+1,(m,d_1,\ldots,d_n),k).
\]
若存在 $J\subseteq[n]$，$|J|=k-1$，使 $\sum_{i\in J}e_{\lambda i}=t_\lambda$ 对每个 $\lambda$ 成立，则上述 QMOA 存在当且仅当 $2\le m\le K$。特别地，若每层 $Q_\lambda\ge |\{i:e_{\lambda i}>0\}|$，则条件 (ii) 成立。
```

## 原有证明

```latex
对于每个 $\lambda$，由条件 (i)、(ii)，在引理~\ref{lem:mds} 中取 $Q=Q_\lambda$、$L=L_\lambda$、$s=s_\lambda$、$t=t_\lambda$，可得 $K_\lambda=Q_\lambda^{L_\lambda-2t_\lambda}$ 个单位向量 $g_{\lambda,j}$，$1\le j\le K_\lambda$。对指数为零的位置补入一维因子。记
\[
 \mathcal J=\prod_\lambda [K_\lambda],\qquad
 g_{\boldsymbol j}=\bigotimes_\lambda g_{\lambda,j_\lambda}
 \quad(\boldsymbol j\in\mathcal J).
\]
将第 $i$ 个位置的各因子合并为一列。当 $2\le m\le K$ 时，任取 $m$ 个不同的 $\boldsymbol j\in\mathcal J$，将所得向量记为 $g_1,\ldots,g_m$，并定义 $\phi_j=\ket j g_j$，$1\le j\le m$。下证这些向量满足引理~\ref{lem:conditional} 中的条件。

任取 $T\subseteq[n]$，令 $e_\lambda(T)=\sum_{i\in T}e_{\lambda i}$。
当 $|T|=k$ 时，由 $e_\lambda(T)\le s_\lambda$ 及引理~\ref{lem:mds}，有
\[
 (\proj{g_{\boldsymbol j}})_T
 =\bigotimes_\lambda \frac{I_{Q_\lambda^{e_\lambda(T)}}}{Q_\lambda^{e_\lambda(T)}}
 =\frac{I_T}{d_T}.
\]
当 $|T|\le k-1$ 时，由 $e_\lambda(T)\le t_\lambda$，有
\begin{align*}
 (\dy{g_{\boldsymbol j}}{g_{\boldsymbol j'}})_T
 &=\bigotimes_\lambda
 \left(\delta_{j_\lambda,j'_\lambda}
 \frac{I_{Q_\lambda^{e_\lambda(T)}}}{Q_\lambda^{e_\lambda(T)}}\right)
 =\delta_{\boldsymbol j,\boldsymbol j'}I_T/d_T.
\end{align*}
因此，由引理~\ref{lem:conditional}，对任意 $k$ 列集合 $S$ 都有
$d_S\sum_{j,l=1}^m\Tr_{S^c}(\dy{\phi_j}{\phi_l})=mI_S$。
故 $m$ 个向量 $\phi_j$ 构成所需的 QMOA，再由第二节可得任意 $R$ 行的结论。
若对每个 $\lambda$ 均有 $Q_\lambda\ge |\{i:e_{\lambda i}>0\}|$，可在该域内取互异 $a_i$，令 $P_{\lambda i}=(X-a_i)^{e_{\lambda i}}$，故条件 (ii) 成立。

反之，取题设的 $J$。保留第一子系统和 $J$ 中的各方，由 Schmidt 秩界得
\[
 m\le\frac{\prod_{i=1}^n d_i}{(\prod_{i\in J}d_i)^2}
 =\prod_\lambda Q_\lambda^{L_\lambda-2t_\lambda}=K.
\]
故充要条件为 $2\le m\le K$。
```


## V1.0.7 归属边界

部分重合：Feng 2023 的 AG 码及矩阵构造子族；Bajalan等2026定理6.9提供 IrMOA 距离判据，但未明确覆盖全部 CRT 陪集任意 m 范围；其余待查。 V107边界：Feng有理函数域位点及相位判据；Bajalan IrMOA转换；剩余：逐层CRT多项式构造的任意首维，扣除实际判据通过者。
