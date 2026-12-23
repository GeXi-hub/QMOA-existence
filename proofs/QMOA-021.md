# QMOA-021 · 五体 (2,q−1,q,q,q)

来源：I39:th:adjacent。

归属：部分重合／其余范围候选。

文献及内部重叠：q=4归016。任意q≥4同尺度IrMOA至少q²(q−1)行却最多2q(q−1)行；q−1的素因子使独立素数层的AB割失衡。原定理其余范围优先候选。

证明状态：配对、OA、奇乘积、q=33四向量补偿及参数分支完整解析复核；整数与根式证书复跑通过。 详见 audit-five-v108.md 或 legacy-placement-v108.md。未形式化/外审。

[证明依赖](support-I39.md) · [本轮审查](../audit-v107.md) · [历史核查](../audit-v105.md)。

## 定理陈述

```latex
设 $q\ge4$ 为整数。若下列四个条件之一成立，则存在参数为 $(2,q-1,q,q,q)$ 的 QMOA：
\begin{enumerate}
\item $q\in\{4,27,33\}$；
\item $4\mid q$ 且 $q\ge12$；
\item $q\ge39$ 为奇合数且 $q\ne49$；
\item $q=hm$，其中 $h,m$ 为正整数，$h$ 为偶数、$m\ge3$ 为奇数，且存在三张两两正交的 $h$ 阶拉丁方。
\end{enumerate}
```

## 原有证明

