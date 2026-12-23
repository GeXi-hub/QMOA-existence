# QMOA-007 · 五体较大公因子构造

来源：I39:pr:large。

归属：部分重合／其余范围候选。

文献及内部重叠：部分重合：v=1,2 直接来自第1、3号；a=2 的 v≥3 分支已由第5号推出。 V107边界：v=1,2归001/003；a=2时u=v−1归005（g≥a²）；剩余：a≥3,v≥3,去除004及其他整除交集。

证明状态：原稿证明已提取，完整独立数学复核未结束 V38 同步 OA 分支 g≥a²、g不等于6或10；三MOLS 存在文献依赖未重新逐篇核实。 V39 最新陈述与证明同步；改变条件的独立全证状态不自动升级。

[证明依赖](support-I39.md) · [本轮审查](../audit-v107.md) · [历史核查](../audit-v105.md)。

## 定理陈述

```latex
设 $a,b,q$ 为整数，$2\le a\le b\le q$。令
\[
g=\gcd(b,q),\quad u=b/g,\quad v=q/g.
\]
若 $v=1$ 或 $2$，则存在参数为 $(a,b,q,q,q)$ 的 QMOA。若 $v\ge3$ 且下列三个条件同时成立，结论仍然成立：
\begin{enumerate}[label=(\roman*)]
\item $u^2+v^2-auv\le1$（等价于 $b^2+q^2-abq\le g^2$）；
\item $g\ge a^2$；
\item 存在指标为一的 $\operatorname{OA}(g^2,5,g,2)$。
\end{enumerate}
特别地，第(ii)、(iii)项可合并为充分条件 $g\ge a^2$ 且 $g\notin\{6,10\}$。
```

## 原有证明

```latex
$v=1,2$ 时，由 $\gcd(u,v)=1$ 及 $u\le v$ 得 $u=1$，分别应用定理\ref{th:single}和定理\ref{th:int}(a)。

设 $v\ge3$。由引理\ref{lem:w}，取 $(a,u,v)$ 上的纯态 $\tau$，其后两方的约化分别为 $I_u/u$ 和 $I_v/v$。由引理\ref{lem:g}取四体 $v$ 维二均匀态，将第一方的 Schmidt 分解所给等距映射记为 $V:\C^v\to(\C^v)^{\otimes3}$。由式\eqref{eq:encoding-external}及\eqref{eq:encoding-average}，$(I_{au}\otimes V)\tau$ 的后四方任意二体约化均为最大混合态。条件 (ii)、(iii) 保证可应用下文引理\ref{le:OA}，得到 $(a,b,q,q,q)$ 上的二均匀态。

三张两两正交的 $g$ 阶拉丁方等价于所需正交阵列。当 $g\in\{4,5,7,8,9,11,13\}$ 时用有限域构造；$g=12$ 或 $g>14$ 时见\cite[命题3和4]{brouwer}；$g=14$ 时见\cite{todorov}。由于 $a\ge2$，故 $g\ge a^2$ 且 $g\notin\{6,10\}$ 即可。
```


## V1.1.0 专项复核

v=1,2归001/003；a=2,v≥3归005；在v≥3原假设下，a|g当且仅当参数可按004直接覆盖（取h=1,b=gu/a,q=gv/a），无需u≥a。余a≥3,a∤g扣除其他交集。

三体边缘、OA去极化和三MOLS存在条件复核；3808个有限参数验证007→004。

[详细复核、证明补充及文献](../audit-foundations-v110.md) · [有限精确验证](../verify_foundations_v110.py)
