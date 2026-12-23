# I38 证明依赖

数学辅助引理、公式上下文、构造附证（非完整论文）。

### definition

```latex
设 $1\le k\le N$，$\ket\psi\in\mathcal H$ 为单位向量。若对任意满足 $|T|=k$ 的子集 $T\subseteq\{1,2,\ldots,N\}$，均有
\[
\Tr_{T^c}(\proj\psi)=\frac1{d_T}I_T,
\]
则称 $\ket\psi$ 为 $k$ 均匀态，即任意 $k$ 个子系统的约化态均为最大混合态。本文主要研究 $k=2$ 的情形，称为二均匀态。

```

### definition

```latex
设 $\ket\psi\in\mathcal H$ 为单位向量，其在某组乘积正交规范基下的展开式为
\[
\ket\psi=\sum_{\symbf{i}}c_{\symbf{i}}\ket{\symbf{i}},
\]
其中 $\symbf{i}=(i_1,\ldots,i_N)$，$i_j\in[d_j]$。若所有展开系数均满足
\[
 |c_{\symbf{i}}|=\frac1{\sqrt D},
\]
则称 $\ket\psi$ 在该乘积正交规范基下为等模态。

```

### pr:equiv

```latex
\label{pr:equiv}
设 $\Phi_1,\ldots,\Phi_R$ 为 $\mathcal H$ 中的单位向量。它们构成强度为2的 QMOA 当且仅当
\[
\frac1{\sqrt R}\sum_{i=1}^R\Phi_i
\]
为二均匀纯态。特别地，若 $\mathcal H$ 中存在二均匀纯态，则对任意正整数 $R$，均存在\[\operatorname{QMOA}(R,N;(d_1,\ldots,d_N),2).\]
令 $\psi=R^{-1/2}\sum_{i=1}^R\Phi_i$。对任意 $|T|=2$，有
\[
 d_T\sum_{i,j=1}^R(\dy{\Phi_i}{\Phi_j})_T
 =Rd_T(\proj\psi)_T.
\]
故 QMOA 的定义等价于 $(\proj\psi)_T=I_T/d_T$；取迹即得 $\|\psi\|=1$。

反之，设 $\Omega$ 为二均匀纯态。取 $R$ 个单位模复数 $c_i$ 使 $\sum_i c_i=\sqrt R$。当 $R$ 为偶数时，取等量的 $e^{\mathrm i\theta},e^{-\mathrm i\theta}$，其中 $\cos\theta=1/\sqrt R$；当 $R>1$ 为奇数时，取一个1，其余等量取 $e^{\pm\mathrm i\theta}$，其中 $\cos\theta=1/(1+\sqrt R)$；当 $R=1$ 时取 $c_1=1$。令 $\Phi_i=c_i\Omega$，则 $R^{-1/2}\sum_i\Phi_i=\Omega$，故所得阵列满足 QMOA 的定义。
```

### lem:wheel

```latex
\label{lem:wheel}
设 $q\ge2$ 为整数。五顶点的圈图给出二均匀纯态，六顶点的轮图给出三均匀纯态，其中每个子系统的维数均为 $q$。两者均在计算基下各坐标等模。
对顶点集为 $V$、边集为 $E(G)$ 的图 $G$，取
\[
\psi_G=q^{-|V|/2}\sum_{x\in\Z_q^V}
 \omega_q^{\sum_{\{i,j\}\in E(G)} x_ix_j}\ket{x}.
\]
设 $T\subseteq V$，$M_T$ 为邻接矩阵中由 $T$ 的行与 $T^c$ 的列组成的子矩阵。约化矩阵的 $(x_T,x_T')$ 元除与 $T^c$ 坐标无关的因子外为
\[
\sum_{z\in\Z_q^{T^c}}
\omega_q^{(x_T-x_T')^{\mathsf T}M_Tz}.
\]
若 $M_T$ 含行列式为 $\pm1$ 的 $|T|$ 阶子式，则由特征标正交性，$x_T\ne x_T'$ 时上式为零；各对角元均为 $q^{-|T|}$。

对五顶点圈图，只需区分两个被保留顶点相邻或不相邻。两种情形的 $M_T$ 分别可取为
\[
\begin{pmatrix}1&0&0\\0&0&1\end{pmatrix},
\qquad
\begin{pmatrix}1&0&1\\1&1&0\end{pmatrix}.
\]
两个矩阵均含有所需的二阶子式。六顶点轮图由五顶点圈图与一个连接所有外圈顶点的中心组成。由于互补的两个三体约化具有相同的谱，只需保留中心及两个外圈顶点。按两外圈顶点相邻或不相邻，$M_T$ 可分别取为
\[
\begin{pmatrix}1&1&1\\0&0&1\\1&0&0\end{pmatrix},
\qquad
\begin{pmatrix}1&1&1\\1&0&1\\1&1&0\end{pmatrix}.
\]
二者的行列式绝对值均为 $1$，故六体轮图态三均匀。六体轮图态参见\cite[第IV.C节]{raissiW}。
```

### lem:combine

```latex
\label{lem:combine}
设 $G_0,\ldots,G_{a-1}$ 为四个 $m$ 维因子上的二均匀纯态。设对任一单体 $R$，均有
\begin{equation}\label{eq:cross}
\Tr_{R^c}\dy{G_j}{G_k}=\delta_{jk} I_R/m.
\end{equation}
设 $\xi_0,\ldots,\xi_{a-1}$ 为 $(e_B,e_C,e_D,e_E)$ 上的单位向量，其单体约化均为最大混合态，且 $a^{-1}\sum_j\dy{\xi_j}{\xi_j}$ 的任意二体约化均为最大混合态。则在 $(a,me_B,me_C,me_D,me_E)$ 上存在二均匀态。若两族向量各自在同一组乘积基下等模，则所得态在合并后的乘积基下也等模。这里允许某个因子的维数为 $1$。
将 $G_j,\xi_j$ 的对应因子 $R_1,R_2$ 合为 $R$，令
\begin{equation}\label{eq:combine}
\Psi=\frac1{\sqrt a}\sum_{j=0}^{a-1}\ket j_A\otimes G_j\otimes\xi_j.
\end{equation}
由式\eqref{eq:cross}，对 $R\in\{B,C,D,E\}$，有
\[
\rho_{AR}=\frac1a\sum_{j=0}^{a-1}\proj j\otimes
\frac{I_{R_1}}m\otimes(\proj{\xi_j})_{R_2}
=\frac{I_{AR}}{ame_R}.
\]
对 $R,S\in\{B,C,D,E\}$ 且 $R\ne S$，有
\[
\rho_{RS}=\frac{I_{R_1S_1}}{m^2}\otimes
\left(\frac1a\sum_{j=0}^{a-1}(\proj{\xi_j})_{R_2S_2}\right)
=\frac{I_{RS}}{m^2e_Re_S}.
\]
故 $\Psi$ 二均匀。若两族向量各自在同一组乘积基下等模，则 $\Psi$ 各坐标的模均为\[ (am^4e_Be_Ce_De_E)^{-1/2}.\]
```

### lem:g

```latex
\label{lem:g}
设 $m\ge3$ 为整数。在 $(m,m,m,m)$ 上存在 $m$ 个满足式\eqref{eq:cross}的二均匀态，且在同一组乘积正交规范基下等模。若 $m$ 为奇数、四的倍数或 $6$，则存在 $m^2$ 个这样的态。
若 $m$ 为奇数或四的倍数，应用引理\ref{lem:sixseven-graph}，在所给的加法群 $U$ 中取遍 $m^2$ 个指标。若 $m=6$，见附录\ref{app:six-proof}。其余情形取一对 $m$ 阶正交拉丁方 $L_1,L_2$\cite{bose}，令
\[
G_j=\frac1m\sum_{x,y\in\Z_m}\omega_m^{jy}\ket{x+j,y,L_1(x,y),L_2(x,y)},\quad j\in\Z_m.
\]
固定 $j$ 后，任意两列遍历全部有序数对，故 $G_j$ 二均匀。保留第一方时，迹去后三方使两个求和项的 $(x,y)$ 相同；对 $y$ 求和得交叉偏迹 $\delta_{jk}I_m/m$。保留其余任一方时，被迹去的两个未移动坐标确定 $(x,y)$，第一列再确定 $j=k$，故同样满足式\eqref{eq:cross}。在前两方施加 Fourier 变换，后两方的坐标唯一确定原求和项，故全部振幅等模。
```

### lem:xi

```latex
\label{lem:xi}
设 $a,u,v$ 为正整数，$1\le u\le v$。若 $3\le v\le a$，或 $v=2$ 且 $a\ge4$，则在维数分别为 $u,v,v,v$ 的四个子系统上存在 $a$ 个单位向量 $\xi_0,\ldots,\xi_{a-1}$，具有以下性质：
\begin{enumerate}[label=(\roman*)]
\item 每个 $\xi_j$ 在任一单方上的约化均为归一化单位算子；
\item 混态 $a^{-1}\sum_j\proj{\xi_j}$ 在任意两方上的约化均为归一化单位算子；
\item 全部向量在同一乘积基下各坐标等模。
\end{enumerate}
取 $v$ 阶拉丁方 $L$ 和一个同阶的表 $T$，后者的值取自 $0,\ldots,a-1$，并在 $L$ 的每一行、每一列及每一固定符号类中无重复。存在这样的两表时，令
\begin{equation}\label{eq:xi}
\xi_j=\frac1{v\sqrt u}\sum_{\alpha=0}^{u-1}\sum_{x,y\in\Z_v}\omega_v^{\alpha x}\omega_a^{j(\alpha+T(x,y))}\ket{\alpha,x,y,L(x,y)},\quad 0\le j<a.
\end{equation}
记 $t_1=x,t_2=y,t_3=L(x,y)$，并记 $U$ 为 $u$ 维因子、$V_i$ 为第 $i$ 个 $v$ 维因子。任意两个 $t_i$ 唯一确定 $(x,y)$。对式\eqref{eq:xi}取偏迹，得
\begin{align*}
(\proj{\xi_j})_U
&=\frac{1}{uv^2}\sum_{\alpha,\beta,x,y}\omega_v^{(\alpha-\beta)x}
 \omega_a^{j(\alpha-\beta)}\dy\alpha\beta=\frac{I_U}{u},\\
(\proj{\xi_j})_{V_i}
&=\frac{1}{uv^2}\sum_{\alpha,x,y}\proj{t_i(x,y)}
=\frac{I_{V_i}}v.
\end{align*}
置 $M=a^{-1}\sum_j\proj{\xi_j}$。保留 $U,V_i$ 时，其余两个坐标确定 $(x,y)$；对 $j$ 求和又使 $\alpha=\beta$，故
\[
M_{UV_i}=\frac1{uv^2}\sum_{\alpha,x,y}\proj{\alpha,t_i(x,y)}
=\frac{I_{UV_i}}{uv}.
\]
若保留 $V_i,V_k$，则被迹去的第三个 $v$ 维坐标 $t_l$ 与对 $j$ 求和所得的 $T(x,y)$ 共同确定 $(x,y)$。因此
\[
M_{V_iV_k}=\frac1{v^2}\sum_{x,y}\proj{t_i(x,y),t_k(x,y)}
=\frac{I_{V_iV_k}}{v^2}.
\]
在 $V_3$ 上作 Fourier 变换后，各坐标的模为 $(uv^3)^{-1/2}$。

当 $v\ge3$ 且 $v\ne6$ 时，将两张正交拉丁方取为 $L,T$。当 $v=2$ 且 $a\ge4$ 时，取 $L(x,y)=x+y\pmod2$，$T(x,y)=2x+y$（取整数代表），四个值互不相同，因而满足所需条件。当 $v=6,a\ge7$ 时，取附录\ref{app:six-table}中的 $L,T$。

当 $v=a=6$ 时，取式\eqref{eq:six}给出的各坐标等模四体二均匀态，写为\[6^{-1/2}\sum_{\ell=0}^5\ket\ell V\ket\ell.\]由式\eqref{eq:iso-reduction}，$V\dy\ell kV^\dagger$ 在任一其余方上的约化为 $\delta_{\ell k} I_6/6$，且 $V(I_6/6)V^\dagger$ 的任意二体约化态均为最大混合态。令
\[
\xi_j=\frac1{\sqrt u}\sum_{\alpha=0}^{u-1}\ket\alpha V\ket{j+\alpha\bmod6},\quad0\le j<6.
\]
由 $\alpha\mapsto j+\alpha\bmod6$ 的单射性及式\eqref{eq:iso-reduction}，含第一方的约化态均为最大混合态。又 $\frac1{6u}\sum_{j,\alpha}\proj{j+\alpha\bmod6}=I_6/6$，故由式\eqref{eq:encoding-average}得其余三对约化态的平均亦为最大混合态。原四体态等模，故各 $\xi_j$ 等模。
```

### lem:w

```latex
\label{lem:w}
设 $a,s,t$ 为正整数，$a\ge2$，$1\le s\le t$。若
\begin{equation}\label{eq:w}
s^2+t^2-ast\le\gcd(s,t)^2,
\end{equation}
则 $W_a(s,t)$ 成立。
对 $s+t$ 归纳，交换后两个因子不影响所求性质。由 Schmidt 分解，只需在 $\C^a\otimes\C^s$ 上构造秩 $t$ 的正交投影 $P$，使 $\Tr_{\C^a}P=(t/s)I_s$；取 $P/t$ 的纯化即得所需态。因 $\gcd(s,t)^2\le s^2$，由式\eqref{eq:w}得 $t(t-as)\le0$，故 $t\le as$。当 $t=as$ 时取 $P=I_{as}$。
若 $as/2<t<as$，置 $t'=as-t$，则
\[
s^2+(t')^2-ast'=s^2+t^2-ast,\qquad \gcd(s,t')=\gcd(s,t).
\]
因 $s+t'<s+t$，对 $(s,t')$ 重新排序并应用归纳假设，得到 $W_a(s,t')$；由 Schmidt 分解即得秩 $t'$ 的投影 $P'$，满足 $\Tr_{\C^a}P'=(t'/s)I_s$。取 $P=I_{as}-P'$。故只须证明 $s\le t\le as/2$ 的情形。
当 $s\le t\le as/2$ 时，将单位区间分别等分成 $s$ 段和 $t$ 段，记第 $i$ 个粗段与第 $j$ 个细段的交长为 $p_{ij}$。以 $p_{ij}>0$ 定义二分图的边。粗段至多与 $\lceil t/s\rceil+1$ 个细段有正长交集，细段至多与两个粗段有正长交集。因 $t/s\le a/2$ 且整数 $a\ge2$，有 $\lceil t/s\rceil+1\le\lceil a/2\rceil+1\le a$；另一类顶点度数至多 $2\le a$。由二分图边着色定理，可用至多 $a$ 种颜色使相邻边异色。记颜色为 $c_{ij}$，取
\[
\psi=\sum_{p_{ij}>0}\sqrt{p_{ij}}\ket{c_{ij},i,j}.
\]
交长的行和与列和分别为 $1/s$、$1/t$，故总和为一；相邻边异色保证两方约化的非对角元均为零。因此该单位向量具有所需约化态。由归纳法即得结论。
```

### app:ten

```latex
\label{app:ten}
在 $(10,10,10,10)$ 上存在100个二均匀单位向量，满足式\eqref{eq:cross}，且在同一乘积正交规范基下各坐标等模。
具体构造及其二均匀性、交叉偏迹和等模性的验证见附录\ref{app:ten-proof}。
```

### lem:sixseven-graph

```latex
\label{lem:sixseven-graph}
设 $q\ge3$ 为整数且 $q\not\equiv2\pmod4$。则存在两个加法群 $U,V$，其阶均为 $q^2$，以及四个 $q$ 维子系统上的一组二均匀正交规范基 $\{G_{\ell}:\ell\in U\oplus V\}$。记四方为 $X_1,\ldots,X_4$。若 $\ell-\ell'\in(U\cup V)\setminus\{0\}$，则对任意 $i\in\{1,2,3,4\}$，有
\[
 \Tr_{X_i^c}\dy{G_\ell}{G_{\ell'}}=0.
\]
先设 $q$ 为素数幂，取 $t,\nu\in\F_q\setminus\{0,1\}$，并取 $\F_q$ 上的非平凡加法特征标 $\chi$。一般地，设 $\Gamma$ 为有限域上的对称零对角矩阵，可视为图的加权邻接矩阵。相应的图态由
\[
 q^{-n/2}\sum_{x\in\F_q^n}
 \chi\left(\sum_{i<j}\Gamma_{ij}x_ix_j\right)\ket{x}
\]
定义。这里取
\[
 \Gamma=\begin{pmatrix}
 0&0&1&1\\0&0&1&t\\1&1&0&0\\1&t&0&0
 \end{pmatrix},\qquad
 G_\ell=q^{-2}\sum_{x\in\F_q^4}
 \chi(x_1x_3+x_1x_4+x_2x_3+t x_2x_4+\ell\cdot x)\ket{x},
 \quad \ell\in\F_q^4.
\]
由特征标正交性，
$\langle G_{\ell'}|G_\ell\rangle=\delta_{\ell,\ell'}$。
对分割 $12\mid34$、$13\mid24$、$14\mid23$，邻接矩阵中连接两侧的子矩阵分别为
\[
 \begin{pmatrix}1&1\\1&t\end{pmatrix},\quad
 \begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
 \begin{pmatrix}0&t\\1&0\end{pmatrix}.
\]
其行列式均非零。按引理\ref{lem:wheel}中的偏迹计算，在被迹去的坐标上求特征标之和，使每个二体约化态的非对角元为零；对角元均为 $1/q^2$。所以各 $G_\ell$ 均为二均匀态。

记 $D_i(\ell,\ell')=\Tr_{X_i^c}\dy{G_\ell}{G_{\ell'}}$，其中补集在四方中取。直接展开得
\[
 \bra{x_i}D_i(\ell,\ell')\ket{y_i}
 =q^{-4}\chi(\ell_ix_i-\ell'_iy_i)
 \sum_{z\in\F_q^{\{1,2,3,4\}\setminus\{i\}}}
 \chi\left(\sum_{j\ne i}
 [(x_i-y_i)\Gamma_{ji}+\ell_j-\ell'_j]z_j\right).
\]
令 $e_i$ 为 $\F_q^4$ 的第 $i$ 个标准基向量。由特征标正交性，上式非零必须满足
\begin{equation}\label{eq:sixseven-error}
 \ell-\ell'=u e_i-v\Gamma e_i,\qquad v=x_i-y_i.
\end{equation}
记 $E_i=\langle e_i,\Gamma e_i\rangle$。对固定的 $\ell-\ell'$，式\eqref{eq:sixseven-error}中的 $v$ 唯一确定。若两个指标同时增加 $h$，上式的矩阵元乘以 $\chi(h_iv)$，即
\begin{equation}\label{eq:sixseven-shift}
 D_i(\ell+h,\ell'+h)=\chi(h_iv)D_i(\ell,\ell')
 \quad(\ell-\ell'\in E_i).
\end{equation}
若指标之差不在 $E_i$ 中，则两个交叉偏迹均为零。

在 $\F_q^4=\F_q^2\times\F_q^2$ 中，取
\[
 W=\{(x,x):x\in\F_q^2\},\qquad
 W_\nu=\{(x,\nu x):x\in\F_q^2\}.
\]
二者的交仅含零向量，且维数均为2，故 $\F_q^4=W\oplus W_\nu$。对 $E_i$ 中的非零向量 $u e_i-v\Gamma e_i$，若 $uv=0$，其前、后两个二元坐标中恰有一组非零；若 $uv\ne0$，两组分别含一个和两个非零坐标。但 $W,W_\nu$ 中的非零向量的两组坐标具有相同的非零位置。因此
\[
 W\cap E_i=W_\nu\cap E_i=\{0\}\qquad(1\le i\le4).
\]
取 $U=W,V=W_\nu$，即得所需性质。

若 $q$ 不是素数幂，将其写为互素的素数幂因子之积 $q=\prod_Q Q$。由假设，每个 $Q\ge3$，故各因子上均可作上述构造。取 $U=\prod_Q W(Q)$、$V=\prod_Q W_\nu(Q)$，并将各因子上的图态按对应方取张量积，得到所需正交规范基。若不同指标之差属于 $U$ 或 $V$，至少在一个因子上的差非零；该因子上的单方交叉偏迹为零，故合并后的单方交叉偏迹亦为零。
```

### pr:firsttwo

```latex
\label{pr:firsttwo} 对每个整数 $g\ge2$，在 $(2,2g,3g,3g,3g)$ 上存在各坐标等模的二均匀态。
令 $\zeta_g=\omega_g$，取 $(\alpha_0,\alpha_1,\alpha_2)=(0,0,1)$、$(\beta_0,\beta_1,\beta_2)=(0,1,0)$。设 $z,h\in\Z_2$，$\ell,x\in\Z_3$，$r,t\in\Z_g$，$u=z+\alpha_\ell\pmod2$（取 $0,1$）。记 $k_h(t)=(-1)^ht$、$f_h(t)=-2t^2+2k_h(t)$，令
\begin{equation}\label{eq:firsttwo}
\begin{aligned}
\Psi_g=\frac1{6g}\sum_{z,h,\ell,x,r,t}&(-1)^{\beta_\ell z+uh}\zeta_g^{k_h(t)r+f_h(t)u}\\[-1mm]
&\cdot\ket{z;h,t;r,x;r+u+t,x+\ell;r+2u+2t+h,x+2\ell}.
\end{aligned}
\end{equation}
后三方的坐标分别按模 $g$ 和模3计算。固定 $z,(h,t),(r,x),x+\ell$ 唯一确定全部指标，故 $36g^2$ 项互异，且态已归一。

记后三方的模 $g$ 坐标为 $r,d=r+u+t,e=r+2u+2t+h$。固定各对保留坐标的项数如下：
\begin{center}\begin{tabular}{ccccc}\toprule 保留方&$AB$&$AC,AD,AE$&$BC,BD,BE$&$CD,CE,DE$\\\midrule 对应项数&$9g$&$6g$&6&4\\\bottomrule\end{tabular}\end{center}
前三列分别自由选取 $(\ell,x,r)$、$(h,t,\ell)$、$(z,\ell)$，其余指标由保留坐标确定。对后三方的任意两方，模3坐标确定 $(x,\ell)$；保留 $CD$ 或 $DE$ 时，每个 $(z,h)$ 唯一确定余下指标；保留 $CE$ 时，对每个 $z$，条件 $2t+h=e-r-2u\pmod g$ 恰有两解，因为 $2t+h$ 遍历 $0,\ldots,2g-1$。故所有对角元正确。

对非对角元，令 $N=2t+h$、$N'=2t'+h'$（取标准整数代表），并记 $\gamma_h(t)=f_h(t)-k_h(t)=-N(N-1)/2$。若 $N\equiv N'\pmod g$ 而 $N\ne N'$，则 $N'=N\pm g$，从而
\begin{equation}\label{eq:gamma}
 (-1)^{h-h'}\zeta_g^{\gamma_h(t)-\gamma_{h'}(t')}=(-1)^g(-1)^{g-1}=-1.
\end{equation}
由此式、$f_0(t)=f_1(t-1)$ 及特征标正交性，附录\ref{app:firsttwo-detail}证明全部非对角元为零。因此 $\Psi_g$ 二均匀。

在 $D$ 的 $g$ 维因子及整个 $E$ 上施加 Fourier 变换。其余坐标自由遍历且唯一确定原求和项，故变换后各振幅等模。
```

### le:diff

```latex
\label{le:diff}
若 $q$ 为奇数或 $4\mid q$，$1\le a,b\le q$ 且 $q\mid ab$，则 $(a,b,q,q,q)$ 上存在各坐标等模的二均匀态。这里允许 $a=1$ 或 $b=1$。
$q=1$ 时取一维态。否则令 $R$ 为 $q$ 的各素数幂分量对应的有限域之积，$\chi$ 为各分量非平凡加性特征之积。每个分量至少有三个元素，故可取 $\kappa,\lambda=1-\kappa$ 均为单位。令 $h=\gcd(a,q)$，取 $R$ 的加法群中阶为 $h$ 的子群 $H$。取 $S$ 为 $a/h$ 个陪集的并，$T$ 在每个陪集中取 $bh/q$ 个元素（由 $q\mid ab$ 及 $\gcd(a/h,q/h)=1$，知 $bh/q$ 为整数）。于是 $|S|=a,|T|=b$，且每个 $u\in R$ 恰有 $ab/q$ 个表示 $u=s-t$，故
\[
 \sum_{s\in S}\chi(cs)\sum_{t\in T}\chi(-ct)=ab\delta_{c,0}.
\]
在 $(s,t,x,y,z)\in S\times T\times R^3$ 上取振幅
\[
 \frac1{\sqrt{abq^3}}\chi\bigl(xy+yz+zx+sx+(\kappa s+\lambda t)y+tz\bigr).
\]
记前两方为 $A,B$，后三方为 $X,Y,Z$。保留 $AB$ 时，对 $x,z$ 求和迫使 $\Delta s=\Delta t=0$。保留 $A$ 或 $B$ 与后三方之一时，对被迹去的两个 $R$ 坐标求和，得到下列必须同时为零的系数：
\[
\begin{array}{c|l|l}
 &\text{含 }A&\text{含 }B\\\hline
 X&\Delta x,\ \Delta x+\kappa\Delta s&\Delta x+\lambda\Delta t,\ \Delta x+\Delta t\\
 Y&\Delta y,\ \Delta y+\Delta s&\Delta y,\ \Delta y+\Delta t\\
 Z&\Delta z+\Delta s,\ \Delta z+\kappa\Delta s&\Delta z,\ \Delta z+\lambda\Delta t
\end{array}
\]
由 $\kappa,\lambda$ 可逆，各行均迫使保留坐标的差为零。保留 $XY,XZ,YZ$ 时，先对另一 $R$ 坐标求和，得到两个坐标之差互为相反数。若第一差值 $\delta\ne0$，对 $S,T$ 的求和分别为上式中 $c=\lambda\delta,\delta,\kappa\delta$ 的情形，均为零。因此全部非对角元为零，各对角元由等模性确定，故所得态二均匀。
```

### le:2c

```latex
\label{le:2c}
对奇数 $r\ge3$ 及 $2\le c\le r$，在 $(r,2c,2r,2r,2r)$ 上存在各坐标等模的二均匀态。特别地，$r=3,c=2$ 给出 $(3,4,6,6,6)$。
将五比特圈图态写成 $(\ket0 v_0+\ket1 v_1)/\sqrt2$，其中
\[
 v_0=\frac14\sum_{w\in\Z_2^4}(-1)^{w_1w_2+w_2w_3+w_3w_4}\ket w,\qquad v_1=Z_1Z_4v_0.
\]
令 $\tau(\theta)=\cos\theta\,v_0+\mathrm i\sin\theta\,v_1$，$\sigma=(\proj{v_0}+\proj{v_1})/2$。由圈图态的二均匀性，$\sigma$ 的任意二体约化均为最大混合态；由式\eqref{eq:encoding-block}，$v_0,v_1$ 的单体交叉偏迹为零，故 $\tau(\theta)$ 的任意单体约化亦为最大混合态。$\tau(\theta)$ 的系数为 $v_0$ 的相应系数乘 $\exp(\mathrm i(-1)^{w_1+w_4}\theta)$，故等模。又对任意 $n\ge2$，角度 $\theta_0+\pi j/n$（$j\in[n]$）对应的投影平均恰为 $\sigma$。

取 $i,x,y,z\in\Z_r$、$h\in[c]$，令
\[
 F=h(x+y)+z(x-y)+i(h-x-y+z),\quad
 \theta_{i,h}=\pi\big((i-h)/r+h/c\big).
\]
取单位向量
\[
 \Psi=(cr^4)^{-1/2}\sum_{i,h,x,y,z}\omega_r^F\ket{i,h,x,y,z}\tau(\theta_{i,h}),
\]
将四个比特依次并入 $h,x,y,z$ 所在方。所得态等模。

保留 $AB$ 时，对 $x,z$ 求和得到 $\Delta h-\Delta i=\Delta i=0$。保留 $A$ 或 $B$ 与后三方之一时，被迹去的两个 $r$ 维变量给出下列零系数条件：
\[
\begin{array}{c|l|l}
 &\text{含 }A&\text{含 }B\\\hline
 C&-\Delta i,\ \Delta x+\Delta i &\Delta h,\ \Delta x\\
 D&-\Delta i,\ -\Delta y+\Delta i &\Delta h,\ -\Delta y\\
 E&\Delta z-\Delta i,\ -\Delta z-\Delta i &\Delta h+\Delta z,\ \Delta h-\Delta z
\end{array}
\]
由于 $r$ 奇且 $0\le h<c\le r$，各行均迫使保留的原坐标之差为零。含 $A$ 时余下的一个比特约化为最大混合态；含 $B$ 而不含 $A$ 时，固定 $h$ 后对 $i$ 平均得到 $\sigma$，从而两比特约化也为最大混合态。故这七对的约化均为最大混合态。

保留 $CD,CE,DE$ 时，先对第三个 $r$ 维变量求和，分别得 $\Delta x=\Delta y=\delta$、$\Delta z=0,\Delta x=\delta$、$\Delta z=0,\Delta y=\delta$。记 $L=h-i\pmod r$，剩余相位指数依次为 $2\delta L$、$\delta(L+z)$、$\delta(L-z)$。固定 $L$ 后，$\theta_{i,h}\equiv-\pi L/r+\pi h/c\pmod\pi$，故按 $h$ 平均所得的比特约化为 $\sigma$ 的相应二体约化，与 $L$ 无关。对 $L$ 求和迫使 $\delta=0$，剩余约化亦为最大混合态。故 $\Psi$ 二均匀。
```

### lem:pinch

```latex
\label{lem:pinch}
设 $\phi$ 是 $(a,n,c,c,c)$ 上的单位向量，五方依次记为 $A,B_0,C_0,D_0,E_0$，除 $AB_0$ 外的九个二体约化态均为最大混合态。若 $B_0$ 上有至多 $s^2$ 个两两正交、和为单位算子的投影 $P_\nu$，使
\[
 \sum_\nu(I\otimes P_\nu)\rho_{AB_0}(I\otimes P_\nu)=I_{an}/(an),
\]
则当 $s\ge3$ 时，在 $(a,ns,cs,cs,cs)$ 上存在二均匀纯态。
由引理\ref{lem:g}取四体 $s$ 维二均匀态 $\chi$，四方记为 $B_1,C_1,D_1,E_1$。取 $s$ 维 Weyl 酉算子 $W_\nu$，使 $\Tr(W_\mu^\dagger W_\nu)=s\delta_{\mu\nu}$。这样的算子可取 $\ket k\mapsto\omega_s^{pk}\ket{k+q\bmod s}$（$p,q\in[s]$），共有 $s^2$ 个。由 $P_\nu$ 两两正交且和为单位算子，$\mathcal U=\sum_\nu P_\nu\otimes W_\nu$ 为作用在 $B_0,C_1$ 上的酉算子。记 $\rho=\proj\phi,\sigma=\proj\chi$，并将 $J_0,J_1$ 合为 $J$（$J=B,C,D,E$）。合并前的密度算子为
\[
 \rho'=\sum_{\nu,\mu}(P_\nu\rho P_\mu)\otimes(W_\nu\sigma W_\mu^\dagger).
\]
保留 $AB$ 时，由 $\sigma_{B_1C_1}=I_{s^2}/s^2$ 及迹正交性，有 $(W_\nu\sigma W_\mu^\dagger)_{B_1}=\delta_{\mu\nu}I_{B_1}/s$，故
\[
 \rho'_{AB}=\left[\sum_\nu(I_A\otimes P_\nu)\rho_{AB_0}(I_A\otimes P_\nu)\right]\otimes\frac{I_{B_1}}s
 =\frac{I_{AB}}{ans}.
\]
保留 $BJ$（$J=C,D,E$）时，由 $\rho_{B_0J_0}=I_{B_0J_0}/(nc)$ 及正交性，
\[
 (P_\nu\rho P_\mu)_{B_0J_0}=\frac{\delta_{\nu\mu}}{nc}(P_\nu\otimes I_{J_0}).
\]
又 $(W_\nu\sigma W_\nu^\dagger)_{B_1J_1}=I_{B_1J_1}/s^2$，故求和得 $\rho'_{BJ}=I_{BJ}/(ncs^2)$。

若两方 $T$ 不含 $B$，迹去 $B_0$ 即消去异指标项。以 $T_0,T_1$ 分别记两组中保留的因子，由 $\chi$ 的二均匀性，
\[
 \rho'_T=\sum_\nu(P_\nu\rho P_\nu)_{T_0}\otimes\frac{I_{T_1}}{\dim\mathcal H_{T_1}}=\rho_{T_0}\otimes\frac{I_{T_1}}{\dim\mathcal H_{T_1}}=\frac{I_T}{\dim\mathcal H_T}.
\]
故合并后的纯态二均匀。
```

### le:OA

```latex
\label{le:OA}
设 $g\ge a^2$，且有指标一的 $\operatorname{OA}(g^2,5,g,2)$。令 $\tau$ 是第一方维数为 $a$、后四个因子维数为 $n_1,\ldots,n_4$ 的纯态。若后四个因子的任意二体约化均为最大混合态，则 $(a,gn_1,gn_2,gn_3,gn_4)$ 上存在二均匀态。若 $\tau$ 在后四个因子的乘积基下每个坐标恰对应一个第一方计算基向量，且这 $\prod_i n_i$ 项等模，则输出可各坐标等模。
设 $\mathcal L$ 为正交阵列的行集。对 $z\in[g]$，定义酉矩阵
\[
 U_z(r,i)=a^{-1/2}\omega_a^{ri}\omega_g^{(r+ai)z},\qquad r,i\in[a].
\]
由于 $g\ge a^2$，$r+ai$ 在模 $g$ 意义下两两不同。由特征标正交性，对任意 $a$ 阶矩阵 $M$，有
\[
 \frac1g\sum_z U_z(r,i)\overline{U_z(r',i')}=\frac{\delta_{rr'}\delta_{ii'}}a,
 \qquad \frac1g\sum_z U_z M U_z^\dagger=\frac{\Tr M}{a}I_a.
\]
令
\[
 \Psi=\frac1g\sum_{(r_1,r_2,r_3,r_4,z)\in\mathcal L}
 \ket{r_1,r_2,r_3,r_4}\otimes(U_z\otimes I)\tau.
\]
记第一方为 $A$，将第 $i$ 个标签方与原因子 $J_i$ 合为 $D_i$。任取两个合并方，至少有两个标签方被迹去；因阵列任意两列确定一行，不同行的交叉项均消失。由各列对的均匀性及上式，得
\begin{align*}
 \rho_{D_iD_j}(\Psi)&=\frac{I_{g^2}}{g^2}\otimes\rho_{J_iJ_j}(\tau)=\frac{I_{D_iD_j}}{g^2n_in_j}\quad(i\ne j),\\
 \rho_{AD_i}(\Psi)&=\frac{I_g}{g}\otimes\frac1g\sum_z(U_z\otimes I)
 \rho_{AJ_i}(\tau)(U_z^\dagger\otimes I)=\frac{I_{AD_i}}{agn_i}.
\end{align*}
故 $\Psi$ 二均匀。若满足附加条件，在第三、第四标签方作 Fourier 变换。固定前两个标签及原后四方的坐标，唯一确定阵列行与原第一方的基向量。因此新振幅的模均为 $(ag^4\prod_i n_i)^{-1/2}$。
```

### aux:rank

```latex
\label{aux:rank}
设 $Q,u_1,u_2,u_3,h_1,h_2,h_3,u,v$ 为正整数，且 $u_i\mid Q$、$\gcd(u_1,u_2,u_3)=1$。若 $Q=2$ 且至少一个 $u_i=2$，另要求 $u,v\ge2$。记 $M=u_1u_2u_3$。则在
\[
(u_1h_1,u_2h_2,u_3h_3,Qu,Qv)
\]
上存在秩 $R_0=Q^2h_1h_2h_3uv/M$ 的正交投影 $P$，使 $P/R_0$ 的任意二方约化均为最大混合态。
因 $u_i\mid Q$ 且 $\gcd(u_1,u_2,u_3)=1$，对每个素数 $p$，三个指数 $\nu_p(u_i)$ 中至少一个为零，其余至多为 $\nu_p(Q)$，故 $M\mid Q^2$。若 $M=1$，取整个空间的单位投影即可。以下设 $M>1$。

当 $Q\ge3$ 时，对每个素数 $p\mid Q$，将三个指数 $\nu_p(u_i)$ 增加到不超过 $\nu_p(Q)$，使其和为 $2\nu_p(Q)$（原来的和不超过该数，而总容量为 $3\nu_p(Q)$）。由此可取 $u_i\mid U_i\mid Q$，使 $U_1U_2U_3=Q^2$。先构造 $(U_1,U_2,U_3,Q,Q)$ 上的二均匀态。若某个 $U_i=Q$，其余两者之积为 $Q$，将四体 $Q$ 维二均匀态的一方拆分即可（$Q=6$ 亦成立\cite{bose,bruzda}）。否则，令
\[
 x=Q/U_3,\quad y=Q/U_2,\quad z=Q/U_1.
\]
此时 $(U_1,U_2,U_3)=(xy,xz,yz)$，$xyz=Q$，且 $x,y,z\ge2$。若某个因子至少为3，不妨设 $z\ge3$，将四体 $xy$ 维二均匀态拆分为 $(xy,x,y,xy,xy)$，与 $(1,z,z,z,z)$ 上的四体态按对应因子取张量积。若 $x=y=z=2$，取两个六比特轮图态，分别按 $(1,1,1,2,1)$、$(1,1,1,1,2)$ 分配比特并合并对应方；任意两方在每个原态中至多占三个比特，故所得态二均匀。

由于上述态在后两方上的约化为 $I/Q^2$，相应 Schmidt 系数均为 $1/Q$。将前三方分别拆成 $u_i$ 维及 $U_i/u_i$ 维，记两组因子的基指标为 $x\in[M]$、$\ell\in[Q^2/M]$，则该态可写为
\[
 Q^{-1}\sum_{x,\ell}\ket{x,\ell}\ket{F_{x,\ell}},
\]
其中 $F_{x,\ell}$ 为正交规范向量。迹去三个 $U_i/u_i$ 维因子，得
\[
 \rho=\frac{M}{Q^2}\sum_{\ell}\proj{\gamma_\ell},\qquad
 \gamma_\ell=M^{-1/2}\sum_x\ket x\ket{F_{x,\ell}}.
\]
由 $F_{x,\ell}$ 的正交性，$\gamma_\ell$ 两两正交规范，故 $\rho$ 是秩为 $Q^2/M$ 的归一化投影。任意两个保留因子的约化由原来相应两方的最大混合约化再取偏迹得到，仍为最大混合态。按对应方与 $h_1,h_2,h_3,u,v$ 维最大混合态取张量积，得到所需秩 $R_0$ 的归一化投影。

$Q=2$ 且 $M>1$ 时，构造见附录\ref{app:rank-two}。
```

### aux:rt-nonsquare

```latex
\label{aux:rt-nonsquare}
设 $2\le s<t$，$Q$ 为奇数或四的倍数，且 $(st)^2\mid Q$。若 $st\le m\le sQ^2/t$，其中 $m$ 为整数，则在 $(m,Q,Q,sQ,tQ)$ 上存在各坐标等模二均匀纯态。
沿用 $N=Q^2/M^2$、$P=Ms^2$、$N_0=M^2-s$。若 $N_0P\le m\le NP$，写 $m=(N_0+j)P+u$，其中 $0\le j\le N-N_0-1$、$0\le u\le P$。从 $\gamma=0$ 的一个组删去 $P-u$ 个指标，利用引理\ref{lem:rt-repair}选取 $N_c$ 个修正组，再补上 $N_0-N_c+j$ 个未使用的完整组。因 $N-1\ge N_0+j$，选择可行。全部指标数为 $m$，各约化满足要求。因此存在性成立于
\begin{equation}\label{eq:p3-R.13}
 N_0P\le m\le NP=sQ^2/t.
\end{equation}

每个 $\gamma$ 的 $\nu$ 个组全取时，有 $F=\nu P=sB$ 个指标，投影和为单位矩阵的倍数。任选 $g$ 个 $\gamma$ 全取，其余采用每块至多 $s$ 个平移的 Fourier 构造，可取得
\begin{equation}\label{eq:p3-R.14}
 gF+M\le m\le gF+(Q-g)B.
\end{equation}
当 $0\le g<Q-s$ 时，$(Q-g)B\ge(s+1)B\ge F+M-1$，故相邻范围相接。取 $0\le g\le Q-s$，即得到从 $M$ 到 $(Q-s+1)F$ 的所有整数。又 $Q\ge M^2$、$F\ge P$，从而 $(Q-s)F\ge N_0P$。结合式\eqref{eq:p3-R.13}，结论成立。
```

### lem:endpoint-complement

```latex
\label{lem:endpoint-complement}
设 $\Phi$ 是 $(U,Q,Q,sQ,tQ)$ 上的二均匀纯态，$P$ 为第一方上秩为 $m$ 的正交投影，$1\le m<U$。若 $P$ 投影后的归一化态 $\Phi_P$ 二均匀，则 $I-P$ 投影后的归一化态 $\Phi_{I-P}$ 亦二均匀。
由第一方约化为 $I_U/U$，两个投影态的范数平方分别为 $m/U$ 和 $(U-m)/U$。又任意含第一方的二体约化均为最大混合态，投影并归一化后分别得到 $P/m$、$(I-P)/(U-m)$ 与另一方最大混合态的张量积。对其余任意两方 $J,K$，有
\[
 \rho_{JK}(\Phi)=\frac mU\rho_{JK}(\Phi_P)+\frac{U-m}{U}\rho_{JK}(\Phi_{I-P}).
\]
由 $\Phi,\Phi_P$ 二均匀即得 $\Phi_{I-P}$ 二均匀，其第一方维数为 $U-m$。
```

## 公式上下文

### pr:equiv

```latex


记 $\omega_n=e^{2\pi\mathrm i/n}$。

\begin{proposition}\label{pr:equiv}
设 $\Phi_1,\ldots,\Phi_R$ 为 $\mathcal H$ 中的单位向量。它们构成强度为2的 QMOA 当且仅当
\[
\frac1{\sqrt R}\sum_{i=1}^R\Phi_i
\]
为二均匀纯态。特别地，若 $\mathcal H$ 中存在二均匀纯态，则对任意正整数 $R$，均存在\[\operatorname{QMOA}(R,N;(d_1,\ldots,d_N),2).\]
\end{proposition}
```

### lem:wheel

```latex
由命题\ref{pr:equiv}，只需构造相应的二均匀态。对于五体情形，用 $A,B,C,D,E$ 表示五个子系统，记 $\rho_T(\psi)=\Tr_{T^c}(\proj\psi)$，从上下文可确定 $\psi$ 时简记为 $\rho_T$。称 $I_T/d_T$ 为 $T$ 上的最大混合态。例如，二均匀态满足 $\rho_{AB}=I_{AB}/(d_Ad_B)$。

若维数分别为 $(d_i)$ 和 $(e_i)$ 的两个纯态均为二均匀态，则将它们按对应因子取张量积，所得维数为 $(d_ie_i)$ 的纯态仍为二均匀态。

\begin{lemma}\label{lem:wheel}
设 $q\ge2$ 为整数。五顶点的圈图给出二均匀纯态，六顶点的轮图给出三均匀纯态，其中每个子系统的维数均为 $q$。两者均在计算基下各坐标等模。
\end{lemma}
\begin{proof}
对顶点集为 $V$、边集为 $E(G)$ 的图 $G$，取
\[
\psi_G=q^{-|V|/2}\sum_{x\in\Z_q^V}
```

### eq:encoding-block

```latex
设 $\Omega$ 为 $k$ 均匀态，每方维数为 $d$。将其关于第一方的 Schmidt 分解写成
\[\Omega=d^{-1/2}\sum_{i=0}^{d-1}\ket i V\ket i,\]
其中 $V$ 为从第一方到其余各方的等距映射。利用均匀性，对其余各方的子集 $T$ 有
\begin{align}
 \Tr_{T^c}(V\dy ijV^\dagger)&=\delta_{ij}I_T/d^{|T|},\quad |T|\le k-1,\label{eq:encoding-block}\\
 \Tr_{T^c}\bigl(V(I_d/d)V^\dagger\bigr)&=I_T/d^{|T|},\quad |T|\le k.\label{eq:encoding-average}
\end{align}
此处补集在其余各方中取。第一式由第一方与 $T$ 上的约化态按第一方的基分块得到，第二式由迹去第一方得到。若输入与外部系统 $K$ 有联合算子 $M=\sum_{ij}\dy ij\otimes M_{ij}$，则在 $|T|\le k-1$ 时，第一式逐项给出
\begin{equation}\label{eq:encoding-external}
 \Tr_{T^c}[(V\otimes I_K)M(V^\dagger\otimes I_K)]
 =\frac{I_T}{d^{|T|}}\otimes\Tr_{\mathrm{in}}M .
```

### eq:encoding-average

```latex
\[\Omega=d^{-1/2}\sum_{i=0}^{d-1}\ket i V\ket i,\]
其中 $V$ 为从第一方到其余各方的等距映射。利用均匀性，对其余各方的子集 $T$ 有
\begin{align}
 \Tr_{T^c}(V\dy ijV^\dagger)&=\delta_{ij}I_T/d^{|T|},\quad |T|\le k-1,\label{eq:encoding-block}\\
 \Tr_{T^c}\bigl(V(I_d/d)V^\dagger\bigr)&=I_T/d^{|T|},\quad |T|\le k.\label{eq:encoding-average}
\end{align}
此处补集在其余各方中取。第一式由第一方与 $T$ 上的约化态按第一方的基分块得到，第二式由迹去第一方得到。若输入与外部系统 $K$ 有联合算子 $M=\sum_{ij}\dy ij\otimes M_{ij}$，则在 $|T|\le k-1$ 时，第一式逐项给出
\begin{equation}\label{eq:encoding-external}
 \Tr_{T^c}[(V\otimes I_K)M(V^\dagger\otimes I_K)]
 =\frac{I_T}{d^{|T|}}\otimes\Tr_{\mathrm{in}}M .
\end{equation}
```

### eq:encoding-external

```latex
 \Tr_{T^c}(V\dy ijV^\dagger)&=\delta_{ij}I_T/d^{|T|},\quad |T|\le k-1,\label{eq:encoding-block}\\
 \Tr_{T^c}\bigl(V(I_d/d)V^\dagger\bigr)&=I_T/d^{|T|},\quad |T|\le k.\label{eq:encoding-average}
\end{align}
此处补集在其余各方中取。第一式由第一方与 $T$ 上的约化态按第一方的基分块得到，第二式由迹去第一方得到。若输入与外部系统 $K$ 有联合算子 $M=\sum_{ij}\dy ij\otimes M_{ij}$，则在 $|T|\le k-1$ 时，第一式逐项给出
\begin{equation}\label{eq:encoding-external}
 \Tr_{T^c}[(V\otimes I_K)M(V^\dagger\otimes I_K)]
 =\frac{I_T}{d^{|T|}}\otimes\Tr_{\mathrm{in}}M .
\end{equation}
$d=1$ 时取一维恒等映射，上式仍成立。

特别地，当 $\Omega$ 是四体二均匀态时，对任一输出方 $R$ 及任意 $d$ 阶矩阵 $M$，由式\eqref{eq:encoding-block}得
```

### eq:iso-reduction

```latex
\end{equation}
$d=1$ 时取一维恒等映射，上式仍成立。

特别地，当 $\Omega$ 是四体二均匀态时，对任一输出方 $R$ 及任意 $d$ 阶矩阵 $M$，由式\eqref{eq:encoding-block}得
\begin{equation}\label{eq:iso-reduction}
\Tr_{R^c}(V\dy{h}{h'}V^\dagger)=\delta_{hh'}I_R/d,
\qquad
\Tr_{R^c}(VMV^\dagger)=\frac{\Tr M}{d}I_R.
\end{equation}
式\eqref{eq:encoding-average}给出 $V(I_d/d)V^\dagger$ 的任意二体约化。上述关系亦见\cite[引理1、定理1及引理3]{antipin}。

```

### lem:combine

```latex
\Tr_{R^c}(VMV^\dagger)=\frac{\Tr M}{d}I_R.
\end{equation}
式\eqref{eq:encoding-average}给出 $V(I_d/d)V^\dagger$ 的任意二体约化。上述关系亦见\cite[引理1、定理1及引理3]{antipin}。

\begin{lemma}\label{lem:combine}
设 $G_0,\ldots,G_{a-1}$ 为四个 $m$ 维因子上的二均匀纯态。设对任一单体 $R$，均有
\begin{equation}\label{eq:cross}
\Tr_{R^c}\dy{G_j}{G_k}=\delta_{jk} I_R/m.
\end{equation}
设 $\xi_0,\ldots,\xi_{a-1}$ 为 $(e_B,e_C,e_D,e_E)$ 上的单位向量，其单体约化均为最大混合态，且 $a^{-1}\sum_j\dy{\xi_j}{\xi_j}$ 的任意二体约化均为最大混合态。则在 $(a,me_B,me_C,me_D,me_E)$ 上存在二均匀态。若两族向量各自在同一组乘积基下等模，则所得态在合并后的乘积基下也等模。这里允许某个因子的维数为 $1$。
\end{lemma}
```

### eq:cross

```latex
式\eqref{eq:encoding-average}给出 $V(I_d/d)V^\dagger$ 的任意二体约化。上述关系亦见\cite[引理1、定理1及引理3]{antipin}。

\begin{lemma}\label{lem:combine}
设 $G_0,\ldots,G_{a-1}$ 为四个 $m$ 维因子上的二均匀纯态。设对任一单体 $R$，均有
\begin{equation}\label{eq:cross}
\Tr_{R^c}\dy{G_j}{G_k}=\delta_{jk} I_R/m.
\end{equation}
设 $\xi_0,\ldots,\xi_{a-1}$ 为 $(e_B,e_C,e_D,e_E)$ 上的单位向量，其单体约化均为最大混合态，且 $a^{-1}\sum_j\dy{\xi_j}{\xi_j}$ 的任意二体约化均为最大混合态。则在 $(a,me_B,me_C,me_D,me_E)$ 上存在二均匀态。若两族向量各自在同一组乘积基下等模，则所得态在合并后的乘积基下也等模。这里允许某个因子的维数为 $1$。
\end{lemma}
\begin{proof}
将 $G_j,\xi_j$ 的对应因子 $R_1,R_2$ 合为 $R$，令
```

### eq:combine

```latex
设 $\xi_0,\ldots,\xi_{a-1}$ 为 $(e_B,e_C,e_D,e_E)$ 上的单位向量，其单体约化均为最大混合态，且 $a^{-1}\sum_j\dy{\xi_j}{\xi_j}$ 的任意二体约化均为最大混合态。则在 $(a,me_B,me_C,me_D,me_E)$ 上存在二均匀态。若两族向量各自在同一组乘积基下等模，则所得态在合并后的乘积基下也等模。这里允许某个因子的维数为 $1$。
\end{lemma}
\begin{proof}
将 $G_j,\xi_j$ 的对应因子 $R_1,R_2$ 合为 $R$，令
\begin{equation}\label{eq:combine}
\Psi=\frac1{\sqrt a}\sum_{j=0}^{a-1}\ket j_A\otimes G_j\otimes\xi_j.
\end{equation}
由式\eqref{eq:cross}，对 $R\in\{B,C,D,E\}$，有
\[
\rho_{AR}=\frac1a\sum_{j=0}^{a-1}\proj j\otimes
\frac{I_{R_1}}m\otimes(\proj{\xi_j})_{R_2}
```

### lem:g

```latex
\end{proof}


\subsection{四体二均匀态}
\begin{lemma}\label{lem:g}
设 $m\ge3$ 为整数。在 $(m,m,m,m)$ 上存在 $m$ 个满足式\eqref{eq:cross}的二均匀态，且在同一组乘积正交规范基下等模。若 $m$ 为奇数、四的倍数或 $6$，则存在 $m^2$ 个这样的态。
\end{lemma}
\begin{proof}
若 $m$ 为奇数或四的倍数，应用引理\ref{lem:sixseven-graph}，在所给的加法群 $U$ 中取遍 $m^2$ 个指标。若 $m=6$，见附录\ref{app:six-proof}。其余情形取一对 $m$ 阶正交拉丁方 $L_1,L_2$\cite{bose}，令
\[
G_j=\frac1m\sum_{x,y\in\Z_m}\omega_m^{jy}\ket{x+j,y,L_1(x,y),L_2(x,y)},\quad j\in\Z_m.
```

### lem:xi

```latex
固定 $j$ 后，任意两列遍历全部有序数对，故 $G_j$ 二均匀。保留第一方时，迹去后三方使两个求和项的 $(x,y)$ 相同；对 $y$ 求和得交叉偏迹 $\delta_{jk}I_m/m$。保留其余任一方时，被迹去的两个未移动坐标确定 $(x,y)$，第一列再确定 $j=k$，故同样满足式\eqref{eq:cross}。在前两方施加 Fourier 变换，后两方的坐标唯一确定原求和项，故全部振幅等模。
\end{proof}

\subsection{四体量子态的构造}
\begin{lemma}\label{lem:xi}
设 $a,u,v$ 为正整数，$1\le u\le v$。若 $3\le v\le a$，或 $v=2$ 且 $a\ge4$，则在维数分别为 $u,v,v,v$ 的四个子系统上存在 $a$ 个单位向量 $\xi_0,\ldots,\xi_{a-1}$，具有以下性质：
\begin{enumerate}[label=(\roman*)]
\item 每个 $\xi_j$ 在任一单方上的约化均为归一化单位算子；
\item 混态 $a^{-1}\sum_j\proj{\xi_j}$ 在任意两方上的约化均为归一化单位算子；
\item 全部向量在同一乘积基下各坐标等模。
\end{enumerate}
```

### eq:xi

```latex
\item 全部向量在同一乘积基下各坐标等模。
\end{enumerate}
\end{lemma}
\begin{proof} 取 $v$ 阶拉丁方 $L$ 和一个同阶的表 $T$，后者的值取自 $0,\ldots,a-1$，并在 $L$ 的每一行、每一列及每一固定符号类中无重复。存在这样的两表时，令
\begin{equation}\label{eq:xi}
\xi_j=\frac1{v\sqrt u}\sum_{\alpha=0}^{u-1}\sum_{x,y\in\Z_v}\omega_v^{\alpha x}\omega_a^{j(\alpha+T(x,y))}\ket{\alpha,x,y,L(x,y)},\quad 0\le j<a.
\end{equation}
记 $t_1=x,t_2=y,t_3=L(x,y)$，并记 $U$ 为 $u$ 维因子、$V_i$ 为第 $i$ 个 $v$ 维因子。任意两个 $t_i$ 唯一确定 $(x,y)$。对式\eqref{eq:xi}取偏迹，得
\begin{align*}
(\proj{\xi_j})_U
&=\frac{1}{uv^2}\sum_{\alpha,\beta,x,y}\omega_v^{(\alpha-\beta)x}
```

### lem:w

```latex


\subsection{三体量子态的构造}
记 $W_a(s,t)$ 为如下命题：存在单位向量 $\psi\in\C^a\otimes\C^s\otimes\C^t$，使后两个因子的单体约化算子分别为 $I_s/s$ 和 $I_t/t$。关于给定约化算子的秩理论，见 Li、Poon 和 Wang\cite[定理2.5]{li}；相近补投影递推见\cite{bryan,coskun}。下面给出所需存在性引理的直接构造。
\begin{lemma}\label{lem:w}
设 $a,s,t$ 为正整数，$a\ge2$，$1\le s\le t$。若
\begin{equation}\label{eq:w}
s^2+t^2-ast\le\gcd(s,t)^2,
\end{equation}
则 $W_a(s,t)$ 成立。
\end{lemma}
```

### eq:w

```latex
\subsection{三体量子态的构造}
记 $W_a(s,t)$ 为如下命题：存在单位向量 $\psi\in\C^a\otimes\C^s\otimes\C^t$，使后两个因子的单体约化算子分别为 $I_s/s$ 和 $I_t/t$。关于给定约化算子的秩理论，见 Li、Poon 和 Wang\cite[定理2.5]{li}；相近补投影递推见\cite{bryan,coskun}。下面给出所需存在性引理的直接构造。
\begin{lemma}\label{lem:w}
设 $a,s,t$ 为正整数，$a\ge2$，$1\le s\le t$。若
\begin{equation}\label{eq:w}
s^2+t^2-ast\le\gcd(s,t)^2,
\end{equation}
则 $W_a(s,t)$ 成立。
\end{lemma}
\begin{proof}
对 $s+t$ 归纳，交换后两个因子不影响所求性质。由 Schmidt 分解，只需在 $\C^a\otimes\C^s$ 上构造秩 $t$ 的正交投影 $P$，使 $\Tr_{\C^a}P=(t/s)I_s$；取 $P/t$ 的纯化即得所需态。因 $\gcd(s,t)^2\le s^2$，由式\eqref{eq:w}得 $t(t-as)\le0$，故 $t\le as$。当 $t=as$ 时取 $P=I_{as}$。
```

### app:ten

```latex
\psi=\sum_{p_{ij}>0}\sqrt{p_{ij}}\ket{c_{ij},i,j}.
\]
交长的行和与列和分别为 $1/s$、$1/t$，故总和为一；相邻边异色保证两方约化的非对角元均为零。因此该单位向量具有所需约化态。由归纳法即得结论。
\end{proof}
\begin{lemma}\label{app:ten}
在 $(10,10,10,10)$ 上存在100个二均匀单位向量，满足式\eqref{eq:cross}，且在同一乘积正交规范基下各坐标等模。
\end{lemma}
\begin{proof}
具体构造及其二均匀性、交叉偏迹和等模性的验证见附录\ref{app:ten-proof}。
\end{proof}

```

### lem:sixseven-graph

```latex
\begin{proof}
具体构造及其二均匀性、交叉偏迹和等模性的验证见附录\ref{app:ten-proof}。
\end{proof}

\begin{lemma}\label{lem:sixseven-graph}
设 $q\ge3$ 为整数且 $q\not\equiv2\pmod4$。则存在两个加法群 $U,V$，其阶均为 $q^2$，以及四个 $q$ 维子系统上的一组二均匀正交规范基 $\{G_{\ell}:\ell\in U\oplus V\}$。记四方为 $X_1,\ldots,X_4$。若 $\ell-\ell'\in(U\cup V)\setminus\{0\}$，则对任意 $i\in\{1,2,3,4\}$，有
\[
 \Tr_{X_i^c}\dy{G_\ell}{G_{\ell'}}=0.
\]
\end{lemma}
\begin{proof}
```

### eq:sixseven-error

```latex
 \chi\left(\sum_{j\ne i}
 [(x_i-y_i)\Gamma_{ji}+\ell_j-\ell'_j]z_j\right).
\]
令 $e_i$ 为 $\F_q^4$ 的第 $i$ 个标准基向量。由特征标正交性，上式非零必须满足
\begin{equation}\label{eq:sixseven-error}
 \ell-\ell'=u e_i-v\Gamma e_i,\qquad v=x_i-y_i.
\end{equation}
记 $E_i=\langle e_i,\Gamma e_i\rangle$。对固定的 $\ell-\ell'$，式\eqref{eq:sixseven-error}中的 $v$ 唯一确定。若两个指标同时增加 $h$，上式的矩阵元乘以 $\chi(h_iv)$，即
\begin{equation}\label{eq:sixseven-shift}
 D_i(\ell+h,\ell'+h)=\chi(h_iv)D_i(\ell,\ell')
 \quad(\ell-\ell'\in E_i).
```

### eq:sixseven-shift

```latex
\begin{equation}\label{eq:sixseven-error}
 \ell-\ell'=u e_i-v\Gamma e_i,\qquad v=x_i-y_i.
\end{equation}
记 $E_i=\langle e_i,\Gamma e_i\rangle$。对固定的 $\ell-\ell'$，式\eqref{eq:sixseven-error}中的 $v$ 唯一确定。若两个指标同时增加 $h$，上式的矩阵元乘以 $\chi(h_iv)$，即
\begin{equation}\label{eq:sixseven-shift}
 D_i(\ell+h,\ell'+h)=\chi(h_iv)D_i(\ell,\ell')
 \quad(\ell-\ell'\in E_i).
\end{equation}
若指标之差不在 $E_i$ 中，则两个交叉偏迹均为零。

在 $\F_q^4=\F_q^2\times\F_q^2$ 中，取
```

### sec:single

```latex
\]
四个 $Q$ 维子系统上至少存在 $K(Q)$ 个满足式\eqref{eq:cross}的等模二均匀态。事实上，若 $Q\equiv2\pmod4$ 且 $Q$ 为 $6$ 或 $10$ 的倍数，可写 $Q=Q_0v$，其中 $Q_0=6$ 或 $10$，$v$ 为奇数。将两个向量族按对应方取张量积，得到 $Q_0^2v^2=Q^2$ 个所需向量（$v=1$ 时直接取原向量族）。不同指标至少在一个因子上不同，故交叉偏迹仍为零。

\section{几类五体 QMOA 的存在性}
\subsection{参数为 \texorpdfstring{$(m,q,q,q,q)$}{(m,q,q,q,q)} 的 QMOA}\label{sec:single}
\begin{theorem}\label{th:single}
设 $q,m\ge2$ 为整数。参数为 $(m,q,q,q,q)$ 的 QMOA 存在当且仅当下列条件之一成立。条件成立时，相应二均匀态可取为等模态：
\begin{enumerate}[label=(\roman*)]
\item $q\ge3$ 且 $2\le m\le q^2$；
\item $q=2$ 且 $m=2$ 或 $4$。
\end{enumerate}
```

### th:single

```latex
四个 $Q$ 维子系统上至少存在 $K(Q)$ 个满足式\eqref{eq:cross}的等模二均匀态。事实上，若 $Q\equiv2\pmod4$ 且 $Q$ 为 $6$ 或 $10$ 的倍数，可写 $Q=Q_0v$，其中 $Q_0=6$ 或 $10$，$v$ 为奇数。将两个向量族按对应方取张量积，得到 $Q_0^2v^2=Q^2$ 个所需向量（$v=1$ 时直接取原向量族）。不同指标至少在一个因子上不同，故交叉偏迹仍为零。

\section{几类五体 QMOA 的存在性}
\subsection{参数为 \texorpdfstring{$(m,q,q,q,q)$}{(m,q,q,q,q)} 的 QMOA}\label{sec:single}
\begin{theorem}\label{th:single}
设 $q,m\ge2$ 为整数。参数为 $(m,q,q,q,q)$ 的 QMOA 存在当且仅当下列条件之一成立。条件成立时，相应二均匀态可取为等模态：
\begin{enumerate}[label=(\roman*)]
\item $q\ge3$ 且 $2\le m\le q^2$；
\item $q=2$ 且 $m=2$ 或 $4$。
\end{enumerate}
此外，当 $q\ge3$ 时，四个 $q$ 维子系统上亦存在等模二均匀纯态（对应 $m=1$）。
```

### eq:single-frame

```latex

情形 1. $q=2$。当 $m=2$ 时取引理\ref{lem:wheel}的五体圈图态；$m=4$ 时取六体轮图态并合并任意两个因子。任意两个新因子至多包含原三个因子，故所得态二均匀且等模。

情形 2. $q\ge3$。先给出构造所需的两个条件。若四个 $q$ 维方上的 $m$ 个单位向量 $G_j$ 在同一组乘积基下等模，且满足
\begin{equation}\label{eq:single-frame}
\begin{aligned}
\Tr_{R^c}\dy{G_j}{G_k}&=\delta_{jk}I_q/q &&(|R|=1),\\
\frac1m\sum_j(\proj{G_j})_T&=I_{q^2}/q^2 &&(|T|=2),
\end{aligned}
\end{equation}
令 $\psi_m=m^{-1/2}\sum_{j\in[m]}\ket j G_j$，第一方记为 $A$。对任一原来的因子 $R$ 及任意两个不同的原因子 $S,T$，由式\eqref{eq:single-frame}，
```

### th:powers

```latex
\end{proof}


\subsection{参数为 \texorpdfstring{$(q^{e_1},\ldots,q^{e_5})$}{(q 的 e1 次幂, ..., q 的 e5 次幂)} 的 QMOA}
\begin{theorem}\label{th:powers}
设 $q,e_1,\ldots,e_5$ 为整数，$q\ge2$，$1\le e_1\le\cdots\le e_5$。参数为 $(q^{e_1},\ldots,q^{e_5})$ 的 QMOA 存在的充要条件为
\[
e_4+e_5\le e_1+e_2+e_3.
\]
条件成立时，相应二均匀态可取为等模态。
\end{theorem}
```

### th:int, th:ratio

```latex
\end{proof}


\subsection{参数为 \texorpdfstring{$(a,b,q,q,q)$}{(a,b,q,q,q)} 的 QMOA}
\begin{theorem}\label{th:int}\label{th:ratio}
设 $a,b,q$ 为整数，$2\le a\le b\le q$。若下列条件之一成立：
\begin{enumerate}[label=(\alph*)]
\item $q=bt$，其中 $t$ 为整数且 $1\le t\le a$；
\item $b=2g,\ q=3g$，其中 $g\ge2$ 为整数；
\item $q\mid ab$，
\end{enumerate}
```

### pr:firsttwo

```latex

以下给出定理中用到的几个构造。


\begin{lemma}\label{pr:firsttwo} 对每个整数 $g\ge2$，在 $(2,2g,3g,3g,3g)$ 上存在各坐标等模的二均匀态。\end{lemma}
\begin{proof}
令 $\zeta_g=\omega_g$，取 $(\alpha_0,\alpha_1,\alpha_2)=(0,0,1)$、$(\beta_0,\beta_1,\beta_2)=(0,1,0)$。设 $z,h\in\Z_2$，$\ell,x\in\Z_3$，$r,t\in\Z_g$，$u=z+\alpha_\ell\pmod2$（取 $0,1$）。记 $k_h(t)=(-1)^ht$、$f_h(t)=-2t^2+2k_h(t)$，令
\begin{equation}\label{eq:firsttwo}
\begin{aligned}
\Psi_g=\frac1{6g}\sum_{z,h,\ell,x,r,t}&(-1)^{\beta_\ell z+uh}\zeta_g^{k_h(t)r+f_h(t)u}\\[-1mm]
&\cdot\ket{z;h,t;r,x;r+u+t,x+\ell;r+2u+2t+h,x+2\ell}.
```

### eq:firsttwo

```latex

\begin{lemma}\label{pr:firsttwo} 对每个整数 $g\ge2$，在 $(2,2g,3g,3g,3g)$ 上存在各坐标等模的二均匀态。\end{lemma}
\begin{proof}
令 $\zeta_g=\omega_g$，取 $(\alpha_0,\alpha_1,\alpha_2)=(0,0,1)$、$(\beta_0,\beta_1,\beta_2)=(0,1,0)$。设 $z,h\in\Z_2$，$\ell,x\in\Z_3$，$r,t\in\Z_g$，$u=z+\alpha_\ell\pmod2$（取 $0,1$）。记 $k_h(t)=(-1)^ht$、$f_h(t)=-2t^2+2k_h(t)$，令
\begin{equation}\label{eq:firsttwo}
\begin{aligned}
\Psi_g=\frac1{6g}\sum_{z,h,\ell,x,r,t}&(-1)^{\beta_\ell z+uh}\zeta_g^{k_h(t)r+f_h(t)u}\\[-1mm]
&\cdot\ket{z;h,t;r,x;r+u+t,x+\ell;r+2u+2t+h,x+2\ell}.
\end{aligned}
\end{equation}
后三方的坐标分别按模 $g$ 和模3计算。固定 $z,(h,t),(r,x),x+\ell$ 唯一确定全部指标，故 $36g^2$ 项互异，且态已归一。
```

### eq:gamma

```latex
\begin{center}\begin{tabular}{ccccc}\toprule 保留方&$AB$&$AC,AD,AE$&$BC,BD,BE$&$CD,CE,DE$\\\midrule 对应项数&$9g$&$6g$&6&4\\\bottomrule\end{tabular}\end{center}
前三列分别自由选取 $(\ell,x,r)$、$(h,t,\ell)$、$(z,\ell)$，其余指标由保留坐标确定。对后三方的任意两方，模3坐标确定 $(x,\ell)$；保留 $CD$ 或 $DE$ 时，每个 $(z,h)$ 唯一确定余下指标；保留 $CE$ 时，对每个 $z$，条件 $2t+h=e-r-2u\pmod g$ 恰有两解，因为 $2t+h$ 遍历 $0,\ldots,2g-1$。故所有对角元正确。

对非对角元，令 $N=2t+h$、$N'=2t'+h'$（取标准整数代表），并记 $\gamma_h(t)=f_h(t)-k_h(t)=-N(N-1)/2$。若 $N\equiv N'\pmod g$ 而 $N\ne N'$，则 $N'=N\pm g$，从而
\begin{equation}\label{eq:gamma}
 (-1)^{h-h'}\zeta_g^{\gamma_h(t)-\gamma_{h'}(t')}=(-1)^g(-1)^{g-1}=-1.
\end{equation}
由此式、$f_0(t)=f_1(t-1)$ 及特征标正交性，附录\ref{app:firsttwo-detail}证明全部非对角元为零。因此 $\Psi_g$ 二均匀。

在 $D$ 的 $g$ 维因子及整个 $E$ 上施加 Fourier 变换。其余坐标自由遍历且唯一确定原求和项，故变换后各振幅等模。
\end{proof}
```

### le:diff

```latex
在 $D$ 的 $g$ 维因子及整个 $E$ 上施加 Fourier 变换。其余坐标自由遍历且唯一确定原求和项，故变换后各振幅等模。
\end{proof}


\begin{lemma}\label{le:diff}
若 $q$ 为奇数或 $4\mid q$，$1\le a,b\le q$ 且 $q\mid ab$，则 $(a,b,q,q,q)$ 上存在各坐标等模的二均匀态。这里允许 $a=1$ 或 $b=1$。
\end{lemma}
\begin{proof}
$q=1$ 时取一维态。否则令 $R$ 为 $q$ 的各素数幂分量对应的有限域之积，$\chi$ 为各分量非平凡加性特征之积。每个分量至少有三个元素，故可取 $\kappa,\lambda=1-\kappa$ 均为单位。令 $h=\gcd(a,q)$，取 $R$ 的加法群中阶为 $h$ 的子群 $H$。取 $S$ 为 $a/h$ 个陪集的并，$T$ 在每个陪集中取 $bh/q$ 个元素（由 $q\mid ab$ 及 $\gcd(a/h,q/h)=1$，知 $bh/q$ 为整数）。于是 $|S|=a,|T|=b$，且每个 $u\in R$ 恰有 $ab/q$ 个表示 $u=s-t$，故
\[
 \sum_{s\in S}\chi(cs)\sum_{t\in T}\chi(-ct)=ab\delta_{c,0}.
```

### le:2c

```latex
\]
由 $\kappa,\lambda$ 可逆，各行均迫使保留坐标的差为零。保留 $XY,XZ,YZ$ 时，先对另一 $R$ 坐标求和，得到两个坐标之差互为相反数。若第一差值 $\delta\ne0$，对 $S,T$ 的求和分别为上式中 $c=\lambda\delta,\delta,\kappa\delta$ 的情形，均为零。因此全部非对角元为零，各对角元由等模性确定，故所得态二均匀。
\end{proof}

\begin{lemma}\label{le:2c}
对奇数 $r\ge3$ 及 $2\le c\le r$，在 $(r,2c,2r,2r,2r)$ 上存在各坐标等模的二均匀态。特别地，$r=3,c=2$ 给出 $(3,4,6,6,6)$。
\end{lemma}
\begin{proof}
将五比特圈图态写成 $(\ket0 v_0+\ket1 v_1)/\sqrt2$，其中
\[
 v_0=\frac14\sum_{w\in\Z_2^4}(-1)^{w_1w_2+w_2w_3+w_3w_4}\ket w,\qquad v_1=Z_1Z_4v_0.
```

### th:sync

```latex
保留 $CD,CE,DE$ 时，先对第三个 $r$ 维变量求和，分别得 $\Delta x=\Delta y=\delta$、$\Delta z=0,\Delta x=\delta$、$\Delta z=0,\Delta y=\delta$。记 $L=h-i\pmod r$，剩余相位指数依次为 $2\delta L$、$\delta(L+z)$、$\delta(L-z)$。固定 $L$ 后，$\theta_{i,h}\equiv-\pi L/r+\pi h/c\pmod\pi$，故按 $h$ 平均所得的比特约化为 $\sigma$ 的相应二体约化，与 $L$ 无关。对 $L$ 求和迫使 $\delta=0$，剩余约化亦为最大混合态。故 $\Psi$ 二均匀。
\end{proof}

\subsection{利用等距映射的构造}
\begin{theorem}\label{th:sync}
设 $a,b,q$ 为整数，$2\le a\le b\le q$，并令 $g=\gcd(b,q)$。若
\[
b^2+q^2-abq\le g^2,
\]
则对每个正整数 $h$，存在参数为 $(a,ahb,ahq,ahq,ahq)$ 的 QMOA。
\end{theorem}
```

### lem:pinch

```latex
故 $\Psi$ 是 $(a,ab_0,aq_0,aq_0,aq_0)$ 上的二均匀态。
\end{proof}
等距映射构造参见文献\cite{antipin}。定理\ref{th:sync}将后四列水平数同时乘以 $ah$（$h\ge1$），不要求存在五列正交阵列；另见定理\ref{pr:large}。

\begin{lemma}\label{lem:pinch}
设 $\phi$ 是 $(a,n,c,c,c)$ 上的单位向量，五方依次记为 $A,B_0,C_0,D_0,E_0$，除 $AB_0$ 外的九个二体约化态均为最大混合态。若 $B_0$ 上有至多 $s^2$ 个两两正交、和为单位算子的投影 $P_\nu$，使
\[
 \sum_\nu(I\otimes P_\nu)\rho_{AB_0}(I\otimes P_\nu)=I_{an}/(an),
\]
则当 $s\ge3$ 时，在 $(a,ns,cs,cs,cs)$ 上存在二均匀纯态。
\end{lemma}
```

### th:two-complete

```latex
 \rho'_T=\sum_\nu(P_\nu\rho P_\nu)_{T_0}\otimes\frac{I_{T_1}}{\dim\mathcal H_{T_1}}=\rho_{T_0}\otimes\frac{I_{T_1}}{\dim\mathcal H_{T_1}}=\frac{I_T}{\dim\mathcal H_T}.
\]
故合并后的纯态二均匀。
\end{proof}
\begin{theorem}\label{th:two-complete}
设 $n,s$ 为整数，$n\ge2$，$s\ge2$。则存在参数为
\[
 (2,ns,(n+1)s,(n+1)s,(n+1)s)
\]
的 QMOA。
\end{theorem}
```

### th:gcd

```latex
\end{proof}
另由定理\ref{th:single}及定理\ref{th:int}\,(a)，$q=b$ 或 $q=2b$ 时 $(2,b,q,q,q)$ 的 QMOA 已存在，不另列定理。
\section{利用张量积和正交投影的构造}
\subsection{后四列水平数具有公因子的 QMOA}
\begin{theorem}\label{th:gcd}
设以下参数均为正整数，且 $g\ge3$。下列两类 QMOA 均存在，且相应二均匀态可取为等模态。
\begin{enumerate}[label=(\alph*)]
\item 在 $(h,gu,gv,gv,gv)$ 上，要求 $1\le u\le v$、$v\ge2$，且满足
\[
\begin{cases}
h\ge v,&v\ge3,\\
```

### pr:large

```latex
\]
其余九对约化仍为最大混合态。取 $P_b=\proj b$，由 $a\le g^2$ 及引理\ref{lem:pinch}（取 $s=g,n=a,c=v$），得所需二均匀态。该构造使用等模四体态、计算基投影及带相位的置换矩阵，故保持等模性。
\end{proof}

\begin{theorem}\label{pr:large}
设 $a,b,q$ 为整数，$2\le a\le b\le q$。令
\[
g=\gcd(b,q),\quad u=b/g,\quad v=q/g.
\]
若 $v=1$ 或 $2$，则存在参数为 $(a,b,q,q,q)$ 的 QMOA。若 $v\ge3$ 且下列三个条件同时成立，结论仍然成立：
\begin{enumerate}[label=(\roman*)]
```

### th:product

```latex
\end{proof}
当 $a=2$、$v\ge3$ 时，由条件 (i) 及 $\gcd(u,v)=1$ 得 $v=u+1$，而 $g\ge4$，所以也可由定理\ref{th:two-complete}得到结论。

\subsection{利用张量积与正交阵列的构造}
\begin{theorem}\label{th:product}
设 $Q,x,y,z,m$ 为正整数，$Q\ge3$，$1\le x\le y\le z$，$m\ge2$。若 $z^2\le m\le K(Q)$，则存在参数为
\[
(m,Qx,Qy,Qz,Qxyz)
\]
的 QMOA，且相应二均匀态可取为等模态。
必要条件为 $z^2\le m\le Q^2$。当 $K(Q)=Q^2$ 时，该条件也是充分条件。
```

### le:OA

```latex
\]
故由引理\ref{lem:combine}及式\eqref{eq:combine}，得到所需等模二均匀态。
\end{proof}

\begin{lemma}\label{le:OA}
设 $g\ge a^2$，且有指标一的 $\operatorname{OA}(g^2,5,g,2)$。令 $\tau$ 是第一方维数为 $a$、后四个因子维数为 $n_1,\ldots,n_4$ 的纯态。若后四个因子的任意二体约化均为最大混合态，则 $(a,gn_1,gn_2,gn_3,gn_4)$ 上存在二均匀态。若 $\tau$ 在后四个因子的乘积基下每个坐标恰对应一个第一方计算基向量，且这 $\prod_i n_i$ 项等模，则输出可各坐标等模。
\end{lemma}
\begin{proof}
设 $\mathcal L$ 为正交阵列的行集。对 $z\in[g]$，定义酉矩阵
\[
 U_z(r,i)=a^{-1/2}\omega_a^{ri}\omega_g^{(r+ai)z},\qquad r,i\in[a].
```

### cor:oa-product

```latex
\end{align*}
故 $\Psi$ 二均匀。若满足附加条件，在第三、第四标签方作 Fourier 变换。固定前两个标签及原后四方的坐标，唯一确定阵列行与原第一方的基向量。因此新振幅的模均为 $(ag^4\prod_i n_i)^{-1/2}$。
\end{proof}

\begin{corollary}\label{cor:oa-product}
设 $u,x,y,g\ge1$、$a\ge2$ 均为整数。若满足下列条件之一，则存在参数为 $(a,g,ug,uxg,u^2yg)$ 的 QMOA，且相应二均匀态可取为等模态：
\begin{enumerate}[label=(\roman*)]
\item $u^2xy\le a$、$g\ge a^2$，且存在指标一的 $\operatorname{OA}(g^2,5,g,2)$；
\item $y=xh^2$、$h\mid g$（$h\ge1$ 为整数），$Q_0=g/h\ge3$，且 $u^2xy\le a\le K(Q_0)$。
\end{enumerate}
必要条件为 $a\ge u^2xy$。因而，在 $g\ge a^2$ 且所需正交阵列存在时，此条件也是充分条件。
```

### th:aux

```latex
\]
将其三个因子分别与上述态的第一、第四、第五方合并，所得维数为 $(u^2xy,1,u,ux,u^2y)$。后四方任意两方约化仍为最大混合态，且固定后四方的坐标唯一确定第一方的基向量，非零振幅等模。将第一方嵌入 $a$ 维空间，再用引理\ref{le:OA}得结论。
\end{proof}

\begin{theorem}\label{th:aux}
设 $Q\ge3$、$a\ge2$、$h\ge1$、$2\le t,u\le ah$ 均为整数。令 $s=a^2h$、$S=tsu$，并设 $m\ge2$ 为整数。若
\[
 a^3h^2\le m\le aK(Q),\qquad a\mid m,
\]
则存在参数为 $(m,aQt,Qs,Qu,QS)$ 的 QMOA，且相应二均匀态可取为等模态。
当 $K(Q)=Q^2$ 且 $a\mid m$ 时，上述两个界为充要条件。
```

### th:rt

```latex
\]
（$s=a^2h$）。故仅有相等的对角元，$C'E'$ 约化亦为最大混合态。至此全部二体约化均已验证。
\end{proof}

\begin{theorem}\label{th:rt}
设 $Q,s,t,m$ 为正整数，$2\le s\le t$。参数为 $(m,Q,Q,sQ,tQ)$ 的 QMOA 存在的必要条件为
\[
st\le m\le\frac{sQ^2}{t}.
\]
当 $Q$ 为奇数或四的倍数且 $(st)^2\mid Q$ 时，上述条件也是充分条件。若 $t=sh^2$、$h\mid Q$（$h$ 为正整数）、$Q_0=Q/h\ge3$，则 $st\le m\le K(Q_0)$ 为充分条件；当 $K(Q_0)=Q_0^2$ 时，上述必要条件也是充分条件。
在这些充分条件下，相应二均匀态可取为等模态。
```

### aux:rank

```latex
则逐素数应用 Feng 等\cite[作者版定理16、17及推论18]{feng}也可得到二均匀纯态。事实上，这两式等价于每个素数分量中最大的两个指数之和不超过其余指数之和。该分量的非平凡因子数为四或五，故 $p>10$ 满足相应的素数下界。各分量所得纯态均等模，按对应因子取张量积即得所需纯态。


\subsection{利用正交投影的构造}
\begin{auxlemma}\label{aux:rank}
设 $Q,u_1,u_2,u_3,h_1,h_2,h_3,u,v$ 为正整数，且 $u_i\mid Q$、$\gcd(u_1,u_2,u_3)=1$。若 $Q=2$ 且至少一个 $u_i=2$，另要求 $u,v\ge2$。记 $M=u_1u_2u_3$。则在
\[
(u_1h_1,u_2h_2,u_3h_3,Qu,Qv)
\]
上存在秩 $R_0=Q^2h_1h_2h_3uv/M$ 的正交投影 $P$，使 $P/R_0$ 的任意二方约化均为最大混合态。
\end{auxlemma}
```

### th:commongcd

```latex

$Q=2$ 且 $M>1$ 时，构造见附录\ref{app:rank-two}。
\end{proof}

\begin{theorem}\label{th:commongcd}
设 $a,b,c,d,e$ 为整数，$2\le a\le b\le c<d\le e$。记
\[
N=abcde,\qquad L=\gcd(d,e),
\]
并记
\[
```

### cor:common

```latex
若 $a,b,c$ 均整除 $d,e$，则 $G=abc$。由 $abc\ge de$ 得 $N\le G^2$。
\end{proof}
例如 $(6t,9t,10t,15t,15t)$，其中 $t\ge20$。此时 $s=t$、$Q=15$、$(u_1,u_2,u_3)=(3,3,5)$，余因子为 $(2,3,2,1,1)$。取出 $(2,2,3)$ 后，投影的秩由 $60$ 降为 $20\le s$，由条件 (b) 得存在性。取 $t=20$ 得 $(120,180,200,300,300)$。

\begin{corollary}\label{cor:common}
设 $Q,s,t$ 为正整数，$Q\ge2$，$1\le s\le t$。参数为 $(Q,Q,Q,Qs,Qt)$ 的 QMOA 存在的充要条件为 $st\le Q$。
\end{corollary}
\begin{proof}
必要性由保留最后两方的 Schmidt 秩界得到。若 $s=1$，将 $Qt$ 置于第一方，由 $t\le Q$ 知 $Qt\le Q^2$（$Q=2$ 时 $Qt\in\{2,4\}$），应用定理\ref{th:single}即可。若 $s\ge2$，前三个维数 $Q$ 均整除 $Qs,Qt$，且 $Q^3\ge Q^2st$，由定理\ref{th:commongcd}得结论。
\end{proof}
\subsection{参数为 \texorpdfstring{$(m,Q,Q,sQ,tQ)$}{(m,Q,Q,sQ,tQ)} 的进一步存在性结果}
```

### th:endpoint-upper

```latex
\begin{proof}
必要性由保留最后两方的 Schmidt 秩界得到。若 $s=1$，将 $Qt$ 置于第一方，由 $t\le Q$ 知 $Qt\le Q^2$（$Q=2$ 时 $Qt\in\{2,4\}$），应用定理\ref{th:single}即可。若 $s\ge2$，前三个维数 $Q$ 均整除 $Qs,Qt$，且 $Q^3\ge Q^2st$，由定理\ref{th:commongcd}得结论。
\end{proof}
\subsection{参数为 \texorpdfstring{$(m,Q,Q,sQ,tQ)$}{(m,Q,Q,sQ,tQ)} 的进一步存在性结果}
\begin{theorem}\label{th:endpoint-upper}
设 $Q,d,s,t$ 为正整数，$d\mid Q$，$s\ge2$，$2\le t\le d$。令 $u=Q/d$，若 $u$ 为奇数或四的倍数，取 $(b,L)=(1,u^2)$；若 $u=2v$ 且 $v$ 为奇数，取 $(b,L)=(2,2v^2)$。设非负整数 $h,c$ 满足 $h+c\le L$，并满足：
\begin{enumerate}[label=(\roman*)]
\item 若 $h>0$，则 $s^2\le dt$；
\item 若 $c>0$，则 $c\ge s$，且有整数 $1\le r<s$ 使 $rs\le dt$。
\end{enumerate}
若 $m=bd(sh+rc)>0$（$c=0$ 时令 $rc=0$），则存在参数为 $(m,Q,Q,sQ,tQ)$ 的 QMOA，且相应二均匀态可取为等模态。
```

### th:endpoint-multiple

```latex
\begin{proof}
见附录\ref{app:endpoint-details}。
\end{proof}

\begin{theorem}\label{th:endpoint-multiple}
设 $Q,t$ 为正整数，$2\le t\le Q$，$t\mid Q$，且 $Q/t\equiv2\pmod4$。若 $m$ 为 $2t$ 的正整数倍，且
\[
2t\le m\le 2Q^2/t,
\]
则存在参数为 $(m,Q,Q,2Q,tQ)$ 的 QMOA，且相应二均匀态可取为等模态。对每个这样的 $m$，可选择一个五方维数分别为 $(2Q^2/t,Q,Q,2Q,tQ)$ 的二均匀纯态和第一方上的秩 $m$ 正交投影，使投影后归一化的纯态仍二均匀。这里的纯态可随 $m$ 的选取而改变。
\end{theorem}
```

### cor:smallQ

```latex
\begin{proof}
详见附录\ref{app:endpoint-details}。
\end{proof}

\begin{corollary}\label{cor:smallQ}
对于下表中每组 $(m,Q)$，均存在参数为 $(m,Q,Q,2Q,3Q)$ 的 QMOA。除 $Q=18,m=9$ 外，下表各参数的相应二均匀态可取为等模态。
\begin{center}
\begin{tabular}{clc}
\toprule
$Q$ & 第一列的水平数 $m$ & 参数个数 \\
\midrule
```

### sec:special-dims

```latex
\begin{proof}
除 $(m,Q)=(9,18)$ 外，其余各参数由附录\ref{app:endpoint-details}中的构造得到。对于 $(9,18,18,36,54)$，前三个维数均整除后两个，且 $9\cdot18^2\ge36\cdot54$，由定理\ref{th:commongcd}得结论。
\end{proof}

\section{特殊参数及其他存在性结果}\label{sec:special-dims}
\subsection{特殊参数}
\begin{theorem}\label{th:cases}
下列参数的 QMOA 均存在：
\[
(2,3,4,4,4),\quad (3,6,8,8,8),\quad (2,3,3,3,6),\quad (2,8,9,12,12).
\]
```

### th:cases

```latex
\end{proof}

\section{特殊参数及其他存在性结果}\label{sec:special-dims}
\subsection{特殊参数}
\begin{theorem}\label{th:cases}
下列参数的 QMOA 均存在：
\[
(2,3,4,4,4),\quad (3,6,8,8,8),\quad (2,3,3,3,6),\quad (2,8,9,12,12).
\]
\end{theorem}
\begin{proof}
```

### eq:23444-row

```latex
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
```

### app:33444

```latex
\]
按 $A=A_2$、$B=B_2B_4$、$D=D_4D_3$、$E=E_4E_3$ 合并因子，即得到所需维数。九个酉算子的具体选取及 $\psi$ 的二均匀性验证见附录\ref{app:2891212-detail}。
\end{proof}

\subsection{参数为 \texorpdfstring{$(3,3,4,4,4)$}{(3,3,4,4,4)} 的 QMOA}\label{app:33444}
\begin{theorem}\label{pr:33444}
存在参数为 $(3,3,4,4,4)$ 的 QMOA。
\end{theorem}
\begin{proof}
(1) 约化态方程。令 $\Psi(x)$（$x\in\mathbb R^9$）为附录\ref{app:33444-polys}给出的五体向量，其各振幅是 $x$ 的线性函数（系数可为复数）。对任意两方 $P$，将其基坐标按字典序合并为 $k\in[d_P]$，记余下三方的坐标为 $t$。置 $A_{P;t,k}(x)=4\Psi_{t,k}(x)$，并定义
\[
```

### pr:33444

```latex
按 $A=A_2$、$B=B_2B_4$、$D=D_4D_3$、$E=E_4E_3$ 合并因子，即得到所需维数。九个酉算子的具体选取及 $\psi$ 的二均匀性验证见附录\ref{app:2891212-detail}。
\end{proof}

\subsection{参数为 \texorpdfstring{$(3,3,4,4,4)$}{(3,3,4,4,4)} 的 QMOA}\label{app:33444}
\begin{theorem}\label{pr:33444}
存在参数为 $(3,3,4,4,4)$ 的 QMOA。
\end{theorem}
\begin{proof}
(1) 约化态方程。令 $\Psi(x)$（$x\in\mathbb R^9$）为附录\ref{app:33444-polys}给出的五体向量，其各振幅是 $x$ 的线性函数（系数可为复数）。对任意两方 $P$，将其基坐标按字典序合并为 $k\in[d_P]$，记余下三方的坐标为 $t$。置 $A_{P;t,k}(x)=4\Psi_{t,k}(x)$，并定义
\[
 B_{P;kl}(x)=d_P\sum_t A_{P;t,k}(x)\overline{A_{P;t,l}(x)}-16\delta_{kl}.
```

### cor:tensor-special

```latex
由 Banach 不动点定理，$\mathcal N$ 在 $\mathcal C$ 中有唯一不动点。因 $L$ 可逆，该点满足 $G(x)=0$。由 (1)，$\Psi(x)$ 为所需二均匀态。
\end{proof}


\begin{corollary}\label{cor:tensor-special}
设 $s,m$ 为正整数。若 $s\ge3$、$1\le m\le s^2$，或 $s=2$、$m\in\{2,4\}$，则下列两类参数的 QMOA 均存在：
\[
(2s,2gs,3gm,3gs,3gs)\quad(g\ge2),\qquad
(2s,3s,4m,4s,4s).
\]
\end{corollary}
```

### th:289s

```latex
\end{proof}
例如第二类取 $s=3,m=1,2$，重排因子后分别得到 $(4,6,9,12,12)$、$(6,8,9,12,12)$。

\subsection{第一列水平数为2的两类 QMOA}
\begin{theorem}\label{th:289s}
设 $s\ge1$ 为整数，则存在参数为 $(2,8s,9s,12s,12s)$ 的 QMOA。
\end{theorem}
\begin{proof}
$s=1$ 时由定理\ref{th:cases}得结论。设 $s\ge2$。由定理\ref{th:single}，取四体 $2s$ 维二均匀态 $\Omega$。将其中一方分为维数分别为 $2,s$ 的 $A,C_0$ 两个因子，其余三方记为 $B_0,D_0,E_0$。

沿用附录\ref{app:2891212-detail}中的酉矩阵 $P_{g_i},U_i$（$i\in[9]$），定义
```

### eq:nine-bells

```latex
\[
 \beta_i=(I_2\otimes U_i)(\ket{00}+\ket{11})/\sqrt2.
\]
由式\eqref{eq:abcqq-twirl}及同组向量的正交性，有
\begin{equation}\label{eq:nine-bells}
 \frac19\sum_{i=0}^{8}\proj{\beta_i}=\frac14 I_4,
 \qquad \langle\beta_j|\beta_i\rangle=0
 \quad(i\ne j,\ g_i=g_j).
\end{equation}
每个 $\beta_i$ 的两个单体约化均为 $I_2/2$。另取两个三维子系统上的最大纠缠正交规范基 $\{\Gamma_i:i\in[9]\}$，例如
\[
```

### eq:289s-state

```latex
 \Gamma_{3u+v}=\frac1{\sqrt3}\sum_{x\in\Z_3}\omega_3^{vx}\ket{x,x+u},
 \qquad u,v\in[3].
\]
令 $\Omega_i=P_{g_i}^{(A)}\Omega$，其中上标表示算子仅作用于 $A$。构造
\begin{equation}\label{eq:289s-state}
 \Psi_s=\frac13\sum_{i=0}^8
 \Omega_i\otimes(\beta_i)_{B_1D_1}\otimes(\beta_i)_{B_2E_2}
 \otimes\ket i_{C_9}\otimes(\Gamma_i)_{D_3E_3}.
\end{equation}
合并 $B=B_0B_1B_2$、$C=C_0C_9$、$D=D_0D_1D_3$、$E=E_0E_2E_3$，所得五方的维数分别为 $2,8s,9s,12s,12s$。由 $C_9$ 上基向量的正交性，$\Psi_s$ 归一化。

```

### th:266s

```latex

故 $\Psi_s$ 为二均匀态。由命题\ref{pr:equiv}得结论。
\end{proof}

\begin{theorem}\label{th:266s}
设 $s\ge2$ 为整数，则存在参数为 $(2,6s,6s,8s,9s)$ 的 QMOA。
\end{theorem}
\begin{proof}
先构造维数为 $(2,s,s,2s,s)$ 的二均匀态 $\eta$，五方依次记为 $A,B_0,C_0,D_0,E_0$。当 $s=2$ 时，由引理\ref{lem:wheel}中的六体二维三均匀态合并两方得到；当 $s=3$ 时，由定理\ref{th:cases}中的 $(2,3,3,3,6)$ 重排因子得到。

设 $s\ge4$。由定理\ref{th:single}，取 $B_0,C_0,D',E_0$ 上的四体 $s$ 维二均匀态
```

### eq:266s-complement

```latex
\]
故 $\eta$ 为所需二均匀态。

以上三种情形中，$d_{AB_0E_0}=d_{C_0D_0}=2s^2$，$d_{AC_0E_0}=d_{B_0D_0}=2s^2$。由纯态在互补两组子系统上的约化态具有相同的非零特征值，得
\begin{equation}\label{eq:266s-complement}
 \rho_{AB_0E_0}(\eta)=\mu_{AB_0E_0},\qquad
 \rho_{AC_0E_0}(\eta)=\mu_{AC_0E_0}.
\end{equation}

沿用定理\ref{th:289s}证明中的 $\beta_i,\Gamma_i,P_{g_i}$，令 $\eta_i=P_{g_i}^{(A)}\eta$，构造
\begin{equation}\label{eq:266s-state}
```

### eq:266s-state

```latex
 \rho_{AC_0E_0}(\eta)=\mu_{AC_0E_0}.
\end{equation}

沿用定理\ref{th:289s}证明中的 $\beta_i,\Gamma_i,P_{g_i}$，令 $\eta_i=P_{g_i}^{(A)}\eta$，构造
\begin{equation}\label{eq:266s-state}
 \Theta_s=\frac13\sum_{i=0}^8 \eta_i\otimes
 (\beta_i)_{B_1D_1}\otimes(\beta_i)_{C_1D_2}
 \otimes(\Gamma_i)_{B_3C_3}\otimes\ket i_{E_9}.
\end{equation}
合并 $B=B_0B_1B_3$、$C=C_0C_1C_3$、$D=D_0D_1D_2$、$E=E_0E_9$，即得维数为 $(2,6s,6s,8s,9s)$ 的单位向量 $\Theta_s$。

```

### sec:adjacent

```latex

故 $\Theta_s$ 为二均匀态，由命题\ref{pr:equiv}得结论。
\end{proof}

\subsection{参数为 \texorpdfstring{$(2,q-1,q,q,q)$}{(2,q-1,q,q,q)} 的 QMOA}\label{sec:adjacent}
\begin{theorem}\label{th:adjacent}
设 $q\ge4$ 为整数。若下列四个条件之一成立，则存在参数为 $(2,q-1,q,q,q)$ 的 QMOA：
\begin{enumerate}
\item $q\in\{4,27,33\}$；
\item $4\mid q$ 且 $q\ge12$；
\item $q\ge39$ 为奇合数且 $q\ne49$；
```

### th:adjacent

```latex
故 $\Theta_s$ 为二均匀态，由命题\ref{pr:equiv}得结论。
\end{proof}

\subsection{参数为 \texorpdfstring{$(2,q-1,q,q,q)$}{(2,q-1,q,q,q)} 的 QMOA}\label{sec:adjacent}
\begin{theorem}\label{th:adjacent}
设 $q\ge4$ 为整数。若下列四个条件之一成立，则存在参数为 $(2,q-1,q,q,q)$ 的 QMOA：
\begin{enumerate}
\item $q\in\{4,27,33\}$；
\item $4\mid q$ 且 $q\ge12$；
\item $q\ge39$ 为奇合数且 $q\ne49$；
\item $q=hm$，其中 $h,m$ 为正整数，$h$ 为偶数、$m\ge3$ 为奇数，且存在三张两两正交的 $h$ 阶拉丁方。
```

### eq:adj-pair

```latex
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

```

### th:sixdual

```latex
最后设 $q\ge39$ 为奇合数且 $q\ne49$。有至少三个奇素因子（按重数计）时，已由上述配对构造证明。否则写 $q=pr$，其中 $3\le p\le r$ 为奇素数。当 $p=3$ 时 $r\ge13$；当 $p\ge5$ 时 $r\ge11$。取 $h=r,m=p$，均可应用附录\ref{app:adj-odd}。因此四种条件下的结论均成立。
\end{proof}

\section{六体 QMOA 的存在性}
\begin{theorem}\label{th:sixdual}
设 $q,a,b,R$ 为整数，$q,a,b\ge2$、$R\ge1$。关于
\[
 \operatorname{QMOA}(R,6;(a,b,q,q,q,q),2)
\]
的存在性，有下列结论：
\begin{enumerate}[label=(\roman*)]
```

### eq:six-special

```latex
 g=(0,0,0,1),\qquad h=(0,1,\delta,0),\qquad
 L=W\cup(g+W).
\]
由于 $g\notin W$，有 $|L|=2q^2$。从 $L$ 中任取 $b$ 个互异指标 $\ell_j$（$j\in[b]$）。当 $\ell\in W$ 时取 $\eta_\ell=1$，当 $\ell\in g+W$ 时取 $\eta_\ell=-1$。构造
\begin{equation}\label{eq:six-special}
 \Psi=\frac1{\sqrt{2b}}\sum_{j\in[b]}
 \left(\ket{0,j}G_{\ell_j}+\eta_{\ell_j}\ket{1,j}G_{\ell_j+h}\right).
\end{equation}
该态归一化。用 $(\ell_3-\ell_1,\ell_4-\ell_2)$ 表示模 $W$ 的陪集，则 $L$ 的陪集指标为 $(0,0),(0,1)$，$L+h$ 的陪集指标为 $(\delta,-1),(\delta,0)$。两组不交，故式\eqref{eq:six-special}中的 $2b$ 个图态两两正交，从而 $\rho_{AB}=I_{AB}/(2b)$。

因为 $h$ 的前、后两个二元坐标各含一个非零坐标，故 $h\notin E_s$（见引理\ref{lem:sixseven-graph}中对 $E_s$ 的说明）。因此 $D_s(\ell_j,\ell_j+h)=0$，而每个图态的单方约化态为 $I_{X_s}/q$，于是 $\rho_{AX_s}=I_{AX_s}/(2q)$。又由图态的二均匀性，迹去 $AB$ 后得 $\rho_{X_sX_t}=I_{X_sX_t}/q^2$（$s\ne t$）。
```

### eq:six-cancel

```latex

因为 $h$ 的前、后两个二元坐标各含一个非零坐标，故 $h\notin E_s$（见引理\ref{lem:sixseven-graph}中对 $E_s$ 的说明）。因此 $D_s(\ell_j,\ell_j+h)=0$，而每个图态的单方约化态为 $I_{X_s}/q$，于是 $\rho_{AX_s}=I_{AX_s}/(2q)$。又由图态的二均匀性，迹去 $AB$ 后得 $\rho_{X_sX_t}=I_{X_sX_t}/q^2$（$s\ne t$）。

下面计算 $\rho_{BX_s}$。在 $B$ 的计算基下，其第 $(j,k)$ 个矩阵块为
\begin{equation}\label{eq:six-cancel}
 \frac1{2b}\left[D_s(\ell_j,\ell_k)+
 \eta_{\ell_j}\overline{\eta_{\ell_k}}D_s(\ell_j+h,\ell_k+h)\right].
\end{equation}
当 $j=k$ 时，该块为 $I_{X_s}/(bq)$。当 $j\ne k$ 且两个指标属于同一陪集时，由 $W\cap E_s=\{0\}$，该块为零。对于不同陪集中的两个指标，交换 $j,k$ 后可设其差为 $(a_0,b_0,a_0,b_0+1)\in g+W$。将此向量与式\eqref{eq:sixseven-error}比较，得到交叉偏迹可能非零的全部情形：
\[
\begin{array}{c|c|c|c|c}
```

### th:seven

```latex

Chen 等\cite[定理4(ii)、推论3]{chen2026}在存在 $\operatorname{OA}(q^2,5,q,2)$ 的前提下，由 $ab\mid q$ 得到相应的六体二均匀态。该条件所覆盖的参数满足 $ab\le q^2$。此外，合并七体 $q$ 维三均匀态的两个子系统，可得 $(q^2,q,q,q,q,q)$ 上的二均匀态，相关七体构造见文献\cite{shiame2026}。这些已知参数不另计为本文的新结果。

\section{七体 QMOA 的存在性}
\begin{theorem}\label{th:seven}
设 $q,d,m,R$ 为整数，$q\ge3$、$q\not\equiv2\pmod4$、$2\le d\le q$、$m\ge2$ 且 $R\ge1$。则
\[
 \operatorname{QMOA}(R,7;(m,d,d,q,q,q,q),2)
\]
存在的充要条件为 $2\le m\le d^2q^2$。
\end{theorem}
```

### eq:seven-phi

```latex
\]
将 $\beta_{r,t}$ 编号为 $\beta_{rd+t}$。由特征标正交性，这些向量构成正交规范基，且各向量的两个单体约化均为 $I_d/d$。

对于 $\ell\in[d^2]$、$v\in V$，定义
\begin{equation}\label{eq:seven-phi}
 \phi_{\ell,v}=\frac1d\sum_{j\in[d^2]}\omega_{d^2}^{\ell j}
 \beta_j\otimes G_{a_j+v}.
\end{equation}
记 $f_{j,v}=\beta_j\otimes G_{a_j+v}$。对六方中任意一方 $T$，有
\[
 \Tr_{T^c}\dy{f_{j,v}}{f_{j',v'}}=\delta_{jj'}\delta_{vv'}\frac{I_T}{d_T}.
```

### app:rt

```latex
\makeatletter
\renewcommand{\@seccntformat}[1]{\csname appendixprefix@#1\endcsname\csname the#1\endcsname\quad}
\def\appendixprefix@section{附录\,}
\makeatother
\section{\texorpdfstring{维数 $(m,Q,Q,sQ,tQ)$ 的补充证明}{维数 (m,Q,Q,sQ,tQ) 的构造}}\label{app:rt}

设 $2\le s<t$，$Q$ 为奇数或四的倍数，且 $(st)^2\mid Q$。记 $M=st$，五方依次记为 $E,X_1,X_2,Y_1X,Y_2Y$。其中 $X_i,Y_i$ 均为 $Q$ 维，$X,Y$ 分别为 $s,t$ 维。
写 $Q=\prod_p p^{e_p}$，$\mathcal R=\prod_p\F_{p^{e_p}}$。对 $p\mid M$，记 $d_p=\nu_p(M)$，在 $\F_{p^{e_p}}$ 中取次数为 $e_p$ 的元素 $z_p$，置
\[
 B_p=\operatorname{span}_{\F_p}(1,z_p,\ldots,z_p^{d_p-1}),\qquad \zeta_p=z_p^{d_p}.
\]
```

### lem:rt-core

```latex
 X=\prod_{p\mid M}A_{x,p},\quad Y=\prod_{p\mid M}A_{y,p},\quad L=X\times Y,
\]
并定义加法群嵌入 $\iota:L\to\mathcal R$，其 $p\mid M$ 的分量为 $x_p+y_p$，其余分量为零。

\begin{rtlemma}\label{lem:rt-core}
沿用上述记号，存在 $Q^2$ 个四体等模单位向量 $\tau_{\gamma,h}$（$\gamma,h\in\mathcal R$），满足：
\begin{enumerate}[label=(\roman*)]
\item 保留至多一方时，不同指标的交叉偏迹为零，各向量的约化算子为归一化单位算子。
\item 保留两方 $T$ 时，若 $h-h'=\delta\in\iota(L)$，则同一 $\gamma$ 下的交叉偏迹仅依赖 $\gamma,T,\delta$，且满足式\eqref{eq:p3-R.5}。
\end{enumerate}
\end{rtlemma}
```

### eq:p3-R.2

```latex
\end{enumerate}
\end{rtlemma}
\begin{proof}
对 $p\mid M$，取 $\xi=(0,1)$、$\eta=(\zeta_p,1-\zeta_p)$，因 $B_p\cap\zeta_pB_p=\{0\}$，这四个元素互异。令 $C_{ij}=(\xi_i-\eta_j)^{-1}$，$\chi_p(a)=\exp(2\pi\mathrm i\Tr_{\F_{p^{e_p}}/\F_p}(a)/p)$，置
\begin{equation}\label{eq:p3-R.2}
 \tau^{(p)}_{\gamma_p,h_p}
 =p^{-2e_p}\sum_{x,y\in\F_{p^{e_p}}^2}
 \chi_p\left(x^{\mathsf T}Cy+h_p\sum_i x_i+(\gamma_p+h_p)\sum_j y_j\right)\ket{x,y}.
\end{equation}
对 $p\nmid M$，有限域至少有三个元素，取 $C=\left(\begin{smallmatrix}1&1\\1&\lambda\end{smallmatrix}\right)$，$\lambda\ne0,1$，将相位改为 $x^{\mathsf T}Cy+\gamma_p(x_1+y_1)+h_p(x_2+y_2)$。按对应方取张量积，得到 $\tau_{\gamma,h}$。

```

### eq:p3-R.3

```latex
设 $T=X_I\cup Y_J$，$I,J\subseteq\{1,2\}$。对 $p\mid M$，特征标正交性表明非零矩阵元的保留坐标差必须满足
\begin{align}
 h_p-h_p'+\sum_{j\in J}C_{ij}\Delta y_j&=0\quad(i\notin I),\notag\\
 \gamma_p-\gamma_p'+h_p-h_p'+\sum_{i\in I}C_{ij}\Delta x_i&=0\quad(j\notin J).
 \label{eq:p3-R.3}
\end{align}
当 $|T|\le1$ 时，利用 $C$ 的每行、每列中两元素不同，得坐标差为零，且两个指标相同。对 $p\nmid M$，例如保留 $Y_j$ 时，迹去 $Y_{3-j}$ 得一个指标相同，再由 $C_{3-j,j}=1$ 得 $\Delta y_j=0$，从而另一指标亦相同；保留 $X_i$ 同理。由等模性，
\begin{equation}\label{eq:p3-R.4}
 \Tr_{T^c}\dy{\tau_{\gamma,h}}{\tau_{\gamma',h'}}
 =\mathbf1_{(\gamma,h)=(\gamma',h')}\,I_T/Q^{|T|}\qquad(|T|\le1).
\end{equation}
```

### eq:p3-R.4

```latex
 \gamma_p-\gamma_p'+h_p-h_p'+\sum_{i\in I}C_{ij}\Delta x_i&=0\quad(j\notin J).
 \label{eq:p3-R.3}
\end{align}
当 $|T|\le1$ 时，利用 $C$ 的每行、每列中两元素不同，得坐标差为零，且两个指标相同。对 $p\nmid M$，例如保留 $Y_j$ 时，迹去 $Y_{3-j}$ 得一个指标相同，再由 $C_{3-j,j}=1$ 得 $\Delta y_j=0$，从而另一指标亦相同；保留 $X_i$ 同理。由等模性，
\begin{equation}\label{eq:p3-R.4}
 \Tr_{T^c}\dy{\tau_{\gamma,h}}{\tau_{\gamma',h'}}
 =\mathbf1_{(\gamma,h)=(\gamma',h')}\,I_T/Q^{|T|}\qquad(|T|\le1).
\end{equation}

设 $|T|=2$ 且 $\gamma=\gamma'$。对 Cauchy 矩阵 $V=(1/(u_i-v_j))$，比较恒等式
\[
```

### eq:p3-R.5

```latex
 \sum_{i\in I}\Delta x_i+\sum_{j\in J}\Delta y_j=0,\quad
 \kappa_{p,T}=\sum_{i\notin I}\xi_i-\sum_{j\in J}\eta_j.
\]
空子块的和取零。故同时改变 $h_p,h'_p$ 不影响矩阵元，改变 $\gamma_p$ 仅乘以 $\chi_p(-\gamma_p\delta_p\kappa_{p,T})$。对 $p\nmid M$，有 $\delta_p=0$，两个指标相同，且任意二体切分的跨割子阵可逆，故相应约化为最大混合态。记 $R_{\gamma,T}(\delta)=\Tr_{T^c}\dy{\tau_{\gamma,h}}{\tau_{\gamma,h'}}$，遂得
\begin{equation}\label{eq:p3-R.5}
 R_{\gamma,T}(0)=I_T/Q^2,\qquad
 R_{\gamma,T}(\delta)=R_{0,T}(\delta)
 \prod_{p\mid M}\chi_p(-\gamma_p\delta_p\kappa_{p,T}).
\end{equation}
各 $\kappa_{p,T}$ 的取值为
\[
```

### lem:rt-match

```latex
\end{array}
\]
\end{proof}

\begin{rtlemma}\label{lem:rt-match}
设 $R$ 为 $M$ 阶零对角 Hermitian 矩阵，其非零位置的无序下标对互不共端点，即构成一个匹配，且 $|R_{vv'}|\le1$。令 $b_*=1$（$M$ 偶）或 $2$（$M$ 奇），则存在 $b_*M$ 个等模单位向量 $w_k$，满足
\[
\sum_k\proj{w_k}=b_*I_M+R.
\]
\end{rtlemma}
\begin{proof}
```

### eq:p3-R.6

```latex
\end{proof}

\paragraph{五体态的构造}
取定 $\mathcal R/\iota(L)$ 的陪集代表。对 $e\in[m]$，选择 $(\gamma(e),b(e))$（$b(e)$ 为陪集代表）、平移 $a_e\in L$ 及等模单位向量 $w_e\in\C^L$，置
\begin{equation}\label{eq:p3-R.6}
 \Psi=m^{-1/2}\sum_{e\in[m]}\sum_{v\in L}w_e(v)\ket e_E
 \otimes\tau_{\gamma(e),b(e)+\iota(v-a_e)}\otimes\ket v .
\end{equation}
将 $(\gamma,b)$ 相同的指标归为一块，$X,Y$ 分别并入 $Y_1,Y_2$。所得态各振幅的模为 $(mMQ^4)^{-1/2}$。

保留 $E$ 和另一方时，由式\eqref{eq:p3-R.4}，非零项须来自同一块，且 $v-a_e=v'-a_{e'}$。若同块任意两个平移的 $X,Y$ 坐标均不同，则由至少一个附加坐标被迹去知 $e=e',v=v'$。各对角元相等，故约化为最大混合态。每块可选择 $s$ 个这样的平移。
```

### eq:p3-R.7

```latex

保留 $E$ 和另一方时，由式\eqref{eq:p3-R.4}，非零项须来自同一块，且 $v-a_e=v'-a_{e'}$。若同块任意两个平移的 $X,Y$ 坐标均不同，则由至少一个附加坐标被迹去知 $e=e',v=v'$。各对角元相等，故约化为最大混合态。每块可选择 $s$ 个这样的平移。

保留后四方中的两方时，记其原四方中的两方为 $T$，令 $G_\gamma=\sum_{e:\gamma(e)=\gamma}\proj{w_e}$。固定被迹去的附加坐标后，对应矩阵块为
\begin{equation}\label{eq:p3-R.7}
 \frac1m\sum_\gamma (G_\gamma)_{vv'}R_{\gamma,T}(\iota(v-v')).
\end{equation}
此时 $v,v'$ 在被迹去的坐标上相同；还须对这些坐标求和。因 $\sum_\gamma(G_\gamma)_{vv}=m/M$，$v=v'$ 的项由式\eqref{eq:p3-R.5}给出归一化单位算子。故只需消去 $v\ne v'$ 的矩阵块，分别为
\[
\begin{array}{c|l}
T&\text{需消去的附加坐标差}\\\hline
```

### eq:p3-R.8

```latex
 \mathcal T_F(R)=\sum_\ell(W_\ell\otimes W_{F(\ell)})R
 (W_\ell\otimes W_{F(\ell)})^\dagger .
\]
每个 $\gamma$ 的块分为 $\nu=Q/M^2$ 组，每组 $M$ 块；全取时每组有 $P=Ms^2$ 个指标，共有 $N=Q^2/M^2$ 组。取 $Y$ 上 $s$ 个不同的特征标 $\lambda_x$，令
\begin{equation}\label{eq:p3-R.8}
 w_0(x,y)=\lambda_x(y)/\sqrt M.
\end{equation}
一组的 $M$ 块分别使用 $w_0$ 的 $M$ 种对角特征标调制，且使用同一单射 $F$。这些调制向量构成正交规范基，因此对每个 Weyl 指标的投影和为 $I_M$，全组的投影和为 $s^2I_M$。称这样的组为完整组。

\begin{rtlemma}\label{lem:rt-repair}
沿用上述记号，令 $N_0=M^2-s$。在 $\gamma=0$ 的一个完整组中，可删去任意给定数目 $0\le r\le P$ 的指标，并另选至多 $N_0$ 个具有不同非零 $\gamma$ 的完整组，每组仍含 $P$ 个指标。适当改变所选组的等模向量及 Weyl 指标，可使所有组保持含 $E$ 的约化条件，且在式\eqref{eq:p3-R.7}中产生的非对角贡献之和为零。
```

### lem:rt-repair

```latex
 w_0(x,y)=\lambda_x(y)/\sqrt M.
\end{equation}
一组的 $M$ 块分别使用 $w_0$ 的 $M$ 种对角特征标调制，且使用同一单射 $F$。这些调制向量构成正交规范基，因此对每个 Weyl 指标的投影和为 $I_M$，全组的投影和为 $s^2I_M$。称这样的组为完整组。

\begin{rtlemma}\label{lem:rt-repair}
沿用上述记号，令 $N_0=M^2-s$。在 $\gamma=0$ 的一个完整组中，可删去任意给定数目 $0\le r\le P$ 的指标，并另选至多 $N_0$ 个具有不同非零 $\gamma$ 的完整组，每组仍含 $P$ 个指标。适当改变所选组的等模向量及 Weyl 指标，可使所有组保持含 $E$ 的约化条件，且在式\eqref{eq:p3-R.7}中产生的非对角贡献之和为零。
\end{rtlemma}
\begin{proof}
写 $r=kM+d$，$0\le d<M$。先删去 $k$ 个完整 Weyl 指标列（每列含 $M$ 个向量），再从一列删去 $d$ 个向量。记被删投影和的非对角部分为 $H$。完整列的投影和为 $I_M$，故
\begin{equation}\label{eq:p3-R.9}
 |H_{vv'}|\le\min(d,M-d)/M\le1/2\quad(v\ne v').
```

### eq:p3-R.9

```latex
沿用上述记号，令 $N_0=M^2-s$。在 $\gamma=0$ 的一个完整组中，可删去任意给定数目 $0\le r\le P$ 的指标，并另选至多 $N_0$ 个具有不同非零 $\gamma$ 的完整组，每组仍含 $P$ 个指标。适当改变所选组的等模向量及 Weyl 指标，可使所有组保持含 $E$ 的约化条件，且在式\eqref{eq:p3-R.7}中产生的非对角贡献之和为零。
\end{rtlemma}
\begin{proof}
写 $r=kM+d$，$0\le d<M$。先删去 $k$ 个完整 Weyl 指标列（每列含 $M$ 个向量），再从一列删去 $d$ 个向量。记被删投影和的非对角部分为 $H$。完整列的投影和为 $I_M$，故
\begin{equation}\label{eq:p3-R.9}
 |H_{vv'}|\le\min(d,M-d)/M\le1/2\quad(v\ne v').
\end{equation}
将 $H$ 分成 $H_x,H_y,H_{xy}$，分别对应只改变 $x$、只改变 $y$ 及同时改变 $x,y$ 的位置。由式\eqref{eq:p3-R.8}，固定 $x\ne x'$ 后，$H_x$ 的矩阵元为 $y$ 上的非平凡特征标 $\theta=\lambda_{x-a_x}\overline{\lambda_{x'-a_x}}$ 乘以常数，其中 $a$ 为部分删减列的平移。以下构造产生相应的正贡献以抵消 $-H$。

\noindent (i) 匹配上的修正。对引理\ref{lem:rt-match}中的 $R$，把投影和为 $b_*I_M\pm R$ 的两组向量各分到 $b_*$ 个组，每个组的 $M$ 个块使用同一单射 $F$ 或 $F'$。总投影和为 $2b_*s^2I_M+(\mathcal T_F-\mathcal T_{F'})(R)$。给定 $Y$ 上任一非恒等 Weyl 算子 $W$，令 $F,F'$ 仅在 $X$ 的恒等指标处不同，分别取 $I,W$，其余 $s^2-1$ 个像在 $t^2-2$ 个可用指标中选取（$s<t$）。于是
\begin{equation}\label{eq:p3-R.10}
```

### eq:p3-R.10

```latex
\end{equation}
将 $H$ 分成 $H_x,H_y,H_{xy}$，分别对应只改变 $x$、只改变 $y$ 及同时改变 $x,y$ 的位置。由式\eqref{eq:p3-R.8}，固定 $x\ne x'$ 后，$H_x$ 的矩阵元为 $y$ 上的非平凡特征标 $\theta=\lambda_{x-a_x}\overline{\lambda_{x'-a_x}}$ 乘以常数，其中 $a$ 为部分删减列的平移。以下构造产生相应的正贡献以抵消 $-H$。

\noindent (i) 匹配上的修正。对引理\ref{lem:rt-match}中的 $R$，把投影和为 $b_*I_M\pm R$ 的两组向量各分到 $b_*$ 个组，每个组的 $M$ 个块使用同一单射 $F$ 或 $F'$。总投影和为 $2b_*s^2I_M+(\mathcal T_F-\mathcal T_{F'})(R)$。给定 $Y$ 上任一非恒等 Weyl 算子 $W$，令 $F,F'$ 仅在 $X$ 的恒等指标处不同，分别取 $I,W$，其余 $s^2-1$ 个像在 $t^2-2$ 个可用指标中选取（$s<t$）。于是
\begin{equation}\label{eq:p3-R.10}
 \mathcal T_F-\mathcal T_{F'}=\operatorname{Id}-\operatorname{Ad}(I\otimes W).
\end{equation}
若修正组在式\eqref{eq:p3-R.5}中的特征标因子相同，则其非对角贡献正是上式作用于 $R$ 后乘该公共因子。每个 $\gamma$ 只取一组。

\noindent (ii) 分解 $H$。\label{app:rt-matching}
对 $H_x$，固定无序对 $\{x,x'\}$，各边随 $y$ 构成匹配。取 $W=X_a$，使 $|1-\theta(-a)|\ge\sqrt3$（取 $\theta$ 的像中距 $1$ 最远的单位根）。将该匹配的有向边除以 $1-\theta(-a)$，反向取共轭，得 $|R_{vv'}|\le1$，由式\eqref{eq:p3-R.10}恢复原匹配。因此共需 $b_*s(s-1)$ 组。
```

### app:rt-matching

```latex
 \mathcal T_F-\mathcal T_{F'}=\operatorname{Id}-\operatorname{Ad}(I\otimes W).
\end{equation}
若修正组在式\eqref{eq:p3-R.5}中的特征标因子相同，则其非对角贡献正是上式作用于 $R$ 后乘该公共因子。每个 $\gamma$ 只取一组。

\noindent (ii) 分解 $H$。\label{app:rt-matching}
对 $H_x$，固定无序对 $\{x,x'\}$，各边随 $y$ 构成匹配。取 $W=X_a$，使 $|1-\theta(-a)|\ge\sqrt3$（取 $\theta$ 的像中距 $1$ 最远的单位根）。将该匹配的有向边除以 $1-\theta(-a)$，反向取共轭，得 $|R_{vv'}|\le1$，由式\eqref{eq:p3-R.10}恢复原匹配。因此共需 $b_*s(s-1)$ 组。

当 $M$ 为奇数时，还可得到另一上界：将 $X$ 的无序对按端点编号和模 $s$ 分为 $s$ 个匹配，每个最多 $(s-1)/2$ 条边。对每条边，至少一半的 $a\in Y$ 满足 $|1-\theta(-a)|\ge1$（距 $1$ 小于 $1$ 的像中单位根不足一半）。故每次可选一个平移，处理至少一半剩余边，所得仍为匹配且 $|R_{vv'}|\le1/2$。每个匹配至多处理 $L_s=\lceil\log_2((s+1)/2)\rceil$ 次，共需至多 $4sL_s$ 组。由 $s,t$ 为奇数及 $t\ge s+2$，
\[
 4sL_s\le s(s+3)\le t^2-1
\]
```

### ux7ec4ux53f7ux5206ux914dux548cux533aux95f4ux62fcux63a5

```latex
（若 $L_s\ge2$，则 $s\ge2^{L_s}+1$，且 $2^{L_s}+4\ge4L_s$；$L_s=1$ 时显然）。

对 $H_y$，按 $y-y'$ 的非零无序差类 $\{\delta,-\delta\}$ 分组。二阶差类为匹配，其余差类形成圈，各可分为至多三个匹配，故总数 $n_y\le3(t-1)/2$。对 $H_{xy}$，先将 $X$ 的无序对按端点编号和模 $s$ 分为至多 $s$ 个匹配，再定向并按 $y-y'\ne0$ 分组，得至多 $s(t-1)$ 个匹配。两类匹配的每条边均有同一有向非零差 $\delta$。取 $W=Z_\lambda$，使 $|1-\lambda(\delta)|\ge\sqrt3$，将有向边除以 $1-\lambda(\delta)$、反向取共轭，即得满足引理\ref{lem:rt-match}的 $R$。由式\eqref{eq:p3-R.10}，每个匹配矩阵 $D$ 或 $-D$ 可用 $2b_*$ 组实现。Weyl 共轭保持边的坐标差，故上述三类修正互不影响。

\noindent (iii) 分配 $\gamma$。\label{ux7ec4ux53f7ux5206ux914dux548cux533aux95f4ux62fcux63a5}
由 $B_p\cap\zeta_pB_p=\{0\}$，有 $\zeta_p B_p\cap(\zeta_p-1)B_p=\{0\}$。利用非退化的绝对迹配对，可在直和空间
\[
 (\zeta_p-1)A_{y,p}\oplus\zeta_p A_{y,p}\oplus
 (\zeta_p-1)A_{x,p}\oplus\zeta_p A_{x,p}
\]
上独立指定线性泛函；固定该直和空间的一个补空间，将泛函在补空间上的值取零。由非退化迹配对，每个这样的泛函唯一对应一个 $\gamma_p$。仅在第一个、第二个或后两个空间上取任意泛函，分别得到指标子群 $U,V,W_0$，其余分量均为零。故 $|U|=|V|=t$、$|W_0|=s^2$，三者为直和，共有 $M^2$ 个指标；$\gamma=0$ 已用于删减。
```

### eq:p3-R.11

```latex
\]
上独立指定线性泛函；固定该直和空间的一个补空间，将泛函在补空间上的值取零。由非退化迹配对，每个这样的泛函唯一对应一个 $\gamma_p$。仅在第一个、第二个或后两个空间上取任意泛函，分别得到指标子群 $U,V,W_0$，其余分量均为零。故 $|U|=|V|=t$、$|W_0|=s^2$，三者为直和，共有 $M^2$ 个指标；$\gamma=0$ 已用于删减。

由式\eqref{eq:p3-R.5}，$T=Y_1Y_2$ 时特征标因子恒为 $1$。对 $H_x$，另需考虑 $T=X_iY_1$，相应 $\delta_p\kappa_{p,T}$ 属于第三或第四个空间，故取 $W_0$ 坐标为零即可使因子为 $1$。对 $H_y$ 的匹配 $D$，取非零 $\alpha\in U,\beta\in V$，在 $U\oplus V$ 坐标为 $\alpha,\beta,\alpha+\beta$ 的三类指标中分别实现 $D,D,-D$，每类用 $2b_*$ 个不同的 $W_0$ 坐标。对 $T=X_iY_2$，特征标 $\chi_{T,\delta}$ 在 $U,V$ 中的一个子群上恒为 $1$，且不依赖 $W_0$，故
\begin{equation}\label{eq:p3-R.11}
 \chi_{T,\delta}(\alpha)+\chi_{T,\delta}(\beta)-\chi_{T,\delta}(\alpha+\beta)=1.
\end{equation}
$T=Y_1Y_2$ 时同样成立。因此对 $H_y$ 的每个匹配恰需 $6b_*$ 组。

先分配 $H_y$：将 $U,V$ 的 $t-1$ 个非零元素按相同下标配对，再循环移动一位配对，从中取 $n_y\le3(t-1)/2$ 对。由于 $t\ge3$，两次配对无重复；每个轴上坐标至多用 $4b_*$ 组，每个非轴坐标至多用 $2b_*$ 组。若 $s\ge3$，因 $s^2-1\ge8$，均可取非零 $W_0$ 坐标，故其余 $t^2-1$ 个非零指标（$W_0$ 坐标为零）足够用于 $H_x$。若 $s=2$，则 $b_*=1$，轴上可用全部四个 $W_0$ 坐标，非轴上只用两个非零坐标；从 $(t-1)^2\ge4$ 个非轴坐标中取两个 $W_0$ 坐标为零的指标供 $H_x$ 使用。$H_{xy}$ 仅需在 $T=Y_1Y_2$ 时修正，可取任意剩余指标。

```

### eq:p3-R.12

```latex

先分配 $H_y$：将 $U,V$ 的 $t-1$ 个非零元素按相同下标配对，再循环移动一位配对，从中取 $n_y\le3(t-1)/2$ 对。由于 $t\ge3$，两次配对无重复；每个轴上坐标至多用 $4b_*$ 组，每个非轴坐标至多用 $2b_*$ 组。若 $s\ge3$，因 $s^2-1\ge8$，均可取非零 $W_0$ 坐标，故其余 $t^2-1$ 个非零指标（$W_0$ 坐标为零）足够用于 $H_x$。若 $s=2$，则 $b_*=1$，轴上可用全部四个 $W_0$ 坐标，非轴上只用两个非零坐标；从 $(t-1)^2\ge4$ 个非轴坐标中取两个 $W_0$ 坐标为零的指标供 $H_x$ 使用。$H_{xy}$ 仅需在 $T=Y_1Y_2$ 时修正，可取任意剩余指标。

\noindent (iv) 组数。由上述构造，修正组总数 $N_c$ 满足
\begin{equation}\label{eq:p3-R.12}
 N_c\le b_*\bigl(s(s-1)+(9+2s)(t-1)\bigr).
\end{equation}
$s=2$ 时，右端为 $13t-11\le4t^2-2$。$s\ge3$ 时，由 $t\ge4$，
\[
 \frac{N_c}{M^2}\le\frac{2s^2+10s(t-1)}{s^2t^2}
 \le\frac18+\frac58=\frac34.
```

### aux:rt-nonsquare

```latex
又 $M^2\ge4s$，故 $N_c\le M^2-s=N_0$，所有修正组都可使用不同的非零指标。由式\eqref{eq:p3-R.5}、\eqref{eq:p3-R.7}、\eqref{eq:p3-R.11}，修正组在各指定位置的贡献（略去公共归一化因子）为\[H_{vv'}R_{0,T}(\iota(v-v')),\]
恰与删减组的贡献抵消。含 $E$ 的约化条件由 Weyl 构造保证。
\end{proof}

\begin{auxlemma}\label{aux:rt-nonsquare}
设 $2\le s<t$，$Q$ 为奇数或四的倍数，且 $(st)^2\mid Q$。若 $st\le m\le sQ^2/t$，其中 $m$ 为整数，则在 $(m,Q,Q,sQ,tQ)$ 上存在各坐标等模二均匀纯态。
\end{auxlemma}
\begin{proof}
沿用 $N=Q^2/M^2$、$P=Ms^2$、$N_0=M^2-s$。若 $N_0P\le m\le NP$，写 $m=(N_0+j)P+u$，其中 $0\le j\le N-N_0-1$、$0\le u\le P$。从 $\gamma=0$ 的一个组删去 $P-u$ 个指标，利用引理\ref{lem:rt-repair}选取 $N_c$ 个修正组，再补上 $N_0-N_c+j$ 个未使用的完整组。因 $N-1\ge N_0+j$，选择可行。全部指标数为 $m$，各约化满足要求。因此存在性成立于
\begin{equation}\label{eq:p3-R.13}
 N_0P\le m\le NP=sQ^2/t.
```

### eq:p3-R.13

```latex
设 $2\le s<t$，$Q$ 为奇数或四的倍数，且 $(st)^2\mid Q$。若 $st\le m\le sQ^2/t$，其中 $m$ 为整数，则在 $(m,Q,Q,sQ,tQ)$ 上存在各坐标等模二均匀纯态。
\end{auxlemma}
\begin{proof}
沿用 $N=Q^2/M^2$、$P=Ms^2$、$N_0=M^2-s$。若 $N_0P\le m\le NP$，写 $m=(N_0+j)P+u$，其中 $0\le j\le N-N_0-1$、$0\le u\le P$。从 $\gamma=0$ 的一个组删去 $P-u$ 个指标，利用引理\ref{lem:rt-repair}选取 $N_c$ 个修正组，再补上 $N_0-N_c+j$ 个未使用的完整组。因 $N-1\ge N_0+j$，选择可行。全部指标数为 $m$，各约化满足要求。因此存在性成立于
\begin{equation}\label{eq:p3-R.13}
 N_0P\le m\le NP=sQ^2/t.
\end{equation}

每个 $\gamma$ 的 $\nu$ 个组全取时，有 $F=\nu P=sB$ 个指标，投影和为单位矩阵的倍数。任选 $g$ 个 $\gamma$ 全取，其余采用每块至多 $s$ 个平移的 Fourier 构造，可取得
\begin{equation}\label{eq:p3-R.14}
 gF+M\le m\le gF+(Q-g)B.
```

### eq:p3-R.14

```latex
 N_0P\le m\le NP=sQ^2/t.
\end{equation}

每个 $\gamma$ 的 $\nu$ 个组全取时，有 $F=\nu P=sB$ 个指标，投影和为单位矩阵的倍数。任选 $g$ 个 $\gamma$ 全取，其余采用每块至多 $s$ 个平移的 Fourier 构造，可取得
\begin{equation}\label{eq:p3-R.14}
 gF+M\le m\le gF+(Q-g)B.
\end{equation}
当 $0\le g<Q-s$ 时，$(Q-g)B\ge(s+1)B\ge F+M-1$，故相邻范围相接。取 $0\le g\le Q-s$，即得到从 $M$ 到 $(Q-s+1)F$ 的所有整数。又 $Q\ge M^2$、$F\ge P$，从而 $(Q-s)F\ge N_0P$。结合式\eqref{eq:p3-R.13}，结论成立。
\end{proof}

\section{正交投影构造的证明}\label{app:endpoint-details}
```

### app:endpoint-details

```latex
\end{equation}
当 $0\le g<Q-s$ 时，$(Q-g)B\ge(s+1)B\ge F+M-1$，故相邻范围相接。取 $0\le g\le Q-s$，即得到从 $M$ 到 $(Q-s+1)F$ 的所有整数。又 $Q\ge M^2$、$F\ge P$，从而 $(Q-s)F\ge N_0P$。结合式\eqref{eq:p3-R.13}，结论成立。
\end{proof}

\section{正交投影构造的证明}\label{app:endpoint-details}
\paragraph{六体轮图态的投影}\label{ux516dux65b9ux8f6eux56feux53caux4e00ux4e2aux6761ux4ef6ux8fb9ux7f18}
取引理\ref{lem:wheel}的六体 $d$ 维轮图态，外顶点依次编号为 $0,1,2,3,4$，中心为 $5$。设 $2\le t\le d$，将顶点 $1$ 投影到前 $t$ 个计算基向量张成的空间，归一化后合并 $0,1$ 为 $E$，其余顶点 $5,3,4,2$ 分别记为 $A_0,B,C,D_0$。所得等模态 $\Omega$ 的维数为 $(d,d,d,d,dt)$。任意两个新方的约化均可由原态至多三个方（包含顶点 $1$）的最大混合约化经投影、偏迹并归一化得到，故 $\Omega$ 二均匀。

记 $g=dt$，按 $E$ 的计算基展开
\begin{equation}\label{eq:endpoint-4}
 |\Omega\rangle=g^{-1/2}\sum_{e\in[g]}|e\rangle_E|\varphi_e\rangle_{A_0BCD_0}.
```

### ux516dux65b9ux8f6eux56feux53caux4e00ux4e2aux6761ux4ef6ux8fb9ux7f18

```latex
当 $0\le g<Q-s$ 时，$(Q-g)B\ge(s+1)B\ge F+M-1$，故相邻范围相接。取 $0\le g\le Q-s$，即得到从 $M$ 到 $(Q-s+1)F$ 的所有整数。又 $Q\ge M^2$、$F\ge P$，从而 $(Q-s)F\ge N_0P$。结合式\eqref{eq:p3-R.13}，结论成立。
\end{proof}

\section{正交投影构造的证明}\label{app:endpoint-details}
\paragraph{六体轮图态的投影}\label{ux516dux65b9ux8f6eux56feux53caux4e00ux4e2aux6761ux4ef6ux8fb9ux7f18}
取引理\ref{lem:wheel}的六体 $d$ 维轮图态，外顶点依次编号为 $0,1,2,3,4$，中心为 $5$。设 $2\le t\le d$，将顶点 $1$ 投影到前 $t$ 个计算基向量张成的空间，归一化后合并 $0,1$ 为 $E$，其余顶点 $5,3,4,2$ 分别记为 $A_0,B,C,D_0$。所得等模态 $\Omega$ 的维数为 $(d,d,d,d,dt)$。任意两个新方的约化均可由原态至多三个方（包含顶点 $1$）的最大混合约化经投影、偏迹并归一化得到，故 $\Omega$ 二均匀。

记 $g=dt$，按 $E$ 的计算基展开
\begin{equation}\label{eq:endpoint-4}
 |\Omega\rangle=g^{-1/2}\sum_{e\in[g]}|e\rangle_E|\varphi_e\rangle_{A_0BCD_0}.
\end{equation}
```

### eq:endpoint-4

```latex
\paragraph{六体轮图态的投影}\label{ux516dux65b9ux8f6eux56feux53caux4e00ux4e2aux6761ux4ef6ux8fb9ux7f18}
取引理\ref{lem:wheel}的六体 $d$ 维轮图态，外顶点依次编号为 $0,1,2,3,4$，中心为 $5$。设 $2\le t\le d$，将顶点 $1$ 投影到前 $t$ 个计算基向量张成的空间，归一化后合并 $0,1$ 为 $E$，其余顶点 $5,3,4,2$ 分别记为 $A_0,B,C,D_0$。所得等模态 $\Omega$ 的维数为 $(d,d,d,d,dt)$。任意两个新方的约化均可由原态至多三个方（包含顶点 $1$）的最大混合约化经投影、偏迹并归一化得到，故 $\Omega$ 二均匀。

记 $g=dt$，按 $E$ 的计算基展开
\begin{equation}\label{eq:endpoint-4}
 |\Omega\rangle=g^{-1/2}\sum_{e\in[g]}|e\rangle_E|\varphi_e\rangle_{A_0BCD_0}.
\end{equation}
固定 $e$ 后，剩余图为路径 $2,3,4$ 加与三者相连的中心 $5$，外加局部线性相位。切分 $A_0D_0\mid BC$ 的跨割矩阵为 $\left(\begin{smallmatrix}1&1\\1&0\end{smallmatrix}\right)$，行列式为 $-1$，故
\begin{equation}\label{eq:endpoint-5}
 \rho_{A_0D_0}(\varphi_e)=I_{d^2}/d^2.
\end{equation}
```

### eq:endpoint-5

```latex
\begin{equation}\label{eq:endpoint-4}
 |\Omega\rangle=g^{-1/2}\sum_{e\in[g]}|e\rangle_E|\varphi_e\rangle_{A_0BCD_0}.
\end{equation}
固定 $e$ 后，剩余图为路径 $2,3,4$ 加与三者相连的中心 $5$，外加局部线性相位。切分 $A_0D_0\mid BC$ 的跨割矩阵为 $\left(\begin{smallmatrix}1&1\\1&0\end{smallmatrix}\right)$，行列式为 $-1$，故
\begin{equation}\label{eq:endpoint-5}
 \rho_{A_0D_0}(\varphi_e)=I_{d^2}/d^2.
\end{equation}
又由 $\Omega$ 的二均匀性，对 $J\in\{A_0,B,C,D_0\}$，
\begin{equation}\label{eq:endpoint-6}
 \operatorname{Tr}_{\{A_0,B,C,D_0\}\setminus\{J\}}
 |\varphi_e\rangle\langle\varphi_f|=\mathbf1_{e=f} I_d/d.
```

### eq:endpoint-6

```latex
\begin{equation}\label{eq:endpoint-5}
 \rho_{A_0D_0}(\varphi_e)=I_{d^2}/d^2.
\end{equation}
又由 $\Omega$ 的二均匀性，对 $J\in\{A_0,B,C,D_0\}$，
\begin{equation}\label{eq:endpoint-6}
 \operatorname{Tr}_{\{A_0,B,C,D_0\}\setminus\{J\}}
 |\varphi_e\rangle\langle\varphi_f|=\mathbf1_{e=f} I_d/d.
\end{equation}

\paragraph{增加两个子系统的维数}\label{sec:endpoint-control}\label{ux7528ux63a7ux5236ux5750ux6807ux6269ux5145ux4e24ux4e2aux65b9}
设 $s\ge2$、$1\le r\le s$ 且 $rs\le g$。定义 $s\times r$ 矩阵
```

### sec:endpoint-control, ux7528ux63a7ux5236ux5750ux6807ux6269ux5145ux4e24ux4e2aux65b9

```latex
 \operatorname{Tr}_{\{A_0,B,C,D_0\}\setminus\{J\}}
 |\varphi_e\rangle\langle\varphi_f|=\mathbf1_{e=f} I_d/d.
\end{equation}

\paragraph{增加两个子系统的维数}\label{sec:endpoint-control}\label{ux7528ux63a7ux5236ux5750ux6807ux6269ux5145ux4e24ux4e2aux65b9}
设 $s\ge2$、$1\le r\le s$ 且 $rs\le g$。定义 $s\times r$ 矩阵
\begin{equation}\label{eq:endpoint-7}
 (V_e^{(r)})_{ij}=s^{-1/2}\omega_s^{ij}\omega_g^{(i+sj)e},
 \qquad i\in[s],\ j\in[r],
\end{equation}
其列正交归一。取
```

### eq:endpoint-7

```latex
\end{equation}

\paragraph{增加两个子系统的维数}\label{sec:endpoint-control}\label{ux7528ux63a7ux5236ux5750ux6807ux6269ux5145ux4e24ux4e2aux65b9}
设 $s\ge2$、$1\le r\le s$ 且 $rs\le g$。定义 $s\times r$ 矩阵
\begin{equation}\label{eq:endpoint-7}
 (V_e^{(r)})_{ij}=s^{-1/2}\omega_s^{ij}\omega_g^{(i+sj)e},
 \qquad i\in[s],\ j\in[r],
\end{equation}
其列正交归一。取
\begin{equation}\label{eq:endpoint-8}
 |\xi_e^{(r)}\rangle=r^{-1/2}\sum_{j\in[r]}|j\rangle_R V_e^{(r)}|j\rangle_{D_1},
```

### eq:endpoint-8

```latex
 (V_e^{(r)})_{ij}=s^{-1/2}\omega_s^{ij}\omega_g^{(i+sj)e},
 \qquad i\in[s],\ j\in[r],
\end{equation}
其列正交归一。取
\begin{equation}\label{eq:endpoint-8}
 |\xi_e^{(r)}\rangle=r^{-1/2}\sum_{j\in[r]}|j\rangle_R V_e^{(r)}|j\rangle_{D_1},
\end{equation}
\begin{equation}\label{eq:endpoint-9}
 |\Theta_r\rangle=g^{-1/2}\sum_{e\in[g]}|e\rangle_E|\varphi_e\rangle|\xi_e^{(r)}\rangle.
\end{equation}
按 $(A_0R,B,C,D_0D_1,E)$ 合并，得到维数为 $(rd,d,d,sd,td)$ 的等模态。由于 $i+sj$ 模 $g$ 互异，
```

### eq:endpoint-9

```latex
其列正交归一。取
\begin{equation}\label{eq:endpoint-8}
 |\xi_e^{(r)}\rangle=r^{-1/2}\sum_{j\in[r]}|j\rangle_R V_e^{(r)}|j\rangle_{D_1},
\end{equation}
\begin{equation}\label{eq:endpoint-9}
 |\Theta_r\rangle=g^{-1/2}\sum_{e\in[g]}|e\rangle_E|\varphi_e\rangle|\xi_e^{(r)}\rangle.
\end{equation}
按 $(A_0R,B,C,D_0D_1,E)$ 合并，得到维数为 $(rd,d,d,sd,td)$ 的等模态。由于 $i+sj$ 模 $g$ 互异，
\begin{equation}\label{eq:endpoint-10}
 \frac1g\sum_e|\xi_e^{(r)}\rangle\langle\xi_e^{(r)}|=\frac{I_{rs}}{rs}.
\end{equation}
```

### eq:endpoint-10

```latex
\begin{equation}\label{eq:endpoint-9}
 |\Theta_r\rangle=g^{-1/2}\sum_{e\in[g]}|e\rangle_E|\varphi_e\rangle|\xi_e^{(r)}\rangle.
\end{equation}
按 $(A_0R,B,C,D_0D_1,E)$ 合并，得到维数为 $(rd,d,d,sd,td)$ 的等模态。由于 $i+sj$ 模 $g$ 互异，
\begin{equation}\label{eq:endpoint-10}
 \frac1g\sum_e|\xi_e^{(r)}\rangle\langle\xi_e^{(r)}|=\frac{I_{rs}}{rs}.
\end{equation}
记 $P_e=V_e^{(r)}V_e^{(r)\dagger}$，则 $\rho_R(\xi_e^{(r)})=I_r/r$、$\rho_{D_1}(\xi_e^{(r)})=P_e/r$，后者的对角元均为 $1/s$。

对 $A_0R,D_0D_1$，由式\eqref{eq:endpoint-5}和\eqref{eq:endpoint-10}得最大混合约化。对其余含 $A_0R$ 的三对，由 $\rho_R=I_r/r$ 及 $\Omega$ 的二均匀性得同一结论（含 $E$ 时由式\eqref{eq:endpoint-6}消去交叉项）。不含 $A_0R,D_0D_1$ 的三对约化亦与 $\Omega$ 相同，含 $E$ 时同样应用式\eqref{eq:endpoint-6}。剩下三对含 $D_0D_1$ 的约化由相应的 $\varphi_e$ 约化与 $P_e/r$ 的张量积求和得到；含 $E$ 时仍由式\eqref{eq:endpoint-6}消去交叉项。因此 $r=s$ 时 $P_e=I_s$，$\Theta_s$ 二均匀。

```

### eq:endpoint-11

```latex

对 $A_0R,D_0D_1$，由式\eqref{eq:endpoint-5}和\eqref{eq:endpoint-10}得最大混合约化。对其余含 $A_0R$ 的三对，由 $\rho_R=I_r/r$ 及 $\Omega$ 的二均匀性得同一结论（含 $E$ 时由式\eqref{eq:endpoint-6}消去交叉项）。不含 $A_0R,D_0D_1$ 的三对约化亦与 $\Omega$ 相同，含 $E$ 时同样应用式\eqref{eq:endpoint-6}。剩下三对含 $D_0D_1$ 的约化由相应的 $\varphi_e$ 约化与 $P_e/r$ 的张量积求和得到；含 $E$ 时仍由式\eqref{eq:endpoint-6}消去交叉项。因此 $r=s$ 时 $P_e=I_s$，$\Theta_s$ 二均匀。

若 $r<s$，取 $c\ge s$，在 $D_1$ 上分别施加
\begin{equation}\label{eq:endpoint-11}
 Z_l=\operatorname{diag}(\omega_c^{il})_{i\in[s]},\qquad l\in[c].
\end{equation}
由特征标正交性，$c^{-1}\sum_l Z_l(P_e/r)Z_l^\dagger=I_s/s$。所得 $c$ 个态各自保持含第一方的最大混合约化，且它们的等权混合在其余四方的任意两方上亦为最大混合态。

\paragraph{满足交叉偏迹条件的纯态}\label{sec:endpoint-labels}\label{ux56dbux4e2aux516cux5171ux56e0ux5b50ux4e0aux7684ux6b63ux4ea4ux6807ux7b7eux7ec4}
给定 $u\ge1$，以下构造 $L$ 个维数为 $(b,u,u,u,u)$ 的等模二均匀态 $\kappa_l$，其中允许 $b=1$，第一方记为 $F$。要求对任意其余一方 $J$，
```

### sec:endpoint-labels, ux56dbux4e2aux516cux5171ux56e0ux5b50ux4e0aux7684ux6b63ux4ea4ux6807ux7b7eux7ec4

```latex
 Z_l=\operatorname{diag}(\omega_c^{il})_{i\in[s]},\qquad l\in[c].
\end{equation}
由特征标正交性，$c^{-1}\sum_l Z_l(P_e/r)Z_l^\dagger=I_s/s$。所得 $c$ 个态各自保持含第一方的最大混合约化，且它们的等权混合在其余四方的任意两方上亦为最大混合态。

\paragraph{满足交叉偏迹条件的纯态}\label{sec:endpoint-labels}\label{ux56dbux4e2aux516cux5171ux56e0ux5b50ux4e0aux7684ux6b63ux4ea4ux6807ux7b7eux7ec4}
给定 $u\ge1$，以下构造 $L$ 个维数为 $(b,u,u,u,u)$ 的等模二均匀态 $\kappa_l$，其中允许 $b=1$，第一方记为 $F$。要求对任意其余一方 $J$，
\begin{equation}\label{eq:endpoint-12}
 \operatorname{Tr}_{(FJ)^c}|\kappa_l\rangle\langle\kappa_{l'}|
 =\mathbf1_{l=l'}\,I_{bu}/(bu).
\end{equation}

```

### eq:endpoint-12

```latex
由特征标正交性，$c^{-1}\sum_l Z_l(P_e/r)Z_l^\dagger=I_s/s$。所得 $c$ 个态各自保持含第一方的最大混合约化，且它们的等权混合在其余四方的任意两方上亦为最大混合态。

\paragraph{满足交叉偏迹条件的纯态}\label{sec:endpoint-labels}\label{ux56dbux4e2aux516cux5171ux56e0ux5b50ux4e0aux7684ux6b63ux4ea4ux6807ux7b7eux7ec4}
给定 $u\ge1$，以下构造 $L$ 个维数为 $(b,u,u,u,u)$ 的等模二均匀态 $\kappa_l$，其中允许 $b=1$，第一方记为 $F$。要求对任意其余一方 $J$，
\begin{equation}\label{eq:endpoint-12}
 \operatorname{Tr}_{(FJ)^c}|\kappa_l\rangle\langle\kappa_{l'}|
 =\mathbf1_{l=l'}\,I_{bu}/(bu).
\end{equation}

\noindent (i) $u$ 为奇数或四的倍数。\label{u-ux4e3aux5947ux6570ux6216-4mid-u}
取 $b=1,L=u^2$。当 $u\ge3$ 时由引理\ref{lem:sixseven-graph}从 $U$ 中取 $u^2$ 个四体等模二均匀态，即满足式\eqref{eq:endpoint-12}；$u=1$ 时取一维单位向量。
```

### u-ux4e3aux5947ux6570ux6216-4mid-u

```latex
 \operatorname{Tr}_{(FJ)^c}|\kappa_l\rangle\langle\kappa_{l'}|
 =\mathbf1_{l=l'}\,I_{bu}/(bu).
\end{equation}

\noindent (i) $u$ 为奇数或四的倍数。\label{u-ux4e3aux5947ux6570ux6216-4mid-u}
取 $b=1,L=u^2$。当 $u\ge3$ 时由引理\ref{lem:sixseven-graph}从 $U$ 中取 $u^2$ 个四体等模二均匀态，即满足式\eqref{eq:endpoint-12}；$u=1$ 时取一维单位向量。
 
\noindent (ii) $u=2v$，$v$ 为奇数。\label{u2v-ux4e14-v-ux4e3aux5947ux6570}
取 $b=2,L=2v^2$。在二元六体轮图态中指定两个不同的顶点 $T,F$，将 $T$ 投影到 $|h\rangle$ 并归一化，得 $\eta_h$（$h=0,1$）。由原态三均匀性，各 $\eta_h$ 二均匀，且在 $F,J$ 上的交叉偏迹为 $\mathbf1_{h=h'}I_4/4$。将 $\eta_h$ 与 (i) 中的 $v^2$ 个四体态按相应方取张量积，即得式\eqref{eq:endpoint-12}。两种情形均有 $bL=u^2$。


```

### u2v-ux4e14-v-ux4e3aux5947ux6570

```latex

\noindent (i) $u$ 为奇数或四的倍数。\label{u-ux4e3aux5947ux6570ux6216-4mid-u}
取 $b=1,L=u^2$。当 $u\ge3$ 时由引理\ref{lem:sixseven-graph}从 $U$ 中取 $u^2$ 个四体等模二均匀态，即满足式\eqref{eq:endpoint-12}；$u=1$ 时取一维单位向量。
 
\noindent (ii) $u=2v$，$v$ 为奇数。\label{u2v-ux4e14-v-ux4e3aux5947ux6570}
取 $b=2,L=2v^2$。在二元六体轮图态中指定两个不同的顶点 $T,F$，将 $T$ 投影到 $|h\rangle$ 并归一化，得 $\eta_h$（$h=0,1$）。由原态三均匀性，各 $\eta_h$ 二均匀，且在 $F,J$ 上的交叉偏迹为 $\mathbf1_{h=h'}I_4/4$。将 $\eta_h$ 与 (i) 中的 $v^2$ 个四体态按相应方取张量积，即得式\eqref{eq:endpoint-12}。两种情形均有 $bL=u^2$。


\begin{proof}[定理\ref{th:endpoint-upper}的证明]
取 $h$ 个 $\Theta_s$ 和式\eqref{eq:endpoint-11}得到的 $c$ 个相位变换后的 $\Theta_r$，分别记为 $\Theta_{r_l}^{(l)}$，$r_l=s$ 或 $r$。分别与不同的 $\kappa_l$ 按对应方取张量积，再将第一方取正交直和（嵌入记为 $\iota_l$），得
\begin{equation}\label{eq:endpoint-14}
```

### eq:endpoint-14

```latex


\begin{proof}[定理\ref{th:endpoint-upper}的证明]
取 $h$ 个 $\Theta_s$ 和式\eqref{eq:endpoint-11}得到的 $c$ 个相位变换后的 $\Theta_r$，分别记为 $\Theta_{r_l}^{(l)}$，$r_l=s$ 或 $r$。分别与不同的 $\kappa_l$ 按对应方取张量积，再将第一方取正交直和（嵌入记为 $\iota_l$），得
\begin{equation}\label{eq:endpoint-14}
 |\Psi\rangle=\sum_{l=1}^{h+c}\sqrt{\frac{bd r_l}{m}}\,
 (\iota_l\otimes I)\bigl(|\Theta_{r_l}^{(l)}\rangle\otimes|\kappa_l\rangle\bigr),
 \qquad m=bd(sh+rc).
\end{equation}
保留第一方及另一方时，由式\eqref{eq:endpoint-12}，不同组的交叉偏迹为零，同组约化为最大混合态且权重与第一方维数成正比。保留其余两方时，迹去第一方消去交叉项；各 $\kappa_l$ 的约化均为 $I_{u^2}/u^2$，前 $h$ 个 $\Theta_s$ 的约化为最大混合态，后 $c$ 个态权重相同，其平均约化亦为最大混合态。因此 $\Psi$ 二均匀；由所取权重，各振幅的模均为 $1/\sqrt{mstQ^4}$。特别地，取 $d=t$、$h=L$、$c=0$，由 $s\le t$ 及 $bL=(Q/t)^2$，得 $m=sQ^2/t$。
\end{proof}
```

### ux4e0aux7aefux548cux4e00ux6bb5ux8fdeux7eedux7684ux7b49ux5deeux6570ux5217

```latex
\end{equation}
保留第一方及另一方时，由式\eqref{eq:endpoint-12}，不同组的交叉偏迹为零，同组约化为最大混合态且权重与第一方维数成正比。保留其余两方时，迹去第一方消去交叉项；各 $\kappa_l$ 的约化均为 $I_{u^2}/u^2$，前 $h$ 个 $\Theta_s$ 的约化为最大混合态，后 $c$ 个态权重相同，其平均约化亦为最大混合态。因此 $\Psi$ 二均匀；由所取权重，各振幅的模均为 $1/\sqrt{mstQ^4}$。特别地，取 $d=t$、$h=L$、$c=0$，由 $s\le t$ 及 $bL=(Q/t)^2$，得 $m=sQ^2/t$。
\end{proof}

\medskip\noindent\textbf{第一方维数的构造}\label{ux4e0aux7aefux548cux4e00ux6bb5ux8fdeux7eedux7684ux7b49ux5deeux6570ux5217}

以下先取 $d=t$ 且 $2\le s\le t$，这样 $s^2\le dt$。

若 $L\ge(s-1)(2s-1)$，还可取得
\begin{equation}\label{eq:endpoint-15}
 m=btj,\qquad s\le j\le sL-s.
```

### eq:endpoint-15

```latex

以下先取 $d=t$ 且 $2\le s\le t$，这样 $s^2\le dt$。

若 $L\ge(s-1)(2s-1)$，还可取得
\begin{equation}\label{eq:endpoint-15}
 m=btj,\qquad s\le j\le sL-s.
\end{equation}
事实上，$s\mid j$ 时取 $h=j/s,c=0$；若 $j=sh_0+a$、$1\le a<s$，取 $h=h_0-1,c=s+a,r=1$，则 $h\ge0,c\ge s$；当 $s\le j\le sL-(s-1)(2s-1)$ 时，$h+c\le L$。另取 $s\le c\le L$、$h=L-c,r=s-1$，得 $j=sL-c$，覆盖 $(s-1)L\le j\le sL-s$。由于 $L\ge(s-1)(2s-1)$，两段相接。

\medskip\noindent\textbf{$(s,t)=(2,3)$ 与 $(3,2)$}\label{ux7684ux4e24ux79cdux4f7fux7528ux65b9ux5411}
取 $s=2,t=d=3$，由式\eqref{eq:endpoint-15}及定理\ref{th:endpoint-upper}得到下表前两行。再取 $s=3,t=d=2$，在定理\ref{th:endpoint-upper}中取 $h=0,r=1$、$3\le c\le L$，交换末两方，得到表中后两行。
```

### ux7684ux4e24ux79cdux4f7fux7528ux65b9ux5411

```latex
 m=btj,\qquad s\le j\le sL-s.
\end{equation}
事实上，$s\mid j$ 时取 $h=j/s,c=0$；若 $j=sh_0+a$、$1\le a<s$，取 $h=h_0-1,c=s+a,r=1$，则 $h\ge0,c\ge s$；当 $s\le j\le sL-(s-1)(2s-1)$ 时，$h+c\le L$。另取 $s\le c\le L$、$h=L-c,r=s-1$，得 $j=sL-c$，覆盖 $(s-1)L\le j\le sL-s$。由于 $L\ge(s-1)(2s-1)$，两段相接。

\medskip\noindent\textbf{$(s,t)=(2,3)$ 与 $(3,2)$}\label{ux7684ux4e24ux79cdux4f7fux7528ux65b9ux5411}
取 $s=2,t=d=3$，由式\eqref{eq:endpoint-15}及定理\ref{th:endpoint-upper}得到下表前两行。再取 $s=3,t=d=2$，在定理\ref{th:endpoint-upper}中取 $h=0,r=1$、$3\le c\le L$，交换末两方，得到表中后两行。
\[
\begin{array}{cc|ccc|l}
(s,t)&Q&u&b&L&m\\\hline
(2,3)&12&4&1&16&3j\ (2\le j\le30),\ 96\\
(2,3)&18&6&2&18&6j\ (2\le j\le34),\ 216\\
```

### lem:endpoint-complement

```latex
\]
当 $Q=12$ 时，另取 $d=4,s=2,t=3,h=1,c=0$，得 $m=8$。对于推论\ref{cor:smallQ}中其他需构造等模态的参数，尚余 $Q=18,m=210$，由下述投影构造得到。

\paragraph{互补投影}
\begin{lemma}\label{lem:endpoint-complement}
设 $\Phi$ 是 $(U,Q,Q,sQ,tQ)$ 上的二均匀纯态，$P$ 为第一方上秩为 $m$ 的正交投影，$1\le m<U$。若 $P$ 投影后的归一化态 $\Phi_P$ 二均匀，则 $I-P$ 投影后的归一化态 $\Phi_{I-P}$ 亦二均匀。
\end{lemma}
\begin{proof}
由第一方约化为 $I_U/U$，两个投影态的范数平方分别为 $m/U$ 和 $(U-m)/U$。又任意含第一方的二体约化均为最大混合态，投影并归一化后分别得到 $P/m$、$(I-P)/(U-m)$ 与另一方最大混合态的张量积。对其余任意两方 $J,K$，有
\[
 \rho_{JK}(\Phi)=\frac mU\rho_{JK}(\Phi_P)+\frac{U-m}{U}\rho_{JK}(\Phi_{I-P}).
```

### ux5728-s2-uqt2v-ux65f6ux5d4cux5165-2t-ux7ef4ux5206ux652f

```latex
由 $\Phi,\Phi_P$ 二均匀即得 $\Phi_{I-P}$ 二均匀，其第一方维数为 $U-m$。
\end{proof}

\begin{proof}[定理\ref{th:endpoint-multiple}的证明]
式\eqref{eq:endpoint-15}所得态均可由维数 $(U,Q,Q,sQ,tQ)$ 的二均匀态投影得到：在式\eqref{eq:endpoint-14}中以 $V_e^{(s)}$ 替代 $V_e^{(r)}$，保留各组相位并填满未用的组，再将相应组的 $R$ 投影到前 $r$ 个基向量，未用的组投影为零。投影后各组的范数平方为 $bd r_l/U$，归一化后即恢复式\eqref{eq:endpoint-14}。特别地，$b=1$ 时得到 $t$ 的倍数 $st\le m\le U-st$ 及 $m=U$。以下处理定理中 $s=2,u=2v$（$v$ 奇）的剩余两种维数 $2t,U-2t$。\label{ux5728-s2-uqt2v-ux65f6ux5d4cux5165-2t-ux7ef4ux5206ux652f}

取 $d=t$，$g=t^2$，$U=2Q^2/t=8tv^2$。构造 $U$ 维第一方的态时，将全部 $L=2v^2$ 组中的 $V_e^{(2)}$ 换为 $W_e=V_e^{(2)}F_2^\dagger$，$F_2$ 为二阶归一化 Fourier 矩阵。此操作只在 $R$ 上附加同一酉变换，故保持二均匀性。以 $a$ 编号 (i) 中的 $v^2$ 个四体态 $\tau_a$，将 (ii) 中 $T$ 的两个投影分支重新叠加，恢复二元六体轮图态 $\Gamma_2$。记 $|\Phi_2\rangle=(|00\rangle+|11\rangle)/\sqrt2$，则第一方维数为 $U$ 的态可写为
\begin{equation}\label{eq:endpoint-17}
 |\Psi_U\rangle=\frac1{v\sqrt g}\sum_{a,e}|a\rangle_{A_v}|e\rangle_E|\varphi_e\rangle
 \otimes(I_R\otimes W_e)|\Phi_2\rangle_{RD_1}
 \otimes|\Gamma_2\rangle_{TFB_2C_2D_2E_2}\otimes|\tau_a\rangle.
```

### eq:endpoint-17

```latex
\begin{proof}[定理\ref{th:endpoint-multiple}的证明]
式\eqref{eq:endpoint-15}所得态均可由维数 $(U,Q,Q,sQ,tQ)$ 的二均匀态投影得到：在式\eqref{eq:endpoint-14}中以 $V_e^{(s)}$ 替代 $V_e^{(r)}$，保留各组相位并填满未用的组，再将相应组的 $R$ 投影到前 $r$ 个基向量，未用的组投影为零。投影后各组的范数平方为 $bd r_l/U$，归一化后即恢复式\eqref{eq:endpoint-14}。特别地，$b=1$ 时得到 $t$ 的倍数 $st\le m\le U-st$ 及 $m=U$。以下处理定理中 $s=2,u=2v$（$v$ 奇）的剩余两种维数 $2t,U-2t$。\label{ux5728-s2-uqt2v-ux65f6ux5d4cux5165-2t-ux7ef4ux5206ux652f}

取 $d=t$，$g=t^2$，$U=2Q^2/t=8tv^2$。构造 $U$ 维第一方的态时，将全部 $L=2v^2$ 组中的 $V_e^{(2)}$ 换为 $W_e=V_e^{(2)}F_2^\dagger$，$F_2$ 为二阶归一化 Fourier 矩阵。此操作只在 $R$ 上附加同一酉变换，故保持二均匀性。以 $a$ 编号 (i) 中的 $v^2$ 个四体态 $\tau_a$，将 (ii) 中 $T$ 的两个投影分支重新叠加，恢复二元六体轮图态 $\Gamma_2$。记 $|\Phi_2\rangle=(|00\rangle+|11\rangle)/\sqrt2$，则第一方维数为 $U$ 的态可写为
\begin{equation}\label{eq:endpoint-17}
 |\Psi_U\rangle=\frac1{v\sqrt g}\sum_{a,e}|a\rangle_{A_v}|e\rangle_E|\varphi_e\rangle
 \otimes(I_R\otimes W_e)|\Phi_2\rangle_{RD_1}
 \otimes|\Gamma_2\rangle_{TFB_2C_2D_2E_2}\otimes|\tau_a\rangle.
\end{equation}
其中 $\tau_a$ 的四方依次为 $B_v,C_v,D_v,E_v$。五个合并方及其维数如下：
\[
```

### app:rank-two

```latex

特别地，$Q=18,t=3$ 时，互补投影给出 $m=216-6=210$，推论\ref{cor:smallQ}中要求等模态的参数均得证。

\Needspace{5\baselineskip}
\subsection{公共因子为2时的投影构造}\label{app:rank-two}
采用引理\ref{aux:rank}中的记号，以下处理 $Q=2$ 且 $M>1$ 的情形。
当 $Q=2$ 时，$M=2$ 或 $4$，且 $u,v\ge2$。取四比特态
\[
 \varphi=\tfrac12\sum_{b,c=0}^1\ket{b,c,b,b\oplus c}_{I_1I_2O_1O_2}.
\]
其单体约化为 $I_2/2$，六个二体约化中仅有
```

### sec:coverage

```latex
 u^{-1}\sum_{i\in[u]}W_iXW_i^\dagger=0
\]
（旋转一周的正弦、余弦和为零），故其约化亦为最大混合态。若 $M=4$，保留两个输入比特，$\rho_*$ 为秩 $uv$ 的归一化投影；若 $M=2$，迹去一个输入比特，每个正交的 $(i,j)$ 块的非零谱为 $(1/2,1/2)$，故所得归一化投影的秩为 $2uv$。按 $u_i$ 的位置放置输入因子，补上一维因子，再逐方张量 $h_1,h_2,h_3$ 维最大混合态，即得秩 $R_0$ 的所需归一化投影。

\section{与已有结果的比较}\label{sec:coverage}
Pang、Zhang 与 Zhang\cite[定理1]{pangq}已证明：给定 $\operatorname{IrMOA}(n^2,m+2,n^2d^m,2)$ 可构造相应的 $\operatorname{QMOA}(n^2,m+2,n^2d^m,2)$，其中 $n^2d^m$ 表示两个 $n$ 维方与 $m$ 个 $d$ 维方。取 $m=3$ 并重排列，得到参数 $(d,d,d,n,n)$ 的构造。当 $n=Qs$、$d=Q$、$s^2\le Q$ 且 $Q\ge3$ 为奇数或四的倍数时，与定理\ref{th:commongcd}的 $s=t$ 情形有交集。该文献以相应 IrMOA 存在为前提，不能据此断言上述交集中的 IrMOA 全部存在。本文直接给出各列水平数的充分条件，不将已有转换方法本身视为新的结果。

Shi 等\cite{shi}已给出 $(2,2,2,2,4)$、$(2,2,4,4,4)$ 和 $(2,4,4,4,4)$ 的纯态，五比特二均匀态亦为已知圈图态。Chen 等\cite[定理1、2]{chen2026} 明确给出 $q\ge2$ 时的 $(q^2,q,q,q,q)$ 与 $(2q,q,q,q,q)$ 纯码参数；其推论3明确给出 $m\mid q$、$q\ge4$ 且 $q\notin\{6,10\}$ 的情形（取非平凡第一方维数 $m\ge2$）。其推论1(ii)还给出 $q=ab\ne6$（$2\le a\le b$）的相应五体纯码参数。Feng 等\cite[作者版定理15]{feng}覆盖 $m\mid q$、$\gcd(q,24)=1$ 的分支。其有限域二次相位构造（作者版定理16--20及推论18、21）也可用于底数相同的整数幂情形：推论18处理单素数的情形，定理20及推论21进一步考虑多个素因子的情形。这里区分文献明确给出的纯态参数、由文献构造进一步推得的范围以及本文直接证明的充分条件。纯码或纯态的结论不等同于文献已经明文陈述相应 QMOA 定理。为准确说明文献构造所覆盖的参数范围，以下直接核对相应矩阵的满秩条件，而不将文献推论另列为本文主定理。

与本文相关的近期研究还包括 Ball 与 Zhang\cite{ballzhang2026} 关于不同维数子系统上的量子纠错码的稳定子构造与 Singleton 界，以及 González-Lociga 与 Ball\cite{gonzalezball2026} 关于混合维数 MacWilliams 恒等式及相应的量子码和绝对最大纠缠态的界。上述研究中按维数定义的纠缠条件与本文要求任意两个子系统的约化态均为最大混合态的条件有所不同。本文研究的是后一条件所对应的强度二 QMOA 的存在性。

```

### eq:coverage-prob

```latex

与本文相关的近期研究还包括 Ball 与 Zhang\cite{ballzhang2026} 关于不同维数子系统上的量子纠错码的稳定子构造与 Singleton 界，以及 González-Lociga 与 Ball\cite{gonzalezball2026} 关于混合维数 MacWilliams 恒等式及相应的量子码和绝对最大纠缠态的界。上述研究中按维数定义的纠缠条件与本文要求任意两个子系统的约化态均为最大混合态的条件有所不同。本文研究的是后一条件所对应的强度二 QMOA 的存在性。

设 $M$ 是 $p$ 元域上均匀随机的 $r\times c$ 矩阵，$r\le c$，$r\ge1$。对偶空间每个一维子空间选取一个非零向量 $v$，事件 $v^{\mathsf T}M=0$ 的概率为 $p^{-c}$。对所有这些一维子空间使用并集上界，
\begin{equation}\label{eq:coverage-prob}
\Pr(\operatorname{rank}M<r)\le\frac{p^r-1}{p-1}p^{-c}
<\frac{p^{r-c}}{p-1}.
\end{equation}
在随机对称二次相位矩阵中，任意跨割块的各项均独立均匀；不同跨割块不要求独立。对于最多五个维数大于1的因子，只要每个所需两方跨割块满足 $r\le c$，$p>10$ 时十个失秩事件的概率之和严格小于 $10/(p-1)\le1$。这也核实了定理\ref{th:rt}后的文献比较。

对于定理\ref{th:powers}的五个正指数，设 $L=\sum_i e_i$。二体保留的行数为 $r=e_i+e_j$，列数为 $c=L-r$。若无等号 $r=c$，十个跨割块的总失秩概率小于 $10/[p(p-1)]$。若存在等号，则任意两个满足 $r=c$ 的二元组必有公共下标，否则四个指数之和为 $L$，与第五个指数为正矛盾。两两相交的二元组或者有公共下标（至多四个），或者包含于一个三元组（至多三个）。故至多四个二元组满足 $r=c$。此时 $L$ 为偶数，其余二元组均有 $c-r\ge2$。由式\eqref{eq:coverage-prob}，总失秩概率小于或等于
```

### app:verification

```latex
\]
故对底数的所有素因子均不小于7的分支，逐素数应用该文二次相位构造并张量合并亦可得到二均匀纯态。本文定理\ref{th:powers}则不要求此素因子下界。由命题\ref{pr:equiv}，已有二均匀纯态的参数同时具有 QMOA 存在性。本文的贡献在于新的充分条件及独立构造；上述比较并非全面的优先权判定。


\section{特殊参数的构造及验证}\label{app:verification}
记 $p(\ell)$ 为乘积基坐标，$A(\ell)$ 为去掉公共归一化因子后的振幅。先合并相同基坐标的振幅，使 $\ell$ 遍历互异的非零项。令 $N=\sum_\ell|A(\ell)|^2$。对任意两方 $T$，按补集坐标分组，所得未归一化的约化矩阵为
\[
 M_T(i,j)=\sum_{\substack{p_T(\ell)=i,\ p_T(\ell')=j\\
                         p_{T^c}(\ell)=p_{T^c}(\ell')}}
 A(\ell)\overline{A(\ell')}.
\]
```

### app:23444-gram

```latex
由二均匀态的定义，只须验证 $d_TM_T=NI_T$ 对所有 $|T|=2$ 成立。对于 $M$ 阶单位根相位，计算可在整数环 $\Z[X]/(\Phi_M(X))$ 中进行，其中 $\Phi_M$ 为第 $M$ 个分圆多项式，复共轭用 $X\mapsto X^{-1}$ 表示。对定理\ref{th:cases}情形(1)的纯态，取 $z=e^{\pi i/8}$，并将原振幅乘以 $\sqrt{192}$；由 $2c=z+z^{-1}$、$2s=(z-z^{-1})/z^4$、$2h=z^2+z^{-2}$、$i=z^4$，全部放大后的振幅属于 $\Z[z]/(z^8+1)$。矩阵元用次数小于8的整数多项式表示，故可精确检验等式。

随文核验程序包括定理\ref{th:cases}前三个参数的十个二体约化矩阵、定理\ref{pr:33444}的全部二次多项式与不动点估计、附录\ref{app:six-proof}和\ref{app:ten-proof}的相位表、附录\ref{app:2891212-detail}的九个向量的投影和，以及定理\ref{th:aux}、\ref{th:sixdual}、\ref{th:seven}的部分参数和中间等式的精确核验。一般参数的存在性由正文及附录的理论证明给出。

\subsection{\texorpdfstring{维数 $(2,3,4,4,4)$ 的约化态计算}{维数 (2,3,4,4,4) 的约化态计算}}\label{app:23444-gram}
沿用定理\ref{th:cases}情形(1)的记号。此处 $G_T=48(\proj{\Psi_0})_T$。

\medskip\noindent (a) 保留 $AB$ 或 $AR$（$R\in\{C,D,E\}$）。
保留 $AB$ 时，被迹去的 $D,E$ 唯一确定 $e,d$。若 $b=b'$，由式\eqref{eq:23444-row}，$G_{AB}$ 的相应块为 $4H_bH_b^\dagger=8I_2$。若 $b\ne b'$ 且 $u_b\ne u_{b'}$，则被迹去的 $C$ 坐标不同；若 $b\ne b'$ 且 $u_b=u_{b'}$，则 $v_b\ne v_{b'}$，对 $e$ 求和给出 $\sum_e\chi((v_b+v_{b'})e)=0$。故 $G_{AB}=8I_6$。

保留 $AR$ 时，两个被迹去的其余因子及 $b$ 确定 $e,d$，因此不同的 $R$ 坐标不能配对。固定一个 $R$ 坐标和任意 $b,d$，唯一确定 $e$；由式\eqref{eq:23444-row}，每个相同 $R$ 坐标所对应的 $A$ 块为 $\sum_{b=0}^2H_bH_b^\dagger=6I_2$。故 $G_{AR}=6I_8$。
```

### eq:23444-data

```latex
CD&r_C+r_D&1&\alpha
\end{array}
\]
这里 $r_C,r_D,r_E$ 表示第一项相应的保留坐标，$d_0'$ 由第二项的相同公式给出。若不满足 $e'+e=\kappa\delta$，该矩阵元为零；满足时，该条件与 $b$ 无关（$e$ 和 $e'$ 的公共 $u_b$ 项相消），而 Gram 元素为
\begin{equation}\label{eq:23444-data}
\sum_{b=0}^2\chi(v_b\kappa\delta)
 F_b(d_0+\mu u_b,d_0'+\mu u_b).
\end{equation}
若 $\delta=0$，配对条件强制 $e'=e$，所以两个保留坐标字相同；$F_0,F_1$ 的对角元之和为2，$F_2$ 的对角元为1，式\eqref{eq:23444-data} 等于3。若 $\delta\notin\{0,\beta\}$，三个 $F_b$ 对应的非对角元均为零。余下 $\delta=\beta$。取 $d_0\in\{0,1\}$，由上表、$\chi(\beta)=-1$ 和 $\chi(\alpha\beta)=\chi(1)=1$，式\eqref{eq:23444-data} 的三个加项分别如下：
\[
\begin{array}{c|ccc}
```

### app:33444-polys

```latex
\end{array}
\]
每行之和为零；$d_0\in\{\alpha,\beta\}$ 的情形取共轭即得。故 $G_{DE}=G_{CE}=G_{CD}=3I_{16}$，从而全部十个 $G_T$ 均满足 $G_T=48I_T/d_T$。

\subsection{\texorpdfstring{维数 $(3,3,4,4,4)$ 的多项式及系数验证}{维数 (3,3,4,4,4) 的多项式及系数验证}}\label{app:33444-polys}
下面给出定理\ref{pr:33444}所用的向量系数、多项式及整数运算。

\paragraph{五体向量的系数。}三个四维方的基用 $\{0,1,2,3\}$ 标记，$\oplus$ 表示比特异或。定义
\[
 (F(0),F(1),F(2),F(3))=(0,2,3,1),\qquad (T(0),T(1),T(2),T(3))=(0,0,1,1).
\]
```

### app:36888-detail

```latex
\]
以上等式、不等式及各约化矩阵的多项式恒等式可运行随文程序
\texttt{verify\_QMOA\_33444.py} 复核；全部比较均用整数运算。

\subsection{\texorpdfstring{维数 $(3,6,8,8,8)$ 的约化态计算}{维数 (3,6,8,8,8) 的约化态计算}}\label{app:36888-detail}
沿用定理\ref{th:cases}情形(2)的记号。只须验证各二体约化态的非对角元为零。

(a) 保留 $CD,CE,DE$。此时三阶单位根相位差与外部比特无关，余下条件为 $(\Gamma\delta)_{J^c}=0$。三个解空间的非零向量的支撑及用于求和消项的三元变量如下：
\[
\begin{array}{c|ccc}
CD&\{1\}(a)&\{4\}(b)&\{1,4\}(a)\\
```

### app:23336-detail

```latex
\]
横线表示不相容，$0$ 表示零解。各列可用所给 $Q$ 的线性化按行求解，例如 $BC$ 的左端为 $(\delta_2,\delta_0+\delta_1,\delta_0,\delta_0+\delta_3)$。前三行的每个余项满足 $\delta_4=\delta_7=h_1(\delta)=h_2(\delta)=0$，于是外部 $b$ 只带因子 $\omega_3^{(a-a')b}$，求和为零。后三行同理用 $\delta_1=\delta_7=f_1(\delta)=f_2(\delta)=0$，对 $a$ 求和。故全部非对角元为零。

\Needspace{5\baselineskip}
\subsection{\texorpdfstring{维数 $(2,3,3,3,6)$ 的约化态计算}{维数 (2,3,3,3,6) 的约化态计算}}\label{app:23336-detail}
沿用定理\ref{th:cases}情形(3)的记号。36个基串互异且振幅模为 $1/6$，故 $\psi$ 归一化。

(a) 保留 $AE$。被迹去的三个坐标确定 $(x,y,b)$。若 $a\ne a'$，随 $y$ 求和的相位差为 $(a'-a)(1+b)y$，其和为零；各对角元有三项，均为 $1/12$。

(b) 保留 $RE$，或保留其补集中两个因子。对任一 $R\in\{B,C,D\}$，以 $(b,t,R)$ 编展平矩阵行，$(a,S,T)$ 编列，其中 $t=x-y+a$，$S,T$ 是另两个三维方。固定 $a,b$ 后，$(R,t)$ 和 $(S,T)$ 都分别唯一恢复 $(x,y)$。同一 $a$ 的不同列无共同支撑，每列含两个模为 $1/6$ 的项。比较 $a=0,1$ 两列，第一列在 $b=0$ 的坐标记 $(X,Y)$，第二列的坐标增量为 $(u,v)$。同一矩阵行要求 $u-v=-1$ 并保持 $R$ 不变。代入 $f$ 得
\[
```

### app:2891212-detail

```latex
\]
对应 $(S,T)$ 的增量与 $b$ 无关，故两列或无共同支撑，或在两个 $b$ 下各有一个共同非零元，后者因 $(-1)^b$ 相消。由方阵的列正交，两侧均为最大混合态。三个这样的平衡分割再加 $AE$，涵盖全部二体约化态。最后在 $D$ 和 $E$ 的三维因子上作 Fourier 变换，固定未变换的 $(a,b,x,y)$ 时仅一项贡献，故得到各坐标等模的纯态。

\Needspace{5\baselineskip}
\subsection{\texorpdfstring{维数 $(2,8,9,12,12)$ 的构造及验证}{维数 (2,8,9,12,12) 的构造及验证}}\label{app:2891212-detail}
沿用定理\ref{th:cases}情形(4)的记号。先构造九个酉算子，再计算二体约化态。
设 $e_0,e_1,e_2,e_3$ 是 $\mathbb{R}^4$ 的标准基，$R$ 固定 $e_0,e_1$，并在 $\operatorname{span}\{e_2,e_3\}$ 中旋转 $2\pi/3$。选取以下四组单位向量：
\[
\{e_1,e_2,e_3\},\qquad
\left\{
 R^j\left(\tfrac{\sqrt3}{2}e_0+\tfrac12e_2\right),
```

### eq:abcqq-twirl

```latex
U(v)=v_0 I+\mathrm i(v_1X+v_2Y+v_3Z),
\qquad U_i=U(v_i),\quad W_i=P_{g_i}\otimes U_i.
\]
由 Pauli 算子的乘法关系，$U(v)$ 在 $\|v\|=1$ 时为酉。对同组向量，$\Tr(U(v_i)^{\dagger}U(v_j))=2v_i^{\mathsf T}v_j$；对异组向量，$\Tr(P_{g_i}^{\dagger}P_{g_j})=0$。故 $\Tr(W_i^{\dagger}W_j)=4\delta_{ij}$。又由前述投影和等式，对任意二阶算子 $T$，
\begin{equation}\label{eq:abcqq-twirl}
\frac19\sum_{i=0}^8U(v_i)T U(v_i)^\dagger
=\frac14(T+XTX+YTY+ZTZ)
=\frac{\Tr T}{2}I_2.
\end{equation}

在 $ABC\mid DE$ 分割上，态 $\psi$ 展开为
```

### app:adjacent

```latex
\]
其中 $\Tr(W_j^{\dagger}W_i)I_{F_4}/16$ 来自对 $(W_iW_j^\dagger\otimes I_{F_4})/16$ 取 $Q$ 的偏迹。由迹正交性，非对角块为零，对角块为 $I_{F_4F_3}/108$，从而 $\rho_{CF}=I_{108}/108$。故 $\psi$ 二均匀。

\Needspace{7\baselineskip}
\section{定理\ref{th:adjacent}的补充证明}\label{app:adjacent}
记 $b=q-1$。

\subsection{三个奇因子及二的整数幂}\label{app:adj-pair-cases}
(1) $q=abc$，其中 $a,b,c\ge3$ 均为奇数。

取 $G=\Z_a\times\Z_b\times\Z_c$、$\beta=2I$。将第三坐标的非零值两两配对。对每对 $(t,t')$，按 $a\times b$ 网格的蛇形次序排列点对 $\{(u,v,t),(u,v,t')\}$，相邻两组采用相反次序。再将第三坐标为零的点两两配对，第一对选取与前组末点第一坐标相同的两个点，其余任意配对，最后余一个单点。于是相邻点对（包括最后的单点）至少有一个共同坐标。依次将点对放在排列的对称位置 $(i,q-1-i)$，单点置于正中。每对边的所有端点有一个共同坐标，取该坐标为零的子群 $H_j$，则 $H_j+\beta H_j=H_j\ne G$。
```

### app:adj-pair-cases

```latex
\Needspace{7\baselineskip}
\section{定理\ref{th:adjacent}的补充证明}\label{app:adjacent}
记 $b=q-1$。

\subsection{三个奇因子及二的整数幂}\label{app:adj-pair-cases}
(1) $q=abc$，其中 $a,b,c\ge3$ 均为奇数。

取 $G=\Z_a\times\Z_b\times\Z_c$、$\beta=2I$。将第三坐标的非零值两两配对。对每对 $(t,t')$，按 $a\times b$ 网格的蛇形次序排列点对 $\{(u,v,t),(u,v,t')\}$，相邻两组采用相反次序。再将第三坐标为零的点两两配对，第一对选取与前组末点第一坐标相同的两个点，其余任意配对，最后余一个单点。于是相邻点对（包括最后的单点）至少有一个共同坐标。依次将点对放在排列的对称位置 $(i,q-1-i)$，单点置于正中。每对边的所有端点有一个共同坐标，取该坐标为零的子群 $H_j$，则 $H_j+\beta H_j=H_j\ne G$。

(2) $q=2^e$，$e\ge4$。取 $G=(\F_{2^e},+)$，$\beta x=\alpha x$，其中 $\alpha\notin\{0,1\}$。取 $\langle1\rangle$ 的陪集代表 $r_0,\ldots,r_{q/2-1}$，将其依次排列于前半段，后半段按逆序排列 $r_j+1$。每对不同的边的四个端点之差由 $1$ 与相邻代表之差 $\delta$ 生成。故只需证明 $\dim_{\F_2}\langle1,\alpha,\delta,\alpha\delta\rangle<e$。当 $e\ge5$ 时显然成立。当 $e=4$ 时，取次数为4的 $\alpha$；$\alpha,\alpha^{-1},(1+\alpha)^{-1}$ 在 $\F_{16}/\langle1\rangle$ 中线性无关。事实上，若有线性关系，乘 $\alpha(1+\alpha)$，即得次数至多3的非零多项式在 $\alpha$ 处为零，矛盾。以这三个方向为基，按 Gray 序排列八个陪集代表（相邻代表仅差一个基向量）。此时 $\delta,\alpha\delta,(1+\alpha)\delta$ 至少有一个属于 $\langle1,\alpha\rangle$，故上式左侧至多为3。于是取 $H_j=\langle1,\delta\rangle$，有 $H_j+\beta H_j\ne G$，式\eqref{eq:adj-pair}适用。

```

### app:adj-even-product

```latex
取 $G=\Z_a\times\Z_b\times\Z_c$、$\beta=2I$。将第三坐标的非零值两两配对。对每对 $(t,t')$，按 $a\times b$ 网格的蛇形次序排列点对 $\{(u,v,t),(u,v,t')\}$，相邻两组采用相反次序。再将第三坐标为零的点两两配对，第一对选取与前组末点第一坐标相同的两个点，其余任意配对，最后余一个单点。于是相邻点对（包括最后的单点）至少有一个共同坐标。依次将点对放在排列的对称位置 $(i,q-1-i)$，单点置于正中。每对边的所有端点有一个共同坐标，取该坐标为零的子群 $H_j$，则 $H_j+\beta H_j=H_j\ne G$。

(2) $q=2^e$，$e\ge4$。取 $G=(\F_{2^e},+)$，$\beta x=\alpha x$，其中 $\alpha\notin\{0,1\}$。取 $\langle1\rangle$ 的陪集代表 $r_0,\ldots,r_{q/2-1}$，将其依次排列于前半段，后半段按逆序排列 $r_j+1$。每对不同的边的四个端点之差由 $1$ 与相邻代表之差 $\delta$ 生成。故只需证明 $\dim_{\F_2}\langle1,\alpha,\delta,\alpha\delta\rangle<e$。当 $e\ge5$ 时显然成立。当 $e=4$ 时，取次数为4的 $\alpha$；$\alpha,\alpha^{-1},(1+\alpha)^{-1}$ 在 $\F_{16}/\langle1\rangle$ 中线性无关。事实上，若有线性关系，乘 $\alpha(1+\alpha)$，即得次数至多3的非零多项式在 $\alpha$ 处为零，矛盾。以这三个方向为基，按 Gray 序排列八个陪集代表（相邻代表仅差一个基向量）。此时 $\delta,\alpha\delta,(1+\alpha)\delta$ 至少有一个属于 $\langle1,\alpha\rangle$，故上式左侧至多为3。于是取 $H_j=\langle1,\delta\rangle$，有 $H_j+\beta H_j\ne G$，式\eqref{eq:adj-pair}适用。

\subsection{利用五列正交阵列的构造}\label{app:adj-even-product}
设 $q=hm$，$h$ 为偶数，$m\ge3$ 为奇数。由三张两两正交的 $h$ 阶拉丁方取正交阵列 $(s,c,d,e,Y)$，各列水平为 $[h]$，任意两列确定一行。 特别地，若 $h$ 为不小于4的素数幂，可取 $\F_h$ 上的 $(x,y,x+y,x+\alpha y,x+\beta y)$，其中 $\alpha,\beta$ 为不同的非0、1元素，任意两列均为可逆线性变换。

对每个 $s\in[h]$，取 $\Z_m$ 的排列 $\pi_s$，使首尾分别为 $s\bmod2$ 与 $(s+1)\bmod2$。记 $\zeta=\omega_m$，$B$ 方的正交规范基为 $e_{r,Y}$（$1\le r<m,\ Y\in[h]$）及 $f_s$（$1\le s<h$）。当 $j=ms+r$、$1\le r<m$ 时，若 $s$ 为偶数，取 $u_j=e_{r,Y}$；否则取 $u_j=e_{m-r,Y}$。
对 $1\le s<h/2$，令
\[
u_{ms}=\frac{f_s+\zeta^tf_{h-s}}{\sqrt2},\qquad
```

### eq:adj-product

```latex
u_{m(h-s)}=\frac{f_s-\zeta^tf_{h-s}}{\sqrt2},
\qquad u_{mh/2}=f_{h/2},
\]
并取 $u_0=u_q=0$。在每一阵列行及 $r,t\in[m]$ 上，令 $i=ms+r$、$k=\pi_s(r)$，并令 $\epsilon_i=2$（若 $m\mid i+1$），否则为1。构造
\begin{equation}\label{eq:adj-product}
\Psi=\frac1{q\sqrt b}\sum
\bigl(\sqrt i\,\zeta^{\epsilon_i t}\ket0 u_i+
\sqrt{b-i}\ket1 u_{i+1}\bigr)
\ket{(c,t),(d,t+k),(e,t+2k)}.
\end{equation}

```

### app:adj-odd

```latex
后三方任意两方的坐标确定阵列行及 $t,k$，因而确定 $i$。固定后三方中的任一方及其坐标，$s$ 遍历 $[h]$ 时 $Y$ 也恰遍历一次，故内部下标 $ms+r$ 的两次出现给出同一基向量。边界 $ms$ 的前后两项均有 $k=s\bmod2$，对应同一 $t$；又 $s,h-s$ 同奇偶，配对边界向量正交。故各下标 $1,\ldots,b$ 对应一组正交规范基。按定理\ref{th:adjacent}证明中 (1)、(2) 的计算，除 $AB$ 外的九个二体约化均为最大混合态。

保留 $AB$。在除以 $q^2b$ 前，$A=0$ 对角块中每个 $e_{r,Y}$ 的权重为 $m\sum_{s=0}^{h-1}(ms+r_s)=q^2/2$，其中偶数 $s$ 取 $r_s=r$，奇数 $s$ 取 $r_s=m-r$，每个 $(s,Y)$ 确定一行。对边界 $ms,m(h-s)$，按 $t$ 求和使非对角元消失；每个 $s$ 对应 $h$ 个阵列行，故 $f_s,f_{h-s}$ 的权重均为 $hm(ms+m(h-s))/2=q^2/2$。中央边界 $mh/2$ 的权重也是 $q^2/2$。$A=1$ 的权重为互补权重 $q-j$，同理得到 $q^2/2$。两个相邻的下标至多有一个是边界下标，由 $\epsilon_i$ 的定义，跨 $A$ 的每个非零矩阵元所含的 $\zeta$ 指数为1或2，对 $t$ 求和为零。因此 $\rho_{AB}=I_{AB}/(2b)$，式\eqref{eq:adj-product}给出二均匀态。

\subsection{其他奇数乘积的构造}\label{app:adj-odd}
设 $q=hm$，$h\ge11$、$m\ge3$ 均为奇数，且 $3\nmid h$。先给出通用的构造，再分别处理 $m\ge5$、$m=3$ 且 $h\ge13$ 的情形。$h=11,m=3$ 的相位选择见下一节。置 $\zeta=\omega_m$。

\paragraph{下标分组}
将 $1,\ldots,h-1$ 分为下列各组（组内按所列次序排列）：
\begin{equation}\label{eq:adj-odd-groups}
\begin{aligned}
```

### eq:adj-odd-groups

```latex
设 $q=hm$，$h\ge11$、$m\ge3$ 均为奇数，且 $3\nmid h$。先给出通用的构造，再分别处理 $m\ge5$、$m=3$ 且 $h\ge13$ 的情形。$h=11,m=3$ 的相位选择见下一节。置 $\zeta=\omega_m$。

\paragraph{下标分组}
将 $1,\ldots,h-1$ 分为下列各组（组内按所列次序排列）：
\begin{equation}\label{eq:adj-odd-groups}
\begin{aligned}
G_0&=\{(h+d)/2:d=-9,-1,3,7\},\\
G_1&=\{(h+d)/2:d=-7,-3,1,9\},\\
G_2&=\{(h-5)/2,(h+5)/2\},\\
G_d&=\{(h-d)/2,(h+d)/2\},\qquad d=11,13,\ldots,h-2 .
\end{aligned}
```

### eq:adj-odd-perm

```latex
G_d&=\{(h-d)/2,(h+d)/2\},\qquad d=11,13,\ldots,h-2 .
\end{aligned}
\end{equation}
对 $G_0,G_1,G_2$ 分别取 $e_s=0,1,2$，对 $G_{11+2j}$，当 $j$ 为偶数时取 $e_s=2$，为奇数时取 $e_s=0$。因此中间十项依次为 $(0,1,2,1,0,1,0,2,0,1)$，两端向外交替为 $2,0$。另取 $e_0=e_1+1,e_h=e_{h-1}+1$（模 $m$），则相邻 $e_s$ 不同。选 $\Z_m$ 的排列 $\pi_s$，使
\begin{equation}\label{eq:adj-odd-perm}
\pi_s(0)=e_s,\qquad \pi_s(m-1)=e_{s+1}.
\end{equation}
其余项按递增次序排列。

\paragraph{正交矩阵}
对 $G_0,G_1$ 分别取
```

### eq:adj-odd-r0

```latex
其余项按递增次序排列。

\paragraph{正交矩阵}
对 $G_0,G_1$ 分别取
\begin{equation}\label{eq:adj-odd-r0}
R_0=\frac1{4\sqrt2}
\begin{pmatrix}
0&2\sqrt6&2\sqrt2&0\\
\sqrt{14}&0&0&3\sqrt2\\
-3&-2&2\sqrt3&\sqrt7\\
3&-2&2\sqrt3&-\sqrt7
```

### eq:adj-odd-r1

```latex
-3&-2&2\sqrt3&\sqrt7\\
3&-2&2\sqrt3&-\sqrt7
\end{pmatrix},
\end{equation}
\begin{equation}\label{eq:adj-odd-r1}
R_1=\frac1{4\sqrt2}
\begin{pmatrix}
0&2\sqrt2&2\sqrt6&0\\
3\sqrt2&0&0&\sqrt{14}\\
-\sqrt7&-2\sqrt3&2&3\\
\sqrt7&-2\sqrt3&2&-3
```

### eq:adj-odd-average

```latex
D_0=\operatorname{diag}(-9,-1,3,7),\qquad
D_1=\operatorname{diag}(-7,-3,1,9).
\]
直接计算有 $R_\nu R_\nu^{\mathsf T}=I_4$，且
\begin{equation}\label{eq:adj-odd-average}
R_\nu D_\nu R_\nu^{\mathsf T}=
\begin{pmatrix}
0&0&\sqrt6/2&\sqrt6/2\\
0&0&3\sqrt{14}/2&-3\sqrt{14}/2\\
\sqrt6/2&3\sqrt{14}/2&0&(-1)^\nu 2\\
\sqrt6/2&-3\sqrt{14}/2&(-1)^\nu 2&0
```

### eq:adj-odd-r2

```latex
\sqrt6/2&-3\sqrt{14}/2&(-1)^\nu 2&0
\end{pmatrix}.
\end{equation}
四阶组取 $(n_0,n_1,n_2,n_3)=(0,0,1,2)$。对二元组取
\begin{equation}\label{eq:adj-odd-r2}
R_G=\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix},
\qquad (n_0,n_1)=(0,1).
\end{equation}
此时 $R_G\operatorname{diag}(-d,d)R_G^{\mathsf T}$ 的对角元为零。两类矩阵中，指数相同的不同方向之间的元素均为零。

\paragraph{五体态的构造}
```

### eq:adj-odd-inner

```latex
\operatorname{span}\{\ket{r,y}:1\le r<m,\ y\in\Z_h\}
\oplus\bigoplus_G\operatorname{span}\{\ket{G,\ell}:0\le\ell<|G|\}.
\]
其维数为 $b$。取单位模函数 $\gamma_s(x)$（下文指定）。记 $r_-=\min(r,m-r)$、$r_+=\max(r,m-r)$；当 $r<m/2$ 时 $\sigma_r=1$，否则 $\sigma_r=-1$。定义
\begin{equation}\label{eq:adj-odd-inner}
u_{ms+r}(x,t)=
\frac{\ket{r_-,x+3s}+\sigma_r\gamma_s(x)\ket{r_+,x+3s}}{\sqrt2}
\quad(1\le r<m,\ 0\le s<h).
\end{equation}
若 $s$ 属于组 $G$，且组内列号为 $c(s)$，定义
\begin{equation}\label{eq:adj-odd-boundary}
```

### eq:adj-odd-boundary

```latex
\frac{\ket{r_-,x+3s}+\sigma_r\gamma_s(x)\ket{r_+,x+3s}}{\sqrt2}
\quad(1\le r<m,\ 0\le s<h).
\end{equation}
若 $s$ 属于组 $G$，且组内列号为 $c(s)$，定义
\begin{equation}\label{eq:adj-odd-boundary}
u_{ms}(x,t)=\sum_{\ell=0}^{|G|-1}(R_G)_{\ell,c(s)}\zeta^{n_\ell t}\ket{G,\ell}.
\end{equation}
取 $u_0=u_q=0$。对 $i=ms+r$、$k=\pi_s(r)$，令
\begin{equation}\label{eq:adj-odd-state}
\begin{aligned}
\Psi=\frac1{q\sqrt b}\sum_{s=0}^{h-1}\sum_{r=0}^{m-1}\sum_{x\in\Z_h}\sum_{t\in\Z_m}
```

### eq:adj-odd-state

```latex
\begin{equation}\label{eq:adj-odd-boundary}
u_{ms}(x,t)=\sum_{\ell=0}^{|G|-1}(R_G)_{\ell,c(s)}\zeta^{n_\ell t}\ket{G,\ell}.
\end{equation}
取 $u_0=u_q=0$。对 $i=ms+r$、$k=\pi_s(r)$，令
\begin{equation}\label{eq:adj-odd-state}
\begin{aligned}
\Psi=\frac1{q\sqrt b}\sum_{s=0}^{h-1}\sum_{r=0}^{m-1}\sum_{x\in\Z_h}\sum_{t\in\Z_m}
&\left(\sqrt i\,\eta_i\zeta^{\epsilon_i t}\ket0_A u_i(x,t)
+\sqrt{b-i}\ket1_A u_{i+1}(x,t)\right)\\
&\otimes\ket{x,t}_C\ket{x+s,t+k}_D\ket{x+2s,t+2k}_E .
\end{aligned}
```

### eq:adj-odd-nine

```latex
其中 $|\eta_i|=1$、$\epsilon_i$ 为整数；后三方坐标分别模 $h,m$ 运算，权重及向量下标为普通整数。

\paragraph{含 $C,D,E$ 的二体约化}
后三方任意两方确定 $(s,k,x,t)$，继而确定 $r$。每个括号范数平方为 $b$，共 $q^2$ 项，故 $\Psi$ 归一化。固定 $J\in\{C,D,E\}$ 的坐标 $(y,v)$，分别记 $c=0,1,2$，则 $x=y-cs,t=v-ck$。由于 $3-c$ 在 $\Z_h$ 中可逆，$x+3s$ 随 $s$ 遍历 $\Z_h$；式\eqref{eq:adj-odd-inner}中 $r,m-r$ 给出正交向量。边界下标 $ms$ 的两次出现均有 $k=e_s$，且每组的 $e_s$ 恒定，故组内边界向量由同一对角酉矩阵作用于 $R_G$ 的各列得到。各下标对应的向量因而构成正交规范基，同一下标的两次出现相同。按定理\ref{th:adjacent}证明中 (1)、(2) 的计算，得到
\begin{equation}\label{eq:adj-odd-nine}
\rho_{CD}=\rho_{CE}=\rho_{DE}=I_{q^2}/q^2,\qquad
\rho_{BJ}=I_{bq}/(bq),\quad \rho_{AJ}=I_{2q}/(2q).
\end{equation}

\paragraph{$AB$ 的对角块}
令 $P_j(x,t)=\proj{u_j(x,t)}$。若 $\gamma_s$ 满足 $\sum_s\gamma_s(y-3s)=0$（任意 $y\in\Z_h$），则
```

### eq:adj-odd-weight

```latex
\end{equation}

\paragraph{$AB$ 的对角块}
令 $P_j(x,t)=\proj{u_j(x,t)}$。若 $\gamma_s$ 满足 $\sum_s\gamma_s(y-3s)=0$（任意 $y\in\Z_h$），则
\begin{equation}\label{eq:adj-odd-weight}
\sum_{x,t}\sum_{j=1}^b jP_j(x,t)=\frac{q^2}{2}I_b.
\end{equation}
事实上，每个内部二维空间 $(r,y),(m-r,y)$（$r<m/2$）的两个对角权重均为 $ms+m/2$，对 $s,t$ 求和得 $q^2/2$；非对角元为 $(2r-m)\overline{\gamma_s(y-3s)}/2$ 及其共轭，按假设求和为零。对边界组，由 $ms=m(h+d)/2$ 及式\eqref{eq:adj-odd-average}、\eqref{eq:adj-odd-r2}，加权矩阵 $R_G\operatorname{diag}(ms:s\in G)R_G^{\mathsf T}$ 的对角元为 $q/2$，其余元素或为零，或对 $t$ 求和后为零。再对 $x$ 求和得式\eqref{eq:adj-odd-weight}。因每个 $x,t$ 的 $u_j$ 构成正交规范基，互补权重 $q-j$ 的计算相同，故 $AB$ 的两个对角块均为 $I_b/(2b)$。

\paragraph{$m\ge5$ 的情形}
取 $\gamma_s(x)=\omega_h^x$，则 $\sum_s\gamma_s(y-3s)=0$。令 $\eta_i=1,\epsilon_i=1$，仅在 $i=ms-1$ 时，四阶组取 $\epsilon_i=3$，二元组取 $\epsilon_i=2$。$AB$ 的非对角块为 $K/(q^2b)$，其中
```

### eq:adj-odd-K

```latex
事实上，每个内部二维空间 $(r,y),(m-r,y)$（$r<m/2$）的两个对角权重均为 $ms+m/2$，对 $s,t$ 求和得 $q^2/2$；非对角元为 $(2r-m)\overline{\gamma_s(y-3s)}/2$ 及其共轭，按假设求和为零。对边界组，由 $ms=m(h+d)/2$ 及式\eqref{eq:adj-odd-average}、\eqref{eq:adj-odd-r2}，加权矩阵 $R_G\operatorname{diag}(ms:s\in G)R_G^{\mathsf T}$ 的对角元为 $q/2$，其余元素或为零，或对 $t$ 求和后为零。再对 $x$ 求和得式\eqref{eq:adj-odd-weight}。因每个 $x,t$ 的 $u_j$ 构成正交规范基，互补权重 $q-j$ 的计算相同，故 $AB$ 的两个对角块均为 $I_b/(2b)$。

\paragraph{$m\ge5$ 的情形}
取 $\gamma_s(x)=\omega_h^x$，则 $\sum_s\gamma_s(y-3s)=0$。令 $\eta_i=1,\epsilon_i=1$，仅在 $i=ms-1$ 时，四阶组取 $\epsilon_i=3$，二元组取 $\epsilon_i=2$。$AB$ 的非对角块为 $K/(q^2b)$，其中
\begin{equation}\label{eq:adj-odd-K}
K=\sum_{i=1}^{b-1}\sqrt{i(b-i)}\eta_i
\sum_{x,t}\zeta^{\epsilon_i t}\dy{u_i(x,t)}{u_{i+1}(x,t)}.
\end{equation}
式\eqref{eq:adj-odd-inner}、\eqref{eq:adj-odd-boundary}表明，对 $t$ 求和时，非边界相邻项的指数为 $1$，四阶组前后项分别为 $3-n_\ell,1+n_\ell$，二元组前后项为 $2-n_\ell,1+n_\ell$。这些指数均在 $1,2,3$ 中，模 $m$ 非零，故 $K=0$。因此
\begin{equation}\label{eq:adj-odd-AB}
\rho_{AB}=I_{2b}/(2b).
```

### eq:adj-odd-AB

```latex
K=\sum_{i=1}^{b-1}\sqrt{i(b-i)}\eta_i
\sum_{x,t}\zeta^{\epsilon_i t}\dy{u_i(x,t)}{u_{i+1}(x,t)}.
\end{equation}
式\eqref{eq:adj-odd-inner}、\eqref{eq:adj-odd-boundary}表明，对 $t$ 求和时，非边界相邻项的指数为 $1$，四阶组前后项分别为 $3-n_\ell,1+n_\ell$，二元组前后项为 $2-n_\ell,1+n_\ell$。这些指数均在 $1,2,3$ 中，模 $m$ 非零，故 $K=0$。因此
\begin{equation}\label{eq:adj-odd-AB}
\rho_{AB}=I_{2b}/(2b).
\end{equation}

\paragraph{$m=3$ 的情形}
设 $h\ge13$，令 $n=(h-11)/2$，取
\begin{equation}\label{eq:adj-odd-a}
```

### eq:adj-odd-a

```latex
\end{equation}

\paragraph{$m=3$ 的情形}
设 $h\ge13$，令 $n=(h-11)/2$，取
\begin{equation}\label{eq:adj-odd-a}
\begin{aligned}
a_0&=e^{\mathrm i\pi/3},&a_{h-1}&=e^{-\mathrm i\pi/3},\\
a_s&=1,&a_{h-1-s}&=-1\quad(1\le s\le n-1),\\
a_s&=(-1)^{s-n+1}&& (n\le s\le n+10).
\end{aligned}
\end{equation}
```

### eq:adj-odd-a-sign

```latex
a_s&=(-1)^{s-n+1}&& (n\le s\le n+10).
\end{aligned}
\end{equation}
中间十一项之和为 $-1$，首尾两项之和为1，其余成对抵消，故 $\sum_s a_s=0$。取 $\gamma_s(x)=a_s$，则式\eqref{eq:adj-odd-weight}仍成立。由 $G_0=n+\{1,5,7,9\}$、$G_1=n+\{2,4,6,10\}$，得
\begin{equation}\label{eq:adj-odd-a-sign}
\begin{array}{c|cc}
& a_s&a_{s-1}\\\hline
s\in G_0&1&-1\\
s\in G_1&-1&1
\end{array}.
\end{equation}
```

### eq:adj-odd-w

```latex
\end{array}.
\end{equation}

对 $G=G_0,G_1$ 及 $\delta=-1,0$，令
\begin{equation}\label{eq:adj-odd-w}
w_s^{(\delta)}=(R_G)_{2,c(s)}\sqrt{(3s+\delta)(b-3s-\delta)},\qquad s\in G.
\end{equation}
以下选择单位相位 $\eta_{3s+\delta}$，使
\begin{equation}\label{eq:adj-odd-cancel}
\sum_{s\in G}\eta_{3s+\delta}w_s^{(\delta)}=0 .
\end{equation}
```

### eq:adj-odd-cancel

```latex
\begin{equation}\label{eq:adj-odd-w}
w_s^{(\delta)}=(R_G)_{2,c(s)}\sqrt{(3s+\delta)(b-3s-\delta)},\qquad s\in G.
\end{equation}
以下选择单位相位 $\eta_{3s+\delta}$，使
\begin{equation}\label{eq:adj-odd-cancel}
\sum_{s\in G}\eta_{3s+\delta}w_s^{(\delta)}=0 .
\end{equation}
设 $B_*=3h-1\ge38$、$s=(h+d)/2$，则
\[
4(3s+\delta)(b-3s-\delta)=B_*^2-(3d+2\delta+1)^2 .
\]
```

### eq:adj-odd-length

```latex
\[
4(3s+\delta)(b-3s-\delta)=B_*^2-(3d+2\delta+1)^2 .
\]
因此，由式\eqref{eq:adj-odd-r0}、\eqref{eq:adj-odd-r1}的第三行，
\begin{equation}\label{eq:adj-odd-length}
L_s:=|w_s^{(\delta)}|=\frac{c_s}{8\sqrt2}
\sqrt{B_*^2-(3d+2\delta+1)^2},
\end{equation}
其中四个 $c_s$ 是 $2,3,\sqrt7,2\sqrt3$ 的某个排列，且 $|3d+2\delta+1|\le28$。由 $B_*\ge38$ 可知
\[
B_*^2-28^2>4B_*^2/9,\qquad
```

### app:adj-33

```latex
对于四阶组的 $s$，令 $\epsilon_{3s-1}=1$、$\epsilon_{3s}=2$，$\eta_{3s+\delta}$ 采用式\eqref{eq:adj-odd-cancel}。其余位置取 $\eta_i=1$、$\epsilon_i=1$，但二元组前一项 $i=3s-1$ 取 $\epsilon_i=2$。相位指标互不重合。对式\eqref{eq:adj-odd-K}中的 $t$ 求和，非边界及二元组相邻项均消失；四阶组前后项的指数 $1-n_\ell,2+n_\ell$ 仅在第三行（$n_\ell=1$）时模3为零。

令 $\ket{S_r}=\sum_{y\in\Z_h}\ket{r,y}$。四阶组前一项对 $x$ 求和后的内部向量为 $(\ket{S_1}-a_{s-1}\ket{S_2})/\sqrt2$，后一项的内部向量为 $(\ket{S_1}+a_s\ket{S_2})/\sqrt2$。由式\eqref{eq:adj-odd-a-sign}，它们在同一组内分别相同，故各组剩余系数由式\eqref{eq:adj-odd-cancel}消去（公共因子为3）。于是 $K=0$，故式\eqref{eq:adj-odd-nine}、\eqref{eq:adj-odd-weight}给出 $\Psi$ 的二均匀性。

\subsection{\texorpdfstring{$q=33$}{q=33} 的构造}\label{app:adj-33}
在式\eqref{eq:adj-odd-state}中取 $h=11,m=3,b=32$，下标分组、排列及边界向量仍由式\eqref{eq:adj-odd-groups}、\eqref{eq:adj-odd-perm}、\eqref{eq:adj-odd-boundary}给出。此时
\[
G_0=(1,5,7,9),\quad G_1=(2,4,6,10),\quad G_2=(3,8).
\]
仅将式\eqref{eq:adj-odd-inner}中的内部向量改为
\[
```

### eq:adj-33-vector

```latex
令 $N(\beta)=4n(0)+n(\alpha)+n(-\beta)$。有 $\|N(0)\|=6$、$\|N(\pi/2)\|\le4$（此时 $n(-\beta)=-n(0)$）。由连续性可取 $\beta$ 使 $\|N\|=5$，再令五个奇数 $s$ 的角均为 $\theta_o$，满足 $n(\theta_o)=-N/5$。于是 $\sum_s n(\theta_s)=0$，式\eqref{eq:adj-odd-weight}成立。

\paragraph{$AB$ 的非对角块}
取 $\epsilon_i=1$，仅当 $i=3s$ 且 $s\in G_0\cup G_1$，或 $i=3s-1$ 且 $s\in G_2$ 时改为2。按式\eqref{eq:adj-odd-K}先对 $t$ 求和，只有四阶组第三行的前后项尚未消去。对于 $g=0,1$、$\Delta=-1,0$，这些项（略去公共因子）由以下向量和决定：
\begin{equation}\label{eq:adj-33-vector}
\begin{aligned}
&\sum_{s\in G_g}\eta_{3s+\Delta}w_{g,s,\Delta}v_{s,\Delta},\\
w_{g,s,\Delta}&=(R_g)_{2,c(s)}\sqrt{(3s+\Delta)(32-3s-\Delta)},\\
(v_{s,0},v_{s,-1})&=(p_s,p_{s-1}^\perp).
\end{aligned}
\end{equation}
```

### app:prelim-ratio

```latex
\]
故可取两个单位相位，使余下两项合成为 $-H$ 倍水平单位向量。各组的相位指标互不重合，其余 $\eta_i$ 取1，故式\eqref{eq:adj-33-vector}中的四个向量和同时为零，即 $K=0$。由式\eqref{eq:adj-odd-nine}、\eqref{eq:adj-odd-weight}得所需二均匀态。


\section{第二节及第三节的补充证明}\label{app:prelim-ratio}
\subsection{六维情形}\label{app:six-proof}
记 $\zeta=\omega_6$，取相位表
\[
H=\begin{pmatrix}4&1&0&5&0&1\\1&1&5&1&1&5\\4&3&4&5&2&5\\5&3&1&1&1&3\\0&3&4&3&0&1\\1&3&1&5&5&5\end{pmatrix}.
\]
对 $p,t\in\Z_6$，定义四体向量 $G_{p,t}$ 的系数为
```

### app:six-proof

```latex
故可取两个单位相位，使余下两项合成为 $-H$ 倍水平单位向量。各组的相位指标互不重合，其余 $\eta_i$ 取1，故式\eqref{eq:adj-33-vector}中的四个向量和同时为零，即 $K=0$。由式\eqref{eq:adj-odd-nine}、\eqref{eq:adj-odd-weight}得所需二均匀态。


\section{第二节及第三节的补充证明}\label{app:prelim-ratio}
\subsection{六维情形}\label{app:six-proof}
记 $\zeta=\omega_6$，取相位表
\[
H=\begin{pmatrix}4&1&0&5&0&1\\1&1&5&1&1&5\\4&3&4&5&2&5\\5&3&1&1&1&3\\0&3&4&3&0&1\\1&3&1&5&5&5\end{pmatrix}.
\]
对 $p,t\in\Z_6$，定义四体向量 $G_{p,t}$ 的系数为
\begin{equation}\label{eq:six}
```

### eq:six

```latex
\[
H=\begin{pmatrix}4&1&0&5&0&1\\1&1&5&1&1&5\\4&3&4&5&2&5\\5&3&1&1&1&3\\0&3&4&3&0&1\\1&3&1&5&5&5\end{pmatrix}.
\]
对 $p,t\in\Z_6$，定义四体向量 $G_{p,t}$ 的系数为
\begin{equation}\label{eq:six}
G_{p,t}(x,y,z,w)=\frac1{36}\zeta^{xy+zw+H_{y-w,x+z}+p(x+z)+t(y-w)}.
\end{equation}
所有下标模6。六阶四体等模二均匀态已有构造\cite{rather,bruzda}，其中 Bruzda 等\cite[命题1]{bruzda}给出 $BH(36,6)$ 型二酉矩阵。以下直接验证36个向量满足式\eqref{eq:cross}，无需求证 $H$ 的等价分类。

令 $u=x+z,v=y-w$。验证 $G_{0,0}$ 的二体约化时，对 $12,14$ 两个保留侧分别将 $(x,y),(x,w)$ 平移 $(r,s)$，被迹去变量均可用 $(u,v)$ 遍历。略去常数后的相位差及其模6各余类的出现次数如下：
\begin{center}\small\begin{tabular}{lcc}\toprule
```

### app:six-table

```latex
=\frac{\delta_{p,p'}\delta_{t,t'}}6.
\]
即式\eqref{eq:cross}。

\medskip\noindent\textbf{六阶拉丁方及相应的表}\label{app:six-table}
当 $v=6,a\ge7$ 时，引理\ref{lem:xi}中的 $L,T$ 可取为
\[
L=\begin{pmatrix}0&1&2&3&4&5\\3&4&5&1&0&2\\2&0&3&5&1&4\\4&3&1&2&5&0\\1&5&0&4&2&3\\5&2&4&0&3&1\end{pmatrix},\quad
T=\begin{pmatrix}0&1&2&3&4&5\\1&6&0&2&5&3\\4&3&5&1&6&2\\5&0&4&6&3&1\\3&2&6&0&1&4\\6&5&1&4&2&0\end{pmatrix}.
\]
$T$ 在各行、各列及 $L$ 的各符号类中分别缺少 $(6,4,0,2,5,3)$、$(2,4,3,5,0,6)$、$(2,5,0,6,3,4)$，且各含其余六个符号恰一次。六阶拉丁方对应的图着色见\cite{besh}。
```

### app:ratio-three

```latex
T=\begin{pmatrix}0&1&2&3&4&5\\1&6&0&2&5&3\\4&3&5&1&6&2\\5&0&4&6&3&1\\3&2&6&0&1&4\\6&5&1&4&2&0\end{pmatrix}.
\]
$T$ 在各行、各列及 $L$ 的各符号类中分别缺少 $(6,4,0,2,5,3)$、$(2,4,3,5,0,6)$、$(2,5,0,6,3,4)$，且各含其余六个符号恰一次。六阶拉丁方对应的图着色见\cite{besh}。

\subsection{\texorpdfstring{维数 $(3,b,2b,2b,2b)$ 的构造}{维数 (3,b,2b,2b,2b) 的构造}}\label{app:ratio-three}
以下证明定理\ref{th:int}(a)中 $a=3,t=2$ 的情形，即对每个 $b\ge3$ 构造 $(3,b,2b,2b,2b)$ 上的等模二均匀态。

\textit{情形1.} $b=3$ 或 $b\ge8$。取两张 $b$ 阶正交拉丁方 $L,M$，令 $\omega=\omega_3$，取
\[
p_0=(0,0,0),\quad p_1=(0,1,1),\quad p_2=(1,0,1),\quad p_3=(1,1,0),
\]
```

### eq:cycleorth

```latex
(\epsilon_0,\epsilon_1,\epsilon_2,\epsilon_3)=(0,1,2,0),\quad
f_{j,s}(e)=\bigl(\lambda_e\omega^{c(e)+\epsilon_s}\bigr)^j,
\]
其中 $j=0,1,2$。对 $j\ne j'$ 有
\begin{equation}\label{eq:cycleorth}
\sum_{e\in\Z_b}\sum_{s=0}^3 f_{j,s}(e)\overline{f_{j',s}(e)}=0.
\end{equation}
因为令 $d=j-j'$，有 $2+\omega^d+\omega^{2d}=1$，故对 $s$ 求和得 $\lambda_e^d\omega^{dc(e)}$。每个三循环的和为零，二循环总和为 $(1+\omega^d)\sum_{h=0}^{n-1}\omega_n^{dh}=0$（若 $n>0$，则 $n=4$ 或5）。

记 $e=M(x,y)$，置 $e_s=e$（$s=0,1,2$），$e_3=\pi(e)$。取
\begin{equation}\label{eq:threebig}
```

### eq:threebig

```latex
\end{equation}
因为令 $d=j-j'$，有 $2+\omega^d+\omega^{2d}=1$，故对 $s$ 求和得 $\lambda_e^d\omega^{dc(e)}$。每个三循环的和为零，二循环总和为 $(1+\omega^d)\sum_{h=0}^{n-1}\omega_n^{dh}=0$（若 $n>0$，则 $n=4$ 或5）。

记 $e=M(x,y)$，置 $e_s=e$（$s=0,1,2$），$e_3=\pi(e)$。取
\begin{equation}\label{eq:threebig}
\Psi=\frac1{\sqrt{12}\,b}\sum_{\substack{j=0,1,2;\ s=0,1,2,3\\x,y\in\Z_b}} f_{j,s}(M(x,y))
\ket{j,x+j;(y,i_s),(L(x,y),k_s),(e_s,\ell_s)}.
\end{equation}
第二方模 $b$ 运算。各项互异，故 $\Psi$ 归一化。

保留 $AB$ 时，$CDE$ 确定 $s,x,y$，故非对角元只能来自 $j\ne j'$、$b_0-j=b_0'-j'$ 的情形。此时对 $s,y$ 求和，由式\eqref{eq:cycleorth}知其为零（$M(x,y)$ 随 $y$ 遍历 $\Z_b$）。对角元有 $4b$ 项，故 $\rho_{AB}=I_{3b}/(3b)$。
```

### eq:smallnum

```latex

在 $D,E$ 的 $b$ 维因子及 $E$ 的二元因子上作 Fourier 变换。固定未变换坐标 $j,x+j,y,i_s,k_s$ 唯一确定原指标，故各系数的模均为 $1/\sqrt{24b^4}$。

\textit{情形2.} $b=4,5,7$。取有限域 $\F_b$。当 $b=4$ 时用 $0,1,2,3$ 分别表示 $0,1,\alpha,\alpha+1$，其中 $\alpha^2=\alpha+1$；令 $\lambda=\alpha,\beta=\alpha+1$。当 $b=5,7$ 时取 $\lambda=\beta=2$。令 $j\in\{0,1,2\}$（其数值在域内按上述方式解释），$x,t\in\F_b$。数值坐标取为
\begin{equation}\label{eq:smallnum}
(j,\ t+\beta j,\ x,\ x+t,\ \lambda x+t+j).
\end{equation}
固定 $j$ 时，其余四个坐标的系数行 $(0,1),(1,0),(1,1),(\lambda,1)$ 两两线性无关，故任意两个遍历 $\F_b^2$。而 $BCD,BCE,BDE,CDE$ 的三阶行列式（至多相差符号）分别为 $\beta,\beta-1,1+\beta(\lambda-1),1$，代入所选 $\lambda,\beta$ 均非零。因此任意三个数值坐标确定 $(j,x,t)$。

令 $u(j,t),v(j,t),w(j,t)$ 取值于 $\Z_3$，由下表给出。每个数字串按 $t=0,\ldots,b-1$ 排列。
\begin{center}\small
```

### eq:small457

```latex
 &2&\texttt{0101012}&\texttt{1020202}&\texttt{0110220}\\\bottomrule
\end{tabular}
\end{center}
取 $i,k\in\Z_2$，$\ell=i+k\pmod2$。定义
\begin{equation}\label{eq:small457}
\begin{aligned}
\Psi_b=\frac1{\sqrt{12}\,b}\sum_{j,x,t,i,k}&\omega_3^{iu(j,t)+kv(j,t)+\ell w(j,t)}\\[-1mm]
&\cdot\ket{j,t+\beta j;(x,i),(x+t,k),(\lambda x+t+j,\ell)}.
\end{aligned}
\end{equation}
各项互异，故 $\Psi_b$ 归一化。迹去任意三方时，不同 $(j,x,t)$ 的交叉项均消失。
```

### app:firsttwo-detail

```latex
\]
在第三方的 $\alpha$ 坐标和第四方上作 Fourier 变换。未变换的 $r,y$ 及第三方常数坐标唯一确定 $h$，故三个向量在同一乘积基下的各系数模均为 $1/\sqrt{128}$。由引理\ref{lem:combine}取 $a=m=3$，即得所需态。三种情形覆盖所有 $b\ge3$。


\subsection{引理\ref{pr:firsttwo}中的非对角元计算}\label{app:firsttwo-detail}
沿用引理\ref{pr:firsttwo}的记号，对匹配被迹去坐标的两个求和项，以撇号标记后一项的指标。若迹去后三方中的两方，则 $(x,\ell)=(x',\ell')$。以下验证非对角元为零。

\emph{含 $A$ 的约化。} 对 $AB$，匹配条件为 $r=r',h=h',t'=t+u-u'$；若 $u\ne u'$，则 $k_h(t)-k_h(t')=\pm1\pmod g$，对 $r$ 求和为零。对 $AC,AE$，固定 $h,t$ 后匹配迫使 $u=u',r=r'$。对 $AD$，匹配条件为 $r=r'$、$2(u-u')=0\pmod g$，仅在 $g=2$ 时有异 $u$ 项；此时 $f_h(t)$ 为偶数，$h=0,1$ 的贡献因 $(-1)^{(u-u')h}$ 抵消。

\emph{含 $B$ 而不含 $A$ 的约化。} 迹去 $A$ 得 $z=z'$，故 $u=u'$。以下分别计算固定保留坐标时相位比中依赖 $u$ 的因子。对 $BC$ 的非对角项，不妨设 $h=0,h'=1$，反向取共轭。由 $d=d',e=e'$ 得 $t'=t-1,r'=r+1$，利用 $f_0(t)=f_1(t-1)$ 得因子 $(-1)^u$。对 $BD$，有 $r=r'$、$2t+h\equiv2t'+h'\pmod g$。代入 $r=d-u-t$ 得因子
\[
```

### app:ten-proof

```latex
$CD$ 行利用 $f_h(t)-2k_h(t)=-2t^2$，固定 $t$ 后对 $h$ 求和为零；$DE$ 行由 $f_0(t)=f_1(t-1)$ 得两项相消；$CE$ 行中两项的 $2t+h$ 相差 $g$，由式\eqref{eq:gamma}相位比为 $-1$（$\delta=\pm1$）。因此全部非对角元均为零。


\Needspace{5\baselineskip}
\subsection{十维情形}\label{app:ten-proof}
以下证明引理\ref{app:ten}。
记 $G=\F_2\times\F_5$，$x=(\alpha,a)$ 编为 $j=5\alpha+a$。设 $\zeta=\omega_5$，取
\[
\begin{array}{c|rrrrrrrrrr}
j&0&1&2&3&4&5&6&7&8&9\\\hline
u_j&0&0&1&4&2&1&3&4&3&2\\
```

### app:four-proof

```latex
$\Tr_{J^c}\dy{\Omega_\lambda}{\Omega_\mu}=\delta_{\lambda\mu}I_{10}/10$。
在第四方作 Fourier 变换，固定另外三个坐标时仅一个求和项贡献，所有向量在同一基中各坐标等模。这100个向量满足式\eqref{eq:cross}。

\Needspace{5\baselineskip}
\subsection{\texorpdfstring{维数 $(4,4,6,6,6)$ 的构造}{维数 (4,4,6,6,6) 的构造}}\label{app:four-proof}
下面构造 $(4,4,6,6,6)$ 上的等模二均匀态。
将 $A$ 的坐标写为两个比特 $(s,k)$，将 $B,C,D,E$ 各拆成一个比特和一个剩余因子，其中剩余因子的维数为 $(2,3,3,3)$。在四个比特 $B_1,C_1,D_1,E_1$ 上，令 $G_{sk}$ 是对易 Pauli 算符组
\[
XXXX,\qquad ZZZZ,\qquad ZZII,\qquad YXZI
\]
的公共单位本征态，本征值依次为 $1,1,(-1)^s,(-1)^k$。四算符独立，秩一公共本征投影为四个本征投影的乘积。其中仅 $ZZII$ 和 $IIZZ$ 两个非恒等稳定子有重量二，且其在 $G_{sk}$ 上的本征值均为 $(-1)^s$。可直接检查前三个生成元的八个乘积。乘 $YXZI$ 得到的八个乘积都含奇数个 $Y$，且重量为三。所以在 $B_1C_1,D_1E_1$ 上，约化态为
```

### eq:four

```latex
\[
\xi_{sk}=\frac1{\sqrt3}\sum_{\alpha=0}^1\sum_{x\in\F_3} c_{k\alpha}(-1)^{s\alpha}p_{s,\alpha,x}\ket{x,x+r,x-r},\qquad r=k+\alpha
\]
（后三个坐标按模三计算）。合并各方的两个局部因子，令
\begin{equation}\label{eq:four}
\psi=\tfrac12\sum_{s,k}\ket{s,k}_A\,G_{sk}\xi_{sk}.
\end{equation}
每个 $\xi_{sk}$ 的三个三维约化态均为最大混合态，因为任两个三维坐标确定 $(x,r)$，对每个 $r$ 所保留的坐标均随 $x$ 遍历 $\F_3$。在 $B_2$ 上，$p_{s,\alpha,x}$ 对 $x$ 平均得到 $I_2/2$。结合 $G_{sk}$ 的单体交叉偏迹，式\eqref{eq:four}中含 $A$ 的四个二体约化态均为最大混合态。以下保留另外六对，迹去 $A$ 后只需对 $(s,k)$ 平均。

\emph{两对具有 $M_s$ 的位置。} 固定 $s$，对 $k$ 等权平均。在 $B_2C_2$ 上，固定 $x$ 时 $p_{s,0,x},p_{s,1,x}$ 正交，每个 $\alpha$ 有 $\sum_k c_{k\alpha}^2=1$，故平均为 $I_6/6$。在 $D_2E_2$ 上，迹去 $C_2$ 固定 $x$，迹去 $B_2$ 时不同 $\alpha$ 的内积为零。对每个 $r\in\{0,1,2\}$，满足 $k+\alpha=r$ 的各项的 $c_{k\alpha}^2$ 之和均为 $2/3$。由于 $(x,r)\mapsto(x+r,x-r)$ 双射，平均约化态为 $I_9/9$。最后对 $s$ 平均，有 $(M_0+M_1)/2=I_4/4$，这两对合并方的约化态均为最大混合态。

```

## 构造附证和表
```latex
\appendix
\makeatletter
\renewcommand{\@seccntformat}[1]{\csname appendixprefix@#1\endcsname\csname the#1\endcsname\quad}
\def\appendixprefix@section{附录\,}
\makeatother
\section{\texorpdfstring{维数 $(m,Q,Q,sQ,tQ)$ 的补充证明}{维数 (m,Q,Q,sQ,tQ) 的构造}}\label{app:rt}

设 $2\le s<t$，$Q$ 为奇数或四的倍数，且 $(st)^2\mid Q$。记 $M=st$，五方依次记为 $E,X_1,X_2,Y_1X,Y_2Y$。其中 $X_i,Y_i$ 均为 $Q$ 维，$X,Y$ 分别为 $s,t$ 维。
写 $Q=\prod_p p^{e_p}$，$\mathcal R=\prod_p\F_{p^{e_p}}$。对 $p\mid M$，记 $d_p=\nu_p(M)$，在 $\F_{p^{e_p}}$ 中取次数为 $e_p$ 的元素 $z_p$，置
\[
 B_p=\operatorname{span}_{\F_p}(1,z_p,\ldots,z_p^{d_p-1}),\qquad \zeta_p=z_p^{d_p}.
\]
因 $e_p\ge2d_p$，有 $B_p\cap\zeta_p B_p=\{0\}$。取分解 $B_p=A_{x,p}\oplus A_{y,p}$，两空间的维数分别为 $\nu_p(s),\nu_p(t)$。令
\[
 X=\prod_{p\mid M}A_{x,p},\quad Y=\prod_{p\mid M}A_{y,p},\quad L=X\times Y,
\]
并定义加法群嵌入 $\iota:L\to\mathcal R$，其 $p\mid M$ 的分量为 $x_p+y_p$，其余分量为零。

\begin{rtlemma}\label{lem:rt-core}
沿用上述记号，存在 $Q^2$ 个四体等模单位向量 $\tau_{\gamma,h}$（$\gamma,h\in\mathcal R$），满足：
\begin{enumerate}[label=(\roman*)]
\item 保留至多一方时，不同指标的交叉偏迹为零，各向量的约化算子为归一化单位算子。
\item 保留两方 $T$ 时，若 $h-h'=\delta\in\iota(L)$，则同一 $\gamma$ 下的交叉偏迹仅依赖 $\gamma,T,\delta$，且满足式\eqref{eq:p3-R.5}。
\end{enumerate}
\end{rtlemma}
\begin{proof}
对 $p\mid M$，取 $\xi=(0,1)$、$\eta=(\zeta_p,1-\zeta_p)$，因 $B_p\cap\zeta_pB_p=\{0\}$，这四个元素互异。令 $C_{ij}=(\xi_i-\eta_j)^{-1}$，$\chi_p(a)=\exp(2\pi\mathrm i\Tr_{\F_{p^{e_p}}/\F_p}(a)/p)$，置
\begin{equation}\label{eq:p3-R.2}
 \tau^{(p)}_{\gamma_p,h_p}
 =p^{-2e_p}\sum_{x,y\in\F_{p^{e_p}}^2}
 \chi_p\left(x^{\mathsf T}Cy+h_p\sum_i x_i+(\gamma_p+h_p)\sum_j y_j\right)\ket{x,y}.
\end{equation}
对 $p\nmid M$，有限域至少有三个元素，取 $C=\left(\begin{smallmatrix}1&1\\1&\lambda\end{smallmatrix}\right)$，$\lambda\ne0,1$，将相位改为 $x^{\mathsf T}Cy+\gamma_p(x_1+y_1)+h_p(x_2+y_2)$。按对应方取张量积，得到 $\tau_{\gamma,h}$。

设 $T=X_I\cup Y_J$，$I,J\subseteq\{1,2\}$。对 $p\mid M$，特征标正交性表明非零矩阵元的保留坐标差必须满足
\begin{align}
 h_p-h_p'+\sum_{j\in J}C_{ij}\Delta y_j&=0\quad(i\notin I),\notag\\
 \gamma_p-\gamma_p'+h_p-h_p'+\sum_{i\in I}C_{ij}\Delta x_i&=0\quad(j\notin J).
 \label{eq:p3-R.3}
\end{align}
当 $|T|\le1$ 时，利用 $C$ 的每行、每列中两元素不同，得坐标差为零，且两个指标相同。对 $p\nmid M$，例如保留 $Y_j$ 时，迹去 $Y_{3-j}$ 得一个指标相同，再由 $C_{3-j,j}=1$ 得 $\Delta y_j=0$，从而另一指标亦相同；保留 $X_i$ 同理。由等模性，
\begin{equation}\label{eq:p3-R.4}
 \Tr_{T^c}\dy{\tau_{\gamma,h}}{\tau_{\gamma',h'}}
 =\mathbf1_{(\gamma,h)=(\gamma',h')}\,I_T/Q^{|T|}\qquad(|T|\le1).
\end{equation}

设 $|T|=2$ 且 $\gamma=\gamma'$。对 Cauchy 矩阵 $V=(1/(u_i-v_j))$，比较恒等式
\[
 1-\sum_j\frac{(V^{-1}\mathbf1)_j}{Z-v_j}
 =\frac{\prod_i(Z-u_i)}{\prod_j(Z-v_j)}
\]
两边的 $Z^{-1}$ 系数，得 $\mathbf1^{\mathsf T}V^{-1}\mathbf1=\sum_i u_i-\sum_j v_j$。该恒等式由分子零点和首项系数相同得到。各非空 Cauchy 子块均可逆，故式\eqref{eq:p3-R.3}给出
\[
 \Delta y=-\delta_p C_{I^c,J}^{-1}\mathbf1,\qquad
 \Delta x=-\delta_p C_{I,J^c}^{-\mathsf T}\mathbf1.
\]
由于 $\sum_i\xi_i=\sum_j\eta_j$，上式推出
\[
 \sum_{j\in J}\Delta y_j=-\delta_p\kappa_{p,T},\qquad
 \sum_{i\in I}\Delta x_i+\sum_{j\in J}\Delta y_j=0,\quad
 \kappa_{p,T}=\sum_{i\notin I}\xi_i-\sum_{j\in J}\eta_j.
\]
空子块的和取零。故同时改变 $h_p,h'_p$ 不影响矩阵元，改变 $\gamma_p$ 仅乘以 $\chi_p(-\gamma_p\delta_p\kappa_{p,T})$。对 $p\nmid M$，有 $\delta_p=0$，两个指标相同，且任意二体切分的跨割子阵可逆，故相应约化为最大混合态。记 $R_{\gamma,T}(\delta)=\Tr_{T^c}\dy{\tau_{\gamma,h}}{\tau_{\gamma,h'}}$，遂得
\begin{equation}\label{eq:p3-R.5}
 R_{\gamma,T}(0)=I_T/Q^2,\qquad
 R_{\gamma,T}(\delta)=R_{0,T}(\delta)
 \prod_{p\mid M}\chi_p(-\gamma_p\delta_p\kappa_{p,T}).
\end{equation}
各 $\kappa_{p,T}$ 的取值为
\[
\begin{array}{c|rrrrrr}
T&X_1X_2&Y_1Y_2&X_1Y_1&X_2Y_1&X_1Y_2&X_2Y_2\\ \hline
\kappa_{p,T}&0&0&1-\zeta_p&-\zeta_p&\zeta_p&\zeta_p-1 .
\end{array}
\]
\end{proof}

\begin{rtlemma}\label{lem:rt-match}
设 $R$ 为 $M$ 阶零对角 Hermitian 矩阵，其非零位置的无序下标对互不共端点，即构成一个匹配，且 $|R_{vv'}|\le1$。令 $b_*=1$（$M$ 偶）或 $2$（$M$ 奇），则存在 $b_*M$ 个等模单位向量 $w_k$，满足
\[
\sum_k\proj{w_k}=b_*I_M+R.
\]
\end{rtlemma}
\begin{proof}
若 $M$ 为偶数，将 Fourier 矩阵的列配成 $f=f_j,g=f_{j+M/2}$，$0\le j<M/2$。对匹配中的每条边 $(v,v')$，使用不同的一对列，取
\[
 b=\overline{R_{vv'}},\qquad a=\mathrm i b\sqrt{1-|b|^2}/|b|\ (b\ne0),
\]
以 $f,ag+bf$ 为两端点的列；$b=0$ 时取 $a=1$。孤立点使用剩余列。因 $g(k)=(-1)^kf(k)$，$|a|^2+|b|^2=1$ 且 $\Re(a\overline b)=0$，各行均为等模单位向量。两端点间的行坐标积之和为 $\overline b=R_{vv'}$，其余不同列间为零，故行向量的投影和为 $I_M+R$。

若 $M$ 为奇数，取两份 Fourier 矩阵，每份中同一边共用一列，不同边和孤立点使用不同列。在两份矩阵中分别给端点乘相位，使两份的端点相对相位之和为 $R_{vv'}$；因 $|R_{vv'}|\le1$，必可做到，例如取 $e^{\mathrm i(\arg R_{vv'}\pm\arccos(|R_{vv'}|/2))}$（零值取相反相位）。所得 $2M$ 个行向量的投影和即为 $2I_M+R$。此构造亦适用于 $|R_{vv'}|\le2$。
\end{proof}

\paragraph{五体态的构造}
取定 $\mathcal R/\iota(L)$ 的陪集代表。对 $e\in[m]$，选择 $(\gamma(e),b(e))$（$b(e)$ 为陪集代表）、平移 $a_e\in L$ 及等模单位向量 $w_e\in\C^L$，置
\begin{equation}\label{eq:p3-R.6}
 \Psi=m^{-1/2}\sum_{e\in[m]}\sum_{v\in L}w_e(v)\ket e_E
 \otimes\tau_{\gamma(e),b(e)+\iota(v-a_e)}\otimes\ket v .
\end{equation}
将 $(\gamma,b)$ 相同的指标归为一块，$X,Y$ 分别并入 $Y_1,Y_2$。所得态各振幅的模为 $(mMQ^4)^{-1/2}$。

保留 $E$ 和另一方时，由式\eqref{eq:p3-R.4}，非零项须来自同一块，且 $v-a_e=v'-a_{e'}$。若同块任意两个平移的 $X,Y$ 坐标均不同，则由至少一个附加坐标被迹去知 $e=e',v=v'$。各对角元相等，故约化为最大混合态。每块可选择 $s$ 个这样的平移。

保留后四方中的两方时，记其原四方中的两方为 $T$，令 $G_\gamma=\sum_{e:\gamma(e)=\gamma}\proj{w_e}$。固定被迹去的附加坐标后，对应矩阵块为
\begin{equation}\label{eq:p3-R.7}
 \frac1m\sum_\gamma (G_\gamma)_{vv'}R_{\gamma,T}(\iota(v-v')).
\end{equation}
此时 $v,v'$ 在被迹去的坐标上相同；还须对这些坐标求和。因 $\sum_\gamma(G_\gamma)_{vv}=m/M$，$v=v'$ 的项由式\eqref{eq:p3-R.5}给出归一化单位算子。故只需消去 $v\ne v'$ 的矩阵块，分别为
\[
\begin{array}{c|l}
T&\text{需消去的附加坐标差}\\\hline
X_1X_2&\text{无}\\
X_iY_1&x\ne x',\ y=y'\\
X_iY_2&x=x',\ y\ne y'\\
Y_1Y_2&(x,y)\ne(x',y').
\end{array}
\]
特别地，若每个 $G_\gamma$ 为单位矩阵的倍数，则这些块均为零。

固定 $\gamma$，共有 $Q/M$ 块；在每块内取 $s$ 个平移，其 $X,Y$ 坐标分别不重复（$|X|=s\le t=|Y|$），故最多可取 $B=Q/t$ 个这样的指标。对 $M\le r\le B$，将 $r$ 阶 Fourier 矩阵的前 $M$ 列的各行归一化，得 $r$ 个等模向量，其投影和为 $(r/M)I_M$。由于 $B\ge2M$，在任意给定的 $k$ 个 $\gamma$ 下，可取得 $m=0$ 或任意 $M\le m\le kB$：使用 $j$ 个 $\gamma$ 时，$jM\le m\le jB$，相邻范围相接。

\paragraph{利用 Weyl 算子增加指标}
对有限加法群 $A$，置
\[
 (X_af)(u)=f(u-a),\quad (Z_\lambda f)(u)=\lambda(u)f(u),\quad
 W(a,\lambda)=Z_\lambda X_a\quad(\lambda\in\widehat A).
\]
取 $X$ 的 $s^2$ 个 Weyl 指标到 $Y$ 的 $t^2$ 个 Weyl 指标的单射 $F$。同一块内取 $w_e=(W_\ell\otimes W_{F(\ell)})w$，其中 $w$ 为等模单位向量，$a_e$ 为相应平移。取遍 $s^2$ 个 $\ell$ 时称为满块。保留 $E$ 和另一方时，若 $e\ne e'$，则在任一被迹去的附加坐标上，两个 Weyl 指标不同。平移若不同，$v-a_e=v'-a_{e'}$ 不成立；若平移相同，则在该坐标上对不同特征标的乘积求和为零（此时 $w$ 的振幅积为 $1/M$）。因此任意选取满块中的指标，仍满足含 $E$ 的约化条件。

令
\[
 \mathcal T_F(R)=\sum_\ell(W_\ell\otimes W_{F(\ell)})R
 (W_\ell\otimes W_{F(\ell)})^\dagger .
\]
每个 $\gamma$ 的块分为 $\nu=Q/M^2$ 组，每组 $M$ 块；全取时每组有 $P=Ms^2$ 个指标，共有 $N=Q^2/M^2$ 组。取 $Y$ 上 $s$ 个不同的特征标 $\lambda_x$，令
\begin{equation}\label{eq:p3-R.8}
 w_0(x,y)=\lambda_x(y)/\sqrt M.
\end{equation}
一组的 $M$ 块分别使用 $w_0$ 的 $M$ 种对角特征标调制，且使用同一单射 $F$。这些调制向量构成正交规范基，因此对每个 Weyl 指标的投影和为 $I_M$，全组的投影和为 $s^2I_M$。称这样的组为完整组。

\begin{rtlemma}\label{lem:rt-repair}
沿用上述记号，令 $N_0=M^2-s$。在 $\gamma=0$ 的一个完整组中，可删去任意给定数目 $0\le r\le P$ 的指标，并另选至多 $N_0$ 个具有不同非零 $\gamma$ 的完整组，每组仍含 $P$ 个指标。适当改变所选组的等模向量及 Weyl 指标，可使所有组保持含 $E$ 的约化条件，且在式\eqref{eq:p3-R.7}中产生的非对角贡献之和为零。
\end{rtlemma}
\begin{proof}
写 $r=kM+d$，$0\le d<M$。先删去 $k$ 个完整 Weyl 指标列（每列含 $M$ 个向量），再从一列删去 $d$ 个向量。记被删投影和的非对角部分为 $H$。完整列的投影和为 $I_M$，故
\begin{equation}\label{eq:p3-R.9}
 |H_{vv'}|\le\min(d,M-d)/M\le1/2\quad(v\ne v').
\end{equation}
将 $H$ 分成 $H_x,H_y,H_{xy}$，分别对应只改变 $x$、只改变 $y$ 及同时改变 $x,y$ 的位置。由式\eqref{eq:p3-R.8}，固定 $x\ne x'$ 后，$H_x$ 的矩阵元为 $y$ 上的非平凡特征标 $\theta=\lambda_{x-a_x}\overline{\lambda_{x'-a_x}}$ 乘以常数，其中 $a$ 为部分删减列的平移。以下构造产生相应的正贡献以抵消 $-H$。

\noindent (i) 匹配上的修正。对引理\ref{lem:rt-match}中的 $R$，把投影和为 $b_*I_M\pm R$ 的两组向量各分到 $b_*$ 个组，每个组的 $M$ 个块使用同一单射 $F$ 或 $F'$。总投影和为 $2b_*s^2I_M+(\mathcal T_F-\mathcal T_{F'})(R)$。给定 $Y$ 上任一非恒等 Weyl 算子 $W$，令 $F,F'$ 仅在 $X$ 的恒等指标处不同，分别取 $I,W$，其余 $s^2-1$ 个像在 $t^2-2$ 个可用指标中选取（$s<t$）。于是
\begin{equation}\label{eq:p3-R.10}
 \mathcal T_F-\mathcal T_{F'}=\operatorname{Id}-\operatorname{Ad}(I\otimes W).
\end{equation}
若修正组在式\eqref{eq:p3-R.5}中的特征标因子相同，则其非对角贡献正是上式作用于 $R$ 后乘该公共因子。每个 $\gamma$ 只取一组。

\noindent (ii) 分解 $H$。\label{app:rt-matching}
对 $H_x$，固定无序对 $\{x,x'\}$，各边随 $y$ 构成匹配。取 $W=X_a$，使 $|1-\theta(-a)|\ge\sqrt3$（取 $\theta$ 的像中距 $1$ 最远的单位根）。将该匹配的有向边除以 $1-\theta(-a)$，反向取共轭，得 $|R_{vv'}|\le1$，由式\eqref{eq:p3-R.10}恢复原匹配。因此共需 $b_*s(s-1)$ 组。

当 $M$ 为奇数时，还可得到另一上界：将 $X$ 的无序对按端点编号和模 $s$ 分为 $s$ 个匹配，每个最多 $(s-1)/2$ 条边。对每条边，至少一半的 $a\in Y$ 满足 $|1-\theta(-a)|\ge1$（距 $1$ 小于 $1$ 的像中单位根不足一半）。故每次可选一个平移，处理至少一半剩余边，所得仍为匹配且 $|R_{vv'}|\le1/2$。每个匹配至多处理 $L_s=\lceil\log_2((s+1)/2)\rceil$ 次，共需至多 $4sL_s$ 组。由 $s,t$ 为奇数及 $t\ge s+2$，
\[
 4sL_s\le s(s+3)\le t^2-1
\]
（若 $L_s\ge2$，则 $s\ge2^{L_s}+1$，且 $2^{L_s}+4\ge4L_s$；$L_s=1$ 时显然）。

对 $H_y$，按 $y-y'$ 的非零无序差类 $\{\delta,-\delta\}$ 分组。二阶差类为匹配，其余差类形成圈，各可分为至多三个匹配，故总数 $n_y\le3(t-1)/2$。对 $H_{xy}$，先将 $X$ 的无序对按端点编号和模 $s$ 分为至多 $s$ 个匹配，再定向并按 $y-y'\ne0$ 分组，得至多 $s(t-1)$ 个匹配。两类匹配的每条边均有同一有向非零差 $\delta$。取 $W=Z_\lambda$，使 $|1-\lambda(\delta)|\ge\sqrt3$，将有向边除以 $1-\lambda(\delta)$、反向取共轭，即得满足引理\ref{lem:rt-match}的 $R$。由式\eqref{eq:p3-R.10}，每个匹配矩阵 $D$ 或 $-D$ 可用 $2b_*$ 组实现。Weyl 共轭保持边的坐标差，故上述三类修正互不影响。

\noindent (iii) 分配 $\gamma$。\label{ux7ec4ux53f7ux5206ux914dux548cux533aux95f4ux62fcux63a5}
由 $B_p\cap\zeta_pB_p=\{0\}$，有 $\zeta_p B_p\cap(\zeta_p-1)B_p=\{0\}$。利用非退化的绝对迹配对，可在直和空间
\[
 (\zeta_p-1)A_{y,p}\oplus\zeta_p A_{y,p}\oplus
 (\zeta_p-1)A_{x,p}\oplus\zeta_p A_{x,p}
\]
上独立指定线性泛函；固定该直和空间的一个补空间，将泛函在补空间上的值取零。由非退化迹配对，每个这样的泛函唯一对应一个 $\gamma_p$。仅在第一个、第二个或后两个空间上取任意泛函，分别得到指标子群 $U,V,W_0$，其余分量均为零。故 $|U|=|V|=t$、$|W_0|=s^2$，三者为直和，共有 $M^2$ 个指标；$\gamma=0$ 已用于删减。

由式\eqref{eq:p3-R.5}，$T=Y_1Y_2$ 时特征标因子恒为 $1$。对 $H_x$，另需考虑 $T=X_iY_1$，相应 $\delta_p\kappa_{p,T}$ 属于第三或第四个空间，故取 $W_0$ 坐标为零即可使因子为 $1$。对 $H_y$ 的匹配 $D$，取非零 $\alpha\in U,\beta\in V$，在 $U\oplus V$ 坐标为 $\alpha,\beta,\alpha+\beta$ 的三类指标中分别实现 $D,D,-D$，每类用 $2b_*$ 个不同的 $W_0$ 坐标。对 $T=X_iY_2$，特征标 $\chi_{T,\delta}$ 在 $U,V$ 中的一个子群上恒为 $1$，且不依赖 $W_0$，故
\begin{equation}\label{eq:p3-R.11}
 \chi_{T,\delta}(\alpha)+\chi_{T,\delta}(\beta)-\chi_{T,\delta}(\alpha+\beta)=1.
\end{equation}
$T=Y_1Y_2$ 时同样成立。因此对 $H_y$ 的每个匹配恰需 $6b_*$ 组。

先分配 $H_y$：将 $U,V$ 的 $t-1$ 个非零元素按相同下标配对，再循环移动一位配对，从中取 $n_y\le3(t-1)/2$ 对。由于 $t\ge3$，两次配对无重复；每个轴上坐标至多用 $4b_*$ 组，每个非轴坐标至多用 $2b_*$ 组。若 $s\ge3$，因 $s^2-1\ge8$，均可取非零 $W_0$ 坐标，故其余 $t^2-1$ 个非零指标（$W_0$ 坐标为零）足够用于 $H_x$。若 $s=2$，则 $b_*=1$，轴上可用全部四个 $W_0$ 坐标，非轴上只用两个非零坐标；从 $(t-1)^2\ge4$ 个非轴坐标中取两个 $W_0$ 坐标为零的指标供 $H_x$ 使用。$H_{xy}$ 仅需在 $T=Y_1Y_2$ 时修正，可取任意剩余指标。

\noindent (iv) 组数。由上述构造，修正组总数 $N_c$ 满足
\begin{equation}\label{eq:p3-R.12}
 N_c\le b_*\bigl(s(s-1)+(9+2s)(t-1)\bigr).
\end{equation}
$s=2$ 时，右端为 $13t-11\le4t^2-2$。$s\ge3$ 时，由 $t\ge4$，
\[
 \frac{N_c}{M^2}\le\frac{2s^2+10s(t-1)}{s^2t^2}
 \le\frac18+\frac58=\frac34.
\]
又 $M^2\ge4s$，故 $N_c\le M^2-s=N_0$，所有修正组都可使用不同的非零指标。由式\eqref{eq:p3-R.5}、\eqref{eq:p3-R.7}、\eqref{eq:p3-R.11}，修正组在各指定位置的贡献（略去公共归一化因子）为\[H_{vv'}R_{0,T}(\iota(v-v')),\]
恰与删减组的贡献抵消。含 $E$ 的约化条件由 Weyl 构造保证。
\end{proof}

\begin{auxlemma}\label{aux:rt-nonsquare}
设 $2\le s<t$，$Q$ 为奇数或四的倍数，且 $(st)^2\mid Q$。若 $st\le m\le sQ^2/t$，其中 $m$ 为整数，则在 $(m,Q,Q,sQ,tQ)$ 上存在各坐标等模二均匀纯态。
\end{auxlemma}
\begin{proof}
沿用 $N=Q^2/M^2$、$P=Ms^2$、$N_0=M^2-s$。若 $N_0P\le m\le NP$，写 $m=(N_0+j)P+u$，其中 $0\le j\le N-N_0-1$、$0\le u\le P$。从 $\gamma=0$ 的一个组删去 $P-u$ 个指标，利用引理\ref{lem:rt-repair}选取 $N_c$ 个修正组，再补上 $N_0-N_c+j$ 个未使用的完整组。因 $N-1\ge N_0+j$，选择可行。全部指标数为 $m$，各约化满足要求。因此存在性成立于
\begin{equation}\label{eq:p3-R.13}
 N_0P\le m\le NP=sQ^2/t.
\end{equation}

每个 $\gamma$ 的 $\nu$ 个组全取时，有 $F=\nu P=sB$ 个指标，投影和为单位矩阵的倍数。任选 $g$ 个 $\gamma$ 全取，其余采用每块至多 $s$ 个平移的 Fourier 构造，可取得
\begin{equation}\label{eq:p3-R.14}
 gF+M\le m\le gF+(Q-g)B.
\end{equation}
当 $0\le g<Q-s$ 时，$(Q-g)B\ge(s+1)B\ge F+M-1$，故相邻范围相接。取 $0\le g\le Q-s$，即得到从 $M$ 到 $(Q-s+1)F$ 的所有整数。又 $Q\ge M^2$、$F\ge P$，从而 $(Q-s)F\ge N_0P$。结合式\eqref{eq:p3-R.13}，结论成立。
\end{proof}

\section{正交投影构造的证明}\label{app:endpoint-details}
\paragraph{六体轮图态的投影}\label{ux516dux65b9ux8f6eux56feux53caux4e00ux4e2aux6761ux4ef6ux8fb9ux7f18}
取引理\ref{lem:wheel}的六体 $d$ 维轮图态，外顶点依次编号为 $0,1,2,3,4$，中心为 $5$。设 $2\le t\le d$，将顶点 $1$ 投影到前 $t$ 个计算基向量张成的空间，归一化后合并 $0,1$ 为 $E$，其余顶点 $5,3,4,2$ 分别记为 $A_0,B,C,D_0$。所得等模态 $\Omega$ 的维数为 $(d,d,d,d,dt)$。任意两个新方的约化均可由原态至多三个方（包含顶点 $1$）的最大混合约化经投影、偏迹并归一化得到，故 $\Omega$ 二均匀。

记 $g=dt$，按 $E$ 的计算基展开
\begin{equation}\label{eq:endpoint-4}
 |\Omega\rangle=g^{-1/2}\sum_{e\in[g]}|e\rangle_E|\varphi_e\rangle_{A_0BCD_0}.
\end{equation}
固定 $e$ 后，剩余图为路径 $2,3,4$ 加与三者相连的中心 $5$，外加局部线性相位。切分 $A_0D_0\mid BC$ 的跨割矩阵为 $\left(\begin{smallmatrix}1&1\\1&0\end{smallmatrix}\right)$，行列式为 $-1$，故
\begin{equation}\label{eq:endpoint-5}
 \rho_{A_0D_0}(\varphi_e)=I_{d^2}/d^2.
\end{equation}
又由 $\Omega$ 的二均匀性，对 $J\in\{A_0,B,C,D_0\}$，
\begin{equation}\label{eq:endpoint-6}
 \operatorname{Tr}_{\{A_0,B,C,D_0\}\setminus\{J\}}
 |\varphi_e\rangle\langle\varphi_f|=\mathbf1_{e=f} I_d/d.
\end{equation}

\paragraph{增加两个子系统的维数}\label{sec:endpoint-control}\label{ux7528ux63a7ux5236ux5750ux6807ux6269ux5145ux4e24ux4e2aux65b9}
设 $s\ge2$、$1\le r\le s$ 且 $rs\le g$。定义 $s\times r$ 矩阵
\begin{equation}\label{eq:endpoint-7}
 (V_e^{(r)})_{ij}=s^{-1/2}\omega_s^{ij}\omega_g^{(i+sj)e},
 \qquad i\in[s],\ j\in[r],
\end{equation}
其列正交归一。取
\begin{equation}\label{eq:endpoint-8}
 |\xi_e^{(r)}\rangle=r^{-1/2}\sum_{j\in[r]}|j\rangle_R V_e^{(r)}|j\rangle_{D_1},
\end{equation}
\begin{equation}\label{eq:endpoint-9}
 |\Theta_r\rangle=g^{-1/2}\sum_{e\in[g]}|e\rangle_E|\varphi_e\rangle|\xi_e^{(r)}\rangle.
\end{equation}
按 $(A_0R,B,C,D_0D_1,E)$ 合并，得到维数为 $(rd,d,d,sd,td)$ 的等模态。由于 $i+sj$ 模 $g$ 互异，
\begin{equation}\label{eq:endpoint-10}
 \frac1g\sum_e|\xi_e^{(r)}\rangle\langle\xi_e^{(r)}|=\frac{I_{rs}}{rs}.
\end{equation}
记 $P_e=V_e^{(r)}V_e^{(r)\dagger}$，则 $\rho_R(\xi_e^{(r)})=I_r/r$、$\rho_{D_1}(\xi_e^{(r)})=P_e/r$，后者的对角元均为 $1/s$。

对 $A_0R,D_0D_1$，由式\eqref{eq:endpoint-5}和\eqref{eq:endpoint-10}得最大混合约化。对其余含 $A_0R$ 的三对，由 $\rho_R=I_r/r$ 及 $\Omega$ 的二均匀性得同一结论（含 $E$ 时由式\eqref{eq:endpoint-6}消去交叉项）。不含 $A_0R,D_0D_1$ 的三对约化亦与 $\Omega$ 相同，含 $E$ 时同样应用式\eqref{eq:endpoint-6}。剩下三对含 $D_0D_1$ 的约化由相应的 $\varphi_e$ 约化与 $P_e/r$ 的张量积求和得到；含 $E$ 时仍由式\eqref{eq:endpoint-6}消去交叉项。因此 $r=s$ 时 $P_e=I_s$，$\Theta_s$ 二均匀。

若 $r<s$，取 $c\ge s$，在 $D_1$ 上分别施加
\begin{equation}\label{eq:endpoint-11}
 Z_l=\operatorname{diag}(\omega_c^{il})_{i\in[s]},\qquad l\in[c].
\end{equation}
由特征标正交性，$c^{-1}\sum_l Z_l(P_e/r)Z_l^\dagger=I_s/s$。所得 $c$ 个态各自保持含第一方的最大混合约化，且它们的等权混合在其余四方的任意两方上亦为最大混合态。

\paragraph{满足交叉偏迹条件的纯态}\label{sec:endpoint-labels}\label{ux56dbux4e2aux516cux5171ux56e0ux5b50ux4e0aux7684ux6b63ux4ea4ux6807ux7b7eux7ec4}
给定 $u\ge1$，以下构造 $L$ 个维数为 $(b,u,u,u,u)$ 的等模二均匀态 $\kappa_l$，其中允许 $b=1$，第一方记为 $F$。要求对任意其余一方 $J$，
\begin{equation}\label{eq:endpoint-12}
 \operatorname{Tr}_{(FJ)^c}|\kappa_l\rangle\langle\kappa_{l'}|
 =\mathbf1_{l=l'}\,I_{bu}/(bu).
\end{equation}

\noindent (i) $u$ 为奇数或四的倍数。\label{u-ux4e3aux5947ux6570ux6216-4mid-u}
取 $b=1,L=u^2$。当 $u\ge3$ 时由引理\ref{lem:sixseven-graph}从 $U$ 中取 $u^2$ 个四体等模二均匀态，即满足式\eqref{eq:endpoint-12}；$u=1$ 时取一维单位向量。
 
\noindent (ii) $u=2v$，$v$ 为奇数。\label{u2v-ux4e14-v-ux4e3aux5947ux6570}
取 $b=2,L=2v^2$。在二元六体轮图态中指定两个不同的顶点 $T,F$，将 $T$ 投影到 $|h\rangle$ 并归一化，得 $\eta_h$（$h=0,1$）。由原态三均匀性，各 $\eta_h$ 二均匀，且在 $F,J$ 上的交叉偏迹为 $\mathbf1_{h=h'}I_4/4$。将 $\eta_h$ 与 (i) 中的 $v^2$ 个四体态按相应方取张量积，即得式\eqref{eq:endpoint-12}。两种情形均有 $bL=u^2$。


\begin{proof}[定理\ref{th:endpoint-upper}的证明]
取 $h$ 个 $\Theta_s$ 和式\eqref{eq:endpoint-11}得到的 $c$ 个相位变换后的 $\Theta_r$，分别记为 $\Theta_{r_l}^{(l)}$，$r_l=s$ 或 $r$。分别与不同的 $\kappa_l$ 按对应方取张量积，再将第一方取正交直和（嵌入记为 $\iota_l$），得
\begin{equation}\label{eq:endpoint-14}
 |\Psi\rangle=\sum_{l=1}^{h+c}\sqrt{\frac{bd r_l}{m}}\,
 (\iota_l\otimes I)\bigl(|\Theta_{r_l}^{(l)}\rangle\otimes|\kappa_l\rangle\bigr),
 \qquad m=bd(sh+rc).
\end{equation}
保留第一方及另一方时，由式\eqref{eq:endpoint-12}，不同组的交叉偏迹为零，同组约化为最大混合态且权重与第一方维数成正比。保留其余两方时，迹去第一方消去交叉项；各 $\kappa_l$ 的约化均为 $I_{u^2}/u^2$，前 $h$ 个 $\Theta_s$ 的约化为最大混合态，后 $c$ 个态权重相同，其平均约化亦为最大混合态。因此 $\Psi$ 二均匀；由所取权重，各振幅的模均为 $1/\sqrt{mstQ^4}$。特别地，取 $d=t$、$h=L$、$c=0$，由 $s\le t$ 及 $bL=(Q/t)^2$，得 $m=sQ^2/t$。
\end{proof}

\medskip\noindent\textbf{第一方维数的构造}\label{ux4e0aux7aefux548cux4e00ux6bb5ux8fdeux7eedux7684ux7b49ux5deeux6570ux5217}

以下先取 $d=t$ 且 $2\le s\le t$，这样 $s^2\le dt$。

若 $L\ge(s-1)(2s-1)$，还可取得
\begin{equation}\label{eq:endpoint-15}
 m=btj,\qquad s\le j\le sL-s.
\end{equation}
事实上，$s\mid j$ 时取 $h=j/s,c=0$；若 $j=sh_0+a$、$1\le a<s$，取 $h=h_0-1,c=s+a,r=1$，则 $h\ge0,c\ge s$；当 $s\le j\le sL-(s-1)(2s-1)$ 时，$h+c\le L$。另取 $s\le c\le L$、$h=L-c,r=s-1$，得 $j=sL-c$，覆盖 $(s-1)L\le j\le sL-s$。由于 $L\ge(s-1)(2s-1)$，两段相接。

\medskip\noindent\textbf{$(s,t)=(2,3)$ 与 $(3,2)$}\label{ux7684ux4e24ux79cdux4f7fux7528ux65b9ux5411}
取 $s=2,t=d=3$，由式\eqref{eq:endpoint-15}及定理\ref{th:endpoint-upper}得到下表前两行。再取 $s=3,t=d=2$，在定理\ref{th:endpoint-upper}中取 $h=0,r=1$、$3\le c\le L$，交换末两方，得到表中后两行。
\[
\begin{array}{cc|ccc|l}
(s,t)&Q&u&b&L&m\\\hline
(2,3)&12&4&1&16&3j\ (2\le j\le30),\ 96\\
(2,3)&18&6&2&18&6j\ (2\le j\le34),\ 216\\
(3,2)&12&6&2&18&4c\ (3\le c\le18)\\
(3,2)&18&9&1&81&2c\ (3\le c\le81)
\end{array}
\]
当 $Q=12$ 时，另取 $d=4,s=2,t=3,h=1,c=0$，得 $m=8$。对于推论\ref{cor:smallQ}中其他需构造等模态的参数，尚余 $Q=18,m=210$，由下述投影构造得到。

\paragraph{互补投影}
\begin{lemma}\label{lem:endpoint-complement}
设 $\Phi$ 是 $(U,Q,Q,sQ,tQ)$ 上的二均匀纯态，$P$ 为第一方上秩为 $m$ 的正交投影，$1\le m<U$。若 $P$ 投影后的归一化态 $\Phi_P$ 二均匀，则 $I-P$ 投影后的归一化态 $\Phi_{I-P}$ 亦二均匀。
\end{lemma}
\begin{proof}
由第一方约化为 $I_U/U$，两个投影态的范数平方分别为 $m/U$ 和 $(U-m)/U$。又任意含第一方的二体约化均为最大混合态，投影并归一化后分别得到 $P/m$、$(I-P)/(U-m)$ 与另一方最大混合态的张量积。对其余任意两方 $J,K$，有
\[
 \rho_{JK}(\Phi)=\frac mU\rho_{JK}(\Phi_P)+\frac{U-m}{U}\rho_{JK}(\Phi_{I-P}).
\]
由 $\Phi,\Phi_P$ 二均匀即得 $\Phi_{I-P}$ 二均匀，其第一方维数为 $U-m$。
\end{proof}

\begin{proof}[定理\ref{th:endpoint-multiple}的证明]
式\eqref{eq:endpoint-15}所得态均可由维数 $(U,Q,Q,sQ,tQ)$ 的二均匀态投影得到：在式\eqref{eq:endpoint-14}中以 $V_e^{(s)}$ 替代 $V_e^{(r)}$，保留各组相位并填满未用的组，再将相应组的 $R$ 投影到前 $r$ 个基向量，未用的组投影为零。投影后各组的范数平方为 $bd r_l/U$，归一化后即恢复式\eqref{eq:endpoint-14}。特别地，$b=1$ 时得到 $t$ 的倍数 $st\le m\le U-st$ 及 $m=U$。以下处理定理中 $s=2,u=2v$（$v$ 奇）的剩余两种维数 $2t,U-2t$。\label{ux5728-s2-uqt2v-ux65f6ux5d4cux5165-2t-ux7ef4ux5206ux652f}

取 $d=t$，$g=t^2$，$U=2Q^2/t=8tv^2$。构造 $U$ 维第一方的态时，将全部 $L=2v^2$ 组中的 $V_e^{(2)}$ 换为 $W_e=V_e^{(2)}F_2^\dagger$，$F_2$ 为二阶归一化 Fourier 矩阵。此操作只在 $R$ 上附加同一酉变换，故保持二均匀性。以 $a$ 编号 (i) 中的 $v^2$ 个四体态 $\tau_a$，将 (ii) 中 $T$ 的两个投影分支重新叠加，恢复二元六体轮图态 $\Gamma_2$。记 $|\Phi_2\rangle=(|00\rangle+|11\rangle)/\sqrt2$，则第一方维数为 $U$ 的态可写为
\begin{equation}\label{eq:endpoint-17}
 |\Psi_U\rangle=\frac1{v\sqrt g}\sum_{a,e}|a\rangle_{A_v}|e\rangle_E|\varphi_e\rangle
 \otimes(I_R\otimes W_e)|\Phi_2\rangle_{RD_1}
 \otimes|\Gamma_2\rangle_{TFB_2C_2D_2E_2}\otimes|\tau_a\rangle.
\end{equation}
其中 $\tau_a$ 的四方依次为 $B_v,C_v,D_v,E_v$。五个合并方及其维数如下：
\[
\begin{array}{c|l|c}
 &\text{所含因子}&\text{维数}\\\hline
 A^*&A_v,T,F,A_0,R&8tv^2=U\\
 B^*&B,B_2,B_v&2tv=Q\\
 C^*&C,C_2,C_v&Q\\
 D^*&D_0,D_1,D_2,D_v&2Q\\
 E^*&E,E_2,E_v&tQ
\end{array}
\]
在第一方上取秩 $2t$ 的投影
\[
 P=\proj{a_0}_{A_v}\otimes\proj{\Phi_2}_{RT}\otimes I_{A_0F}.
\]
由 $\langle\Phi_2|_{RT}(|\Phi_2\rangle_{RD_1}|x\rangle_T)=\tfrac12|x\rangle_{D_1}$，投影效果是将 $\Gamma_2$ 的 $T$ 方移到 $D_1$，再对该方施加 $W_e$。记所得归一化二元部分为 $\Gamma_e$，其五方为 $F,B_2,C_2,D_1D_2,E_2$。由原轮图态三均匀性，合并后 $\Gamma_e$ 二均匀。投影范数平方为 $2t/U=1/(4v^2)$，故归一化后得到
\[
 |\Psi_{2t}\rangle=g^{-1/2}\sum_e|e\rangle_E|\varphi_e\rangle
 \otimes|\Gamma_e\rangle\otimes|\tau_{a_0}\rangle.
\]
第一方现为 $A_0F$，其余合并方不变。任取两方 $S$，记 $S_0,S_2,S_v$ 为其在 $\Omega$、$\Gamma_e$ 和 $\tau_{a_0}$ 中对应的因子。若 $S$ 不含 $E^*$，由 $\Gamma_e,\tau_{a_0}$ 的二均匀性，
\[
 \rho_S=\frac1g\sum_e\rho_{S_0}(\varphi_e)\otimes\frac{I_{S_2}}{d_{S_2}}
 \otimes\frac{I_{S_v}}{d_{S_v}}=\frac{I_S}{d_S},
\]
其中 $\tau_{a_0}$ 若只保留一方，也有相应的最大混合约化。若 $S$ 含 $E^*$，由式\eqref{eq:endpoint-6}消去异 $e$ 项，且 $\Omega$ 部分的约化为 $I_E/g\otimes I_t/t$；另两部分的约化仍为归一化单位算子，故也有 $\rho_S=I_S/d_S$。故 $\Psi_{2t}$ 二均匀，由引理\ref{lem:endpoint-complement}，互补投影得到第一方维数 $U-2t$ 的二均匀态。

最后验证等模性。在 $RT$ 因子取 Bell 基，固定 $\Gamma_2$ 的其余五个计算基坐标后，$T$ 上振幅向量为 $2^{-5/2}F_2|j\rangle$ 乘单位相位，$j\in\Z_2$。与任一 Bell 向量缩并，相当于乘以 $1/2$ 并施加 Pauli 算子。Pauli 算子只在两个 $F_2|j\rangle$ 之间置换或乘相位，随后施加 $W_e$ 即得到 $V_e^{(2)}$ 的一列乘以相位。由式\eqref{eq:endpoint-7}知每个振幅模相同。因此 $\Psi_U$ 在此基下等模，保留指定 Bell 子空间或其正交补归一化后仍然等模。

当 $v\ge3$ 时，式\eqref{eq:endpoint-15}和定理\ref{th:endpoint-upper}已给出 $m/(2t)=2,\ldots,u^2-2,u^2$；上述投影补齐 $1,u^2-1$。当 $v=1$ 时，全组构造给出 $2,4$，上述投影给出 $1,3$。定理得证。
\end{proof}

特别地，$Q=18,t=3$ 时，互补投影给出 $m=216-6=210$，推论\ref{cor:smallQ}中要求等模态的参数均得证。

\Needspace{5\baselineskip}
\subsection{公共因子为2时的投影构造}\label{app:rank-two}
采用引理\ref{aux:rank}中的记号，以下处理 $Q=2$ 且 $M>1$ 的情形。
当 $Q=2$ 时，$M=2$ 或 $4$，且 $u,v\ge2$。取四比特态
\[
 \varphi=\tfrac12\sum_{b,c=0}^1\ket{b,c,b,b\oplus c}_{I_1I_2O_1O_2}.
\]
其单体约化为 $I_2/2$，六个二体约化中仅有
\[
 \rho_{I_1O_1}=\tfrac14(I_4+Z\otimes Z),\qquad
 \rho_{I_2O_2}=\tfrac14(I_4+X\otimes X)
\]
不等于 $I_4/4$，其中 $X,Z$ 为 Pauli 矩阵。在 $O_1,O_2$ 上分别附加 $u,v$ 维因子 $J_1,J_2$，置 $U_j=\exp(-\pi\mathrm i jX/v)$、$W_i=\exp(-\pi\mathrm i iZ/u)$，并取
\[
 \rho_*=(uv)^{-1}\sum_{i\in[u],j\in[v]}
 \proj{\varphi_{ij}}\otimes\proj{i}_{J_1}\otimes\proj{j}_{J_2},
 \qquad
 \varphi_{ij}=(I_{I_1I_2}\otimes U_j\otimes W_i)\varphi.
\]
将 $O_1J_1,O_2J_2$ 分别合并。输入对、输出对及交叉配对 $I_1,O_2J_2$ 和 $I_2,O_1J_1$ 均为最大混合态。对另两个配对，分别利用
\[
 v^{-1}\sum_{j\in[v]}U_jZU_j^\dagger=0,\qquad
 u^{-1}\sum_{i\in[u]}W_iXW_i^\dagger=0
\]
（旋转一周的正弦、余弦和为零），故其约化亦为最大混合态。若 $M=4$，保留两个输入比特，$\rho_*$ 为秩 $uv$ 的归一化投影；若 $M=2$，迹去一个输入比特，每个正交的 $(i,j)$ 块的非零谱为 $(1/2,1/2)$，故所得归一化投影的秩为 $2uv$。按 $u_i$ 的位置放置输入因子，补上一维因子，再逐方张量 $h_1,h_2,h_3$ 维最大混合态，即得秩 $R_0$ 的所需归一化投影。

\section{与已有结果的比较}\label{sec:coverage}
Pang、Zhang 与 Zhang\cite[定理1]{pangq}已证明：给定 $\operatorname{IrMOA}(n^2,m+2,n^2d^m,2)$ 可构造相应的 $\operatorname{QMOA}(n^2,m+2,n^2d^m,2)$，其中 $n^2d^m$ 表示两个 $n$ 维方与 $m$ 个 $d$ 维方。取 $m=3$ 并重排列，得到参数 $(d,d,d,n,n)$ 的构造。当 $n=Qs$、$d=Q$、$s^2\le Q$ 且 $Q\ge3$ 为奇数或四的倍数时，与定理\ref{th:commongcd}的 $s=t$ 情形有交集。该文献以相应 IrMOA 存在为前提，不能据此断言上述交集中的 IrMOA 全部存在。本文直接给出各列水平数的充分条件，不将已有转换方法本身视为新的结果。

Shi 等\cite{shi}已给出 $(2,2,2,2,4)$、$(2,2,4,4,4)$ 和 $(2,4,4,4,4)$ 的纯态，五比特二均匀态亦为已知圈图态。Chen 等\cite[定理1、2]{chen2026} 明确给出 $q\ge2$ 时的 $(q^2,q,q,q,q)$ 与 $(2q,q,q,q,q)$ 纯码参数；其推论3明确给出 $m\mid q$、$q\ge4$ 且 $q\notin\{6,10\}$ 的情形（取非平凡第一方维数 $m\ge2$）。其推论1(ii)还给出 $q=ab\ne6$（$2\le a\le b$）的相应五体纯码参数。Feng 等\cite[作者版定理15]{feng}覆盖 $m\mid q$、$\gcd(q,24)=1$ 的分支。其有限域二次相位构造（作者版定理16--20及推论18、21）也可用于底数相同的整数幂情形：推论18处理单素数的情形，定理20及推论21进一步考虑多个素因子的情形。这里区分文献明确给出的纯态参数、由文献构造进一步推得的范围以及本文直接证明的充分条件。纯码或纯态的结论不等同于文献已经明文陈述相应 QMOA 定理。为准确说明文献构造所覆盖的参数范围，以下直接核对相应矩阵的满秩条件，而不将文献推论另列为本文主定理。

与本文相关的近期研究还包括 Ball 与 Zhang\cite{ballzhang2026} 关于不同维数子系统上的量子纠错码的稳定子构造与 Singleton 界，以及 González-Lociga 与 Ball\cite{gonzalezball2026} 关于混合维数 MacWilliams 恒等式及相应的量子码和绝对最大纠缠态的界。上述研究中按维数定义的纠缠条件与本文要求任意两个子系统的约化态均为最大混合态的条件有所不同。本文研究的是后一条件所对应的强度二 QMOA 的存在性。

设 $M$ 是 $p$ 元域上均匀随机的 $r\times c$ 矩阵，$r\le c$，$r\ge1$。对偶空间每个一维子空间选取一个非零向量 $v$，事件 $v^{\mathsf T}M=0$ 的概率为 $p^{-c}$。对所有这些一维子空间使用并集上界，
\begin{equation}\label{eq:coverage-prob}
\Pr(\operatorname{rank}M<r)\le\frac{p^r-1}{p-1}p^{-c}
<\frac{p^{r-c}}{p-1}.
\end{equation}
在随机对称二次相位矩阵中，任意跨割块的各项均独立均匀；不同跨割块不要求独立。对于最多五个维数大于1的因子，只要每个所需两方跨割块满足 $r\le c$，$p>10$ 时十个失秩事件的概率之和严格小于 $10/(p-1)\le1$。这也核实了定理\ref{th:rt}后的文献比较。

对于定理\ref{th:powers}的五个正指数，设 $L=\sum_i e_i$。二体保留的行数为 $r=e_i+e_j$，列数为 $c=L-r$。若无等号 $r=c$，十个跨割块的总失秩概率小于 $10/[p(p-1)]$。若存在等号，则任意两个满足 $r=c$ 的二元组必有公共下标，否则四个指数之和为 $L$，与第五个指数为正矛盾。两两相交的二元组或者有公共下标（至多四个），或者包含于一个三元组（至多三个）。故至多四个二元组满足 $r=c$。此时 $L$ 为偶数，其余二元组均有 $c-r\ge2$。由式\eqref{eq:coverage-prob}，总失秩概率小于或等于
\[
\frac{4}{p-1}+\frac{6}{p^2(p-1)}<1\qquad(p\ge7).
\]
故对底数的所有素因子均不小于7的分支，逐素数应用该文二次相位构造并张量合并亦可得到二均匀纯态。本文定理\ref{th:powers}则不要求此素因子下界。由命题\ref{pr:equiv}，已有二均匀纯态的参数同时具有 QMOA 存在性。本文的贡献在于新的充分条件及独立构造；上述比较并非全面的优先权判定。


\section{特殊参数的构造及验证}\label{app:verification}
记 $p(\ell)$ 为乘积基坐标，$A(\ell)$ 为去掉公共归一化因子后的振幅。先合并相同基坐标的振幅，使 $\ell$ 遍历互异的非零项。令 $N=\sum_\ell|A(\ell)|^2$。对任意两方 $T$，按补集坐标分组，所得未归一化的约化矩阵为
\[
 M_T(i,j)=\sum_{\substack{p_T(\ell)=i,\ p_T(\ell')=j\\
                         p_{T^c}(\ell)=p_{T^c}(\ell')}}
 A(\ell)\overline{A(\ell')}.
\]
由二均匀态的定义，只须验证 $d_TM_T=NI_T$ 对所有 $|T|=2$ 成立。对于 $M$ 阶单位根相位，计算可在整数环 $\Z[X]/(\Phi_M(X))$ 中进行，其中 $\Phi_M$ 为第 $M$ 个分圆多项式，复共轭用 $X\mapsto X^{-1}$ 表示。对定理\ref{th:cases}情形(1)的纯态，取 $z=e^{\pi i/8}$，并将原振幅乘以 $\sqrt{192}$；由 $2c=z+z^{-1}$、$2s=(z-z^{-1})/z^4$、$2h=z^2+z^{-2}$、$i=z^4$，全部放大后的振幅属于 $\Z[z]/(z^8+1)$。矩阵元用次数小于8的整数多项式表示，故可精确检验等式。

随文核验程序包括定理\ref{th:cases}前三个参数的十个二体约化矩阵、定理\ref{pr:33444}的全部二次多项式与不动点估计、附录\ref{app:six-proof}和\ref{app:ten-proof}的相位表、附录\ref{app:2891212-detail}的九个向量的投影和，以及定理\ref{th:aux}、\ref{th:sixdual}、\ref{th:seven}的部分参数和中间等式的精确核验。一般参数的存在性由正文及附录的理论证明给出。

\subsection{\texorpdfstring{维数 $(2,3,4,4,4)$ 的约化态计算}{维数 (2,3,4,4,4) 的约化态计算}}\label{app:23444-gram}
沿用定理\ref{th:cases}情形(1)的记号。此处 $G_T=48(\proj{\Psi_0})_T$。

\medskip\noindent (a) 保留 $AB$ 或 $AR$（$R\in\{C,D,E\}$）。
保留 $AB$ 时，被迹去的 $D,E$ 唯一确定 $e,d$。若 $b=b'$，由式\eqref{eq:23444-row}，$G_{AB}$ 的相应块为 $4H_bH_b^\dagger=8I_2$。若 $b\ne b'$ 且 $u_b\ne u_{b'}$，则被迹去的 $C$ 坐标不同；若 $b\ne b'$ 且 $u_b=u_{b'}$，则 $v_b\ne v_{b'}$，对 $e$ 求和给出 $\sum_e\chi((v_b+v_{b'})e)=0$。故 $G_{AB}=8I_6$。

保留 $AR$ 时，两个被迹去的其余因子及 $b$ 确定 $e,d$，因此不同的 $R$ 坐标不能配对。固定一个 $R$ 坐标和任意 $b,d$，唯一确定 $e$；由式\eqref{eq:23444-row}，每个相同 $R$ 坐标所对应的 $A$ 块为 $\sum_{b=0}^2H_bH_b^\dagger=6I_2$。故 $G_{AR}=6I_8$。

\medskip\noindent (b) 保留 $BR$（$R\in\{C,D,E\}$）。
记 $U=u_b+u_{b'}$、$V=v_b+v_{b'}$。若 $b=b'$，由两个被迹去的其余因子可唯一确定 $e,d$，且两项的 $R$ 坐标必须相同。每个这样的对角元为 $\Tr(H_bH_b^\dagger)=4$。

若 $b\ne b'$，记第一项的保留坐标为 $r$，两项的 $e,d$ 分别记为 $(e,d),(e',d')$。由被迹去的两个数据坐标相等，得到下表。表中 $\sigma=d'+d$，$\lambda$ 是在固定 $r$ 后相位乘积中 $d$ 的系数。
\[
\begin{array}{c|ccc}
R&e'+e&\sigma&\lambda\\\hline
C&0&0&0\\
D&U&\beta U&V\\
E&U&U&\alpha V
\end{array}
\]
例如 $R=D$ 时，$e'=e+U$、$e'+\alpha d'=e+\alpha d$ 给出 $\sigma=\beta U$；由 $e=r+d$ 得 $\lambda=V$。其余同理。固定 $r$ 后，$r'$ 由表中条件唯一确定；不满足条件的矩阵元为零，其余矩阵元除公共符号外为
\[
\sum_{a=0}^1 L^R_{bb'}(a),\qquad
L^R_{bb'}(a)=\sum_{d\in\F_4}
 H_b(a,d)\overline{H_{b'}(a,d+\sigma)}\chi(\lambda d).
\]
对 $b<b'$，将 $K_0,K_1$ 的各行代入该式，所得四项和为
\[
\begin{array}{c|ccc}
(b,b')&L^C_{bb'}(0)&L^D_{bb'}(0)&L^E_{bb'}(0)\\\hline
(0,1)&2sc(1+i)&2sc(1-i)&0\\
(0,2)&0&0&0\\
(1,2)&0&0&s(1+i)-2ich
\end{array}
\]
同样代入 $K_1$，得 $L^R_{bb'}(1)=-L^R_{bb'}(0)$。故所有异 $b$ 的块为零，$G_{BR}=4I_{12}$。

\medskip\noindent (c) 保留 $DE,CE,CD$。
此时只需比较相同 $a,b$ 的项。置
\[
F_b(d,d')=\sum_{a=0}^1H_b(a,d)\overline{H_b(a,d')}.
\]
利用 $c^2-s^2=2sc=h$、$2h^2=1$，得 $F_b$ 的对角及严格上三角非零元如下：
\[
\begin{array}{c|cccc|cc}
 &F_b(0,0)&F_b(1,1)&F_b(\alpha,\alpha)&F_b(\beta,\beta)
 &F_b(0,\beta)&F_b(1,\alpha)\\\hline
 b=0&1-h&1-h&1+h&1+h&ih&ih\\
 b=1&1+h&1+h&1-h&1-h&-h&-h\\
 b=2&1&1&1&1&h-ih&h-ih
\end{array}
\]
其余严格上三角元素为零，下三角由共轭对称确定。

对给定的一对保留坐标字，令第一项的 $d$ 写为 $d_0+\mu u_b$，第二项的 $d$ 写为 $d_0'+\mu u_b$，其中 $d_0,d_0'$ 独立于 $b$；记 $\delta=d_0+d_0'$。被迹去的坐标相等要求 $e'+e=\kappa\delta$。具体取值为
\[
\begin{array}{c|ccc}
T&d_0&\mu&\kappa\\\hline
DE&\alpha(r_D+r_E)&0&0\\
CE&\beta(r_C+r_E)&\beta&1\\
CD&r_C+r_D&1&\alpha
\end{array}
\]
这里 $r_C,r_D,r_E$ 表示第一项相应的保留坐标，$d_0'$ 由第二项的相同公式给出。若不满足 $e'+e=\kappa\delta$，该矩阵元为零；满足时，该条件与 $b$ 无关（$e$ 和 $e'$ 的公共 $u_b$ 项相消），而 Gram 元素为
\begin{equation}\label{eq:23444-data}
\sum_{b=0}^2\chi(v_b\kappa\delta)
 F_b(d_0+\mu u_b,d_0'+\mu u_b).
\end{equation}
若 $\delta=0$，配对条件强制 $e'=e$，所以两个保留坐标字相同；$F_0,F_1$ 的对角元之和为2，$F_2$ 的对角元为1，式\eqref{eq:23444-data} 等于3。若 $\delta\notin\{0,\beta\}$，三个 $F_b$ 对应的非对角元均为零。余下 $\delta=\beta$。取 $d_0\in\{0,1\}$，由上表、$\chi(\beta)=-1$ 和 $\chi(\alpha\beta)=\chi(1)=1$，式\eqref{eq:23444-data} 的三个加项分别如下：
\[
\begin{array}{c|ccc}
T&b=0&b=1&b=2\\\hline
DE&ih&-h&h-ih\\
CE&ih&h&-h-ih\\
CD&ih&-h&h-ih
\end{array}
\]
每行之和为零；$d_0\in\{\alpha,\beta\}$ 的情形取共轭即得。故 $G_{DE}=G_{CE}=G_{CD}=3I_{16}$，从而全部十个 $G_T$ 均满足 $G_T=48I_T/d_T$。

\subsection{\texorpdfstring{维数 $(3,3,4,4,4)$ 的多项式及系数验证}{维数 (3,3,4,4,4) 的多项式及系数验证}}\label{app:33444-polys}
下面给出定理\ref{pr:33444}所用的向量系数、多项式及整数运算。

\paragraph{五体向量的系数。}三个四维方的基用 $\{0,1,2,3\}$ 标记，$\oplus$ 表示比特异或。定义
\[
 (F(0),F(1),F(2),F(3))=(0,2,3,1),\qquad (T(0),T(1),T(2),T(3))=(0,0,1,1).
\]
再置
\[
 \chi_q(c)=(-1)^{T(t_c)},\qquad
 (t_0,t_1,t_2,t_3)=(0,q,F(q),F^2(q)).
\]
对 $a,b\in\{0,1,2\}$ 置 $j=3a+b$。九对 $(p_j,q_j)$ 按行排列为
\[
 \begin{pmatrix}
 (0,1)&(2,3)&(2,0)\\
 (1,2)&(3,0)&(3,3)\\
 (1,0)&(3,2)&(3,1)
 \end{pmatrix}.
\]
给定九个四分量列向量 $r_j$，定义张量
\[
 \Psi_{a,b,c,c\oplus s,c\oplus F(s)\oplus p_j}
      =\tfrac12\chi_{q_j}(c)(r_j)_s,
 \qquad 0\le c,s<4.
\]
其余系数取零。


取 $u\in\mathbb R$ 及 $v,h,k,m\in\C$。令
\[
 r_0=(u,v,-u,-iv)^{\mathsf T},\qquad
 r_1=(h,k,m,-h+ik+im)^{\mathsf T}.
\]
记 $D(t_0,t_1,t_2,t_3)$ 为对角矩阵，$P_{abcd}x=(x_a,x_b,x_c,x_d)^{\mathsf T}$。其余向量取为
\begin{align*}
 r_2&=D(1,-i,-1,-i)P_{2301}r_1,&
 r_3&=D(1,-1,1,-1)P_{3012}r_1,\\
 r_6&=D(1,-i,1,i)P_{1230}r_1,&
 r_4&=U r_1,\qquad r_5=-iV r_0,\\
 r_7&=-D(1,i,-1,i)P_{2301}r_5,&
 r_8&= D(1,i,-1,i)P_{2301}r_4 ,
\end{align*}
其中
\[
 2U=\begin{pmatrix}1&1&i&-i\\i&i&1&-1\\i&-i&-1&-1\\-1&1&i&i\end{pmatrix},
 \qquad
 2V=\begin{pmatrix}1&1&i&-i\\1&1&-i&i\\-i&i&1&1\\i&-i&1&1\end{pmatrix}.
\]
记实参数为
\[
 x=(\Re u,\Re v,\Re h,\Re k,\Re m,\Im v,\Im h,\Im k,\Im m).
\]

\paragraph{约化态方程。}
定义 $G:\mathbb R^9\to\mathbb R^9$ 的九个分量如下。
\[
\begin{array}{c|ccccccccc}
 P&AB&AB&AC&AD&AE&CD&CD&DE&DE\\
 (k,l)&(0,0)&(1,1)&(0,6)&(0,7)&(0,5)&(0,0)&(0,6)&(0,0)&(0,6)\\
 \text{取分量}&\Re&\Re&\Im&\Im&\Re&\Re&\Re&\Re&\Re
\end{array}
\]
写 $G_j=\lambda_jP_j+c_j$，其中
\begin{align*}
(\lambda_1,\ldots,\lambda_9)&=(288,288,96,96,96,64,32,64,32),\\
(c_1,\ldots,c_9)&=(-16,-16,0,0,0,-16,0,-16,0).
\end{align*}
按上面给定的坐标次序，各齐次二次多项式为
{\allowdisplaybreaks[2]
\begin{align*}
P_1={}&x_1^2+x_2^2+x_6^2,\\
P_2={}&x_3^2+x_3(x_8+x_9)+x_4^2+x_4x_5-x_4x_7+x_5^2-x_5x_7\\
     &{}+x_7^2+x_8^2+x_8x_9+x_9^2,\\
P_3={}&x_1(-x_4-x_5+x_7+x_8)-x_2(x_3+x_9)+x_3(x_4+x_9)\\
     &{}+x_4x_9+x_5(x_6-x_7-x_8)-x_6x_7+x_7x_8,\\
P_4={}&x_1(-x_7+x_9)-x_2(x_3+x_9)-x_3(x_5+x_8)\\
     &{}-x_4(x_4+x_5-x_7)+x_5x_6-x_6x_7-x_7x_9-x_8(x_8+x_9),\\
P_5={}&x_1(-x_3+x_4-x_8-x_9)-x_2(x_3+x_9)+x_3(x_4-x_9)\\
     &{}+x_4x_9+x_5(x_6+x_7-x_8)-x_6x_7+x_7x_8.
\end{align*}
\begin{align*}
P_6={}&2x_1^2+3x_3^2+4x_3x_8+2x_3x_9+4x_4(x_4+x_5-x_7)\\
     &{}+3x_5^2-2x_5x_7+3x_7^2+4x_8^2+4x_8x_9+3x_9^2,\\
P_7={}&x_1^2+x_3(x_3-2x_4-2x_5+2x_8)-2x_4(x_5+x_7+x_9)\\
     &{}-x_5^2+2x_5x_8+x_7(x_7-2x_8-2x_9)-2x_8x_9-x_9^2,\\
P_8={}&P_6+2x_2^2+2x_6^2+4x_3x_9-4x_5x_7,\\
P_9={}&x_1(x_1+2x_2-2x_6)+x_3(x_3+4x_4+2x_9)+4x_4x_9\\
     &{}+x_5(x_5-2x_7-4x_8)+x_7(x_7+4x_8)+x_9^2 .
\end{align*}
}

记 $N=(G_1+2G_2)/3$，并令
\[
 \mathcal B(g,h)=\{g,\ 2N-g,\ \pm2(N-g),\ \pm h,\ 2h,-2h\}.
\]
各 $B_{P;kl}$ 的实部和虚部或为零，或为下表所列的多项式（正负号不一定同时出现）。
\begin{center}\small
\begin{tabular}{ll}\toprule
保留的两方 & 非零多项式的可能形式 \\ \midrule
$AB$ & $G_1,G_2$\\
$AC,BC$ & $N,\ \pm G_3$ \\
$AD,BE$ & $N,\ \pm G_4$ \\
$AE,BD$ & $N,\ \pm G_5$ \\
$CD,CE$ & $\mathcal B(G_6,G_7)$ \\
$DE$ & $\mathcal B(G_8,G_9)$ \\ \bottomrule
\end{tabular}\end{center}
各矩阵元只含常数项与齐次二次项。记 $f$ 为 $B_{P;kl}$ 的实部或虚部。其 $x_i^2$ 的系数为 $f(e_i)-f(0)$，$x_ix_j$ 的系数为 $f(e_i+e_j)-f(e_i)-f(e_j)+f(0)$，故由 $0$、$e_i$、$e_i+e_j$（$i<j$）共46个点的取值唯一确定。十个 Hermitian 矩阵共有 $9^2+6\cdot12^2+3\cdot16^2=1713$ 个独立实坐标。按定义累加 $A_{P;t,k}\overline{A_{P;t,l}}$ 并扣去目标项，逐一比较各坐标与候选多项式在46个点的值即可。各对约化矩阵的非零多项式数目如下（上下三角分别计数）。
\[
\begin{array}{c|rrrrrrrrrr}
P&AB&AC&AD&AE&BC&BD&BE&CD&CE&DE\\ \hline
\text{实部}&9&20&20&36&20&20&20&56&56&56\\
\text{虚部}&0&16&16&0&16&16&16&40&40&40
\end{array}
\]

\paragraph{不动点定理中的常数。}
沿用定理\ref{pr:33444}中的 $D_0,K,b$ 及其给定的整数向量。
将 $G_\ell$ 写为 $c_\ell+\sum_{i\le j}g_{\ell ij}x_ix_j$，并记 $n=D_0x_*\in\Z^9$。矩阵 $K$ 和列向量 $b$ 的元素可由整数运算求得。
\begin{align*}
K_{\ell i}
 &= 2g_{\ell ii}n_i+\sum_{j<i}g_{\ell ji}n_j+\sum_{j>i}g_{\ell ij}n_j,\\
b_\ell &= D_0^2c_\ell+\sum_{i\le j}g_{\ell ij}n_in_j .
\end{align*}
对 $K$ 取行列式，用有符号余子式得到 $\operatorname{adj}K$，则
\begin{align*}
 \det K&\equiv54\pmod{101},\\
 40D_0\max_i\sum_j|(\operatorname{adj}K)_{ij}|&<9|\det K|,
 & 2\|\operatorname{adj}K\,b\|_\infty&<|\det K|.
\end{align*}
将伴随矩阵各行的绝对值和取最大值，记为 $a_0$，并记 $b_0=\|\operatorname{adj}K\,b\|_\infty$。用整数除法得到
\[
\lfloor10^6D_0a_0/|\det K|\rfloor=220229,\qquad
\lfloor10^6b_0/|\det K|\rfloor=470976.
\]
以上等式、不等式及各约化矩阵的多项式恒等式可运行随文程序
\texttt{verify\_QMOA\_33444.py} 复核；全部比较均用整数运算。

\subsection{\texorpdfstring{维数 $(3,6,8,8,8)$ 的约化态计算}{维数 (3,6,8,8,8) 的约化态计算}}\label{app:36888-detail}
沿用定理\ref{th:cases}情形(2)的记号。只须验证各二体约化态的非对角元为零。

(a) 保留 $CD,CE,DE$。此时三阶单位根相位差与外部比特无关，余下条件为 $(\Gamma\delta)_{J^c}=0$。三个解空间的非零向量的支撑及用于求和消项的三元变量如下：
\[
\begin{array}{c|ccc}
CD&\{1\}(a)&\{4\}(b)&\{1,4\}(a)\\
CE&\{1,2,7,8\}(b)&\{2,7,9\}(a)&\{1,8,9\}(a)\\
DE&\{4,7\}(a)&\{4,8,9\}(b)&\{7,8,9\}(a)
\end{array}
\]
例如 $CD$ 的外部行是 $0,7,8,9$，依次要求 $\delta_2+\delta_6=\delta_3+\delta_5=\delta_6=\delta_3=0$。对标记为 $a$ 的各项，翻转 $x_1,x_7$ 中恰一个，且 $f_1(\delta)=f_2(\delta)=0$，故对 $a$ 的和为零。标记为 $b$ 的各项同理，利用 $x_4,x_7$ 及 $h_b$。

(b) 保留 $AB$。若 $x_0$ 翻转，对外部 $x_8$ 求和消项。否则异 $a$ 和异 $b$ 分别产生 $\{5,6\}$ 与 $\{2,3\}$ 中的非零二元相位系数，每组至少一个，且两组不交，故仍消项。

(c) 保留 $AR$ 或 $BR$，$R=C,D,E$。三元内坐标相同时，直接解 $\Gamma_{J^c,J}\delta=0$，六个矩阵的列秩依次为 $3,3,3,4,4,4$。三元内坐标不同时，记其线性符号差为 $p$。在 $AR$ 中，取 $K=J^c\setminus\{1,7\}$；在 $BR$ 中，取 $K=J^c\setminus\{4,7\}$。外部二元求和只留下 $(\Gamma\delta)_K=p_K$。用 $p=f_1,f_2,f_1+f_2$ 或 $h_1,h_2,h_1+h_2$ 依次求解，得到
\[
\begin{array}{c|c|ccc}
 &K& p_1&p_2&p_1+p_2\\\hline
AC&0,4,5,6,8,9&-&-&\{1,2\}\\
AD&0,2,3,8,9&0&-&-\\
AE&0,2,3,4,5,6&-&\{8\}&-\\
BC&5,6,8,9&0&0&0\\
BD&1,2,3,8,9&-&\{4\}&-\\
BE&1,2,3,5,6&-&\{9\}&-
\end{array}
\]
横线表示不相容，$0$ 表示零解。各列可用所给 $Q$ 的线性化按行求解，例如 $BC$ 的左端为 $(\delta_2,\delta_0+\delta_1,\delta_0,\delta_0+\delta_3)$。前三行的每个余项满足 $\delta_4=\delta_7=h_1(\delta)=h_2(\delta)=0$，于是外部 $b$ 只带因子 $\omega_3^{(a-a')b}$，求和为零。后三行同理用 $\delta_1=\delta_7=f_1(\delta)=f_2(\delta)=0$，对 $a$ 求和。故全部非对角元为零。

\Needspace{5\baselineskip}
\subsection{\texorpdfstring{维数 $(2,3,3,3,6)$ 的约化态计算}{维数 (2,3,3,3,6) 的约化态计算}}\label{app:23336-detail}
沿用定理\ref{th:cases}情形(3)的记号。36个基串互异且振幅模为 $1/6$，故 $\psi$ 归一化。

(a) 保留 $AE$。被迹去的三个坐标确定 $(x,y,b)$。若 $a\ne a'$，随 $y$ 求和的相位差为 $(a'-a)(1+b)y$，其和为零；各对角元有三项，均为 $1/12$。

(b) 保留 $RE$，或保留其补集中两个因子。对任一 $R\in\{B,C,D\}$，以 $(b,t,R)$ 编展平矩阵行，$(a,S,T)$ 编列，其中 $t=x-y+a$，$S,T$ 是另两个三维方。固定 $a,b$ 后，$(R,t)$ 和 $(S,T)$ 都分别唯一恢复 $(x,y)$。同一 $a$ 的不同列无共同支撑，每列含两个模为 $1/6$ 的项。比较 $a=0,1$ 两列，第一列在 $b=0$ 的坐标记 $(X,Y)$，第二列的坐标增量为 $(u,v)$。同一矩阵行要求 $u-v=-1$ 并保持 $R$ 不变。代入 $f$ 得
\[
\begin{array}{c|c|c|c}
R&(x_b,y_b)&(u,v)& f(1,b,x_b+u,y_b+v)-f(0,b,x_b,y_b)\\\hline
B&(X-b,Y)&(0,1)&XY-X-Y-1\\
C&(X,Y-b)&(-1,0)&Y^2-Y\\
D&(X,Y)&(1,-1)&-XY-X-Y^2+Y .
\end{array}
\]
对应 $(S,T)$ 的增量与 $b$ 无关，故两列或无共同支撑，或在两个 $b$ 下各有一个共同非零元，后者因 $(-1)^b$ 相消。由方阵的列正交，两侧均为最大混合态。三个这样的平衡分割再加 $AE$，涵盖全部二体约化态。最后在 $D$ 和 $E$ 的三维因子上作 Fourier 变换，固定未变换的 $(a,b,x,y)$ 时仅一项贡献，故得到各坐标等模的纯态。

\Needspace{5\baselineskip}
\subsection{\texorpdfstring{维数 $(2,8,9,12,12)$ 的构造及验证}{维数 (2,8,9,12,12) 的构造及验证}}\label{app:2891212-detail}
沿用定理\ref{th:cases}情形(4)的记号。先构造九个酉算子，再计算二体约化态。
设 $e_0,e_1,e_2,e_3$ 是 $\mathbb{R}^4$ 的标准基，$R$ 固定 $e_0,e_1$，并在 $\operatorname{span}\{e_2,e_3\}$ 中旋转 $2\pi/3$。选取以下四组单位向量：
\[
\{e_1,e_2,e_3\},\qquad
\left\{
 R^j\left(\tfrac{\sqrt3}{2}e_0+\tfrac12e_2\right),
 R^j\left(\sqrt{\tfrac5{12}}e_1+\sqrt{\tfrac7{12}}e_3\right)
\right\}
\quad(j=0,1,2).
\]
依次记为 $v_0,\ldots,v_8$，令 $g_i\in[4]$ 为 $v_i$ 所在组的指标。每组内的向量正交。三个旋转方向的向量和为零，且它们的秩一投影和为旋转平面投影的 $3/2$ 倍。于是后三组对 $e_0,e_1$ 及旋转平面的投影系数分别为 $9/4,5/4,5/4$。加入第一组，得
\[
\sum_{i=0}^8 v_i v_i^{\mathsf T}=\frac94 I_4.
\]
令 $(P_0,P_1,P_2,P_3)=(I,X,Z,XZ)$。对 $v=(v_0,v_1,v_2,v_3)\in\mathbb{R}^4$ 定义
\[
U(v)=v_0 I+\mathrm i(v_1X+v_2Y+v_3Z),
\qquad U_i=U(v_i),\quad W_i=P_{g_i}\otimes U_i.
\]
由 Pauli 算子的乘法关系，$U(v)$ 在 $\|v\|=1$ 时为酉。对同组向量，$\Tr(U(v_i)^{\dagger}U(v_j))=2v_i^{\mathsf T}v_j$；对异组向量，$\Tr(P_{g_i}^{\dagger}P_{g_j})=0$。故 $\Tr(W_i^{\dagger}W_j)=4\delta_{ij}$。又由前述投影和等式，对任意二阶算子 $T$，
\begin{equation}\label{eq:abcqq-twirl}
\frac19\sum_{i=0}^8U(v_i)T U(v_i)^\dagger
=\frac14(T+XTX+YTY+ZTZ)
=\frac{\Tr T}{2}I_2.
\end{equation}

在 $ABC\mid DE$ 分割上，态 $\psi$ 展开为
\[
\frac1{12}\sum_{i,x,y}
\bigl(W_i\ket x_Q\otimes\ket y_{B_4}\otimes\ket i_C\bigr)
\otimes\bigl(\ket{x+y,x+\alpha y}_{D_4E_4}\otimes\Gamma_i\bigr).
\]
由于 $W_i$ 为酉算子、$(x,y)\mapsto(x+y,x+\alpha y)$ 为双射，且 $\{\Gamma_i\}$ 为正交规范基，上式是144项等权 Schmidt 展开。因此 $\rho_{ABC}=\rho_{DE}=I_{144}/144$，对 $ABC$ 再取偏迹即得 $AB,AC,BC$ 的约化态。

设 $F\in\{D,E\}$，$F'$ 为另一方。保留 $AF$ 或 $BF$ 时，迹去 $C$ 后只需对 $i$ 求平均。由于 $\rho_{QF_4}(\Omega)=I_{16}/16$，作用 $W_i$ 并迹去 $B_2$ 得 $I_8/8$，再与 $I_3/3$ 取张量积，得 $\rho_{AF}=I_{24}/24$。对 $BF$，迹去 $A_2$ 后，由式\eqref{eq:abcqq-twirl} 对 $i$ 求平均，将 $B_2$ 分离为 $I_2/2$；结合 $\rho_{B_4F_4}(\Omega)=I_{16}/16$ 与 $I_3/3$，得 $\rho_{BF}=I_{96}/96$。

对 $CF$，关于 $C$ 的第 $(i,j)$ 块为
\[
\frac19\,\frac{\Tr(W_j^{\dagger}W_i)}{16}I_{F_4}
\otimes\Tr_{F'_3}\dy{\Gamma_i}{\Gamma_j}.
\]
其中 $\Tr(W_j^{\dagger}W_i)I_{F_4}/16$ 来自对 $(W_iW_j^\dagger\otimes I_{F_4})/16$ 取 $Q$ 的偏迹。由迹正交性，非对角块为零，对角块为 $I_{F_4F_3}/108$，从而 $\rho_{CF}=I_{108}/108$。故 $\psi$ 二均匀。

\Needspace{7\baselineskip}
\section{定理\ref{th:adjacent}的补充证明}\label{app:adjacent}
记 $b=q-1$。

\subsection{三个奇因子及二的整数幂}\label{app:adj-pair-cases}
(1) $q=abc$，其中 $a,b,c\ge3$ 均为奇数。

取 $G=\Z_a\times\Z_b\times\Z_c$、$\beta=2I$。将第三坐标的非零值两两配对。对每对 $(t,t')$，按 $a\times b$ 网格的蛇形次序排列点对 $\{(u,v,t),(u,v,t')\}$，相邻两组采用相反次序。再将第三坐标为零的点两两配对，第一对选取与前组末点第一坐标相同的两个点，其余任意配对，最后余一个单点。于是相邻点对（包括最后的单点）至少有一个共同坐标。依次将点对放在排列的对称位置 $(i,q-1-i)$，单点置于正中。每对边的所有端点有一个共同坐标，取该坐标为零的子群 $H_j$，则 $H_j+\beta H_j=H_j\ne G$。

(2) $q=2^e$，$e\ge4$。取 $G=(\F_{2^e},+)$，$\beta x=\alpha x$，其中 $\alpha\notin\{0,1\}$。取 $\langle1\rangle$ 的陪集代表 $r_0,\ldots,r_{q/2-1}$，将其依次排列于前半段，后半段按逆序排列 $r_j+1$。每对不同的边的四个端点之差由 $1$ 与相邻代表之差 $\delta$ 生成。故只需证明 $\dim_{\F_2}\langle1,\alpha,\delta,\alpha\delta\rangle<e$。当 $e\ge5$ 时显然成立。当 $e=4$ 时，取次数为4的 $\alpha$；$\alpha,\alpha^{-1},(1+\alpha)^{-1}$ 在 $\F_{16}/\langle1\rangle$ 中线性无关。事实上，若有线性关系，乘 $\alpha(1+\alpha)$，即得次数至多3的非零多项式在 $\alpha$ 处为零，矛盾。以这三个方向为基，按 Gray 序排列八个陪集代表（相邻代表仅差一个基向量）。此时 $\delta,\alpha\delta,(1+\alpha)\delta$ 至少有一个属于 $\langle1,\alpha\rangle$，故上式左侧至多为3。于是取 $H_j=\langle1,\delta\rangle$，有 $H_j+\beta H_j\ne G$，式\eqref{eq:adj-pair}适用。

\subsection{利用五列正交阵列的构造}\label{app:adj-even-product}
设 $q=hm$，$h$ 为偶数，$m\ge3$ 为奇数。由三张两两正交的 $h$ 阶拉丁方取正交阵列 $(s,c,d,e,Y)$，各列水平为 $[h]$，任意两列确定一行。 特别地，若 $h$ 为不小于4的素数幂，可取 $\F_h$ 上的 $(x,y,x+y,x+\alpha y,x+\beta y)$，其中 $\alpha,\beta$ 为不同的非0、1元素，任意两列均为可逆线性变换。

对每个 $s\in[h]$，取 $\Z_m$ 的排列 $\pi_s$，使首尾分别为 $s\bmod2$ 与 $(s+1)\bmod2$。记 $\zeta=\omega_m$，$B$ 方的正交规范基为 $e_{r,Y}$（$1\le r<m,\ Y\in[h]$）及 $f_s$（$1\le s<h$）。当 $j=ms+r$、$1\le r<m$ 时，若 $s$ 为偶数，取 $u_j=e_{r,Y}$；否则取 $u_j=e_{m-r,Y}$。
对 $1\le s<h/2$，令
\[
u_{ms}=\frac{f_s+\zeta^tf_{h-s}}{\sqrt2},\qquad
u_{m(h-s)}=\frac{f_s-\zeta^tf_{h-s}}{\sqrt2},
\qquad u_{mh/2}=f_{h/2},
\]
并取 $u_0=u_q=0$。在每一阵列行及 $r,t\in[m]$ 上，令 $i=ms+r$、$k=\pi_s(r)$，并令 $\epsilon_i=2$（若 $m\mid i+1$），否则为1。构造
\begin{equation}\label{eq:adj-product}
\Psi=\frac1{q\sqrt b}\sum
\bigl(\sqrt i\,\zeta^{\epsilon_i t}\ket0 u_i+
\sqrt{b-i}\ket1 u_{i+1}\bigr)
\ket{(c,t),(d,t+k),(e,t+2k)}.
\end{equation}


后三方任意两方的坐标确定阵列行及 $t,k$，因而确定 $i$。固定后三方中的任一方及其坐标，$s$ 遍历 $[h]$ 时 $Y$ 也恰遍历一次，故内部下标 $ms+r$ 的两次出现给出同一基向量。边界 $ms$ 的前后两项均有 $k=s\bmod2$，对应同一 $t$；又 $s,h-s$ 同奇偶，配对边界向量正交。故各下标 $1,\ldots,b$ 对应一组正交规范基。按定理\ref{th:adjacent}证明中 (1)、(2) 的计算，除 $AB$ 外的九个二体约化均为最大混合态。

保留 $AB$。在除以 $q^2b$ 前，$A=0$ 对角块中每个 $e_{r,Y}$ 的权重为 $m\sum_{s=0}^{h-1}(ms+r_s)=q^2/2$，其中偶数 $s$ 取 $r_s=r$，奇数 $s$ 取 $r_s=m-r$，每个 $(s,Y)$ 确定一行。对边界 $ms,m(h-s)$，按 $t$ 求和使非对角元消失；每个 $s$ 对应 $h$ 个阵列行，故 $f_s,f_{h-s}$ 的权重均为 $hm(ms+m(h-s))/2=q^2/2$。中央边界 $mh/2$ 的权重也是 $q^2/2$。$A=1$ 的权重为互补权重 $q-j$，同理得到 $q^2/2$。两个相邻的下标至多有一个是边界下标，由 $\epsilon_i$ 的定义，跨 $A$ 的每个非零矩阵元所含的 $\zeta$ 指数为1或2，对 $t$ 求和为零。因此 $\rho_{AB}=I_{AB}/(2b)$，式\eqref{eq:adj-product}给出二均匀态。

\subsection{其他奇数乘积的构造}\label{app:adj-odd}
设 $q=hm$，$h\ge11$、$m\ge3$ 均为奇数，且 $3\nmid h$。先给出通用的构造，再分别处理 $m\ge5$、$m=3$ 且 $h\ge13$ 的情形。$h=11,m=3$ 的相位选择见下一节。置 $\zeta=\omega_m$。

\paragraph{下标分组}
将 $1,\ldots,h-1$ 分为下列各组（组内按所列次序排列）：
\begin{equation}\label{eq:adj-odd-groups}
\begin{aligned}
G_0&=\{(h+d)/2:d=-9,-1,3,7\},\\
G_1&=\{(h+d)/2:d=-7,-3,1,9\},\\
G_2&=\{(h-5)/2,(h+5)/2\},\\
G_d&=\{(h-d)/2,(h+d)/2\},\qquad d=11,13,\ldots,h-2 .
\end{aligned}
\end{equation}
对 $G_0,G_1,G_2$ 分别取 $e_s=0,1,2$，对 $G_{11+2j}$，当 $j$ 为偶数时取 $e_s=2$，为奇数时取 $e_s=0$。因此中间十项依次为 $(0,1,2,1,0,1,0,2,0,1)$，两端向外交替为 $2,0$。另取 $e_0=e_1+1,e_h=e_{h-1}+1$（模 $m$），则相邻 $e_s$ 不同。选 $\Z_m$ 的排列 $\pi_s$，使
\begin{equation}\label{eq:adj-odd-perm}
\pi_s(0)=e_s,\qquad \pi_s(m-1)=e_{s+1}.
\end{equation}
其余项按递增次序排列。

\paragraph{正交矩阵}
对 $G_0,G_1$ 分别取
\begin{equation}\label{eq:adj-odd-r0}
R_0=\frac1{4\sqrt2}
\begin{pmatrix}
0&2\sqrt6&2\sqrt2&0\\
\sqrt{14}&0&0&3\sqrt2\\
-3&-2&2\sqrt3&\sqrt7\\
3&-2&2\sqrt3&-\sqrt7
\end{pmatrix},
\end{equation}
\begin{equation}\label{eq:adj-odd-r1}
R_1=\frac1{4\sqrt2}
\begin{pmatrix}
0&2\sqrt2&2\sqrt6&0\\
3\sqrt2&0&0&\sqrt{14}\\
-\sqrt7&-2\sqrt3&2&3\\
\sqrt7&-2\sqrt3&2&-3
\end{pmatrix}.
\end{equation}
行列从零编号。记
\[
D_0=\operatorname{diag}(-9,-1,3,7),\qquad
D_1=\operatorname{diag}(-7,-3,1,9).
\]
直接计算有 $R_\nu R_\nu^{\mathsf T}=I_4$，且
\begin{equation}\label{eq:adj-odd-average}
R_\nu D_\nu R_\nu^{\mathsf T}=
\begin{pmatrix}
0&0&\sqrt6/2&\sqrt6/2\\
0&0&3\sqrt{14}/2&-3\sqrt{14}/2\\
\sqrt6/2&3\sqrt{14}/2&0&(-1)^\nu 2\\
\sqrt6/2&-3\sqrt{14}/2&(-1)^\nu 2&0
\end{pmatrix}.
\end{equation}
四阶组取 $(n_0,n_1,n_2,n_3)=(0,0,1,2)$。对二元组取
\begin{equation}\label{eq:adj-odd-r2}
R_G=\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix},
\qquad (n_0,n_1)=(0,1).
\end{equation}
此时 $R_G\operatorname{diag}(-d,d)R_G^{\mathsf T}$ 的对角元为零。两类矩阵中，指数相同的不同方向之间的元素均为零。

\paragraph{五体态的构造}
取 $B$ 方的如下正交分解，各子空间均使用所列正交规范基：
\[
\mathcal H_B=
\operatorname{span}\{\ket{r,y}:1\le r<m,\ y\in\Z_h\}
\oplus\bigoplus_G\operatorname{span}\{\ket{G,\ell}:0\le\ell<|G|\}.
\]
其维数为 $b$。取单位模函数 $\gamma_s(x)$（下文指定）。记 $r_-=\min(r,m-r)$、$r_+=\max(r,m-r)$；当 $r<m/2$ 时 $\sigma_r=1$，否则 $\sigma_r=-1$。定义
\begin{equation}\label{eq:adj-odd-inner}
u_{ms+r}(x,t)=
\frac{\ket{r_-,x+3s}+\sigma_r\gamma_s(x)\ket{r_+,x+3s}}{\sqrt2}
\quad(1\le r<m,\ 0\le s<h).
\end{equation}
若 $s$ 属于组 $G$，且组内列号为 $c(s)$，定义
\begin{equation}\label{eq:adj-odd-boundary}
u_{ms}(x,t)=\sum_{\ell=0}^{|G|-1}(R_G)_{\ell,c(s)}\zeta^{n_\ell t}\ket{G,\ell}.
\end{equation}
取 $u_0=u_q=0$。对 $i=ms+r$、$k=\pi_s(r)$，令
\begin{equation}\label{eq:adj-odd-state}
\begin{aligned}
\Psi=\frac1{q\sqrt b}\sum_{s=0}^{h-1}\sum_{r=0}^{m-1}\sum_{x\in\Z_h}\sum_{t\in\Z_m}
&\left(\sqrt i\,\eta_i\zeta^{\epsilon_i t}\ket0_A u_i(x,t)
+\sqrt{b-i}\ket1_A u_{i+1}(x,t)\right)\\
&\otimes\ket{x,t}_C\ket{x+s,t+k}_D\ket{x+2s,t+2k}_E .
\end{aligned}
\end{equation}
其中 $|\eta_i|=1$、$\epsilon_i$ 为整数；后三方坐标分别模 $h,m$ 运算，权重及向量下标为普通整数。

\paragraph{含 $C,D,E$ 的二体约化}
后三方任意两方确定 $(s,k,x,t)$，继而确定 $r$。每个括号范数平方为 $b$，共 $q^2$ 项，故 $\Psi$ 归一化。固定 $J\in\{C,D,E\}$ 的坐标 $(y,v)$，分别记 $c=0,1,2$，则 $x=y-cs,t=v-ck$。由于 $3-c$ 在 $\Z_h$ 中可逆，$x+3s$ 随 $s$ 遍历 $\Z_h$；式\eqref{eq:adj-odd-inner}中 $r,m-r$ 给出正交向量。边界下标 $ms$ 的两次出现均有 $k=e_s$，且每组的 $e_s$ 恒定，故组内边界向量由同一对角酉矩阵作用于 $R_G$ 的各列得到。各下标对应的向量因而构成正交规范基，同一下标的两次出现相同。按定理\ref{th:adjacent}证明中 (1)、(2) 的计算，得到
\begin{equation}\label{eq:adj-odd-nine}
\rho_{CD}=\rho_{CE}=\rho_{DE}=I_{q^2}/q^2,\qquad
\rho_{BJ}=I_{bq}/(bq),\quad \rho_{AJ}=I_{2q}/(2q).
\end{equation}

\paragraph{$AB$ 的对角块}
令 $P_j(x,t)=\proj{u_j(x,t)}$。若 $\gamma_s$ 满足 $\sum_s\gamma_s(y-3s)=0$（任意 $y\in\Z_h$），则
\begin{equation}\label{eq:adj-odd-weight}
\sum_{x,t}\sum_{j=1}^b jP_j(x,t)=\frac{q^2}{2}I_b.
\end{equation}
事实上，每个内部二维空间 $(r,y),(m-r,y)$（$r<m/2$）的两个对角权重均为 $ms+m/2$，对 $s,t$ 求和得 $q^2/2$；非对角元为 $(2r-m)\overline{\gamma_s(y-3s)}/2$ 及其共轭，按假设求和为零。对边界组，由 $ms=m(h+d)/2$ 及式\eqref{eq:adj-odd-average}、\eqref{eq:adj-odd-r2}，加权矩阵 $R_G\operatorname{diag}(ms:s\in G)R_G^{\mathsf T}$ 的对角元为 $q/2$，其余元素或为零，或对 $t$ 求和后为零。再对 $x$ 求和得式\eqref{eq:adj-odd-weight}。因每个 $x,t$ 的 $u_j$ 构成正交规范基，互补权重 $q-j$ 的计算相同，故 $AB$ 的两个对角块均为 $I_b/(2b)$。

\paragraph{$m\ge5$ 的情形}
取 $\gamma_s(x)=\omega_h^x$，则 $\sum_s\gamma_s(y-3s)=0$。令 $\eta_i=1,\epsilon_i=1$，仅在 $i=ms-1$ 时，四阶组取 $\epsilon_i=3$，二元组取 $\epsilon_i=2$。$AB$ 的非对角块为 $K/(q^2b)$，其中
\begin{equation}\label{eq:adj-odd-K}
K=\sum_{i=1}^{b-1}\sqrt{i(b-i)}\eta_i
\sum_{x,t}\zeta^{\epsilon_i t}\dy{u_i(x,t)}{u_{i+1}(x,t)}.
\end{equation}
式\eqref{eq:adj-odd-inner}、\eqref{eq:adj-odd-boundary}表明，对 $t$ 求和时，非边界相邻项的指数为 $1$，四阶组前后项分别为 $3-n_\ell,1+n_\ell$，二元组前后项为 $2-n_\ell,1+n_\ell$。这些指数均在 $1,2,3$ 中，模 $m$ 非零，故 $K=0$。因此
\begin{equation}\label{eq:adj-odd-AB}
\rho_{AB}=I_{2b}/(2b).
\end{equation}

\paragraph{$m=3$ 的情形}
设 $h\ge13$，令 $n=(h-11)/2$，取
\begin{equation}\label{eq:adj-odd-a}
\begin{aligned}
a_0&=e^{\mathrm i\pi/3},&a_{h-1}&=e^{-\mathrm i\pi/3},\\
a_s&=1,&a_{h-1-s}&=-1\quad(1\le s\le n-1),\\
a_s&=(-1)^{s-n+1}&& (n\le s\le n+10).
\end{aligned}
\end{equation}
中间十一项之和为 $-1$，首尾两项之和为1，其余成对抵消，故 $\sum_s a_s=0$。取 $\gamma_s(x)=a_s$，则式\eqref{eq:adj-odd-weight}仍成立。由 $G_0=n+\{1,5,7,9\}$、$G_1=n+\{2,4,6,10\}$，得
\begin{equation}\label{eq:adj-odd-a-sign}
\begin{array}{c|cc}
& a_s&a_{s-1}\\\hline
s\in G_0&1&-1\\
s\in G_1&-1&1
\end{array}.
\end{equation}

对 $G=G_0,G_1$ 及 $\delta=-1,0$，令
\begin{equation}\label{eq:adj-odd-w}
w_s^{(\delta)}=(R_G)_{2,c(s)}\sqrt{(3s+\delta)(b-3s-\delta)},\qquad s\in G.
\end{equation}
以下选择单位相位 $\eta_{3s+\delta}$，使
\begin{equation}\label{eq:adj-odd-cancel}
\sum_{s\in G}\eta_{3s+\delta}w_s^{(\delta)}=0 .
\end{equation}
设 $B_*=3h-1\ge38$、$s=(h+d)/2$，则
\[
4(3s+\delta)(b-3s-\delta)=B_*^2-(3d+2\delta+1)^2 .
\]
因此，由式\eqref{eq:adj-odd-r0}、\eqref{eq:adj-odd-r1}的第三行，
\begin{equation}\label{eq:adj-odd-length}
L_s:=|w_s^{(\delta)}|=\frac{c_s}{8\sqrt2}
\sqrt{B_*^2-(3d+2\delta+1)^2},
\end{equation}
其中四个 $c_s$ 是 $2,3,\sqrt7,2\sqrt3$ 的某个排列，且 $|3d+2\delta+1|\le28$。由 $B_*\ge38$ 可知
\[
B_*^2-28^2>4B_*^2/9,\qquad
\frac{B_*}{6\sqrt2}<L_s\le \frac{\sqrt3 B_*}{4\sqrt2}.
\]
因此任意三个长度之和均大于第四个。按组内次序记长度为 $L_1,L_2,L_3,L_4$，两个开区间
\[
 (|L_1-L_2|,L_1+L_2),\qquad (|L_3-L_4|,L_3+L_4)
\]
有非空交集。取交集的中点 $d_*$，分别以 $L_1,L_2,d_*$ 和 $L_3,L_4,d_*$ 为边长作三角形，使两组长度为 $d_*$ 的边在复平面上方向相反，即得 $|z_j|=L_j$、$\sum_{j=1}^4z_j=0$ 的四个复数。取相应的 $\eta_{3s+\delta}=z_j/w_s^{(\delta)}$，式\eqref{eq:adj-odd-cancel}成立。

对于四阶组的 $s$，令 $\epsilon_{3s-1}=1$、$\epsilon_{3s}=2$，$\eta_{3s+\delta}$ 采用式\eqref{eq:adj-odd-cancel}。其余位置取 $\eta_i=1$、$\epsilon_i=1$，但二元组前一项 $i=3s-1$ 取 $\epsilon_i=2$。相位指标互不重合。对式\eqref{eq:adj-odd-K}中的 $t$ 求和，非边界及二元组相邻项均消失；四阶组前后项的指数 $1-n_\ell,2+n_\ell$ 仅在第三行（$n_\ell=1$）时模3为零。

令 $\ket{S_r}=\sum_{y\in\Z_h}\ket{r,y}$。四阶组前一项对 $x$ 求和后的内部向量为 $(\ket{S_1}-a_{s-1}\ket{S_2})/\sqrt2$，后一项的内部向量为 $(\ket{S_1}+a_s\ket{S_2})/\sqrt2$。由式\eqref{eq:adj-odd-a-sign}，它们在同一组内分别相同，故各组剩余系数由式\eqref{eq:adj-odd-cancel}消去（公共因子为3）。于是 $K=0$，故式\eqref{eq:adj-odd-nine}、\eqref{eq:adj-odd-weight}给出 $\Psi$ 的二均匀性。

\subsection{\texorpdfstring{$q=33$}{q=33} 的构造}\label{app:adj-33}
在式\eqref{eq:adj-odd-state}中取 $h=11,m=3,b=32$，下标分组、排列及边界向量仍由式\eqref{eq:adj-odd-groups}、\eqref{eq:adj-odd-perm}、\eqref{eq:adj-odd-boundary}给出。此时
\[
G_0=(1,5,7,9),\quad G_1=(2,4,6,10),\quad G_2=(3,8).
\]
仅将式\eqref{eq:adj-odd-inner}中的内部向量改为
\[
u_{3s+1}=p_s=(\cos\theta_s,\sin\theta_s)^{\mathsf T},\qquad
u_{3s+2}=p_s^\perp=(-\sin\theta_s,\cos\theta_s)^{\mathsf T},
\]
二者属于标签 $Y=x+3s$ 的二维空间 $V_Y$，均与 $t$ 无关。因 $p_s,p_s^\perp$ 正交，前述正交规范基条件仍成立，故式\eqref{eq:adj-odd-nine}仍成立。

\paragraph{$AB$ 的对角块}
与式\eqref{eq:adj-odd-weight}的计算相同，各边界空间的权重为 $q^2/2$。在 $V_Y$ 中，每个 $s$ 的加权投影和为
\[
(3s+1)p_sp_s^{\mathsf T}+(3s+2)p_s^\perp(p_s^\perp)^{\mathsf T}
=(3s+2)I_2-p_sp_s^{\mathsf T}.
\]
因此只需取
\[
\sum_s p_sp_s^{\mathsf T}=(11/2)I_2 .
\]
令 $n(\theta)=(\sin2\theta,\cos2\theta)^{\mathsf T}$，该条件恰等价于 $\sum_s n(\theta_s)=0$。

取 $\theta_0=\theta_4=\theta_6=\theta_8=0$，$\theta_2=\alpha$、$\theta_{10}=-\beta$，其中
\[
\alpha=\arcsin\left(\sqrt{540/1092}\sin\beta\right),\quad
0\le\beta\le\pi/2.
\]
令 $N(\beta)=4n(0)+n(\alpha)+n(-\beta)$。有 $\|N(0)\|=6$、$\|N(\pi/2)\|\le4$（此时 $n(-\beta)=-n(0)$）。由连续性可取 $\beta$ 使 $\|N\|=5$，再令五个奇数 $s$ 的角均为 $\theta_o$，满足 $n(\theta_o)=-N/5$。于是 $\sum_s n(\theta_s)=0$，式\eqref{eq:adj-odd-weight}成立。

\paragraph{$AB$ 的非对角块}
取 $\epsilon_i=1$，仅当 $i=3s$ 且 $s\in G_0\cup G_1$，或 $i=3s-1$ 且 $s\in G_2$ 时改为2。按式\eqref{eq:adj-odd-K}先对 $t$ 求和，只有四阶组第三行的前后项尚未消去。对于 $g=0,1$、$\Delta=-1,0$，这些项（略去公共因子）由以下向量和决定：
\begin{equation}\label{eq:adj-33-vector}
\begin{aligned}
&\sum_{s\in G_g}\eta_{3s+\Delta}w_{g,s,\Delta}v_{s,\Delta},\\
w_{g,s,\Delta}&=(R_g)_{2,c(s)}\sqrt{(3s+\Delta)(32-3s-\Delta)},\\
(v_{s,0},v_{s,-1})&=(p_s,p_{s-1}^\perp).
\end{aligned}
\end{equation}
对 $x$ 求和后，各 $V_Y$ 的坐标相同，故只需消去上述二维向量和。令 $\kappa=4\sqrt2$，代入边界矩阵得
\[
\begin{array}{cc|rrrr}
g&\Delta&\multicolumn{4}{c}{\kappa^2|w_{g,s,\Delta}|^2\text{（按组内次序）}}\\\hline
0&0&783&1020&2772&945\\
0&-1&540&1008&2880&1092\\
1&0&1092&2880&1008&540\\
1&-1&945&2772&1020&783
\end{array}
\]
除 $(g,\Delta)=(1,0)$ 外，各组的 $v_{s,\Delta}$ 在组内恒定。由 $3\sqrt{540}>\sqrt{2880}$，表中每组的四个长度满足四边形条件，故按式\eqref{eq:adj-odd-cancel}的选相位方法，消去这三组的向量和。

余下 $(g,\Delta)=(1,0)$。在乘以 $\kappa$ 的尺度下，两项 $s=2,10$ 的长度分别为 $\sqrt{1092},\sqrt{540}$，角为 $\alpha,-\beta$。吸收系数符号并取相同方向的相位，因
\[
\sqrt{1092}\sin\alpha=\sqrt{540}\sin\beta,
\]
两项合成为水平向量，长度 $H=\sqrt{1092}\cos\alpha+\sqrt{540}\cos\beta$。当 $0\le\beta\le\pi/2$ 时，
\[
\sqrt{552}\le H\le\sqrt{1092}+\sqrt{540}.
\]
其余两项 $s=4,6$ 均为水平向量，长度分别为 $\sqrt{2880},\sqrt{1008}$。有
\[
\sqrt{2880}-\sqrt{1008}<\sqrt{552}
\le H\le\sqrt{1092}+\sqrt{540}<\sqrt{2880}+\sqrt{1008}.
\]
故可取两个单位相位，使余下两项合成为 $-H$ 倍水平单位向量。各组的相位指标互不重合，其余 $\eta_i$ 取1，故式\eqref{eq:adj-33-vector}中的四个向量和同时为零，即 $K=0$。由式\eqref{eq:adj-odd-nine}、\eqref{eq:adj-odd-weight}得所需二均匀态。


\section{第二节及第三节的补充证明}\label{app:prelim-ratio}
\subsection{六维情形}\label{app:six-proof}
记 $\zeta=\omega_6$，取相位表
\[
H=\begin{pmatrix}4&1&0&5&0&1\\1&1&5&1&1&5\\4&3&4&5&2&5\\5&3&1&1&1&3\\0&3&4&3&0&1\\1&3&1&5&5&5\end{pmatrix}.
\]
对 $p,t\in\Z_6$，定义四体向量 $G_{p,t}$ 的系数为
\begin{equation}\label{eq:six}
G_{p,t}(x,y,z,w)=\frac1{36}\zeta^{xy+zw+H_{y-w,x+z}+p(x+z)+t(y-w)}.
\end{equation}
所有下标模6。六阶四体等模二均匀态已有构造\cite{rather,bruzda}，其中 Bruzda 等\cite[命题1]{bruzda}给出 $BH(36,6)$ 型二酉矩阵。以下直接验证36个向量满足式\eqref{eq:cross}，无需求证 $H$ 的等价分类。

令 $u=x+z,v=y-w$。验证 $G_{0,0}$ 的二体约化时，对 $12,14$ 两个保留侧分别将 $(x,y),(x,w)$ 平移 $(r,s)$，被迹去变量均可用 $(u,v)$ 遍历。略去常数后的相位差及其模6各余类的出现次数如下：
\begin{center}\small\begin{tabular}{lcc}\toprule
$(r,s)$ & $H_{v,u}-H_{v+s,u+r}$ & $H_{v,u}-H_{v-s,u+r}-rv-su$\\\midrule
$(0,0)$&$(36,0,0,0,0,0)$&$(36,0,0,0,0,0)$\\
均偶且不全为零&$(12,0,12,0,12,0)$&$(12,0,12,0,12,0)$\\
至少一个为奇数&$(6,6,6,6,6,6)$&$(0,12,0,12,0,12)$\\\bottomrule\end{tabular}\end{center}
由 $1+\zeta^2+\zeta^4=0$、$\sum_{h=0}^5\zeta^h=0$，非零位移的相位和均为零。对 $13\mid24$，相位差为 $H_{v,u}-H_{v,u+r+s}-rv-(r+s)w$，对 $w,v$ 依次求和迫使 $r+s=0,r=0$。每个对角元为 $1/36$，故这三个二方约化及其互补约化均为最大混合态。

改变 $p,t$ 只施加局部对角酉，故各态均二均匀。对单方交叉偏迹，设第二项保留坐标等于第一项加 $\delta$。利用 $xy+zw=xv+uw$。保留 $x,z$ 中一方时，以 $(u,v,w)$ 为求和变量，相位差关于 $w$ 的一次项都是 $-\delta w$；保留 $y,w$ 中一方时，以 $(u,v,x)$ 为求和变量，关于 $x$ 的一次项依次为 $-\delta x,\delta x$（其余项与相应变量无关）。求和迫使 $\delta=0$，余下
\[
\frac6{36^2}\sum_{u,v\in\Z_6}\zeta^{(p-p')u+(t-t')v}
=\frac{\delta_{p,p'}\delta_{t,t'}}6.
\]
即式\eqref{eq:cross}。

\medskip\noindent\textbf{六阶拉丁方及相应的表}\label{app:six-table}
当 $v=6,a\ge7$ 时，引理\ref{lem:xi}中的 $L,T$ 可取为
\[
L=\begin{pmatrix}0&1&2&3&4&5\\3&4&5&1&0&2\\2&0&3&5&1&4\\4&3&1&2&5&0\\1&5&0&4&2&3\\5&2&4&0&3&1\end{pmatrix},\quad
T=\begin{pmatrix}0&1&2&3&4&5\\1&6&0&2&5&3\\4&3&5&1&6&2\\5&0&4&6&3&1\\3&2&6&0&1&4\\6&5&1&4&2&0\end{pmatrix}.
\]
$T$ 在各行、各列及 $L$ 的各符号类中分别缺少 $(6,4,0,2,5,3)$、$(2,4,3,5,0,6)$、$(2,5,0,6,3,4)$，且各含其余六个符号恰一次。六阶拉丁方对应的图着色见\cite{besh}。

\subsection{\texorpdfstring{维数 $(3,b,2b,2b,2b)$ 的构造}{维数 (3,b,2b,2b,2b) 的构造}}\label{app:ratio-three}
以下证明定理\ref{th:int}(a)中 $a=3,t=2$ 的情形，即对每个 $b\ge3$ 构造 $(3,b,2b,2b,2b)$ 上的等模二均匀态。

\textit{情形1.} $b=3$ 或 $b\ge8$。取两张 $b$ 阶正交拉丁方 $L,M$，令 $\omega=\omega_3$，取
\[
p_0=(0,0,0),\quad p_1=(0,1,1),\quad p_2=(1,0,1),\quad p_3=(1,1,0),
\]
记 $p_s=(i_s,k_s,\ell_s)$，任意两个位置的值确定 $s$。

在 $\Z_b$ 上取置换 $\pi$，其循环均为二循环或三循环。二循环的个数 $n$ 取为
\[
n=\begin{cases}0,&b\equiv0\pmod3,\\5,&b\equiv1\pmod3,\\4,&b\equiv2\pmod3.\end{cases}
\]
另有 $(b-2n)/3$ 个三循环（所设 $b$ 保证此数为非负整数）。在每个二、三循环内依次赋值 $c(e)=0,1$ 或 $0,1,2$。第 $h$ 个二循环（$h\in[n]$）取 $\lambda_e=\omega_n^h$，三循环取 $\lambda_e=1$。同一循环内 $\lambda_e$ 相同、相邻元素的 $c(e)$ 不同。定义
\[
(\epsilon_0,\epsilon_1,\epsilon_2,\epsilon_3)=(0,1,2,0),\quad
f_{j,s}(e)=\bigl(\lambda_e\omega^{c(e)+\epsilon_s}\bigr)^j,
\]
其中 $j=0,1,2$。对 $j\ne j'$ 有
\begin{equation}\label{eq:cycleorth}
\sum_{e\in\Z_b}\sum_{s=0}^3 f_{j,s}(e)\overline{f_{j',s}(e)}=0.
\end{equation}
因为令 $d=j-j'$，有 $2+\omega^d+\omega^{2d}=1$，故对 $s$ 求和得 $\lambda_e^d\omega^{dc(e)}$。每个三循环的和为零，二循环总和为 $(1+\omega^d)\sum_{h=0}^{n-1}\omega_n^{dh}=0$（若 $n>0$，则 $n=4$ 或5）。

记 $e=M(x,y)$，置 $e_s=e$（$s=0,1,2$），$e_3=\pi(e)$。取
\begin{equation}\label{eq:threebig}
\Psi=\frac1{\sqrt{12}\,b}\sum_{\substack{j=0,1,2;\ s=0,1,2,3\\x,y\in\Z_b}} f_{j,s}(M(x,y))
\ket{j,x+j;(y,i_s),(L(x,y),k_s),(e_s,\ell_s)}.
\end{equation}
第二方模 $b$ 运算。各项互异，故 $\Psi$ 归一化。

保留 $AB$ 时，$CDE$ 确定 $s,x,y$，故非对角元只能来自 $j\ne j'$、$b_0-j=b_0'-j'$ 的情形。此时对 $s,y$ 求和，由式\eqref{eq:cycleorth}知其为零（$M(x,y)$ 随 $y$ 遍历 $\Z_b$）。对角元有 $4b$ 项，故 $\rho_{AB}=I_{3b}/(3b)$。

对 $AR,BR$（$R=C,D,E$），迹去的两个大维数方确定 $s,x,y$，另一方确定 $j$，故无非对角项。固定 $AR,BR$ 的坐标分别有 $2b,6$ 项，故 $\rho_{AR}=I_{6b}/(6b)$、$\rho_{BR}=I_{2b^2}/(2b^2)$。

对 $C,D,E$ 中的任意两方，其二元坐标确定 $s$，$b$ 维坐标确定 $x,y$，故对角元为 $1/(4b^2)$（三个 $j$）。迹去 $AB$ 后须有 $j=j',x=x'$；若 $s=s'$，余下被迹去一方使 $y=y'$，只得对角项。

若 $s\ne s'$，对被迹去的 $C,D,E$，可能的 $\{s,s'\}$ 分别为
\[
 C:\ \{0,1\},\{2,3\};\qquad D:\ \{0,2\},\{1,3\};\qquad E:\ \{0,3\},\{1,2\}.
\]
除迹去 $E$ 且 $\{s,s'\}=\{0,3\}$ 外，均有 $e=e'$、$\epsilon_s\ne\epsilon_{s'}$。例外情形中 $e,e'$ 由 $\pi$ 联系，故 $\lambda_e=\lambda_{e'}$、$c(e)\ne c(e')$，且 $\epsilon_0=\epsilon_3$。两种情形下相位比均为关于 $j$ 的非平凡三阶特征标，且匹配条件与 $j$ 无关，故对 $j$ 求和为零。

在 $D,E$ 的 $b$ 维因子及 $E$ 的二元因子上作 Fourier 变换。固定未变换坐标 $j,x+j,y,i_s,k_s$ 唯一确定原指标，故各系数的模均为 $1/\sqrt{24b^4}$。

\textit{情形2.} $b=4,5,7$。取有限域 $\F_b$。当 $b=4$ 时用 $0,1,2,3$ 分别表示 $0,1,\alpha,\alpha+1$，其中 $\alpha^2=\alpha+1$；令 $\lambda=\alpha,\beta=\alpha+1$。当 $b=5,7$ 时取 $\lambda=\beta=2$。令 $j\in\{0,1,2\}$（其数值在域内按上述方式解释），$x,t\in\F_b$。数值坐标取为
\begin{equation}\label{eq:smallnum}
(j,\ t+\beta j,\ x,\ x+t,\ \lambda x+t+j).
\end{equation}
固定 $j$ 时，其余四个坐标的系数行 $(0,1),(1,0),(1,1),(\lambda,1)$ 两两线性无关，故任意两个遍历 $\F_b^2$。而 $BCD,BCE,BDE,CDE$ 的三阶行列式（至多相差符号）分别为 $\beta,\beta-1,1+\beta(\lambda-1),1$，代入所选 $\lambda,\beta$ 均非零。因此任意三个数值坐标确定 $(j,x,t)$。

令 $u(j,t),v(j,t),w(j,t)$ 取值于 $\Z_3$，由下表给出。每个数字串按 $t=0,\ldots,b-1$ 排列。
\begin{center}\small
\begin{tabular}{ccccc}\toprule
$b$&$j$&$u(j,\cdot)$&$v(j,\cdot)$&$w(j,\cdot)$\\\midrule
4&0&\texttt{1010}&\texttt{1001}&\texttt{0212}\\
 &1&\texttt{0000}&\texttt{1100}&\texttt{1001}\\
 &2&\texttt{2020}&\texttt{1202}&\texttt{1100}\\\midrule
5&0&\texttt{20210}&\texttt{02102}&\texttt{10022}\\
 &1&\texttt{22102}&\texttt{22102}&\texttt{01002}\\
 &2&\texttt{21021}&\texttt{12102}&\texttt{21100}\\\midrule
7&0&\texttt{1202020}&\texttt{1010102}&\texttt{1221001}\\
 &1&\texttt{2000001}&\texttt{1000002}&\texttt{1112000}\\
 &2&\texttt{0101012}&\texttt{1020202}&\texttt{0110220}\\\bottomrule
\end{tabular}
\end{center}
取 $i,k\in\Z_2$，$\ell=i+k\pmod2$。定义
\begin{equation}\label{eq:small457}
\begin{aligned}
\Psi_b=\frac1{\sqrt{12}\,b}\sum_{j,x,t,i,k}&\omega_3^{iu(j,t)+kv(j,t)+\ell w(j,t)}\\[-1mm]
&\cdot\ket{j,t+\beta j;(x,i),(x+t,k),(\lambda x+t+j,\ell)}.
\end{aligned}
\end{equation}
各项互异，故 $\Psi_b$ 归一化。迹去任意三方时，不同 $(j,x,t)$ 的交叉项均消失。

记 $\ket{\pm_h}=(\ket0\pm\omega_3^h\ket1)/\sqrt2$，$S_h=\dy{+_h}{+_h}-\dy{-_h}{-_h}$。有 $S_0+S_1+S_2=0$。式\eqref{eq:small457}在固定数值数组时的归一化三比特态为
\[
\frac{\ket{+_u,+_v,+_w}+\ket{-_u,-_v,-_w}}{\sqrt2}.
\]
其单比特约化为 $I_2/2$，二比特约化为 $(I_4+S_h\otimes S_{h'})/4$。结合数值坐标的均匀分布，含 $A$ 或 $B$ 的七个二体约化均为最大混合态。

对 $CD,CE,DE$，固定两个数值坐标等价于固定对应的差 $h=t,t+j,(1-\lambda)t+j$ 及其中一个数值坐标。给定 $j=0,1,2$ 即确定 $t$。下表列出两个方向的相位指数（例如 $102/111$ 表示依次取 $(1,0,2)$ 和 $(1,1,1)$）。
\begin{center}\small
\begin{tabular}{ccccc}\toprule
$b$&$h$&$CD$&$CE$&$DE$\\\midrule
4&0&102/111&102/000&102/000\\
 &1&000/012&000/210&012/111\\
 &2&102/000&102/111&111/201\\
 &3&000/102&000/201&000/210\\\midrule
5&0&222/021&222/120&021/111\\
 &1&021/222&021/000&222/201\\
 &2&210/111&222/012&021/222\\
 &3&102/000&111/201&102/000\\
 &4&021/222&000/201&210/000\\\midrule
7&0&120/111&111/102&102/111\\
 &1&201/000&222/210&210/111\\
 &2&000/102&000/210&021/000\\
 &3&201/000&201/111&102/000\\
 &4&000/102&000/021&000/102\\
 &5&201/000&201/000&102/222\\
 &6&012/222&000/102&000/210\\\bottomrule
\end{tabular}
\end{center}
每格一侧恒定，另一侧遍历 $0,1,2$。由 $S_0+S_1+S_2=0$，相应平均相关项为零，故这三对亦为最大混合态。

按情形1作 Fourier 变换。固定 $j,t+\beta j,x,i,k$ 唯一确定原指标，故各系数的模同为 $1/\sqrt{24b^4}$。

\textit{情形3.} $b=6$。由引理\ref{lem:g}取三个四体三维向量 $G_j$，下面构造引理\ref{lem:combine}所需的 $(2,4,4,4)$ 上的三个等模向量 $\xi_j$。

在 $\F_4=\{0,1,\alpha,\alpha+1\}$ 中令 $\alpha^2=\alpha+1$，定义等距映射
\[
V\ket{z}=\frac12\sum_{y\in\F_4}\ket{y,z+y,z+\alpha y}.
\]
因为 $(z,y,z+y,z+\alpha y)$ 构成指标一、强度二的正交阵列，$\frac12\sum_z\ket z V\ket z$ 二均匀。因此由式\eqref{eq:encoding-block}、\eqref{eq:encoding-average}，对任一输出方 $R$，
\[
\Tr_{R^c}(VMV^\dagger)=(\Tr M)I_4/4,
\]
且 $V(I_4/4)V^\dagger$ 的二体约化均为最大混合态（$R^c$ 在三个输出方中取补）。

对 $j=0,1,2$，令 $p_j=(\ket0+\omega_3^j\ket1)/\sqrt2$，并置
\[
\eta_j=\frac12\sum_{r,h\in\F_2}\omega_3^{jh}\ket r\ket{h+r\alpha},\qquad
\xi_j=(I_2\otimes V)\eta_j.
\]
$\eta_j$ 的两方约化分别为 $I_2/2$ 及 $\proj{p_j}\otimes I_2/2$（按 $z=h+r\alpha$ 识别第二方）；后者对 $j$ 平均为 $I_4/4$。由 $V$ 的上述性质，$\xi_j$ 的单体约化及含第一方的二体约化均为最大混合态，余下三对的平均约化亦为最大混合态。

再展开
\[
\xi_j=\frac14\sum_{r,h\in\F_2,\ y\in\F_4}\omega_3^{jh}\ket{r,y,h+r\alpha+y,h+r\alpha+\alpha y}.
\]
在第三方的 $\alpha$ 坐标和第四方上作 Fourier 变换。未变换的 $r,y$ 及第三方常数坐标唯一确定 $h$，故三个向量在同一乘积基下的各系数模均为 $1/\sqrt{128}$。由引理\ref{lem:combine}取 $a=m=3$，即得所需态。三种情形覆盖所有 $b\ge3$。


\subsection{引理\ref{pr:firsttwo}中的非对角元计算}\label{app:firsttwo-detail}
沿用引理\ref{pr:firsttwo}的记号，对匹配被迹去坐标的两个求和项，以撇号标记后一项的指标。若迹去后三方中的两方，则 $(x,\ell)=(x',\ell')$。以下验证非对角元为零。

\emph{含 $A$ 的约化。} 对 $AB$，匹配条件为 $r=r',h=h',t'=t+u-u'$；若 $u\ne u'$，则 $k_h(t)-k_h(t')=\pm1\pmod g$，对 $r$ 求和为零。对 $AC,AE$，固定 $h,t$ 后匹配迫使 $u=u',r=r'$。对 $AD$，匹配条件为 $r=r'$、$2(u-u')=0\pmod g$，仅在 $g=2$ 时有异 $u$ 项；此时 $f_h(t)$ 为偶数，$h=0,1$ 的贡献因 $(-1)^{(u-u')h}$ 抵消。

\emph{含 $B$ 而不含 $A$ 的约化。} 迹去 $A$ 得 $z=z'$，故 $u=u'$。以下分别计算固定保留坐标时相位比中依赖 $u$ 的因子。对 $BC$ 的非对角项，不妨设 $h=0,h'=1$，反向取共轭。由 $d=d',e=e'$ 得 $t'=t-1,r'=r+1$，利用 $f_0(t)=f_1(t-1)$ 得因子 $(-1)^u$。对 $BD$，有 $r=r'$、$2t+h\equiv2t'+h'\pmod g$。代入 $r=d-u-t$ 得因子
\[
 \bigl((-1)^{h-h'}\zeta_g^{\gamma_h(t)-\gamma_{h'}(t')}\bigr)^u=(-1)^u,
\]
其中非对角时 $2t+h\ne2t'+h'$（取整数代表），最后一步由式\eqref{eq:gamma}。对 $BE$，有 $r=r',t=t'$，非对角时 $h\ne h'$；代入 $r=e-2u-2t-h$ 并用 $f_h(t)-f_{h'}(t)=2(k_h(t)-k_{h'}(t))$，所得因子也为 $(-1)^u$。故三个约化的非对角项均对 $z$ 求和相消。

\emph{$C,D,E$ 中的两方。} 迹去 $AB$ 固定 $z,h,t$。若 $\ell=\ell'$，余下被迹去一方使 $x=x',r=r'$。若 $\ell\ne\ell'$ 而 $\alpha_\ell=\alpha_{\ell'}$，则 $u=u',r=r'$ 且 $\beta_\ell\ne\beta_{\ell'}$，相位比为 $(-1)^z$。同时将两项的 $z$ 换为 $1-z$ 并调整 $t$ 使 $u+t$ 模 $g$ 不变，其他指标不变，则后三方坐标不变，且仍匹配 $AB$。此无不动点的对合使各项两两相消。

最后设 $\alpha_\ell\ne\alpha_{\ell'}$，记 $\delta=u-u'=\pm1$，略去与 $h,t$ 无关的因子。三种情形的匹配条件、相位因子和保留坐标所确定的量如下：
\[
\begin{array}{c|c|c|c}
\text{保留方}&r'&\text{相位因子}&\text{固定量（模 }g\text{）}\\\hline
CD&r+2\delta&(-1)^h\zeta_g^{-2\delta t^2}&t\\
DE&r&(-1)^h\zeta_g^{\delta f_h(t)}&t+h\\
CE&r+\delta&(-1)^h\zeta_g^{\delta\gamma_h(t)}&2t+h
\end{array}
\]
$CD$ 行利用 $f_h(t)-2k_h(t)=-2t^2$，固定 $t$ 后对 $h$ 求和为零；$DE$ 行由 $f_0(t)=f_1(t-1)$ 得两项相消；$CE$ 行中两项的 $2t+h$ 相差 $g$，由式\eqref{eq:gamma}相位比为 $-1$（$\delta=\pm1$）。因此全部非对角元均为零。


\Needspace{5\baselineskip}
\subsection{十维情形}\label{app:ten-proof}
以下证明引理\ref{app:ten}。
记 $G=\F_2\times\F_5$，$x=(\alpha,a)$ 编为 $j=5\alpha+a$。设 $\zeta=\omega_5$，取
\[
\begin{array}{c|rrrrrrrrrr}
j&0&1&2&3&4&5&6&7&8&9\\\hline
u_j&0&0&1&4&2&1&3&4&3&2\\
A_j&2&0&1&1&2&0&1&0&3&0\\
B_j&2&3&2&1&0&2&3&0&1&0\\
C_j&3&3&1&1&0&3&1&3&1&0
\end{array}
\]
对 $y=(\beta,b),z=(\gamma,c)$ 令
\[
f(x,y,z)=i^{A_j\beta+B_j\gamma+C_j\beta\gamma}\zeta^{u_jb+(a+\beta)c+(a-u_j)\beta}.
\]
取 $10^{-3/2}\sum_{x,y,z} f(x,y,z)\ket{x,y,z,-x-y-z}$。保留 $(1,\ell)$，$\ell=2,3,4$，按 $x_1+x_\ell=(k,h)$ 对展平矩阵分块。每块用 $x$ 编行。$\ell=2$ 时以 $z$ 编列，$\ell=3,4$ 时以 $y$ 编列。去除公共列相位和各行常数相位后，每行写为 $i^{g\epsilon}\zeta^{\nu d}$，其中 $(\epsilon,d)$ 遍历 $\F_2\times\F_5$。令 $\xi=\alpha\oplus k$，计算得到
\[
\begin{array}{c|cc}
\ell&\nu&g\\\hline
2&a+\xi&B_j+C_j\xi\\
3&u_j&A_j+C_j\xi\\
4&u_j-a&A_j+(1-2k)B_j+(1-k)C_j .
\end{array}
\]
具体地，$\ell=2$ 代入 $\beta=\xi,b=h-a$，取 $(\epsilon,d)=(\gamma,c)$；$\ell=3$ 代入 $\gamma=\xi,c=h-a$，去掉 $\zeta^{h\beta}$；$\ell=4$ 代入 $\gamma=k\oplus\beta,c=-h-b$，去掉 $\zeta^{-(h+b)\beta}$。后二者取 $(\epsilon,d)=(\beta,b-\beta)$。同一 $\nu$ 的行号由下表给出。
\[
\begin{array}{cc|ccccc}
\ell&k&0&1&2&3&4\\\hline
2&0&(0,9)&(1,5)&(2,6)&(3,7)&(4,8)\\
2&1&(4,5)&(0,6)&(1,7)&(2,8)&(3,9)\\
3&0,1&(0,1)&(2,5)&(4,9)&(6,8)&(3,7)\\
4&0,1&(0,8)&(3,5)&(6,7)&(4,9)&(1,2)
\end{array}
\]
将各对代入 $g$ 栏，其差均为 $2\pmod4$。于是 $\nu$ 不同的行由五阶特征正交，同 $\nu$ 的不同行由 $1+i^2=0$ 正交。乘归一化常数后，每个展平矩阵的行 Gram 为 $I_{100}/100$。由纯态两侧的 Schmidt 谱相同，其余三对也最大混合。

再令 $s=x_1+x_2,t=x_2+x_3$。对 $G^2$ 的每个特征标 $\lambda$，将振幅乘 $\lambda(s,t)$，得到 $\Omega_\lambda$。该系数是局部特征标乘积，故各态仍二均匀。总和为零的支撑上，三个坐标确定第四个，单方交叉偏迹为对角矩阵。固定 $(s,t)$，支撑点是 $(s-v,v,t-v,v-s-t)$，$v\in G$。固定任意一方的坐标后，每个 $(s,t)$ 恰出现一次，故特征正交给出
$\Tr_{J^c}\dy{\Omega_\lambda}{\Omega_\mu}=\delta_{\lambda\mu}I_{10}/10$。
在第四方作 Fourier 变换，固定另外三个坐标时仅一个求和项贡献，所有向量在同一基中各坐标等模。这100个向量满足式\eqref{eq:cross}。

\Needspace{5\baselineskip}
\subsection{\texorpdfstring{维数 $(4,4,6,6,6)$ 的构造}{维数 (4,4,6,6,6) 的构造}}\label{app:four-proof}
下面构造 $(4,4,6,6,6)$ 上的等模二均匀态。
将 $A$ 的坐标写为两个比特 $(s,k)$，将 $B,C,D,E$ 各拆成一个比特和一个剩余因子，其中剩余因子的维数为 $(2,3,3,3)$。在四个比特 $B_1,C_1,D_1,E_1$ 上，令 $G_{sk}$ 是对易 Pauli 算符组
\[
XXXX,\qquad ZZZZ,\qquad ZZII,\qquad YXZI
\]
的公共单位本征态，本征值依次为 $1,1,(-1)^s,(-1)^k$。四算符独立，秩一公共本征投影为四个本征投影的乘积。其中仅 $ZZII$ 和 $IIZZ$ 两个非恒等稳定子有重量二，且其在 $G_{sk}$ 上的本征值均为 $(-1)^s$。可直接检查前三个生成元的八个乘积。乘 $YXZI$ 得到的八个乘积都含奇数个 $Y$，且重量为三。所以在 $B_1C_1,D_1E_1$ 上，约化态为
\[
M_s=\bigl(I_4+(-1)^s Z\otimes Z\bigr)/4,
\]
在其他四对上为 $I_4/4$。每个非恒等单比特 Pauli 算符与第一或第二个生成元反对易，故其在两个任意 $G_{sk}$ 之间的矩阵元为零。连同 $G_{sk}$ 的正交性，这给出所有单体交叉偏迹。

在 $B_2$ 上取 $p_{s,\alpha,x}=(\ket0+(-1)^{s+\alpha}\omega_3^x\ket1)/\sqrt2$。令 $c_{k\alpha}=\sqrt{2/3}$ 当 $k=\alpha$，$c_{k\alpha}=1/\sqrt3$ 当 $k\ne\alpha$。在剩余四方上取
\[
\xi_{sk}=\frac1{\sqrt3}\sum_{\alpha=0}^1\sum_{x\in\F_3} c_{k\alpha}(-1)^{s\alpha}p_{s,\alpha,x}\ket{x,x+r,x-r},\qquad r=k+\alpha
\]
（后三个坐标按模三计算）。合并各方的两个局部因子，令
\begin{equation}\label{eq:four}
\psi=\tfrac12\sum_{s,k}\ket{s,k}_A\,G_{sk}\xi_{sk}.
\end{equation}
每个 $\xi_{sk}$ 的三个三维约化态均为最大混合态，因为任两个三维坐标确定 $(x,r)$，对每个 $r$ 所保留的坐标均随 $x$ 遍历 $\F_3$。在 $B_2$ 上，$p_{s,\alpha,x}$ 对 $x$ 平均得到 $I_2/2$。结合 $G_{sk}$ 的单体交叉偏迹，式\eqref{eq:four}中含 $A$ 的四个二体约化态均为最大混合态。以下保留另外六对，迹去 $A$ 后只需对 $(s,k)$ 平均。

\emph{两对具有 $M_s$ 的位置。} 固定 $s$，对 $k$ 等权平均。在 $B_2C_2$ 上，固定 $x$ 时 $p_{s,0,x},p_{s,1,x}$ 正交，每个 $\alpha$ 有 $\sum_k c_{k\alpha}^2=1$，故平均为 $I_6/6$。在 $D_2E_2$ 上，迹去 $C_2$ 固定 $x$，迹去 $B_2$ 时不同 $\alpha$ 的内积为零。对每个 $r\in\{0,1,2\}$，满足 $k+\alpha=r$ 的各项的 $c_{k\alpha}^2$ 之和均为 $2/3$。由于 $(x,r)\mapsto(x+r,x-r)$ 双射，平均约化态为 $I_9/9$。最后对 $s$ 平均，有 $(M_0+M_1)/2=I_4/4$，这两对合并方的约化态均为最大混合态。

\emph{其他四对。} 在 $B_2D_2,B_2E_2$ 上，两个被迹去的三维坐标确定 $(x,r)$。固定 $k$ 后也固定了 $\alpha$，两个 $s$ 对应的 $p_{s,\alpha,x}$ 平均为 $I_2/2$。保留的三维坐标对 $x$ 均匀，故平均约化态为 $I_6/6$。在 $C_2D_2,C_2E_2$ 上，迹去 $B_2$ 后所得内积与 $s$ 无关，因为改变 $s$ 等于同时对两个 $p$ 作用 $Z$。于是对 $s$ 平均，因子 $(-1)^{s(\alpha-\alpha')}$ 消去 $\alpha\ne\alpha'$ 的项。$\alpha=\alpha'$ 时，被迹去的三维坐标使 $x=x'$。再用每个 $r$ 的平方权之和 $2/3$ 及相应坐标对的双射性，得平均约化态 $I_9/9$。这四对的比特因子约化态为 $I_4/4$，故合并后也均为最大混合态。

\emph{各坐标等模性。} 在 $B_1,D_1$ 上作 Hadamard 变换。相应的乘积测量在第一、第三比特上测 $X$，其余两比特上测 $Z$。前三生成元的任何非恒等乘积都不在此测量的对角 Pauli 串中。含第四生成元的乘积均有奇数个 $Y$，也不可能对角。因此每个测量结果的概率都是 $1/16$，变换后 $G_{sk}$ 的系数模为 $1/4$。还可选择 $G_{s1}=(IZIZ)G_{s0}$，因为 $IZIZ$ 仅翻转第四个本征值。变换后的 $IZIZ$ 仍为对角算符，所以两个 $k$ 的系数逐点相差实符号。

再在 $E_2$ 作 Fourier 变换，并在 $A$ 上对 $k=1$ 的分量乘以 $i$ 后施加 $k$ 上的 Hadamard 变换。固定 $C_2,D_2$ 的坐标 $x,y$ 即确定 $r=y-x\pmod3$。当 $r=0,2$ 时，只有一个 $(k,\alpha)$ 项，权重模为 $\sqrt{2/3}$；当 $r=1$ 时，两项 $(0,1),(1,0)$ 的权重模均为 $1/\sqrt3$。额外乘以 $i$ 之前两项相差实符号（$G_{sk}$ 与 $p_{s,\alpha,x}$ 的系数比均为实符号，$E_2$ 的 Fourier 相位相同），故合成权重模仍为 $\sqrt{2/3}$。计入归一化系数和两次变换的模，所有系数的模均为
\[
\frac12\cdot\frac14\cdot\frac1{\sqrt3}\cdot\frac1{\sqrt2}\cdot\frac1{\sqrt3}\cdot\frac1{\sqrt2}\cdot\sqrt{\frac23}=\frac1{\sqrt{3456}}.
\]
由于这些变换都是关于原五方的局部酉，式\eqref{eq:four}给出所需各坐标等模的二均匀态。


```