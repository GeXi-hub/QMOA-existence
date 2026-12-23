# QMOA-004 · 五体共同因子构造

来源：I39:th:sync。

归属：部分重合／其余范围候选。

文献及内部重叠：a=2归001或005偶数s（以004为证明来源）；b|q或q/b=3/2归003；达到007的共同因子条件也有重叠。Antipin等距映射与Bryan三体原理为已知工具。剩余族未发现相同明文，非全球首创认证。

证明状态：定理解析通过：三体补投影归纳及边着色、两层等距映射、全部10对约化；母态引用保留。 详见 audit-five-v108.md 或 legacy-placement-v108.md。未形式化/外审。

[证明依赖](support-I39.md) · [本轮审查](../audit-v107.md) · [历史核查](../audit-v105.md)。

## 定理陈述

```latex
设 $a,b,q$ 为整数，$2\le a\le b\le q$，并令 $g=\gcd(b,q)$。若
\[
b^2+q^2-abq\le g^2,
\]
则对每个正整数 $h$，存在参数为 $(a,ahb,ahq,ahq,ahq)$ 的 QMOA。
```

## 原有证明

```latex
令 $b_0=hb,q_0=hq$。由假设，$b_0^2+q_0^2-ab_0q_0\le\gcd(b_0,q_0)^2$，故由引理\ref{lem:w}取 $(a,b_0,q_0)$ 上的态 $\tau$，使后两方约化分别为 $I_{b_0}/b_0$、$I_{q_0}/q_0$。若 $q_0=2$，则 $a=b=q=2,h=1$，所需 $(2,4,4,4,4)$ 上的态由定理\ref{th:single}得到。

设 $q_0\ge3$。由四体 $q_0$ 维二均匀态（引理\ref{lem:g}）及六体 $a$ 维三均匀态（引理\ref{lem:wheel}），分别取等距映射
\[
 V:\C^{q_0}\longrightarrow(\C^{q_0})^{\otimes3},\qquad
 U:\C^a\longrightarrow(\C^a)^{\otimes5}.
\]
令 $\phi=(I_{ab_0}\otimes V)\tau$，记其后四方为 $B_0,C_0,D_0,E_0$。由式\eqref{eq:encoding-external}、\eqref{eq:encoding-average}，后四方任意二体约化均为最大混合态。

再对 $\phi$ 的第一方施加 $U$，记所得五个输出方为 $A',B_1,C_1,D_1,E_1$。将 $J_0,J_1$ 合为 $J$（$J=B,C,D,E$），并令 $n_B=b_0,n_C=n_D=n_E=q_0$。对所得态 $\Psi$ 应用式\eqref{eq:encoding-external}（$k=3$），得
\begin{align*}
 \rho_{A'J}(\Psi)&=\frac{I_{A'J_1}}{a^2}\otimes\rho_{J_0}(\phi)=\frac{I_{A'J}}{a^2n_J},\\
 \rho_{JK}(\Psi)&=\frac{I_{J_1K_1}}{a^2}\otimes\rho_{J_0K_0}(\phi)=\frac{I_{JK}}{a^2n_Jn_K}\quad(J\ne K).
\end{align*}
故 $\Psi$ 是 $(a,ab_0,aq_0,aq_0,aq_0)$ 上的二均匀态。
```


## V1.0.8 专项复核

定理解析通过：三体补投影归纳及边着色、两层等距映射、全部10对约化；母态引用保留。

a=2归001或005偶数s（以004为证明来源）；b|q或q/b=3/2归003；达到007的共同因子条件也有重叠。Antipin等距映射与Bryan三体原理为已知工具。剩余族未发现相同明文，非全球首创认证。

[详细审查](../audit-five-v108.md)。
