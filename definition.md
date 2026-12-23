# 统一定义与基础等价关系

设 $\mathcal H=\bigotimes_{i=1}^n\mathbb C^{d_i}$，$d_T=\prod_{i\in T}d_i$。对于 $R$ 个单位行向量 $\Phi_i\in\mathcal H$，本文采用 Pang 等的双重求和定义（定义9）：

$$d_T\sum_{i,j=1}^R\operatorname{Tr}_{T^c}(|\Phi_i\rangle\langle\Phi_j|)=RI_T,\qquad |T|=k.$$

不额外要求行间正交、逐行均匀或行向量相异。

**命题.** 在上述定义下，对于任一正整数 $R$，强度 $k$ 的 $\operatorname{QMOA}(R,n;(d_1,\ldots,d_n),k)$ 存在当且仅当相同局部维数的 $k$ 均匀纯态存在。

**证明.** 令 $|\psi\rangle=R^{-1/2}\sum_{i=1}^R|\Phi_i\rangle$。双重求和等式意味着每个 $k$ 方边缘为 $I_T/d_T$；取迹知 $\langle\psi|\psi\rangle=1$，故为 $k$ 均匀纯态。反之，设 $\psi$ 为 $k$ 均匀态。取单位复数 $z_1,\dots,z_R$ 使 $|\sum_i z_i|=\sqrt R$。其存在性可由连续性证明：当 $R=1$ 取 $z_1=1$；当 $R\ge2$，令 $z_j(t)=\exp(2\pi\mathrm i(j-1)t/R)$，则 $t=0$ 时模为 $R$，$t=1$ 时为 $0$，中值定理保证某个 $t$ 的模为 $\sqrt R$。取 $\Phi_j=z_j\psi$，则双重求和为 $R\operatorname{Tr}_{T^c}(|\psi\rangle\langle\psi|)=RI_T/d_T$，结论成立。$\square$

此等价关系仅用于本包采用的普通双重求和定义，而非额外要求行正交、相异或具指定支撑的变体。文献若只给出相同维数组的均匀态，应标记为可推出 QMOA，而不误称其原文直接陈述了 QMOA。
