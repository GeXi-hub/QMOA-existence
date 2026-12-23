# QMOA-005 · 第一方维数为2的五体构造

来源：I39:th:two-complete。

归属：部分重合／其余范围候选。

文献及内部重叠：部分重合：n=2 或 s=2 直接来自第3、4号；其余参数待外部查重。 V107边界：n=2归003；所有偶数s由004取h=s/2，而非仅s=2；剩余：n≥3且奇数s≥3，扣除其他已知子族。

证明状态：原稿证明已提取，完整独立数学复核未结束 V39 最新陈述与证明同步；改变条件的独立全证状态不自动升级。

[证明依赖](support-I39.md) · [本轮审查](../audit-v107.md) · [历史核查](../audit-v105.md)。

## 定理陈述

```latex
设 $n,s$ 为整数，$n\ge2$，$s\ge2$。则存在参数为
\[
 (2,ns,(n+1)s,(n+1)s,(n+1)s)
\]
的 QMOA。
```

## 原有证明

```latex
$n=2$ 时由定理\ref{th:int}(b)得结论。设 $n\ge3$。若 $s=2$，由于 $(n+1)^2+n^2-2n(n+1)=1=\gcd(n,n+1)^2$，对 $(a,b,q)=(2,n,n+1)$ 应用定理\ref{th:sync}即可。以下设 $s\ge3$。

取 Bryan 等\cite[式(2.10)]{bryan2019} 给出的三体态
\[
 \tau=\frac1{\sqrt{n+1}}\sum_{k=0}^{n}\left(\sqrt{\frac{n-k}{n}}\ket{0,k}+\sqrt{\frac{k}{n}}\ket{1,k-1}\right)\ket{k}_L,
\]
零系数对应的越界项略去。其三个单体约化分别为 $I_2/2,I_n/n,I_{n+1}/(n+1)$。令 $j=(n-1)/2$，在 $B_0$ 的基上定义
\[
 J_z\ket{k}=(j-k)\ket{k},\qquad J_-\ket{k}=\sqrt{(k+1)(n-1-k)}\ket{k+1},\quad J_+=J_-^\dagger.
\]
记 $Z=\operatorname{diag}(1,-1)$，直接对 $L$ 取偏迹得
\[
 \rho_{AB_0}-\frac{I_{2n}}{2n}=\frac{Z\otimes J_z+\dy01\otimes J_-+\dy10\otimes J_+}{n(n+1)}.
\]
用四体 $(n+1)$ 维二均匀态所给等距映射将 $L$ 分为后三方。由式\eqref{eq:encoding-external}、\eqref{eq:encoding-average}，所得态除 $AB_0$ 外的九个二体约化均为最大混合态。

下面将 $B_0$ 的正交规范基分为至多六类，使各类内 $J_z,J_\pm$ 的矩阵元均为零。以 $\ket m$ 表示 $J_z$ 的本征值为 $m$ 的基向量，令 $e_m^\pm=(\ket m\pm\ket{-m})/\sqrt2$（$m>0$）。

(i) $j$ 为整数。取基 $\ket0,e_m^\pm$（$1\le m\le j$），奇数 $m$ 的正、负向量分别放入类别1、2，偶数 $m$ 的放入类别3、4，另将 $\ket0$ 放入类别3。$J_z$ 只在同组的正、负向量间可能有非零矩阵元，$J_\pm$ 只在相邻 $|m|$ 的组间可能有非零矩阵元。因此同类内各矩阵元均为零。

(ii) $j$ 为半整数。此时 $j\ge3/2$。在 $m=-3/2,-1/2,1/2,3/2$ 的四维空间，$J_+$ 的三个相邻权重依次为 $w,c_0,w$，其中 $c_0=j+1/2$、$w=\sqrt{c_0^2-1}$。因 $c_0\ge2$，可取 $\cos\varphi=c_0/(2w)$。取 $(d_0,d_1,d_2,d_3)=(1,e^{-\mathrm i\varphi},-e^{-\mathrm i\varphi},-1)$。四个向量
\[
 v_\ell=\tfrac12\sum_{k=0}^3d_k\mathrm i^{k\ell}\ket{k-3/2},\qquad \ell\in[4],
\]
构成正交规范基。各向量的 $J_z$ 期望为零，且由相邻相位比得 $J_+$ 的期望为
\[
 \frac{\mathrm i^{-\ell}}4\bigl(we^{\mathrm i\varphi}-c_0+we^{-\mathrm i\varphi}\bigr)=0.
\]
$J_-$ 的期望为其共轭，亦为零。将四个向量分别放入类别1--4。对 $m=5/2,7/2,\ldots,j$ 的 $e_m^\pm$，依次交替使用类别5、6及1、2。中央四维空间仅与第一组相邻，外部各组仅与自身或相邻组耦合；同组正、负向量属于不同类别，且各自的三个期望均为零。因此每类内的矩阵元均为零。

取各类张成空间的正交投影 $P_\nu$，则 $P_\nu J_zP_\nu=P_\nu J_\pm P_\nu=0$，从而
\[
 \sum_\nu(I\otimes P_\nu)\rho_{AB_0}(I\otimes P_\nu)=I_{2n}/(2n).
\]
由 $6\le s^2$ 和引理\ref{lem:pinch}，得结论。
```


## V1.1.0 专项复核

n=2归003，所有偶数s归004；奇合数s由同n奇素因子参数乘四体AME(s/p)推出，完整族保留但优先查奇素数s。

三体偏差矩阵、中央四维傅里叶消项、至多六色压缩及受控Weyl十对偏迹复核；n=3..100有限支撑测试。

[详细复核、证明补充及文献](../audit-foundations-v110.md) · [有限精确验证](../verify_foundations_v110.py)