```latex
设 $G$ 为 $q\ge5$ 阶阿贝尔群，$\beta,\beta-I$ 均为自同构。取 $G$ 的排列 $\lambda_0,\ldots,\lambda_{q-1}$，将第 $j$ 条相邻边（端点 $\lambda_{j-1},\lambda_j$）与第 $q-j$ 条边配对。假设每对不同边的四个端点属于同一子群 $H_j$ 的一个陪集，且 $H_j+\beta H_j$ 为真子群。

令 $b=q-1$，在 $B$ 方取正交规范基 $e_1,\ldots,e_b$。对 $j<q-j$，取在 $H_j+\beta H_j$ 上恒为1的非平凡特征标 $\chi_j$，定义
\[
 u_j(x)=\frac{e_j+\chi_j(x)e_{q-j}}{\sqrt2},\qquad
 u_{q-j}(x)=\frac{e_j-\chi_j(x)e_{q-j}}{\sqrt2}.
\]
若有中央边，则取 $u_{q/2}=e_{q/2}$，另令 $u_0=u_q=0$。取特征标 $\theta_i$，使 $\theta_i(x)u_i(x)u_{i+1}(x)^\dagger$ 的非零矩阵元均为非平凡特征标的常数倍。因每个 $u_j$ 至多含两个非零坐标，至多排除四个特征标，故 $q\ge5$ 时可取。令
\begin{equation}\label{eq:adj-pair}
 \Psi=\frac1{q\sqrt b}\sum_{i=0}^{b}\sum_{x\in G}
 \bigl(\sqrt i\,\theta_i(x)\ket0u_i(x)+\sqrt{b-i}\ket1u_{i+1}(x)\bigr)
 \ket{x,x+\lambda_i,x+\beta\lambda_i}.
\end{equation}
记后三方的坐标为 $p_R(i,x)=x+\gamma_R\lambda_i$，其中 $(\gamma_C,\gamma_D,\gamma_E)=(0,I,\beta)$。记括号内的两体向量为 $w(i,x)$。由于不同 $\gamma_R$ 之差均为自同构，后三方任意两方的坐标唯一确定 $(i,x)$。

固定后三方中的一方 $R$ 及其坐标 $y$，令 $x_i=y-\gamma_R\lambda_i$。配对条件给出
\[
 \chi_j(x_{j-1})/\chi_j(x_j)=\chi_j\bigl(\gamma_R(\lambda_j-\lambda_{j-1})\bigr)=1.
\]
故同一下标 $j$ 的两次出现对应相同向量；配对下标 $j,q-j$ 的特征标取值相同，向量一正一负，故正交。中央下标也不变。由此得到 $B$ 方的一组正交规范基 $v_1(y),\ldots,v_b(y)$，且
\[
 w_i^y:=w(i,x_i)=\sqrt i\,\theta_i(x_i)\ket0v_i(y)+\sqrt{b-i}\ket1v_{i+1}(y),
 \qquad \langle w_{i'}^y,w_i^y\rangle=b\delta_{ii'}.
\]
零权重项略去。按以下三种情形取偏迹。

(1) 保留后三方中的两方 $S,T$。固定另一方的坐标 $y$ 后，不同 $i$ 对应的 $w_i^y$ 正交，故交叉项为零。再由 $(i,x)\mapsto(p_S,p_T)$ 为双射，得 $\rho_{ST}=I_{ST}/q^2$。

(2) 保留 $AR$ 或 $BR$。其余两方的坐标确定 $(i,x)$。由 $v_i(y),v_{i+1}(y)$ 正交以及 $v_j(y)$ 构成正交规范基，分别得
\begin{align*}
 \rho_{AR}&=\frac1{q^2b}\sum_{y\in G}\sum_{i=0}^b(i\proj0+(b-i)\proj1)\otimes\proj y=\frac{I_{AR}}{2q},\\
 \rho_{BR}&=\frac1{q^2b}\sum_{y\in G}\sum_{j=1}^b q\proj{v_j(y)}\otimes\proj y=\frac{I_{BR}}{bq}.
\end{align*}
(3) 保留 $AB$。由后三方确定 $(i,x)$，可得 $\rho_{AB}=(q^2b)^{-1}\sum_{i,x}\proj{w(i,x)}$。记 $E_j=q^{-1}\sum_x\proj{u_j(x)}$。由特征标正交性，每对下标有
\[
 E_j=E_{q-j}=\tfrac12(\proj{e_j}+\proj{e_{q-j}}),\qquad E_{q/2}=\proj{e_{q/2}}\quad(q\text{ 为偶数时}).
\]
故 $\sum_{j=1}^b jE_j=\sum_{j=1}^b(q-j)E_j=qI_B/2$。由 $\theta_i$ 的选取，$\sum_x\theta_i(x)\dy{u_i(x)}{u_{i+1}(x)}=0$。于是
\[
 \rho_{AB}=\frac1{qb}\begin{pmatrix}\sum_j jE_j&0\\0&\sum_j(q-j)E_j\end{pmatrix}=\frac{I_{AB}}{2b}.
\]
故式\eqref{eq:adj-pair}给出二均匀态。下面说明定理中的参数条件。

若 $q$ 为三个不小于3的奇数之积，或 $q=2^e$（$e\ge4$），由附录\ref{app:adj-pair-cases}可取满足上述条件的排列。若满足条件 (4)，则由附录\ref{app:adj-even-product}得结论。

当 $q=4,27,33$ 时，分别应用定理\ref{th:cases}、三个奇因子的构造及附录\ref{app:adj-33}。当 $4\mid q$ 且 $q\ge12$ 时，写 $q=2^em$，$e\ge2$、$m$ 为奇数。若 $m=1$，则 $e\ge4$；若 $m\ge3$，取 $h=2^e$，由有限域上的三张正交拉丁方可知条件 (4) 成立。

最后设 $q\ge39$ 为奇合数且 $q\ne49$。有至少三个奇素因子（按重数计）时，已由上述配对构造证明。否则写 $q=pr$，其中 $3\le p\le r$ 为奇素数。当 $p=3$ 时 $r\ge13$；当 $p\ge5$ 时 $r\ge11$。取 $h=r,m=p$，均可应用附录\ref{app:adj-odd}。因此四种条件下的结论均成立。
```


## V1.0.8 专项复核

配对、OA、奇乘积、q=33四向量补偿及参数分支完整解析复核；整数与根式证书复跑通过。

q=4归016。任意q≥4同尺度IrMOA至少q²(q−1)行却最多2q(q−1)行；q−1的素因子使独立素数层的AB割失衡。原定理其余范围优先候选。

[详细审查](../audit-five-v108.md)。
