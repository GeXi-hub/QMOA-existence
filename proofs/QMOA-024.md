# QMOA-024 · 六体 (a,b,q,q,q,q) 三类结果

来源：I39:th:sixdual。

归属：部分重合／其余范围候选。

文献及内部重叠：部分重合：V38 去掉 ab>q² 限制且扩展素数幂分支。Bajalan等2026例6.10显式 IrMOA 推出 (2,2,4,4,4,4)；Chen 2026 在 ab|q 且 OA 条件下重合；AME 合并分支属文献推导。其余待查。 V107边界：ab≤q²由001拆分；Chen ab|q且OA；Bajalan例(2,2,4⁴)；(q²,q⁵)由AME合并；剩余：第(i)超平方矩形中剩余，(ii)复合平方因子及(iii)奇平方自由扩大段，扣除其他内部。

证明状态：V38 新增 ab≤q²（包括q=2和q≡2 mod4），由第1号(m=ab)的五体二均匀态拆分首方得到；必要的任意两方约化由原二体约化取偏迹或指标分拆保持。V38 范围扩大；两组六体端点30个二体约化及有限域判据精确重算；扩展参数的独立一般复核待续。 V39 最新陈述与证明同步；改变条件的独立全证状态不自动升级。

[证明依赖](support-I39.md) · [本轮审查](../audit-v107.md) · [历史核查](../audit-v105.md)。

## 定理陈述

```latex
设 $q,a,b,R$ 为整数，$q,a,b\ge2$、$R\ge1$。关于
\[
 \operatorname{QMOA}(R,6;(a,b,q,q,q,q),2)
\]
的存在性，有下列结论：
\begin{enumerate}[label=(\roman*)]
\item 若 $2\le a\le b$，且满足下列两个条件之一：$ab\le q^2$；$q\ge3$、$q\not\equiv2\pmod4$ 且 $b\le q^2$，则存在。
\item 若 $a=2$、$q\not\equiv2\pmod4$，且存在素数 $p$ 使 $p^2\mid q$，则存在的充要条件为 $2\le b\le2q^2$。
\item 若 $a=2$、$q\ge3$ 为奇数，则当 $2\le b\le(3q^2-q)/2$ 时均存在。
\end{enumerate}
```

## 原有证明

