# QMOA-017 · 五体 (3,3,4,4,4)

来源：I39:pr:33444。

归属：定理级原创候选（尚待查新）。

文献及内部重叠：精确参数未找到相同明文；同尺度IrMOA需至少144行却最多36行，独立素数层在3层失衡。优先原创候选。

证明状态：完整解析证链复核及精确46点系数、伴随矩阵、有理残差、Hessian证书重跑通过。 详见 audit-five-v108.md 或 legacy-placement-v108.md。未形式化/外审。

[证明依赖](support-I39.md) · [本轮审查](../audit-v107.md) · [历史核查](../audit-v105.md)。

## 定理陈述

```latex
存在参数为 $(3,3,4,4,4)$ 的 QMOA。
```

## 原有证明

```latex
(1) 约化态方程。令 $\Psi(x)$（$x\in\mathbb R^9$）为附录\ref{app:33444-polys}给出的五体向量，其各振幅是 $x$ 的线性函数（系数可为复数）。对任意两方 $P$，将其基坐标按字典序合并为 $k\in[d_P]$，记余下三方的坐标为 $t$。置 $A_{P;t,k}(x)=4\Psi_{t,k}(x)$，并定义
\[
 B_{P;kl}(x)=d_P\sum_t A_{P;t,k}(x)\overline{A_{P;t,l}(x)}-16\delta_{kl}.
\]
从各矩阵元的实部或虚部选取九个二次多项式 $G_1,\ldots,G_9$，构成映射 $G:\mathbb R^9\to\mathbb R^9$，具体表达式见附录\ref{app:33444-polys}。该附录通过精确系数比较证明，各 $B_{P;kl}$ 的实部和虚部都是 $G_1,\ldots,G_9$ 的实线性组合。因而若 $G(x)=0$，则
\[
 \Tr_{P^c}\proj{\Psi(x)}=I_P/d_P\qquad(|P|=2).
\]
取迹得 $\|\Psi(x)\|=1$，故只须证明 $G$ 有实零点。

(2) 实零点的存在性。将下列整数向量除以 $10^{12}$，记为 $x_*$：
\[
\begin{split}
 (&130965573326,-16449878561,-11174421667,45167380012,-152855686198,\\
  &195276664387,-119427079701,138298157525,84718376436).
\end{split}
\]
记 $\|\cdot\|_\infty$ 为向量的无穷范数及其对应的矩阵最大绝对行和范数。令 $D_0=10^{12}$、$K=D_0DG(x_*)$、$b=D_0^2G(x_*)$。由附录\ref{app:33444-polys}中的整数运算，$K$ 可逆，且令 $L=DG(x_*)^{-1}$，有
\[
 \|L\|_\infty<\tfrac14,\qquad \|LG(x_*)\|_\infty<\tfrac12\,10^{-12}.
\]
由九个二次多项式的系数，直接得
\[
 \max_k\sum_{i,j}|\partial_i\partial_jG_k|=6912.
\]
令 $\varepsilon=10^{-7}$，在闭立方体 $\mathcal C=\{x:\|x-x_*\|_\infty\le\varepsilon\}$ 上考虑 $\mathcal N(x)=x-LG(x)$。由 $LDG(x_*)=I_9$，对任意 $x\in\mathcal C$，有
\[
 \|D\mathcal N(x)\|_\infty\le\|L\|_\infty\|DG(x)-DG(x_*)\|_\infty\le\frac{6912\varepsilon}{4}<\frac1{5000}.
\]
因此 $\mathcal N$ 为压缩映射，且
\[
 \|\mathcal N(x)-x_*\|_\infty\le\frac{\varepsilon}{5000}+\|LG(x_*)\|_\infty<\varepsilon.
\]
由 Banach 不动点定理，$\mathcal N$ 在 $\mathcal C$ 中有唯一不动点。因 $L$ 可逆，该点满足 $G(x)=0$。由 (1)，$\Psi(x)$ 为所需二均匀态。
```


## V1.0.8 专项复核

完整解析证链复核及精确46点系数、伴随矩阵、有理残差、Hessian证书重跑通过。

精确参数未找到相同明文；同尺度IrMOA需至少144行却最多36行，独立素数层在3层失衡。优先原创候选。

[详细审查](../audit-five-v108.md)。
