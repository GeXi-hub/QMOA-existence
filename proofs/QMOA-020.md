# QMOA-020 · 五体 (2,6s,6s,8s,9s)

来源：I39:th:266s。

归属：部分重合／其余范围候选。

文献及内部重叠：第一族s=2或偶数s≥6由已知AME母态张量推出；s=4归002，s=3及其奇倍≥9归016母态张量。第二族任意s的3层失衡且同尺度IrMOA至少432s²行、最多72s²行；完整族未发现相同明文。较大倍数不重复计独立构造。

证明状态：两阶段全部十种边缘复核通过；九Bell框架、组内正交及Pauli迹证书复跑。 详见 audit-five-v108.md 或 legacy-placement-v108.md。未形式化/外审。

[证明依赖](support-I39.md) · [本轮审查](../audit-v107.md) · [历史核查](../audit-v105.md)。

## 定理陈述

```latex
设 $s\ge2$ 为整数，则下列两类参数的 QMOA 均存在：
\[
(2,s,s,s,2s),\qquad (2,6s,6s,8s,9s).
\]
```

## 原有证明

```latex
先构造维数为 $(2,s,s,2s,s)$ 的二均匀态 $\eta$，五方依次记为 $A,B_0,C_0,D_0,E_0$。当 $s=2$ 时，由引理\ref{lem:wheel}中的六体二维三均匀态合并两方得到；当 $s=3$ 时，由定理\ref{th:cases}中的 $(2,3,3,3,6)$ 重排因子得到。

设 $s\ge4$。由定理\ref{th:single}，取 $B_0,C_0,D',E_0$ 上的四体 $s$ 维二均匀态
\[
 \Omega=\frac1{\sqrt s}\sum_{j=0}^{s-1}\ket{\Omega_j}_{B_0C_0D'}\ket j_{E_0}.
\]
取四维实单位向量 $v_j$，使 $\sum_j v_jv_j^{\mathsf T}=s I_4/4$。当 $s=4$ 时取标准基；当 $s\ge5$ 时取
\[
 v_j=\frac1{\sqrt2}(\cos\theta_j,\sin\theta_j,
              \cos2\theta_j,\sin2\theta_j)^{\mathsf T},
 \quad \theta_j=2\pi j/s .
\]
利用 $\sum_{j=0}^{s-1}e^{\mathrm i k\theta_j}=0$（$1\le |k|\le4$）即可验证所需等式。沿用附录\ref{app:2891212-detail}中 $U(v)$ 的定义，令
\[
 \gamma_j=(I_2\otimes U(v_j))(\ket{00}+\ket{11})/\sqrt2,
 \qquad \frac1s\sum_j\proj{\gamma_j}=I_4/4.
\]
最后一个等式由 $I_2,\mathrm iX,\mathrm iY,\mathrm iZ$ 迹正交及 $v_j$ 的投影和等式得到。构造
\[
 \eta=\frac1{\sqrt s}\sum_j(\gamma_j)_{AD''}
 \otimes\ket{\Omega_j}_{B_0C_0D'}\otimes\ket j_{E_0},
 \qquad D_0=D'D''.
\]
由于 $\rho_{E_0}(\Omega)=I_{E_0}/s$，各 $\Omega_j$ 正交规范，故 $\eta$ 归一化。记 $\mu_T=I_T/d_T$。对 $F\in\{B_0,C_0,D'\}$，由 $\rho_{FE_0}(\Omega)=\mu_{FE_0}$ 得
\[
 \Tr_{\{B_0,C_0,D'\}\setminus\{F\}}
       \dy{\Omega_j}{\Omega_k}=\delta_{jk}\mu_F.
\]
由此计算 $\eta$ 的约化态：保留 $AE_0$ 时利用 $\Omega_j$ 的正交性，保留 $B_0E_0,C_0E_0,D_0E_0$ 时利用上式消去交叉项，再用 $\gamma_j$ 的单体约化，即得最大混合态。保留 $AB_0,AC_0,B_0C_0,B_0D_0,C_0D_0$ 时，迹去 $E_0$，由 $\Omega$ 的单体、二体约化及 $\gamma_j$ 的单体约化得到最大混合态。最后，
\[
 \rho_{AD_0}=\mu_{D'}\otimes\frac1s\sum_j\proj{\gamma_j}=\mu_{AD_0}.
\]
故 $\eta$ 二均匀。重排因子即得第一类参数的结论。

下面构造第二类参数的 QMOA。以上三种情形中，$d_{AB_0E_0}=d_{C_0D_0}=2s^2$，$d_{AC_0E_0}=d_{B_0D_0}=2s^2$。由纯态在互补两组子系统上的约化态具有相同的非零特征值，得
\begin{equation}\label{eq:266s-complement}
 \rho_{AB_0E_0}(\eta)=\mu_{AB_0E_0},\qquad
 \rho_{AC_0E_0}(\eta)=\mu_{AC_0E_0}.
\end{equation}

沿用定理\ref{th:289s}证明中的 $\beta_i,\Gamma_i,P_{g_i}$，令 $\eta_i=P_{g_i}^{(A)}\eta$，构造
\begin{equation}\label{eq:266s-state}
 \Theta_s=\frac13\sum_{i=0}^8 \eta_i\otimes
 (\beta_i)_{B_1D_1}\otimes(\beta_i)_{C_1D_2}
 \otimes(\Gamma_i)_{B_3C_3}\otimes\ket i_{E_9}.
\end{equation}
合并 $B=B_0B_1B_3$、$C=C_0C_1C_3$、$D=D_0D_1D_2$、$E=E_0E_9$，即得维数为 $(2,6s,6s,8s,9s)$ 的单位向量 $\Theta_s$。

(1) 保留 $DE$ 时，迹去 $B_3C_3$ 使不同 $i$ 的交叉项为零，故
\[
 \rho_{DE}=\frac19\sum_i\mu_{D_0E_0}\otimes
     \mu_{D_1D_2}\otimes(\proj i)_{E_9}=\mu_{DE}.
\]
因 $d_{ABC}=d_{DE}=72s^2$，故 $\rho_{ABC}=\mu_{ABC}$，从而 $AB,AC,BC$ 的约化均为最大混合态。

(2) 保留 $AD,BD,CD$ 时，迹去 $E_9$；保留 $AE$ 时，迹去 $B_3C_3$。四种情形均只需对 $i$ 的对角项求平均。由 $\eta_i$ 的二均匀性及最大纠缠态的单体约化，$AD,AE$ 的约化均为最大混合态。又
\[
 \rho_{BD}=\mu_{B_0D_0}\otimes\mu_{B_3D_2}
     \otimes\frac19\sum_i(\proj{\beta_i})_{B_1D_1}=\mu_{BD}.
\]
同理由式\eqref{eq:nine-bells} 得 $\rho_{CD}=\mu_{CD}$。

(3) 保留 $BE$，若 $g_i\ne g_j$，由式\eqref{eq:266s-complement}得
\[
 \Tr_{AC_0D_0}\dy{\eta_i}{\eta_j}
 =\frac{\Tr(P_{g_j}^{\dagger}P_{g_i})}{2s^2}I_{B_0E_0}=0.
\]
若 $g_i=g_j$ 且 $i\ne j$，则迹去 $C_1D_2$ 时，由式\eqref{eq:nine-bells}消去交叉项。各对角项在 $B_0E_0B_1B_3$ 上均为最大混合态，九个 $E_9$ 基向量等权，故 $\rho_{BE}=\mu_{BE}$。同理，保留 $CE$ 时利用 $AC_0E_0$ 上的最大混合态及 $B_1D_1$ 上向量的正交性，得 $\rho_{CE}=\mu_{CE}$。

故 $\Theta_s$ 为二均匀态，由命题\ref{pr:equiv}得结论。
```


## V1.0.8 专项复核

两阶段全部十种边缘复核通过；九Bell框架、组内正交及Pauli迹证书复跑。

第一族s=2或偶数s≥6由已知AME母态张量推出；s=4归002，s=3及其奇倍≥9归016母态张量。第二族任意s的3层失衡且同尺度IrMOA至少432s²行、最多72s²行；完整族未发现相同明文。较大倍数不重复计独立构造。

[详细审查](../audit-five-v108.md)。
