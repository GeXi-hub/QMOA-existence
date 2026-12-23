# QMOA-035 · 具有辅助整数因子的五体构造（恢复条目）

来源：I39:th:aux。

归属：部分重合／其余范围候选。

文献及内部重叠：平方分支全归008。独立素数层必须满足a³h²|m且m|aQ²；重点保留a|m而违反其一的非平方分支（还须满足原定理）。方法未命中不等于全球首创。

证明状态：必要界、平方重写及十种约化详细复核；三组有限证书共132个交叉矩阵和18个平均边缘复跑通过。母族K(Q)仍依001。 详见 audit-five-v108.md 或 legacy-placement-v108.md。未形式化/外审。

[证明依赖](support-I39.md) · [本轮审查](../audit-v107.md) · [历史核查](../audit-v105.md)。

## 定理陈述

```latex
设 $Q\ge3$、$a\ge2$、$h\ge1$、$2\le t,u\le ah$ 均为整数。令 $s=a^2h$、$S=tsu$，并设 $m\ge2$ 为整数。若
\[
 a^3h^2\le m\le aK(Q),\qquad a\mid m,
\]
则存在参数为 $(m,aQt,Qs,Qu,QS)$ 的 QMOA，且相应二均匀态可取为等模态。
当 $K(Q)=Q^2$ 且 $a\mid m$ 时，上述两个界为充要条件。
此外，若 $a=r^2$（$r\ge2$ 为整数）且 $r\mid u$，则在 $a^3h^2\le m\le K(rQ)$ 时同样存在，不要求 $a\mid m$。
```

## 原有证明

```latex
由第三方与第五方、第一方与第五方的 Schmidt 秩界，分别得 $sS\le matu$ 与 $m\le aQ^2$，即 $a^3h^2\le m\le aQ^2$。

若满足最后一项条件，取 $Q_0=rQ$，三个倍数为 $rt,u/r,s/r$（前两个可交换）。由 $t,u\le ah$，有 $\max(rt,u/r)\le s/r$。于是
\[
 (Q_0rt,Q_0u/r,Q_0s/r,Q_0(rt)(u/r)(s/r))
 =(aQt,Qu,Qs,QS),
\]
且 $(s/r)^2=a^3h^2$，由 $m\le K(Q_0)$ 及定理\ref{th:product}得结论。

设 $a\mid m$，记 $M=m/a$，则 $sh\le M\le K(Q)$、$t^2,u^2\le sh$。取四个 $Q$ 维方上的 $M$ 个等模二均匀态 $G_j$，满足式\eqref{eq:cross}。另外四方依次为 $B'=(p,i),C'=x,D'=k,E'=E_tE_sE_u$，维数为 $at,s,u,S$。定义酉矩阵
\[
 (U_x)_{p\ell}=a^{-1/2}\omega_a^{p\ell}\omega_s^{x(p+a\ell)},
 \qquad
 (W_j(d,H))_{vr}=d^{-1/2}\omega_d^{vr}\omega_M^{j[v+d(r\bmod H)]}.
\]
其中 $p,\ell\in[a]$、$x\in[s]$、$v,r\in[d]$。二者均由归一化 Fourier 矩阵左右乘对角酉矩阵得到。令
\[
 \xi_{j\ell}=S^{-1/2}\sum_{i\in[t],\,x\in[s],\,k\in[u]}
 (U_x\ket\ell)\ket{i,x,k}\otimes
 (W_j(t,t)\ket i\otimes W_j(s,h)\ket x\otimes W_j(u,u)\ket k)_{E'},
\]
\[
 \Psi=m^{-1/2}\sum_{j\in[M],\,\ell\in[a]}\ket{j,\ell}\,G_j\xi_{j\ell}.
\]
将后两组四方按对应位置合并，所得五方的维数即为题设维数。各振幅等模，且 $\Psi$ 归一化。

保留第一方及另一方时，$j\ne j'$ 的交叉项由 $G_j$ 的单方交叉偏迹等式消去。固定 $j$，利用 $W_j$ 各列的正交性，在保留 $B'$ 时，迹去 $E'$ 使两组 $(i,x,k)$ 相同；又有
\[
 \frac1s\sum_{x\in[s]}U_x\dy\ell{\ell'}U_x^\dagger
 =\delta_{\ell\ell'} I_a/a,
\]
因为 $p+a\ell$ 的 $a^2$ 个频率模 $s$ 互异。保留 $C',D'$ 或 $E'$ 时，由 $U_x$ 的列正交性和三个 $W_j$ 的列完备性，得到相应的单体交叉偏迹 $\delta_{\ell\ell'}I/d$，其中 $d$ 为该方维数。故含第一方的四个二体约化均为最大混合态。

保留其余两方时，$G_j$ 的二体约化与 $j$ 无关，只须验证 $\xi_{j\ell}$ 的等权平均。保留 $B',C',D'$ 中任意两方，利用 $E'$ 的列正交性和 $\ell$ 的平均即得最大混合态。保留 $B'E'$ 时，迹去 $C',D'$，对 $\ell$ 平均得 $I_a/a$，对 $x,k$ 求和得 $I_{E_sE_u}/(su)$。对 $j$ 求平均时，由 $M\ge t^2$，频率 $v+ti$ 的互异性使非对角元全为零；对角元相等，故 $B'E'$ 约化为最大混合态。保留 $D'E'$ 同理，用 $M\ge u^2$。

最后保留 $C'E'$。迹去 $B',D'$ 并对 $\ell$ 平均得到因子 $a^{-1}\Tr(U_{x'}^\dagger U_x)$；对 $i,k$ 求和得 $I_{E_tE_u}/(tu)$。对 $j$ 求和，由 $M\ge sh$，仅当
\[
 v+s(x\bmod h)=v'+s(x'\bmod h)
\]
时相应矩阵元可能非零。这要求 $v=v'$、$x\equiv x'\pmod h$。若 $x\ne x'$，则
\[
 a^{-1}\Tr(U_{x'}^\dagger U_x)
 =a^{-2}\sum_{r=0}^{a^2-1}\omega_s^{(x-x')r}=0
\]
（$s=a^2h$）。故仅有相等的对角元，$C'E'$ 约化亦为最大混合态。至此全部二体约化均已验证。
```


## V1.0.8 专项复核

必要界、平方重写及十种约化详细复核；三组有限证书共132个交叉矩阵和18个平均边缘复跑通过。母族K(Q)仍依001。

平方分支全归008。独立素数层必须满足a³h²|m且m|aQ²；重点保留a|m而违反其一的非平方分支（还须满足原定理）。方法未命中不等于全球首创。

[详细审查](../audit-five-v108.md)。