```latex
记前两方为 $A,B$，后四方为 $X_1,\ldots,X_4$。若相应的二均匀态存在，则由 $BX_i$ 上的约化态满秩及 Schmidt 秩不等式，有 $bq\le aq^3$，即 $b\le aq^2$。当 $a=2$ 时即得第(ii)项的必要条件。下面证明充分性。

\medskip\noindent (i) 若 $ab\le q^2$，由定理\ref{th:single}取 $(ab,q,q,q,q)$ 上的二均匀态（$q=2$ 时 $ab=4$），将第一方拆为 $a,b$ 两方。含两个新因子的约化态由原第一方的约化态得到，含一个新因子的二体约化态由原二体约化态取偏迹得到，故拆分后仍为二均匀态。

若 $ab>q^2$，则由题设 $q\ge3$、$q\not\equiv2\pmod4$。由引理\ref{lem:sixseven-graph}取四体二均匀正交规范基 $\{G_\ell\}$ 及两个加法群 $U,V$。由于 $|U|=|V|=q^2$，可在 $V$ 中取 $a$ 个互异元素 $w_i$，在 $U$ 中取 $b$ 个互异元素 $z_j$。记 $D_s(\ell,\ell')=\Tr_{X_s^c}\dy{G_\ell}{G_{\ell'}}$，其中补集在后四方中取。令
\[
 \Psi=\frac1{\sqrt{ab}}\sum_{i\in[a],\,j\in[b]}
 \ket{i,j}_{AB}G_{w_i+z_j}.
\]
各 $w_i+z_j$ 互不相同，故 $\rho_{AB}=I_{AB}/(ab)$，且 $\Psi$ 为单位向量。由引理\ref{lem:sixseven-graph}中的单方交叉偏迹性质，对任意 $s$ 有
\begin{align*}
 \rho_{AX_s}
 &=\frac1{ab}\sum_{i,i',j}\dy i{i'}\otimes
 D_s(w_i+z_j,w_{i'}+z_j)=\frac{I_{AX_s}}{aq},\\
 \rho_{BX_s}
 &=\frac1{ab}\sum_{i,j,j'}\dy j{j'}\otimes
 D_s(w_i+z_j,w_i+z_{j'})=\frac{I_{BX_s}}{bq}.
\end{align*}
对于 $s\ne t$，各 $G_{w_i+z_j}$ 的 $X_sX_t$ 约化态均为 $I_{X_sX_t}/q^2$，因此
$\rho_{X_sX_t}=I_{X_sX_t}/q^2$。故 $\Psi$ 二均匀。

\medskip\noindent (ii)、(iii) 沿用引理\ref{lem:sixseven-graph}中的环 $\mathcal R$、特征标 $\chi$ 及图态。令
\[
 g=(0,0,0,1),\qquad h=(0,1,\delta,0),\qquad \delta\in\mathcal R\setminus\{0\}.
\]
从 $W\cup(g+W)$ 中取指标集 $L$，为每个 $\ell\in L$ 选取单位模复数 $\eta_\ell$。任取 $b$ 个互异指标 $\ell_j\in L$，构造
\begin{equation}\label{eq:six-special}
 \Psi=\frac1{\sqrt{2b}}\sum_{j\in[b]}
 \left(\ket{0,j}G_{\ell_j}+\eta_{\ell_j}\ket{1,j}G_{\ell_j+h}\right).
\end{equation}
用 $(\ell_3-\ell_1,\ell_4-\ell_2)$ 表示模 $W$ 的陪集，则 $L$ 的陪集指标为 $(0,0),(0,1)$，$L+h$ 的陪集指标为 $(\delta,-1),(\delta,0)$（或其中一部分）。两组不交，故全部 $2b$ 个图态两两正交，$\rho_{AB}=I_{AB}/(2b)$，且 $\Psi$ 归一化。

至少在一个域分量中 $\delta\ne0$。在该分量中，$h$ 的前、后两个二元坐标各有一个非零坐标，故 $h\notin E_s$ 对所有 $s$ 成立。于是 $D_s(\ell_j,\ell_j+h)=0$，由图态的二均匀性得 $\rho_{AX_s}=I_{AX_s}/(2q)$、$\rho_{X_sX_t}=I_{X_sX_t}/q^2$（$s\ne t$）。

对 $\rho_{BX_s}$，其第 $(j,k)$ 个矩阵块为
\begin{equation}\label{eq:six-cancel}
 \frac1{2b}\left[D_s(\ell_j,\ell_k)+
 \eta_{\ell_j}\overline{\eta_{\ell_k}}D_s(\ell_j+h,\ell_k+h)\right].
\end{equation}
当 $j=k$ 时，该块为 $I_{X_s}/(bq)$；当 $j\ne k$ 且两个指标在同一陪集中时，由 $W\cap E_s=\{0\}$ 知该块为零。对不同陪集的两个指标，不妨设 $\ell_j-\ell_k=(a_0,b_0,a_0,b_0+1)\in g+W$。由式\eqref{eq:sixseven-error}逐分量比较坐标，得交叉偏迹可能非零的全部情形：
\[
\begin{array}{c|c|c|c}
 s &(a_0,b_0)&v&\chi(h_sv)\\\hline
 1&(1,0)&-1&1\\
 2&(0,-1)&0&1\\
 3&(-1,-1)&1&\chi(\delta)\\
 4&(0,0)&0&1
\end{array}
\]
这里 $t,t-1$ 在 $\mathcal R$ 中均可逆。例如 $s=1$ 时，比较 $(u,0,-v,-v)$ 与 $(a_0,b_0,a_0,b_0+1)$ 即得第一行。由式\eqref{eq:sixseven-shift}，只需在表中各情形使
\[
 \eta_{\ell_j}\overline{\eta_{\ell_k}}\chi(h_sv)=-1.
\]
反向的矩阵块取共轭转置亦为零。

对第(ii)项，取满足 $e_p\ge2$ 的域分量。该分量的非平凡加法特征标的核含 $p^{e_p-1}>1$ 个元素。在其中取非零元素，并令其他分量为零，得到 $\delta\ne0$ 且 $\chi(\delta)=1$。取 $L=W\cup(g+W)$；令 $\eta_\ell=1$（$\ell\in W$）或 $-1$（$\ell\in g+W$）。上表中各相位均为1，故所需相消条件成立。又 $|L|=2q^2$，即得充分性。

对第(iii)项，若某个素数的平方整除 $q$，已由第(ii)项得证。余下设 $q$ 为奇平方自由整数。由中国剩余定理，可将 $\mathcal R$ 视为 $\Z_q$，取 $\chi(x)=\omega_q^x$，令 $\delta=1$、$\zeta=\omega_q$。写 $q=2k+1$，并取
\[
 L=W\cup\{(2i,y,2i,y+1):i\in[k],\ y\in\Z_q\}.
\]
在 $W$ 中对指标 $(x,y,x,y)$ 取相位 $\eta_{(x,y,x,y)}=f(x)$（$x$ 取 $[q]$ 中的代表），其中
\[
 f(x)=
 \begin{cases}
 \zeta^{\lceil x/2\rceil},&0\le x\le q-2,\\
 1,&x=q-1.
 \end{cases}
\]
在 $g+W$ 中令 $\eta_{(2i,y,2i,y+1)}=-\zeta^i$。若交叉偏迹可能非零，由上表可知对应的 $W$ 中指标的第一坐标分别为 $2i-1,2i,2i+1,2i$（模 $q$）。由于
\[
 f(2i-1)=f(2i)=\zeta^i,\qquad f(2i+1)=\zeta^{i+1}\quad\text{（下标模 $q$）},
\]
表中四行均满足所需相消条件。因此 $\rho_{BX_s}=I_{BX_s}/(bq)$，式\eqref{eq:six-special}为二均匀态。指标总数为 $q^2+kq=(3q^2-q)/2$。

特别地，当 $q=3$ 时取 $t=2$，上述12个指标及其相位为
\[
\begin{array}{ccc|c}
\multicolumn{3}{c|}{\ell}&\eta_\ell\\\hline
 (0,0,0,0)&(0,1,0,1)&(0,2,0,2)&1\\
 (1,0,1,0)&(1,1,1,1)&(1,2,1,2)&\zeta\\
 (2,0,2,0)&(2,1,2,1)&(2,2,2,2)&1\\
 (0,0,0,1)&(0,1,0,2)&(0,2,0,0)&-1
\end{array}
\]
其中 $\zeta=\omega_3$。任取 $b$ 个不同指标即得 $2\le b\le12$ 的结论。由命题\ref{pr:equiv}，三项均成立。
```
