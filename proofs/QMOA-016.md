# QMOA-016 · 四组五体特殊参数

来源：I39:th:cases。

归属：部分重合／其余范围候选。

文献及内部重叠：部分重合：四组特殊参数中 (2,8,9,12,12) 与第19号 s=1 重合；需要逐项核查外部同参数。 四例均不满足逐素数Schmidt平衡，排除按素数独立张量的同一维数构造；未排除耦合方法。 V107边界：(2,8,9,12,12)归019 s=1；(2,3,3,3,6)归020第一族；剩余：另外两具体参数及未被其他族覆盖的范围。

证明状态：前三个特殊参数全部30个两体约化矩阵经分圆环精确核验；第四参数九向量框架已精确核验，仍依赖一般母构造。 V39 最新陈述与证明同步；改变条件的独立全证状态不自动升级。

[证明依赖](support-I39.md) · [本轮审查](../audit-v107.md) · [历史核查](../audit-v105.md)。

## 定理陈述

```latex
下列参数的 QMOA 均存在：
\[
(2,3,4,4,4),\quad (3,6,8,8,8),\quad (2,3,3,3,6),\quad (2,8,9,12,12).
\]
```

## 原有证明

```latex
由命题\ref{pr:equiv}，分别构造如下二均匀纯态。

\medskip\noindent (1) $(2,3,4,4,4)$。
记 $\F_4=\{0,1,\alpha,\beta\}$，$\alpha^2=\beta=\alpha+1$，$\chi(t)=(-1)^{t+t^2}$。取 $s=\sin(\pi/8),c=\cos(\pi/8),h=1/\sqrt2$，
\[
K_0=\begin{pmatrix}s&-is&-c&-ic\\c&-ic&is&-s\\h&ih&(-1+i)/2&(1+i)/2\end{pmatrix},\quad
K_1=\begin{pmatrix}s&is&c&-ic\\-c&-ic&is&s\\-h&ih&(-1+i)/2&(-1-i)/2\end{pmatrix}.
\]
设 $H_b(a,d)=K_a(b,d)$。令
\[
V\ket d=\tfrac12\sum_{e\in\F_4}\ket{e,e+d,e+\alpha d},\quad
W_b\ket e=\chi(v_b e)\ket{e+u_b},
\]
其中 $(u_0,u_1,u_2)=(0,0,1)$、$(v_0,v_1,v_2)=(0,1,1)$。$W_b$ 只作用在 $C$。定义
\[
 \xi_b=\tfrac12\sum_{a,d}H_b(a,d)\ket a_A W_b V\ket d,\qquad
 \Psi_0=3^{-1/2}\sum_b\ket b_B\xi_b.
\]
展开 $\Psi_0$，基串 $(a,b,e+u_b,e+d,e+\alpha d)$ 的系数为 $(4\sqrt3)^{-1}\chi(v_be)H_b(a,d)$。按 $0,1,\alpha,\beta$ 排列 $d$，直接计算得
\begin{equation}\label{eq:23444-row}
H_b H_b^\dagger=2I_2\qquad (b=0,1,2),
\end{equation}
各基串互异，由式\eqref{eq:23444-row}得 $\|\Psi_0\|=1$。记 $G_T=48(\proj{\Psi_0})_T$。由附录\ref{app:23444-gram}，
\[
 G_{AB}=8I_6,\quad G_{AR}=6I_8,\quad
 G_{BR}=4I_{12},\quad G_{RS}=3I_{16}
\]
其中 $R,S\in\{C,D,E\}$ 且 $R\ne S$，故 $\Psi_0$ 二均匀。

\medskip\noindent (2) $(3,6,8,8,8)$。
五方的计算基坐标依次为
\[a,\ (b,x_0),\ (x_1,x_2,x_3),\ (x_4,x_5,x_6),\ (x_7,x_8,x_9),\]
其中 $a,b\in\Z_3$，$x_i\in\F_2$。令
\begin{align*}
 Q(x)&=x_0(x_2+x_6+x_8+x_9)+x_1x_6+x_2x_5+x_3(x_4+x_7+x_9)+x_5x_7+x_6x_8,\\
 (f_0,f_1,f_2)&=(0,x_5,x_0+x_6),\quad
 (h_0,h_1,h_2)=(0,x_1+x_2,x_3).
\end{align*}
取振幅
\[
 \frac1{96}(-1)^{Q(x)+f_a(x)+h_b(x)}\omega_3^{ab+ax_1+bx_4+(a+b)x_7}.
\]
其中三阶单位根指数中的比特取整数代表 $0,1$。记 $\Gamma$ 为二次型 $Q$ 的对称零对角系数矩阵。由附录\ref{app:36888-detail}的偏迹计算，各二体约化的非对角元均为零；又因振幅等模，故所得态二均匀。

\medskip\noindent (3) $(2,3,3,3,6)$。
在 $\F_3$ 中取 $x,y$，在 $\{0,1\}$ 中取 $a,b$。令
\[
 f(a,b,x,y)=(b-x)y^2-(a+b+ab)y.
\]
\[
 \psi=\tfrac16\sum_{a,b,x,y}(-1)^{ab}\omega_3^{f(a,b,x,y)}
 \ket{a,x,y,x+y+b,(b,x-y+a)} .
\]
由附录\ref{app:23336-detail}的计算，该态二均匀，并可经酉变换取为等模态。

\medskip\noindent (4) $(2,8,9,12,12)$。
以 $A,B,C,D,E$ 分别表示维数为 $2,8,9,12,12$ 的五个子系统。取
\[
\Omega=\frac14\sum_{x,y\in\F_4}
\ket{x,y,x+y,x+\alpha y}_{Q,B_4,D_4,E_4},
\qquad \alpha\in\F_4\setminus\{0,1\}.
\]
任意两列关于 $(x,y)$ 构成双射，故 $\Omega$ 二均匀。将 $Q$ 分成两个二维因子 $A_2,B_2$。

取附录\ref{app:2891212-detail}给出的九个酉算子 $W_i=P_{g_i}\otimes U_i$。
取 $D_3\otimes E_3$ 上的 Weyl--Bell 正交规范基 $\{\Gamma_i\}_{i=0}^8$，令 $\Omega_i=(W_i\otimes I)\Omega$，并定义
\[
\psi=\frac13\sum_{i=0}^8\ket i_C\,\Omega_i\otimes\Gamma_i.
\]
按 $A=A_2$、$B=B_2B_4$、$D=D_4D_3$、$E=E_4E_3$ 合并因子，即得到所需维数。九个酉算子的具体选取及 $\psi$ 的二均匀性验证见附录\ref{app:2891212-detail}。
```
