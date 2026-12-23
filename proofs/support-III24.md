# III24 数学证明依赖

### lem:conditional

```latex
\label{lem:conditional}
设 $g_1,\ldots,g_m$ 为 $n$ 个其余子系统上的单位向量。若各 $g_j$ 均为 $k$ 均匀态，且
\[
 (\dy{g_j}{g_l})_T=\delta_{jl}I_T/d_T
 \qquad (|T|\le k-1),
\]
则 $\Psi=m^{-1/2}\sum_j\ket{j}g_j$ 在 $n+1$ 方上为 $k$ 均匀态。若各 $g_j$ 在同一乘积基下等模，则 $\Psi$ 也等模。
记 $\phi_j=\ket j g_j$，$j=1,\ldots,m$，并令 $0$ 为第一列的下标。由 $\|g_j\|=1$，各 $\phi_j$ 均为单位向量。任取 $k$ 列的下标集 $S$，记
\[
 T_{jl}=\Tr_{S^c}(\dy{\phi_j}{\phi_l}).
\]
分两种情况证明 $d_S\sum_{j,l=1}^m T_{jl}=mI_S$。

\noindent\textbf{情形1.} 若 $0\in S$，令 $T=S\setminus\{0\}$。由假设，
\begin{align*}
 T_{jl}&=\dy{j}{l}\otimes(\dy{g_j}{g_l})_T
 =\delta_{jl}\dy{j}{j}\otimes I_T/d_T,\\
 d_S\sum_{j,l=1}^m T_{jl}
 &=md_T\sum_{j=1}^m\dy{j}{j}\otimes I_T/d_T=mI_S.
\end{align*}

\noindent\textbf{情形2.} 若 $0\notin S$，则
\begin{align*}
 T_{jl}&=\langle l|j\rangle(\dy{g_j}{g_l})_S
 =\delta_{jl} I_S/d_S,\\
 d_S\sum_{j,l=1}^m T_{jl}&=mI_S.
\end{align*}
故 $\phi_1,\ldots,\phi_m$ 构成所需的 $m$ 行 QMOA，且
$\Psi=m^{-1/2}\sum_j\phi_j$ 为 $k$ 均匀态。若各 $g_j$ 在同一乘积基下等模，则 $\Psi$ 的各系数均具有模 $1/\sqrt{m\prod_i d_i}$，结论成立。
```

### lem:mds

```latex
\label{lem:mds}
设 $Q$ 为素数幂，$P_1,\ldots,P_n\in\F_Q[X]$ 为两两互素的首一多项式，$\deg P_i=e_i\ge1$，记 $L=\sum_i e_i$。设 $0\le t\le s$、$1\le s$、$2s\le L$。在 $\bigotimes_{i=1}^n\C^{Q^{e_i}}$ 上存在 $Q^{L-2t}$ 个单位向量，满足下列条件。
\begin{enumerate}[label=(\roman*)]
 \item 若 $\sum_{i\in T}e_i\le s$，则每个向量在 $T$ 上的约化态为最大混合态。
 \item 若 $\sum_{i\in T}e_i\le t$，则任意两个不同向量在 $T$ 上的交叉偏迹为零。
 \item 各向量在同一乘积基下的全部系数等模。
\end{enumerate}
设 $\mathcal R_i=\F_Q[X]/(P_i)$，$1\le i\le n$，以 $\mathcal R_i$ 中的元素标记第 $i$ 方的计算基。对于 $0\le h\le L$，令
\[
 C_h=\{(f\bmod P_1,\ldots,f\bmod P_n): f\in\F_Q[X],\ \deg f<h\}.
\]
当 $h=0$ 时仅取零多项式。任取 $T\subseteq[n]$，记 $e(T)=\sum_{i\in T}e_i$，$\pi_T$ 为向 $T$ 中各坐标的投影。下证
\[
 \dim_{\F_Q}\pi_T(C_h)=\min\{h,e(T)\}.
\]
事实上，由中国剩余定理，$T$ 中的余式组与模 $\prod_{i\in T}P_i$ 的余式一一对应。当 $h\ge e(T)$ 时，每一余式组均有次数小于 $e(T)$ 的多项式代表，故 $\pi_T$ 满射；当 $h\le e(T)$ 时，若 $\pi_T(f)=0$，则 $\prod_{i\in T}P_i\mid f$，因 $\deg f<h$，必有 $f=0$。特别地，取 $T=[n]$，得 $\dim C_h=h$。

令 $B=C_t$、$A=C_s$、$A'=C_{L-t}$。设 $a$ 遍历 $A'/A$ 的一组陪集代表，$\chi$ 遍历 $A/B$ 的全部加法特征标。对于每一对 $(a,\chi)$，定义
\[
 g_{a,\chi}=Q^{-s/2}\sum_{x\in A}\chi(x+B)\ket{a+x}.
\]
由于 $|A|=Q^s$，且 $\ket{a+x}$ 两两正交，$\langle g_{a,\chi}|g_{a,\chi}\rangle=1$。向量数为 $Q^{L-t-s}Q^{s-t}=Q^{L-2t}$。下证这些向量满足所要求的偏迹条件。

任取 $T\subseteq[n]$，令 $a',\chi'$ 为另一对标号。由计算基的正交性，
\[
\begin{aligned}
 (\dy{g_{a,\chi}}{g_{a',\chi'}})_T
 &=Q^{-s}\sum_{x,x'\in A}\chi(x+B)\overline{\chi'(x'+B)}\\
 &\quad\cdot 1_{\pi_{T^c}(a+x)=\pi_{T^c}(a'+x')}
 \dy{\pi_T(a+x)}{\pi_T(a'+x')}.
\end{aligned}
\]
\noindent\textbf{情形1.} 当 $e(T)\le s$ 且 $(a,\chi)=(a',\chi')$ 时，$e(T^c)=L-e(T)\ge s$，故 $\pi_{T^c}|_A$ 为单射，和式中只有 $x=x'$ 的项保留下来。又因 $\pi_T|_A$ 为满射，每一 $T$ 上的基标号均出现 $Q^{s-e(T)}$ 次，故
\[
 (\proj{g_{a,\chi}})_T
 =Q^{-s}Q^{s-e(T)}I_T=Q^{-e(T)}I_T.
\]

\noindent\textbf{情形2.} 当 $e(T)\le t$ 且 $(a,\chi)\ne(a',\chi')$ 时，由 $e(T^c)\ge L-t$ 可知 $\pi_{T^c}|_{A'}$ 为单射。因此上式中非零项必满足 $a+x=a'+x'$。若 $a\ne a'$，由于 $a,a'$ 属于不同的 $A$ 陪集，等式不成立，交叉偏迹为零。若 $a=a'$，则 $x=x'$ 且 $\chi\ne\chi'$。令 $K_T=\ker(\pi_T|_A)$，由于 $\pi_T(B)=\pi_T(A)$，有 $A=B+K_T$。故特征标 $\chi\overline{\chi'}$ 在 $K_T$ 上非平凡。每一纤维 $x_0+K_T$ 的系数和为
\[
 (\chi\overline{\chi'})(x_0+B)
 \sum_{y\in K_T}(\chi\overline{\chi'})(y+B)=0.
\]
所以交叉偏迹亦为零。

最后，在 $A$ 的生成矩阵中取 $s$ 个线性无关的标量坐标作为信息坐标。每个 $a+A$ 在给定信息坐标后恰有一个向量。在其余 $L-s$ 个标量坐标上作归一化 Fourier 变换，则每个新系数的模均为 $Q^{-s/2}Q^{-(L-s)/2}=Q^{-L/2}$。这些变换均在各原物理方内部进行，故偏迹矩阵只作局部酉共轭，不改变上述两种情形的结论。由此得到满足 (i)--(iii) 的全部向量。
```

### lem:cauchy

```latex
\label{lem:cauchy}
设 $Q$ 为素数幂，$k\ge2$、$\nu\ge0$ 为整数，且 $2k+\nu\le Q$。在 $2k+\nu$ 个 $Q$ 维因子上有一族等模 $k$ 均匀向量 $g_{\gamma,h}$。若 $\nu=0$，$\gamma,h$ 各遍历 $\F_Q$。若 $\nu>0$，$\gamma$ 遍历 $\F_Q^2$，$h$ 遍历 $\F_Q^\nu$。指标不同的向量在任意至多 $k-1$ 方上的交叉偏迹为零。固定 $\gamma$ 时，在至多 $k$ 方上的交叉偏迹仅依赖于 $h-h'$。当 $\nu>0$ 时，同一组内不同 $h$ 的交叉偏迹在至多 $k$ 方上均为零。
固定 $2k+\nu$ 个互异域元素 $a_1,\ldots,a_k,b_1,\ldots,b_{k+\nu}$，令 $C_{ij}=(a_i-b_j)^{-1}$。对特征为 $p$ 的 $\F_Q$，固定非平凡加法特征标 $\chi(z)=\omega_p^{\Tr_{\F_Q/\F_p}(z)}$。对 $\alpha\in\F_Q$、次数至多 $\nu$ 的多项式 $f$，取
\begin{equation}\label{eq:cauchy}
 g_{\alpha,f}=Q^{-(2k+\nu)/2}\sum_{x,y}
 \chi\left(x^{\mathsf T}Cy+\alpha\sum_i x_i+\sum_j f(b_j)y_j\right)
 \ket{x,y}.
\end{equation}
其中 $x\in\F_Q^k$、$y\in\F_Q^{k+\nu}$，故 $\|g_{\alpha,f}\|^2=Q^{-(2k+\nu)}Q^{2k+\nu}=1$。任取 $I\subseteq[k]$、$J\subseteq[k+\nu]$，$|I|+|J|\le k$，保留相应的 $x$ 列与 $y$ 列。记 $\Delta x_i=x_i-x'_i$、$\Delta y_j=y_j-y'_j$、$\Delta\alpha=\alpha-\alpha'$、$\Delta f=f-f'$。将式~\eqref{eq:cauchy} 代入偏迹公式，利用被迹去坐标的计算基内积，把对应的变量取为相同值。保留部分的矩阵元为
\[
\begin{aligned}
 Q^{-|I|-|J|}\chi(\Lambda)
 &\prod_{i\notin I}\left(Q^{-1}\sum_{u\in\F_Q}\chi\left(u\left(\Delta\alpha+\sum_{j\in J}C_{ij}\Delta y_j\right)\right)\right)\\
 {}\cdot&\prod_{j\notin J}\left(Q^{-1}\sum_{v\in\F_Q}\chi\left(v\left(\Delta f(b_j)+\sum_{i\in I}C_{ij}\Delta x_i\right)\right)\right),
\end{aligned}
\]
其中
\[
\begin{aligned}
 \Lambda={}&\sum_{i\in I,j\in J}C_{ij}(x_iy_j-x'_iy'_j)
 +\sum_{i\in I}(\alpha x_i-\alpha'x'_i)\\
 &+\sum_{j\in J}(f(b_j)y_j-f'(b_j)y'_j).
\end{aligned}
\]
由单位根求和公式，
$Q^{-1}\sum_{u\in\F_Q}\chi(au)=1_{a=0}$，
故所得矩阵元非零当且仅当下列两个条件同时成立。
\begin{align*}
 \Delta\alpha+\sum_{j\in J}\frac{\Delta y_j}{a_i-b_j}&=0
                         &&(i\notin I),\\
 \Delta f(b_j)+\sum_{i\in I}\frac{\Delta x_i}{a_i-b_j}&=0
                         &&(j\notin J).
\end{align*}
\smallskip
\noindent\textbf{情形1.} 当 $|I|+|J|<k$ 时，令
\[
 F_1(X)=\Delta\alpha\prod_{j\in J}(X-b_j)
       +\sum_{j\in J}\Delta y_j\prod_{l\in J\setminus\{j\}}(X-b_l).
\]
由第一个条件知 $F_1(a_i)=0$ 对每个 $i\notin I$ 成立。因 $\deg F_1\le |J|$ 而 $k-|I|>|J|$，必有 $F_1=0$。将 $X=b_j$ 代入得 $\Delta y_j=0$，继而 $\Delta\alpha=0$。同样，令
\[
 F_2(X)=\Delta f(X)\prod_{i\in I}(a_i-X)
       +\sum_{i\in I}\Delta x_i\prod_{l\in I\setminus\{i\}}(a_l-X).
\]
由第二个条件知 $F_2$ 有 $k+\nu-|J|$ 个互异根，而 $\deg F_2\le\nu+|I|<k+\nu-|J|$。故 $F_2=0$，代入 $X=a_i$ 得 $\Delta x_i=0$，继而 $\Delta f=0$。因此指标不同时交叉偏迹为零；指标相同时矩阵元为 $Q^{-|I|-|J|}$ 乘保留坐标的 Kronecker 符号。

\noindent\textbf{情形2.} 当 $|I|+|J|=k$ 且 $\alpha=\alpha'$、$[X^\nu]f=[X^\nu]f'$ 时，上述 $F_1,F_2$ 的次数分别至多为 $|J|-1,\nu+|I|-1$（次数上界为负时相应多项式为零）。其根数分别为 $|J|,\nu+|I|$，故仍有 $F_1=F_2=0$，即 $\Delta x=\Delta y=0$、$f=f'$。特别地，任一向量在任意 $k$ 方上的约化矩阵为 $I_{Q^k}/Q^k$。若 $\nu>0$，令 $\gamma=(\alpha,[X^\nu]f)$，$h$ 为其余 $\nu$ 个系数组成的向量，则同一 $\gamma$ 下的交叉偏迹在 $h\ne h'$ 时为零，在 $h=h'$ 时为归一化单位阵，因而仅依赖 $h-h'$。

\smallskip
\noindent\textbf{情形 $\nu=0$（同组平移不变性）。}
改用 $\alpha=h$、$f=\gamma+h$。对等大小的下标集 $U,V$，有
\begin{equation}\label{eq:cauchy-id}
 {\bf1}^{\mathsf T} C_{U,V}^{-1}{\bf1}=\sum_{i\in U}a_i-\sum_{j\in V}b_j .
\end{equation}
事实上，若 $v=C_{U,V}^{-1}{\bf1}$，则
$1-\sum_{j\in V} v_j/(z-b_j)=\prod_{i\in U}(z-a_i)/\prod_{j\in V}(z-b_j)$。
比较无穷远处 $z^{-1}$ 的系数即得该式。可逆性由同一零点论证得到，空矩阵的求和取零。设
$\kappa=\sum_{i=1}^k a_i-\sum_{j=1}^k b_j$。在固定 $\gamma$、保留恰好 $k$ 方时，两个方形 Cauchy 子块分别作用于 $\Delta x,\Delta y$。由式~\eqref{eq:cauchy-id}，
\begin{equation}\label{eq:k-move}
 \sum_{i\in I}\Delta x_i+\sum_{j\in J}\Delta y_j=-\kappa(h-h'),
 \qquad
 \sum_{j\in J}\Delta y_j=-(h-h')\left(\sum_{i\notin I}a_i-\sum_{j\in J}b_j\right).
\end{equation}
同时平移 $h,h'$ 一个值 $z$，式~\eqref{eq:cauchy} 的交叉偏迹矩阵元乘以 $\chi(-\kappa z(h-h'))$。可取单位模函数 $\theta$ 满足
$\theta(h+z)=\theta(h)\theta(z)\chi(\kappa hz)$。
奇特征时取 $\theta(h)=\chi(\kappa h^2/2)$。特征二时，在二元基 $(u_i)$ 中写 $h=\sum_i h_i u_i$，记
$\chi(\kappa u_i u_j)=(-1)^{b_{ij}}$，取
\[
 \theta(h)=i^{\sum_i b_{ii}h_i}
           (-1)^{\sum_{i<j}b_{ij}h_ih_j}.
\]
二元坐标相加后，对角项给出因子 $(-1)^{b_{ii}h_i z_i}$，交叉项给出 $(-1)^{b_{ij}(h_i z_j+h_j z_i)}$，故所需恒等式成立。令 $g_{\gamma,h}=\theta(h)g_{h,\gamma+h}$，则交叉偏迹不随共同平移变化。对少于 $k$ 方再取偏迹即可。
```

### thm:three

```latex
\label{thm:three}
设 $n_0\ge4$、$q\ge2$。若在 $n_0$ 个 $q$ 维子系统上存在满足引理~\ref{lem:conditional}（$k=2$）条件的 $K$ 个二均匀态，在四个 $q$ 维子系统 $B,X_1,X_2,X_3$ 上存在满足同样条件的 $L$ 个二均匀态，则在 $n_0+2$ 个 $q$ 维子系统上存在满足同样条件的 $KL$ 个二均匀态。
设 $\{\phi_e:1\le e\le K\}$ 和 $\{\eta_v:1\le v\le L\}$ 分别为已知的两个向量族。记 $X=X_1X_2X_3$，将 $\eta_v$ 在计算基下的系数记为 $\eta_v(b,x)$，其中 $0\le b<q$，$x\in\{0,\ldots,q-1\}^3$。定义线性映射 $V_v:\C^q\to(\C^q)^{\otimes3}$：
\[
 V_v\ket b=\sqrt q\sum_x\eta_v(b,x)\ket x,
 \qquad \ket{\eta_v}=q^{-1/2}\sum_b\ket b_B V_v\ket b.
\]
首先由四体向量族的性质求 $V_v$ 的有关等式。对任意 $v,w\in\{1,\ldots,L\}$，有
\[
 \ket{\eta_v}\bra{\eta_w}
 =\frac1q\sum_{b,b'}\ket b\bra{b'}\otimes V_v\ket b\bra{b'}V_w^\dagger .
\]
迹去 $X$ 后，其 $(b,b')$ 矩阵元是
$q^{-1}\langle b'\mid V_w^\dagger V_v\mid b\rangle$；
迹去 $B$ 后为 $V_vV_w^\dagger/q$。
所以保留 $B$、保留 $X_i$ 的单方交叉偏迹条件分别给出
\begin{align}
 V_w^\dagger V_v&=\delta_{v,w}I_q,\label{eq:Vorth}\\
 \Tr_{X\setminus X_i}(V_vV_w^\dagger)&=\delta_{v,w}I_{X_i}.\label{eq:Vcross}
\end{align}
此外，由 $\eta_v$ 的二均匀性，秩 $q$ 投影 $P_v=V_vV_v^\dagger$ 满足
\begin{equation}
 \Tr_{X\setminus\{X_i,X_j\}}(P_v/q)=I_{X_iX_j}/q^2\qquad(i\ne j).
 \label{eq:Vpair}
\end{equation}

任取原 $n_0$ 个系统中的一个 $q$ 维方，记为 $b$，其余 $n_0-1$ 个方的集合记为 $O$。将 $b$ 与 $V_v$ 的输入空间识别，对 $1\le e\le K$、$1\le v\le L$ 定义
\[
 \ket{\phi'_{e,v}}=(V_v\otimes I_O)\ket{\phi_e}.
\]
由式\eqref{eq:Vorth}，$V_v$ 为等距映射，且
\(
 \langle\phi'_{f,w}\mid\phi'_{e,v}\rangle
 =\delta_{vw}\langle\phi_f\mid\phi_e\rangle
 =\delta_{vw}\delta_{ef}.
\)
因此所构造的 $KL$ 个向量正交归一，所在系统为 $O\cup\{X_1,X_2,X_3\}$，共 $n_0+2$ 个方。下证它们满足引理\ref{lem:conditional}中的两个条件。

\noindent (1) 任取上述 $n_0+2$ 个方中的一方 $J$，令
$D_J=\Tr_{J^c}\ket{\phi'_{e,v}}\bra{\phi'_{f,w}}$。
若 $J\in O$，由式\eqref{eq:Vorth}和原向量族的性质得
\[
 \begin{aligned}
 D_J
 &=\delta_{vw}\Tr_{J^c_{\rm old}}\ket{\phi_e}\bra{\phi_f}
 =\frac{\delta_{vw}\delta_{ef}}q I_J.
 \end{aligned}
\]
其中 $J^c_{\rm old}$ 为原 $n_0$ 方中 $J$ 的补集；第一个等号是迹去 $X$ 时应用 $V_w^\dagger V_v=\delta_{vw}I_b$。若 $J=X_i$，则
\[
 \begin{aligned}
 D_{X_i}&=\Tr_{X\setminus X_i}
 \bigl(V_v\Tr_O(\ket{\phi_e}\bra{\phi_f})V_w^\dagger\bigr)\\
 &=\frac{\delta_{ef}}q\Tr_{X\setminus X_i}(V_vV_w^\dagger)
 =\frac{\delta_{ef}\delta_{vw}}q I_{X_i}.
 \end{aligned}
\]
\noindent (2) 固定 $e,v$，任取二方集合 $S$，令 $\rho_S=\Tr_{S^c}\ket{\phi'_{e,v}}\bra{\phi'_{e,v}}$。按 $|S\cap O|$ 的取值 $2,1,0$ 分三种情形。

\noindent 情形1. $S=\{J,J'\}\subseteq O$。由 $V_v^\dagger V_v=I_b$，
$\rho_{JJ'}=\Tr_{\{J,J'\}^c_{\rm old}}\ket{\phi_e}\bra{\phi_e}=I_{JJ'}/q^2$。

\noindent 情形2. $S=\{J,X_i\}$，$J\in O$。由原态的二均匀性及式\eqref{eq:Vcross}，
\[
 \begin{aligned}
 \rho_{JX_i}
 &=\Tr_{X\setminus X_i}\left[(I_J\otimes V_v)
 \frac{I_J\otimes I_b}{q^2}(I_J\otimes V_v^\dagger)\right]\\
 &=\frac1{q^2}I_J\otimes\Tr_{X\setminus X_i}(V_vV_v^\dagger)
 =\frac{I_{JX_i}}{q^2}.
 \end{aligned}
\]

\noindent 情形3. $S=\{X_i,X_j\}$，$i\ne j$。由式\eqref{eq:Vpair}，
\[
 \rho_{X_iX_j}=\Tr_{X\setminus\{X_i,X_j\}}
 (V_v I_b V_v^\dagger/q)=I_{X_iX_j}/q^2.
\]
由(1)、(2)知任意单方交叉偏迹均为所需的标量恒等算符，且每个向量为二均匀态。故 $\{\phi'_{e,v}:1\le e\le K,1\le v\le L\}$ 是大小为 $KL$ 的向量族。
```

### prop:endpoint

```latex
\label{prop:endpoint}
设 $q\ge2$。若局部维数为 $(a,q,d_3,\ldots,d_N)$ 的系统上存在二均匀纯态，则局部维数为下列维数组的系统上也存在二均匀纯态：
\[ (aq^2,q,q,q,d_3,\ldots,d_N). \]
设已知的二均匀态为 $\ket\phi=\sum_{\alpha,x,z}c_{\alpha xz}\ket{\alpha,x,z}$，其中 $0\le\alpha<a$，$x\in\Z_q$，$z$ 为其余 $N-2$ 个方的计算基指标。令 $A'$ 为维数 $aq^2$ 的新第一子系统，$Y_1,Y_2,Y_3$ 为三个 $q$ 维方。对 $u,v\in\Z_q$ 作如下构造：
\begin{equation}
 \ket\Psi=\frac1q\sum_{\alpha,x,z}\sum_{u,v\in\Z_q}
 c_{\alpha xz}\ket{\alpha,u,v}_{A'}\ket{x+u,x+u+v,x+v}_{Y_1Y_2Y_3}\ket z.
 \label{eq:endpoint}
\end{equation}
为证式\eqref{eq:endpoint}是归一化二均匀态，先将其视为在 $\phi$ 上添入两对 $q$ 维 Bell 态，各取一方并入第一子系统。令 $U$ 为三元置换 $(x,u,v)\mapsto(x+u,x+u+v,x+v)$ 诱导的算子。由
\[
 x=y_1-y_2+y_3,\qquad u=y_2-y_3,\qquad v=y_2-y_1
\]
可知上述映射为 $\Z_q^3$ 上的双射，故 $U$ 为酉算子；原态及两对 Bell 态均归一化，因而 $\langle\Psi\mid\Psi\rangle=1$。该论证不要求 $q$ 为素数幂。

记 $Y=Y_1Y_2Y_3$，未改动的旧方集合记为 $O$。由于 $x=y_1-y_2+y_3$，若固定 $x$ 且给定任意两个 $Y$ 坐标，则第三个 $Y$ 坐标唯一确定（不需要 $q$ 为素数幂）。据此，对任意矩阵单位 $\ket{u,v}\bra{u',v'}$，
\begin{align}
 &\Tr_{Y\setminus Y_i}\left[
 U\left(\frac{I_q}{q}\otimes\ket{u,v}\bra{u',v'}\right)U^\dagger
 \right] \notag\\
 &\hspace{30mm}=\delta_{u,u'}\delta_{v,v'}\frac{I_{Y_i}}q.
 \label{eq:channelunit}
\end{align}
事实上，展开 $I_q/q=q^{-1}\sum_x\ket x\bra x$ 后，每一项在两侧具有相同的 $x$。部分迹非零要求两侧两个被迹去的坐标相同，由上述唯一性知第三个坐标也相同。逆置换遂推出 $u=u',v=v'$。当这两个等式成立时，随着 $x$ 遍历 $\Z_q$，$Y_i$ 的坐标 $x+u$、$x+u+v$ 或 $x+v$ 遍历 $\Z_q$ 一次，所以得到 $I_{Y_i}/q$。由线性性，对 $u,v$ 上任意算子 $R_0$，
\begin{equation}
 \Tr_{Y\setminus Y_i}\left[U\left(\frac{I_q}{q}\otimes R_0\right)U^\dagger\right]
 =\Tr(R_0)\frac{I_{Y_i}}q.
 \label{eq:channel}
\end{equation}

设原第一子系统为 $A$，两对新增 Bell 态的参照方为 $U_0,V_0$，则 $A'=AU_0V_0$，另一侧的计算基指标为 $u,v$。Bell 态记作 $\ket{\beta}=q^{-1/2}\sum_{t\in\Z_q}\ket{t,t}$。任取 $S\subseteq\{A',Y_1,Y_2,Y_3\}\cup O$，$|S|=2$，令 $\rho_S=\Tr_{S^c}\ket\Psi\bra\Psi$。按两方所属的集合分类讨论。
\begin{enumerate}[label=(\roman*),leftmargin=2em,itemsep=2pt]
\item $S=\{J,J'\}\subseteq O$。由于 $U$ 的作用系统全部被迹去，
\[
 \rho_{JJ'}=\Tr_{\{J,J'\}^c_{\rm old}}\ket\phi\bra\phi
 =I_{JJ'}/(\dim J\dim J').
\]
此处补集在原 $N$ 方中取。
\item $S=\{A',J\}$，$J\in O$。由于 $U$ 为酉算子，迹去全部 $Y$ 等同于在作用 $U$ 前迹去 $x,u,v$，故
\[
 \rho_{A'J}=\frac{I_{AJ}}{a\dim J}\otimes\frac{I_{U_0V_0}}{q^2}
 =\frac{I_{A'J}}{aq^2\dim J},
\]
其中按系统次序识别张量因子。
\item $S=\{Y_i,Y_j\}$，$i\ne j$。由原态的单方均匀性及两对 Bell 态的单方均匀性，迹去 $A'$ 和 $O$ 后有
\[
 \rho_{Y_iY_j}=\Tr_{Y\setminus S}\bigl(U(I_{q^3}/q^3)U^\dagger\bigr)=I_{Y_iY_j}/q^2.
\]
\item $S=\{J,Y_i\}$，$J\in O$。在作用 $U$ 前，由原态的二均匀性，$J,x,u,v$ 的联合状态为 $I_J/\dim J\otimes I_{q^3}/q^3$，故
\[
 \rho_{JY_i}=\frac{I_J}{\dim J}\otimes\Tr_{Y\setminus Y_i}(U I_{q^3}U^\dagger/q^3)=\frac{I_{JY_i}}{q\dim J}.
\]
\item $S=\{A\prime,Y_i\}$。原 $A,x$ 的边缘为 $I_A/a\otimes I_q/q$。两个 Bell 投影的乘积为
\[ q^{-2}\sum_{u,v,u\prime,v\prime}\ket{u,v}\bra{u\prime,v\prime}_{U_0V_0}\otimes\ket{u,v}\bra{u\prime,v\prime}.\]
逐项应用式\eqref{eq:channelunit}，由 $\delta_{uu'}\delta_{vv'}$ 消去非对角项，得
\[
 \rho_{A'Y_i}
 =\frac{I_A}{a}\otimes
 \frac1{q^2}\sum_{u,v}\ket{u,v}\bra{u,v}_{U_0V_0}
 \otimes\frac{I_{Y_i}}q
 =\frac{I_{A'Y_i}}{aq^3}.
\]
\end{enumerate}
上述情形由 $A'$、$O$ 及 $Y$ 的划分得到，互不相交且包含任意二方集合。由各式知式\eqref{eq:endpoint}所定义的 $\Psi$ 为二均匀态。
```

### lem:phase

```latex
\label{lem:phase}
设 $q\ge2$ 为整数，$\omega=\exp(2\pi i/q)$，$h:\Z_q^2\to\C$ 满足 $|h(\tau,z)|=1$。令
\[
 \ket{\varphi}=q^{-5/2}\sum_{b,c_0,\tau,y,z\in\Z_q}
 \omega^{bc_0+c_0\tau+\tau y-yz-zb}h(\tau,z)
 \ket{b,c_0,\tau,y,z}.
\]
则 $\varphi$ 为二均匀态。
记 $F(b,c_0,\tau,y,z)=bc_0+c_0\tau+\tau y-yz-zb$。
由于每个系数的模为 $q^{-5/2}$，共有 $q^5$ 个计算基向量，故 $\langle\varphi\mid\varphi\rangle=1$。任取 $S\subseteq\{b,c_0,\tau,y,z\}$，其中 $|S|=2$。令 $\rho_S=\Tr_{S^c}\ket\varphi\bra\varphi$。设 $x,x'$ 为 $S$ 上的坐标组，$u$ 为 $S^c$ 上的坐标组，则
\[
 (\rho_S)_{x,x'}=q^{-5}\sum_u
 \omega^{F(x,u)-F(x',u)}h(\tau,z)\overline{h(\tau',z')}.
\]
当 $x=x'$ 时，$(\rho_S)_{x,x}=q^{-5}q^3=q^{-2}$。

下证任意非对角元 $(\rho_S)_{x,x'}$ 为0，即设 $x\ne x'$。此时 $S$ 中至少有一个坐标的差非零。五个坐标依次排列为 $b,c_0,\tau,y,z$ 构成长度为5的圈。在长度为5的圈中，对于任意两个不同顶点，各有一个不在 $S$ 中且与另一个顶点不相邻的邻点：相邻时各取另一侧的邻点，不相邻时各取非公共邻点。若保留坐标 $v$ 的差为 $d\ne0$，取这样的邻点 $w$，则指数差中 $w$ 的系数为 $\pm d$。

令 $H_0=\{\tau,z\}$。由于 $h$ 仅依赖这两个坐标，按 $|S\cap H_0|=0,1,2$ 的可能取值分三种情形。

\noindent 情形1. $|S\cap H_0|=0$。由于 $\tau,z$ 均被迹去，两侧 $h$ 的自变量相同，故 $h(\tau,z)\overline{h(\tau,z)}=1$。任选一个差非零的保留坐标并取上述邻点 $w$，固定其余求和变量，以 $w$ 求和得
$\sum_{w\in\Z_q}\omega^{\pm dw}=0$。

\noindent 情形2. $|S\cap H_0|=2$。此时 $h(\tau,z)\overline{h(\tau',z')}$ 与所有被迹去坐标无关；取差非零的保留坐标及其邻点 $w$，可提出该因子，再对 $w$ 求和得 $\sum_{w\in\Z_q}\omega^{\pm dw}=0$。

\noindent 情形3. $|S\cap H_0|=1$。设 $v\in S\cap H_0$。若 $v$ 在 $x,x'$ 中取值相同，则 $h$ 的两个自变量在两侧完全相同，相位比为1，因而对差非零的另一个保留坐标所对应的邻点求和即为0。若 $v$ 在 $x,x'$ 中不同，取 $v$ 的上述邻点 $w$。因为 $\tau,z$ 在长度为5的圈上不相邻，所以 $w\notin H_0$。于是 $h$ 因子与 $w$ 无关，且对 $w$ 求和为零。

上述三种情形穷尽 $S$ 的取法。对角元均为 $q^{-2}$，非对角元均为0，故任意 $S$ 均有 $\rho_S=I_{q^2}/q^2$，即 $\varphi$ 为二均匀态。
```

### lem:four6

```latex
\label{lem:four6}
在局部维数为 $(6,6,6,6)$ 的系统上，存在满足引理~\ref{lem:conditional}（$k=2$）条件的 $36$ 个二均匀态。
令 $q=6$。取前面的六维构造的 Bell 基 $\{\beta_{p,g}:p,g\in\Z_6\}$ 及相位 $\lambda_{p,g}=\omega^{M_{p,-g}}$，对任意 $s,t\in\Z_6$ 定义四体向量
\[
 \ket{\theta_{s,t}}=\frac1q\sum_{p,g}\lambda_{p,g}\omega^{sp+tg}
 \ket{\beta_{p,g}}\otimes\ket{\overline{\beta_{p,g}}}.
\]
其中上划线表示计算基下的复共轭。下证这 $q^2$ 个向量满足引理\ref{lem:conditional}的条件。

(1) 因 $\beta_{p,g}$ 为标准正交基且 $|\lambda_{p,g}|=1$，各 $\theta_{s,t}$ 的平方范数为 $q^{-2}\sum_{p,g}1=1$。特别地，$\theta_{0,0}$ 是 $H$ 的归一化向量化。由补充材料B所核验的三种二方分组的酉性，$\theta_{0,0}$ 的任意二方边缘均为 $I/q^2$。第一组 Bell 对上 $X\otimes X$ 与 $Z\otimes Z^{-1}$ 的本征值分别为 $\omega^{-p}$ 与 $\omega^g$，故作用 $(X\otimes X)^{-s}(Z\otimes Z^{-1})^t$ 可将 $\theta_{0,0}$ 变为 $\theta_{s,t}$。该算子为单方酉算子的张量积，因而 $\theta_{s,t}$ 均为二均匀态。

(2) 任取一个保留方 $J$。迹去完整的另一组 Bell 对时，由其正交性产生 $\delta_{pp'}\delta_{gg'}$；再迹去与 $J$ 同组的另一方，由 Bell 态的最大纠缠性得到 $I_J/q$（复共轭态亦有此性质）。因此
\[
 \Tr_{J^c}\ket{\theta_{s,t}}\bra{\theta_{s',t'}}
 =\frac{I_J}{q^3}\sum_{p,g}\omega^{(s-s')p+(t-t')g}
 =\delta_{s,s'}\delta_{t,t'}I_J/q.
\]
由(1)、(2)，所构造的 $6^2=36$ 个向量满足引理\ref{lem:conditional}的全部条件。
```

### lem:seed10

```latex
\label{lem:seed10}
设 $p\ge5$ 为奇素数，$q=2p$，且相位参数满足式\eqref{eq:balance2p}和式\eqref{eq:pair2p}。记 $x=(\alpha,a),y=(\beta,b),z=(\gamma,c)\in G$，$j=(\alpha,a)$，定义
\begin{equation}
 f_p(x,y,z)=i^{A_j\beta+B_j\gamma+C_j\beta\gamma}
 \xi^{u_j b+(a+\beta)c+(a-u_j)\beta}.
 \label{eq:fp}
\end{equation}
二元变量进入指数时取整数0或1。则四体态
\begin{equation}
 \ket{\Theta_p}=q^{-3/2}\sum_{x,y,z\in G}f_p(x,y,z)\ket{x,y,z,-x-y-z}
 \label{eq:theta10}
\end{equation}
为二均匀态，并且在四个 $q$ 维方上可由此构造大小为 $q^2$ 的向量族。
\noindent (1) 首先证明式\eqref{eq:theta10}所给态为二均匀态。
将式\eqref{eq:theta10}的四个位置依次编号为 $1,2,3,4$，第四坐标记为 $w=-x-y-z$。各系数的模为 $q^{-3/2}$，恰有 $q^3$ 个支撑点，故该态归一化。令 $\rho_S=\Tr_{S^c}\ket{\Theta_p}\bra{\Theta_p}$，$|S|=2$。由于四方维数相同，任意互补二方划分的两边维数均为 $q^2$，且纯态 Schmidt 分解给出相同的边缘谱。故若一侧为 $I/q^2$，另一侧也为 $I/q^2$。六个保留位置对可分成三对互补位置，只需验证 $12,13,14$。
对每一种划分固定保留两方的坐标和 $(k,h)\in G$，则被迹去两方的和为 $-(k,h)$。不同的和对应互不相交的行组和列组；每一组有 $q$ 行 $q$ 列。每个块中第一个保留坐标 $x=(\alpha,a)$ 自由取值，故以 $j=(\alpha,a)$ 为行指标，记 $\kappa=\alpha\oplus k$。

\begin{enumerate}[label=(\roman*),leftmargin=2em,itemsep=2pt]
\item 保留 $12$。此时 $y=(\kappa,h-a)$，列指标为 $(\gamma,c)$，$w$ 由加法约束确定。模4指数为 $A_j\kappa+(B_j+C_j\kappa)\gamma$，$p$ 次根指数中含 $c$ 的项为 $(a+\kappa)c$。故删去只依赖行的单位相位后，行系数为
$i^{(B_j+C_j\kappa)\gamma}\xi^{(a+\kappa)c}$。
\item 保留 $13$。此时 $z=(\kappa,h-a)$，列指标重编号为 $(\beta,b-\beta)$。模4指数为 $B_j\kappa+(A_j+C_j\kappa)\beta$，而 $p$ 次根指数为
\[
 u_j(b-\beta)+a(h-a)+h\beta .
\]
删去行相位 $i^{B_j\kappa}\xi^{a(h-a)}$ 和列相位 $\xi^{h\beta}$，行系数为
$i^{(A_j+C_j\kappa)\beta}\xi^{u_j(b-\beta)}$。
\item 保留 $14$。由 $y+z=-(k,h)$，得 $z=(k\oplus\beta,-h-b)$。列仍以 $(\beta,b-\beta)$ 编号。利用 $k\oplus\beta=k+(1-2k)\beta$ 以及 $\beta(k\oplus\beta)=(1-k)\beta$，模4指数为
\[
 kB_j+\bigl[A_j+(1-2k)B_j+(1-k)C_j\bigr]\beta.
\]
$p$ 次根指数为 $(u_j-a)(b-\beta)-\beta b-h\beta-ha$。删去行相位 $i^{kB_j}\xi^{-ha}$ 和列相位 $\xi^{-\beta b-h\beta}$，得到
\[
 i^{[A_j+(1-2k)B_j+(1-k)C_j]\beta}\xi^{(u_j-a)(b-\beta)}.
\]
\end{enumerate}
由以上三种情形，去掉行、列的单位相位并作所述列重编号后，每一块均具有如下行系数 $i^{g_j\varepsilon}\xi^{\nu_j d}$（列指标 $(\varepsilon,d)\in G$），恰对应表\eqref{eq:pair2p}。
确切地说，同一个方块两个不同行的内积，去掉行的单位相位后等于
\[
 \left(\sum_{d\in\F_p}\xi^{(\nu_j-\nu_{j'})d}\right)
 \left(1+i^{g_j-g_{j'}}\right).
\]
当 $\nu_j\ne\nu_{j'}$ 时，由 $\F_p$ 上的非平凡单位根之和，第一因子为0；当 $\nu_j=\nu_{j'}$ 且 $j\ne j'$ 时，由式\eqref{eq:pair2p}有 $g_j-g_{j'}\equiv2\pmod4$，因而第二因子为 $1+i^2=0$。每行平方范数为 $2p=q$，故未归一化方块的 Gram 矩阵为 $qI_q$。全部 $q$ 个块在互不重叠的列组上，乘回系数 $q^{-3/2}$ 后得到 $q^{-3}qI_{q^2}=I_{q^2}/q^2$。

\noindent (2) 其次构造四体向量族。在式\eqref{eq:theta10}中乘以 $\omega^{s(x+y)+t(y+z)}$（$s,t\in\Z_q$），记新态为 $\Theta_{s,t}$。该相位因子可分成 $\omega^{sx}\omega^{(s+t)y}\omega^{tz}$，因而是三个局部对角酉，不改变二均匀性。为证明交叉偏迹，保留任一单方时，若该方的行列坐标不同，由另外三个共同坐标及加法约束可知相应矩阵元必为零。固定该方的行列坐标相同，设
\[
 (x,y,z,w)=(h_1-v,v,h_2-v,v-h_1-h_2).
\]
无论固定这四者中的哪一个，对于每组 $h_1,h_2$ 均恰有一个 $v$ 满足固定值，这是因为 $v$ 的系数为 $1$ 或 $-1$。此时原相位在交叉乘积中相消，保留坐标的对角元为
\[
 q^{-3}\sum_{h_1,h_2\in\Z_q}
 \omega^{(s-s')h_1+(t-t')h_2}
 =\frac{\delta_{ss'}\delta_{tt'}}q.
\]
故对任意单方 $J$，有 $\Tr_{J^c}\ket{\Theta_{s,t}}\bra{\Theta_{s',t'}}=\delta_{ss'}\delta_{tt'} I_J/q$。结合(1)及局部酉不改变二均匀性，可知 $\{\Theta_{s,t}:s,t\in\Z_q\}$ 是大小为 $q^2$ 的向量族。
```

### lem:sum10

```latex
\label{lem:sum10}
设引理\ref{lem:seed10}的假设成立。任取 $\ell,P\in\Z_q$，定义 $G\times G$ 上的两个函数
\[
 h^B_P(r,v)=f_p(-P,\ell+v,r-v),\qquad
 h^C_P(r,v)=f_p(P-\ell-r,\ell+v,r-v).
\]
则对于任意 $E\in\{2,3\}$、$d\in\Z_q\setminus\{0\}$，取 $h=h^B_P$ 或 $h=h^C_P$ 均有
\begin{equation}
 \sum_{r,v\in G}h(r,v)\overline{h(r,v-d)}\omega^{-Edr}=0.
 \label{eq:sum10}
\end{equation}
任取满足假设的 $\ell,P,E,d$，将非零位移 $d$ 记为 $(\epsilon,\delta)\in\F_2\times\F_p$。首先计算 $f_p$ 在固定第一坐标、对其余两坐标作相反平移时的相位比。
在 $f_p(x,y,z)\overline{f_p(x,y-d,z+d)}$ 中，$x$ 固定，关于 $p$ 次单位根的指数差对 $b$ 的系数为零，对 $c$ 的系数为 $\beta-\beta'$，其中 $\beta'=\beta\oplus\epsilon$。更详细地，令 $b'=b-\delta,c'=c+\delta$，$\beta'=\beta\oplus\epsilon,\gamma'=\gamma\oplus\epsilon$。两项 $p$ 次相位指数之差为
\[
 u_j\delta+(\beta-\beta')c-(a+\beta')\delta
 +(a-u_j)(\beta-\beta').
\]
模4相位只涉及 $j,\beta,\gamma,\epsilon$，与 $b,c$ 无关。当 $\epsilon=0$ 时，$\beta'=\beta,\gamma'=\gamma$，模4相位比为1，故整个相位比为 $\xi^{\delta(u_j-a-\beta)}$。由中国剩余定理，取 $\iota$ 为 $2^{-1}\in\F_p$ 的任一整数代表元，可写
$r\equiv pr_2+2\iota r_p\pmod{2p}$。
这里 $p r_2$ 在模 $p$ 下为0，在模2下为 $r_2$；$2\iota r_p$ 恰好具有相反的两个性质。因此
\[
 \omega^{Dr}=\exp(\pi i D r_2)\exp(2\pi i D\iota r_p/p)
 =(-1)^{D_2r_2}\xi^{\iota D_pr_p}
 \qquad(D,r\in\Z_q).
\]

\noindent 情形1. $h=h^B_P$。
由 $y=\ell+v,z=r-v$，反解出 $r=y+z-\ell,v=y-\ell$，故 $(r,v)$ 与 $(y,z)$ 一一对应，而 $x=-P$ 固定。
若 $\delta\ne0$，固定 $\beta,\gamma,c$，则相位比与 $b$ 无关，相位因子 $\omega^{-Edr}$ 关于 $p$ 次单位根的指数中 $b$ 的系数为 $-\iota E\delta$；由于 $p\ge5$，它非零。因此固定其余变量后，对 $b$ 求和所得因子为 $\sum_{b\in\F_p}\xi^{-\iota E\delta b}=0$。
若 $\delta=0$，必有 $\epsilon=1$，此时 $\omega^{-Edr}$ 与 $b,c$ 无关；相位比在 $c$ 上的系数为 $\beta-\beta'=\pm1$，故对 $c$ 求和为零。

\noindent 情形2. $h=h^C_P$。
固定 $r$，则 $x=P-\ell-r$ 固定，且 $y+z=\ell+r$。$v$ 遍历 $G$ 等价于 $y=(\beta,b)$ 遍历 $G$，其中 $c=\ell_p+r_p-b$。
若 $\epsilon=1$，固定 $\beta$ 后，模4相位比不含 $b$，$p$ 次根指数在 $b$ 上的系数为 $-(\beta-\beta')\ne0$；所以对 $b$ 求和为零，而 $\omega^{-Edr}$ 也与 $b$ 无关。
若 $\epsilon=0$，则 $\delta\ne0$。对 $v$ 求和得到
\[
 \sum_{\beta\in\F_2}\sum_{b\in\F_p}\xi^{\delta(u_j-a-\beta)}
 =p(1+\xi^{-\delta})\xi^{\delta(u_j-a)}.
\]
再乘以 $\omega^{-Edr}$ 并对 $r$ 求和。由于 $x=P-\ell-r$，$r$ 与 $j=(\alpha,a)$ 一一对应，且 $r_p=P_p-\ell_p-a$；因为 $d_2=0$，该因子不含依赖二元坐标的符号项。因此原和等于
\[
 p(1+\xi^{-\delta})\xi^{-\iota E\delta(P_p-\ell_p)}
 \sum_{j\in G}\xi^{\delta[u_j+(\iota E-1)a]} .
\]
当 $E=2$ 时括号内为 $u_j$，当 $E=3$ 时为 $u_j+\iota a$。由\eqref{eq:balance2p}，两个多重集的每个元素恰出现两次，因此末项之和为 $2\sum_{z\in\F_p}\xi^{\delta z}=0$。
因 $d\ne0$，上述两类函数中所讨论的位移情形分别涵盖所有可能取值，且原和均为0。因此式\eqref{eq:sum10}成立。
```

### thm:2pcriterion

```latex
\label{thm:2pcriterion}
设 $p\ge5$ 为奇素数，$q=2p$。若存在满足式\eqref{eq:balance2p}和式\eqref{eq:pair2p}的相位参数，则在五个 $q$ 维方上存在大小为 $q^3$ 的向量族。
\noindent (1) 构造。由引理\ref{lem:seed10}的四体二均匀态定义矩阵
\begin{equation}
 H_{BC,jx}=q^{-1/2}\mathbf1_{B+C=j+x}f_p(-B,j,x).
 \label{eq:H10}
\end{equation}
因为支撑条件 $B+C=j+x$ 等价于 $(-B)+j+x-C=0$，故 $q^{-1}\sum_{BC,jx}H_{BC,jx}\ket{B,C,j,x}$ 与式\eqref{eq:theta10}仅相差局部置换和方的重排。因此 $H$ 的三种二方分组均为酉矩阵。将 $H$ 代入式\eqref{eq:T}定义 $T$。由于所用四体态为二均匀态，引理\ref{prop:endpoint}的证明仍适用，故 $T^\dagger T=I$，且满足式\eqref{eq:Tcross}。因而 $T$ 将任意正交归一输入族变为满足单方交叉偏迹条件的正交归一族。

取 $\ell,s,t\in\Z_q$，定义输入向量
\begin{equation}
 \ket{\chi_{\ell,s,t}}=q^{-1}\sum_{u,v\in\Z_q}
 g(u,v)\omega^{su+tv}\ket{\ell+v,u,v},\qquad
 g(u,v)=e^{\pi i u^2/q}\omega^{-v^2+2uv}.
 \label{eq:input10}
\end{equation}
因为 $q=2p$ 为偶数，$g$ 在两个变量上均以 $q$ 为周期，且模为1。对任意 $\ell,s,t,\ell',s',t'\in\Z_q$，由于 $|g(u,v)|=1$，展开内积得
\[
 \langle\chi_{\ell',s',t'}\mid\chi_{\ell,s,t}\rangle
 =\frac{\delta_{\ell\ell'}}{q^2}\sum_{u,v\in\Z_q}\omega^{(s-s')u+(t-t')v}
 =\delta_{\ell\ell'}\delta_{ss'}\delta_{tt'}.
\]
故所定义的 $q^3$ 个输入向量构成输入空间的标准正交基。

记五个输出坐标为 $B,C,w,y,r$，其中后三个是式\eqref{eq:T}中的 $x+u,x+u+v,x+v$。逆变换给出
\[
 v=y-w,\qquad u=y-r,\qquad x=r-v,\qquad j=\ell+v.
\]
所以 $T\ket{\chi_{\ell,s,t}}$ 的系数为
\begin{equation}
 q^{-2}\mathbf 1_{B+C=\ell+r}\, f_p(-B,\ell+v,r-v)
 g(y-r,y-w)\omega^{s(y-r)+t(y-w)}.
 \label{eq:sparse10}
\end{equation}
由于 $\omega^{s(y-r)+t(y-w)}=\omega^{(s+t)y}\omega^{-sr}\omega^{-tw}$ 是三个单方相位因子的乘积，各输出与同一 $\ell$ 下 $s=t=0$ 的输出局部酉等价。又由 $T$ 的等距性，输出均归一化。

\noindent (2) 二体约化。下证 $\ket{\Phi_\ell}=T\ket{\chi_{\ell,0,0}}$ 为二均匀态。记
\[
 F_r(B,v)=f_p(-B,\ell+v,r-v),\qquad
 A(B,C,w,y,r)=\mathbf1_{B+C=\ell+r}F_r(B,y-w)g(y-r,y-w).
\]
对任意 $S\subseteq\{B,C,w,y,r\}$、$|S|=2$，设 $a,a'$ 为 $S$ 上的坐标组，$z$ 为 $S^c$ 上的坐标组，则
\begin{equation}\label{eq:five-reduction}
 (\rho_S)_{a,a'}=q^{-4}\sum_{z\in\Z_q^3}
 A(a,z)\overline{A(a',z)}.
\end{equation}
当 $a=a'$ 时，$B,C,r$ 中至少有一个坐标未固定。由于支撑方程 $B+C=\ell+r$ 在该坐标上的系数为 $1$ 或 $-1$，任选其余两个未固定坐标后，该坐标唯一确定。又因 $|f_p|=|g|=1$，故恰有 $q^2$ 项各贡献 $q^{-4}$，即 $(\rho_S)_{a,a}=q^{-2}$。

由式\eqref{eq:H10}的酉性，在固定 $r$ 时有
\begin{align}
 \sum_v F_r(B,v)\overline{F_r(B',v)}&=q\delta_{BB'},\label{eq:five-row}\\
 \sum_B F_r(B,v)\overline{F_r(B,v')}&=q\delta_{vv'}.\label{eq:five-col}
\end{align}
用 $C$ 代替 $B$ 作行编号，相当于置换各行（$B=\ell+r-C$），因此同样成立。
为计算下面的非对角元，记
\[
 Q(u,v)=u^2-2v^2+4uv,\qquad g(u,v)=\exp(\pi i Q(u,v)/q).
\]
这里使用整数代表元，$q$ 为偶数，故模 $2q$ 的相位与代表元的选择无关。将 $Q$ 分别在 $(u-d,v)$、$(u+d,v)$、$(u,v-d)$ 及 $(u+d,v+d)$ 处展开，有
\[
 \begin{array}{rl}
 Q(u,v)-Q(u-d,v)&=2du+4dv-d^2,\\
 Q(u,v)-Q(u+d,v)&=-2du-4dv-d^2,\\
 Q(u,v)-Q(u,v-d)&=4d(u-v)+2d^2,\\
 Q(u,v)-Q(u+d,v+d)&=-6du-3d^2 .
 \end{array}
\]
从而各位移对应的相位乘积均可直接由这四个等式得到。以下设 $a\ne a'$。按保留的坐标来自 $\{B,C\}$ 或 $\{w,y,r\}$ 的情况，将十个二方集合分为六类：$BC$（1个），$Pr$（2个），$rw,ry$（2个），$wy$（1个），$Pw$（2个）及 $Py$（2个），其中 $P\in\{B,C\}$。分别计算式\eqref{eq:five-reduction}。

\noindent 情形1. $S=\{B,C\}$。若 $B+C\ne B'+C'$，则无公共 $r$，故该矩阵元为零。否则 $r=B+C-\ell$ 固定且 $B\ne B'$，利用 $u=y-r,v=y-w$，
\[
 (\rho_S)_{(B,C),(B',C')}
 =q^{-4}\sum_{u,v}F_r(B,v)\overline{F_r(B',v)}
 =q^{-2}\delta_{BB'}=0.
\]

\noindent 情形2. $S=\{P,r\}$，$P\in\{B,C\}$。若两侧均满足支撑条件，则 $r'=r+d$、$P'=P+d$，$d\ne0$。令 $F_r^B(b,v)=F_r(b,v)$、$F_r^C(c,v)=F_r(\ell+r-c,v)$，即分别以 $B$、$C$ 的取值作行编号。当保留方为 $B$ 或 $C$ 时，分别使用上面的第一个或第二个函数。下式沿用 $P$ 表示相应方的坐标。由于
\[
 g(u,v)\overline{g(u-d,v)}=e^{-\pi i d^2/q}\omega^{du+2dv},
\]
有
\[
 \begin{aligned}
 (\rho_S)_{(P,r),(P',r+d)}
 &=q^{-4}e^{-\pi i d^2/q}\sum_v F_r^P(P,v)\overline{F_{r+d}^P(P',v)}
 \omega^{2dv}\sum_u\omega^{du}=0.
 \end{aligned}
\]

\noindent 情形3. $S=\{r,w\}$ 或 $\{r,y\}$。由待迹去方中含 $B,C$，只须考虑 $r'=r$。以 $v=y-w$、$v'=y'-w'$ 记两侧的值，则 $v\ne v'$。固定余下的 $y$ 或 $w$，按 $C=\ell+r-B$ 对 $B$ 求和，式\eqref{eq:five-col}给出
\[
 \sum_B F_r(B,v)\overline{F_r(B,v')}g(u,v)\overline{g(u',v')}
 =q\delta_{vv'}g(u,v)\overline{g(u',v')}=0.
\]
故此类非对角元均为零。

\noindent 情形4. $S=\{w,y\}$。若 $v\ne v'$，固定 $r$ 后对 $B$ 求和，由式\eqref{eq:five-col}得零。若 $v=v'$，则 $w'=w+d,y'=y+d$，$d\ne0$。此时 $u'=u+d$，故
\[
 \begin{aligned}
 (\rho_S)_{(w,y),(w+d,y+d)}
 &=q^{-4}\sum_{r,B}|F_r(B,v)|^2
          g(u,v)\overline{g(u+d,v)}\\
 &=q^{-3}e^{-\pi i d^2/q}\omega^{-2dv}
     \sum_{u\in\Z_q}\omega^{-du}=0.
 \end{aligned}
\]

\noindent 情形5. $S=\{P,w\}$，$P\in\{B,C\}$。由支撑条件，$P'=P$，$w'=w+d$（$d\ne0$），此时 $v'=v-d$ 而 $u'=u$。按引理\ref{lem:sum10}的记号，$P=B$ 时取 $h=h^B_P$，$P=C$ 时取 $h=h^C_P$，有
\[
 \begin{aligned}
 (\rho_S)_{(P,w),(P,w+d)}
 &=q^{-4}\sum_{r,v}h(r,v)\overline{h(r,v-d)}
                 \omega^{2d(w-r)+d^2}\\
 &=q^{-4}\omega^{2dw+d^2}\sum_{r,v}h(r,v)\overline{h(r,v-d)}\omega^{-2dr}
 =0.
 \end{aligned}
\]
最后一个等号由式\eqref{eq:sum10}（$E=2$）成立。这里 $y=w+v$，另外一个 Bell 输出由 $B+C=\ell+r$ 确定。

\noindent 情形6. $S=\{P,y\}$，$P\in\{B,C\}$。此时 $P'=P$，$y'=y+d$（$d\ne0$），$u'=u+d,v'=v+d$。利用
$g(u,v)\overline{g(u+d,v+d)}=e^{-3\pi i d^2/q}\omega^{-3du}$，有
\[
 \begin{aligned}
 (\rho_S)_{(P,y),(P,y+d)}
 &=q^{-4}\sum_{r,v}h(r,v)\overline{h(r,v+d)}
              e^{-3\pi i d^2/q}\omega^{-3d(y-r)}\\
 &=q^{-4}e^{-3\pi i d^2/q}\omega^{-3dy}
      \sum_{r,v}h(r,v)\overline{h(r,v+d)}\omega^{3dr}=0,
 \end{aligned}
\]
最后一个等号由式\eqref{eq:sum10}（$E=3$、位移 $-d$）成立。

由上述六种情形，任意 $\rho_S$ 的非对角元均为0，而对角元均为 $q^{-2}$。故 $\Phi_\ell$ 为二均匀态，由(1)知 $T\chi_{\ell,s,t}$ 亦为二均匀态。另一方面，由式\eqref{eq:Tcross}，对任意单方算子 $E_i$，有 $\langle T\chi_{\ell',s',t'}|E_i|T\chi_{\ell,s,t}\rangle=(\Tr E_i/q)\delta_{\ell\ell'}\delta_{ss'}\delta_{tt'}$；取 $E_i$ 为矩阵单位即得单方交叉偏迹条件。因而
$\{T\chi_{\ell,s,t}:\ell,s,t\in\Z_q\}$ 即为所求向量族。
```

### thm:allprimes

```latex
\label{thm:allprimes}
对任意奇素数 $p\ge7$，均存在满足式\eqref{eq:balance2p}和式\eqref{eq:pair2p}的相位参数，且可由有限域运算与沿圈递推给出，无需搜索同余方程的解。
设 $p\ge7$ 为奇素数。下证可选取 $u_j\in\F_p$ 与 $A_j,B_j,C_j\in\Z_4$（$j\in\F_2\times\F_p$）使平衡条件及配对条件同时成立。为此，先构造 $u_j$，再通过模4变量 $D_j,Z_j,X_j$ 确定 $A_j,B_j,C_j$。以下涉及 $D_j,Z_j,X_j$ 的等式均在 $\Z_4$ 中计算，另有说明者除外。

\noindent\textbf{第一步：确定平衡参数与配对结构。}

先选取使式\eqref{eq:balance2p}成立的 $u_j$，再考察相同 $u_j$ 值与相同 $u_j-a$ 值给出的两种配对。取 $\F_p^\times$ 的本原元 $\gamma\notin\{2,6\}$，令
\[
 c_1=2,\qquad c_2=2(2-\gamma)^{-1}.
\]
当 $p=7$ 时，$3^2=2$、$3^3=-1$（模7），故3为本原元；取 $\gamma=3$。当 $p\ge11$ 时，$\varphi(p-1)\ge4$。事实上，由欧拉函数的乘积公式，若 $\varphi(t)\le2$，则 $t$ 不含大于3的素因子；对 $t=2^a3^b$ 代入该公式，只有 $t=1,2,3,4,6$ 满足条件。由于此时 $p-1\ge10$，至少有4个本原元，可避开2、6。因为 $p\ge7$，$c_1=2$ 不属于 $\{0,1,-2^{-1}\}$；又 $\gamma\ne2$，故 $c_2$ 有定义且非零。若 $c_2=1,-2^{-1},c_1$，由定义依次推出 $\gamma=0,6,1$，均与 $\gamma$ 的选取矛盾。故两个斜率均不属于 $\{0,1,-2^{-1}\}$，且 $c_1\ne c_2$。

对 $a\in\F_p$ 定义两个指标 $L(a),R(a)\in\F_2\times\F_p$：当 $a\ne1$ 时，$L(a)=(0,a)$、$R(a)=(1,a)$；当 $a=1$ 时，$L(1)=(1,1)$、$R(1)=(0,1)$。令
\begin{equation}
 u_{L(a)}=c_1a,\qquad u_{R(a)}=c_2a.\label{eq:primitiveu}
\end{equation}
即仅在位置 $a=1$ 交换两条直线的取值。由于 $c_i+t\ne0$ 对 $t=0,-1,2^{-1}$ 均成立，$u_j+ta$ 在每条直线上各遍历 $\F_p$ 一次，故平衡条件\eqref{eq:balance2p}成立。

把具有相同 $u$ 值的两个指标配为一对，记为配对 $U$；把具有相同 $u-a$ 值的两个指标配为一对，记为配对 $V$。二者都是指标集合上的完美配对。由 $c_1,c_2$ 的定义，先经 $U$ 再经 $V$，从 $L(a)$ 出发得到
\[
 L(a)\ \xrightarrow{\ U\ }\ R(c_1c_2^{-1}a)
 \ \xrightarrow{\ V\ }\ L\left(\frac{c_1(c_2-1)}{c_2(c_1-1)}a\right)=L(\gamma a).
\]
由于 $\gamma$ 是 $\F_p^\times$ 的本原元，从任一非零 $L(a)$ 出发每进行一次 $UV$ 便将 $a$ 乘以 $\gamma$，恰经 $p-1$ 次返回初值，其间遍历全部非零 $L$ 型指标，并经 $U$ 的双射遍历全部非零 $R$ 型指标。因此 $L(0),R(0)$ 为公共配对，其余 $2(p-1)$ 个指标恰构成一个 $U,V$ 交替出现的圈。以下记这个长圈的顶点集为 $J$，从任一个非零 $L(a)$ 出发，按先 $U$ 后 $V$ 的方向遍历它。

\noindent\textbf{第二步：选取 $D_j,Z_j$。}

为确定 $A_j,B_j,C_j$，先将式\eqref{eq:pair2p}中的六类同余式化为等价条件。对指标 $j=(\alpha,a)$ 引入三个模4变量
\begin{equation}
 D_j=(-1)^\alpha C_j,\qquad Z_j=B_j+\alpha C_j,\qquad X_j=A_j+\alpha C_j.\label{eq:DXZ}
\end{equation}
此变换可逆。位置对12、$k=0,1$ 的两个条件分别等价于（下标 $a$ 按模 $p$ 计算）
\begin{align}
 Z_{1,a}&=Z_{0,a+1}-2,\notag\\
 Z_{0,a+2}-Z_{0,a}&=D_{0,a}-D_{1,a+1}.\label{eq:Zrec}
\end{align}
这里两式均在模4下成立。当 $k=0$ 时，配对为 $(0,a+1)$ 与 $(1,a)$，相位值分别为 $Z_{0,a+1}$ 和 $Z_{1,a}$。当 $k=1$ 时，配对为 $(0,a)$ 与 $(1,a+1)$，相位值分别为 $Z_{0,a}+D_{0,a}$ 和 $Z_{1,a+1}+D_{1,a+1}$。两对相位差均为2，消去 $Z_{1,a+1}$ 即得第二式。位置对13的两个条件等价于对每一对 $j,j'$ 属于 $U$ 有
\begin{equation}
 X_j-X_{j'}=2,\qquad D_j=D_{j'}.\label{eq:Ueq}
\end{equation}
事实上，$k=0,1$ 的两个相位值分别为 $X_j,X_j+D_j$。位置对14的两个条件等价于对每一对 $j,j'$ 属于 $V$ 有
\begin{equation}
 (X_j-Z_j)-(X_{j'}-Z_{j'})=2,\qquad
 2Z_j+D_j=2Z_{j'}+D_{j'}.\label{eq:Veq}
\end{equation}
这是因为 $k=1$ 的相位值为 $A_j-B_j=X_j-Z_j$，$k=0$ 的相位值为 $A_j+B_j+C_j=(X_j-Z_j)+(2Z_j+D_j)$。于是第二步须构造满足下列三个条件的 $D_j,Z_j$：
\begin{enumerate}[label=(\alph*),leftmargin=2em,itemsep=1pt]
\item 式\eqref{eq:Zrec} 成立，且每条 $U$ 边的两端具有相同的 $D$ 值；
\item 每条 $V$ 边的两端具有相同的 $2Z+D$ 值；
\item $Z_{L(0)}=Z_{R(0)}$，且 $\sum_{a\ne0}(Z_{L(a)}-Z_{R(a)})=0$。
\end{enumerate}
条件(a)、(b)恰为式\eqref{eq:Zrec}、\eqref{eq:Ueq}、\eqref{eq:Veq}中不含 $X_j$ 的全部等式；条件(c)将用于第三步中公共边和长圈上的 $X_j$ 的构造。下面依次构造 $D_j,Z_j$，并证明(a)--(c)。

\noindent (i) 构造 $z_j$ 与 $D_j$。\quad 用 $0,1,\ldots,p-1$ 表示域元素 $a$，定义二元值
\[
 z_{0,a}=\begin{cases}1,&a\ne0\text{ 且 }a\text{ 为偶数},\\0,&\text{其他},\end{cases}
 \qquad z_{1,a}=z_{0,a+1}.
\]
于是 $z_{0,0}=z_{1,0}=0$；对每个 $a\ne0$，$z_{0,a}+z_{1,a}=1$（这里为整数等式），故 $J$ 上恰有 $p-1$ 个值为1的顶点。

令 $D_{0,0}=D_{1,0}=1$。为使长圈上的 $D_j$ 满足条件(a)、(b)，在 $J$ 上定义二元值 $d_j$，使每条 $U$ 边满足 $d_j=d_{j'}$，每条 $V$ 边满足
\[
 d_j+d_{j'}=z_j+z_{j'}\quad(\bmod 2).
\]
从 $L(1)$ 取 $d_{L(1)}=0$ 开始，沿圈依次确定其余值。沿整个圈走一周，只有 $V$ 边会改变 $d$。每个顶点恰属于一条 $V$ 边，故二元值的总变化为
\[
 \sum_{\{j,j'\}\in V,\ j,j'\in J}(z_j+z_{j'})=\sum_{j\in J}z_j=p-1\equiv0\pmod2.
\]
因此无论从何处开始，绕圈一周均回到所选初值，递推相容。取 $D_j=2d_j$（$j\in J$）。如此 $D$ 在 $U$ 配对中相同，且只要 $Z_j\equiv z_j\pmod2$，便有 $2Z_j+D_j=2Z_{j'}+D_{j'}$ 对 $V$ 的每一对成立，包括零指标的一对。

\noindent (ii) 构造 $Z_j$。\quad 令 $Z_{0,0}=0$，用\eqref{eq:Zrec}第二式沿 $a\mapsto a+2$ 依次确定 $Z_{0,a}$。由于 $p$ 为奇数，这一置换遍历全部 $p$ 个元素。递推相容所需的条件为
\[
 \sum_a D_{0,a}-\sum_a D_{1,a}=0\quad(\bmod4).
\]
由 $U$ 配对中的 $D$ 相等，$\sum_a D_{L(a)}=\sum_a D_{R(a)}$。物理指标的两层与 $L,R$ 两条直线仅在 $a=1$ 处交换；交换使两层之差改变 $2(D_{R(1)}-D_{L(1)})$，而二者都是偶数，故所需等式成立。再用\eqref{eq:Zrec}第一式定义 $Z_{1,a}$。将递推按模2化简，有
\[
 z_{0,a+2}-z_{0,a}\equiv \mathbf1_{a=0}+\mathbf1_{a=-1}\pmod2,
\]
这个等式可直接按整数代表元验证：若 $1\le a\le p-3$，则 $a$ 与 $a+2$ 奇偶性相同；若 $a=p-2$，则 $a$ 为奇数而 $a+2=0$（模 $p$），两值仍为0；若 $a=0$ 或 $a=p-1$，两值不同。故右端仅在 $a=0$ 或 $a=-1$ 时为1。这恰是 $D_{0,a}-D_{1,a+1}$ 为奇数的两个情形，因为仅 $D_{0,0},D_{1,0}$ 为奇数。由递推的初值 $Z_{0,0}=z_{0,0}=0$ 知全部 $Z_{0,a}\equiv z_{0,a}$（模2），再由\eqref{eq:Zrec}第一式得到 $Z_{1,a}\equiv z_{1,a}$（模2）。

\noindent (iii) 验证条件(c)。首先证明 $Z_{0,0}=Z_{1,0}$。从0沿加2的递推走 $(p+1)/2$ 步到1，得到
\begin{align*}
 Z_{0,1}-Z_{0,0}
 &=\sum_{a=0,2,\ldots,p-1}(D_{0,a}-D_{1,a+1})\\
 &\equiv 2\sum_{j\in J}z_jd_j\pmod4.
\end{align*}
在上式中，$D_{0,0}$ 与 $D_{1,0}$ 相消；其余参与求和的第一层指标为 $a=2,4,\ldots,p-1$，第二层指标为 $a=1,3,\ldots,p-2$，恰为 $z_j=1$ 的全部顶点。又因这些指标的 $D_j=2d_j$，加、减在模4下相同，故第二个等号成立。

为计算右端奇偶性，给 $U$ 边赋二元值 $d_j$，给 $V$ 边赋二元值 $d_j+z_j$（模2）。两个赋值分别由各自的配对条件保证在边的两端一致。沿长圈按第一步的方向遍历，经过顶点 $j$ 时，相邻两边的值改变当且仅当 $z_j=1$。整个闭圈的边值回到初值，故由0变为1和由1变为0的次数相等。又因 $z_j=1$ 的顶点恰有 $p-1$ 个，其中每个顶点贡献一次改变，故由1变为0的次数为 $(p-1)/2$。经过 $R$ 型顶点时，先经过 $U$ 边再经过 $V$ 边；经过 $L$ 型顶点时，顺序相反。只有 $z_j=1$ 时会发生变化。在这种情况下，两条边的值依次为 $(d_j,1-d_j)$（$R$ 型）或 $(1-d_j,d_j)$（$L$ 型），因此发生由1变为0的指示值分别为 $d_jz_j$ 和 $(1-d_j)z_j$。模2下后一项等于 $d_jz_j+z_j$。由此
\[
 \sum_{j\in J}z_jd_j+\sum_{a\ne0}z_{L(a)}\equiv\frac{p-1}{2}\pmod2.
\]
在未交换两条直线取值时，$\sum_{a\ne0}z_{0,a}=(p-1)/2$；交换 $a=1$ 处的两指标后，该和恰增加1，因为 $z_{0,1}=0,z_{1,1}=1$。故 $\sum_{j\in J}z_jd_j\equiv1\pmod2$，从而 $Z_{0,1}-Z_{0,0}=2$（模4）。由\eqref{eq:Zrec}第一式知 $Z_{1,0}=Z_{0,1}-2=Z_{0,0}$。零指标处的相容性得证。


其次验证长圈上的 $Z$ 值之差。由\eqref{eq:Zrec}第一式，
\[
 \sum_a (Z_{0,a}-Z_{1,a})=2p\equiv2\pmod4.
\]
在 $a=1$ 处，$z_{0,1}=0$、$z_{1,1}=1$，故 $Z_{1,1}-Z_{0,1}$ 为奇数。交换指标只把该处的差变为其相反数，使总差增加 $2(Z_{1,1}-Z_{0,1})\equiv2\pmod4$，故 $\sum_a(Z_{L(a)}-Z_{R(a)})=0$（模4）。零指标处差已经为零，所以条件(c)成立。

\noindent\textbf{第三步：选取 $X_j$，验证全部配对条件。}

由第二步知条件(a)--(c)均成立。现构造 $X_j$ 使式\eqref{eq:Ueq}和式\eqref{eq:Veq}余下的两个等式成立。对公共配对的两个指标，取 $X_{L(0)}=0,X_{R(0)}=2$。由于 $Z_{L(0)}=Z_{R(0)}$，式\eqref{eq:Ueq}、\eqref{eq:Veq}在这一对上成立。对长圈，从 $X_{L(1)}=0$ 开始，沿 $U,V$ 交替递推：在 $U$ 边上使 $X$ 增加2；在 $V$ 边 $R(b)\to L(a')$ 上使 $X$ 增加 $2+Z_{L(a')}-Z_{R(b)}$。一周的总变化为 $4(p-1)+\sum_{a\ne0}(Z_{L(a)}-Z_{R(a)})$。由条件(c)，一周总变化为 $0$（模4），故长圈上的 $X$ 递推闭合。
由条件(a)、(b)，式\eqref{eq:Ueq}、\eqref{eq:Veq}的另外两式也成立。

最后，逆用\eqref{eq:DXZ}取
\[
 C_j=(-1)^\alpha D_j,\qquad B_j=Z_j-\alpha C_j,\qquad A_j=X_j-\alpha C_j
 \quad(\bmod4).
\]
由式\eqref{eq:Zrec}、\eqref{eq:Ueq}和\eqref{eq:Veq}与配对条件的等价性，所构造的 $A_j,B_j,C_j$ 满足全部 $6p$ 个同余式；第一步的 $u_j$ 满足平衡条件。故两个条件同时有解，且所给递推无需搜索同余方程的解。
```

### thm:binarylarge

```latex
\label{thm:binarylarge}
在九个二维子系统上存在 $100$ 个二均匀态，在十一个二维子系统上存在 $416$ 个二均匀态，两组向量分别满足引理~\ref{lem:conditional}（$k=2$）的条件。
\noindent (1) 当系统个数为9时，考虑文献\cite{Rigby19}所研究的100维图码。以下直接以所列邻接向量及补充材料A的整数表进行构造与核验。图的邻接向量按整数表示为
\[
 (6,5,48,72,67,35,387,285,158).
\]
码字集写为 $C=R\cup(R\oplus386)$，其中 $R$ 在补充材料A给出。由补充材料A的50个整数及其平移得到 $|C|=100$。按补充材料A的判据，对全部 $\binom{100}{2}=4950$ 对不同码字作异或运算，均避开单方误差像，故式\eqref{eq:error}成立；对全部 $\binom92=36$ 个二方集合，相应保留子系统与其余子系统之间的邻接子矩阵的秩均为2。上述有限数据及核验方法见补充材料A。由式\eqref{eq:graphcross}及上述图态的秩判据，$\{G_c:c\in C\}$ 为所需的100个向量。

\noindent (2) 当系统个数为11时，考虑同一文献所研究的416维图码，以如下邻接向量和补充材料A的整数表为构造数据：
\[
 (1,1,3,17,9,5,130,66,34,284,2016).
\]
该图对若干二元集合 $T$ 有 $\operatorname{rank}\Gamma_{T^c,T}<2$，因此原图态基不能直接使用。将码字集 $C$ 分成104个互不相交的四元组，每组形如 $\{a,a\oplus u,a\oplus v,a\oplus u\oplus v\}$，其中 $u,v$ 是线性无关的二元向量。补充材料A给出本文所选的104个三元组 $(a,b,c)$，其第四项为 $a\oplus b\oplus c$。依补充材料A的判据核验四元组两两不交，所得的416个码字满足单方误差条件。记 $Z^u=\bigotimes_i Z_i^{u_i}$。在每个四维子空间中取如下四个向量：
\begin{equation}\label{eq:binarychange}
 \ket{\chi_{\epsilon,\eta}}=\tfrac12(I+i(-1)^\epsilon Z^u)(I+i(-1)^\eta Z^v)\ket{G_a},\qquad \epsilon,\eta\in\{0,1\}.
\end{equation}
由于 $Z^u\ket{G_a}=\ket{G_{a\oplus u}}$，以 $Z^{su+tv}\ket{G_a}$（此处二元指数按 $\F_2$ 计算）为基，$(s,t)\in\F_2^2$ 的系数为 $\tfrac12[i(-1)^\epsilon]^s[i(-1)^\eta]^t$。它们是两个矩阵
$2^{-1/2}\begin{pmatrix}1&i\\1&-i\end{pmatrix}$ 的张量积的各行。该二阶矩阵两行正交且范数为1，故四个向量构成该四维空间的正交归一基。由于仍在同一码空间内，式\eqref{eq:cross}保持。

为验证逐态二均匀性，记 $x\in\F_2^{11}$。对 $t=(-1)^\epsilon$ 有
\[
 \frac{1+it(-1)^{u\cdot x}}{\sqrt2}=e^{it\pi/4}(-it)^{(u\cdot x)\bmod2}.
\]
由于二元整数 $y_i=u_i x_i$ 满足 $(\sum_i y_i)\bmod2\equiv\sum_i y_i-2\sum_{i<j}y_i y_j\pmod4$，上式除去整体相位及逐方线性相位后，恰为 $(-1)^{\sum_{i<j}u_i u_j x_i x_j}$。对 $v$ 同理。故式\eqref{eq:binarychange}中的四态均与新图态局部酉等价，新图由原图分别在 $u,v$ 的非零坐标集合内反转所有边得到（同一条边反转两次等于不变）。

对补充材料A的104组参数，逐组检验得到每个新图的55个二方与其余各方的划分的秩均为2。补充材料A给出全部整数参数和可直接核算的判据；这些有限检验以明确给出的整数为对象，并非以随机试验或数值误差作为判据；一般的第一子系统的局部维数范围由引理\ref{lem:conditional}直接推出。故所构造的 $104\cdot4=416$ 个向量逐个为二均匀态，且前述换基保持单方交叉偏迹条件。

由(1)、(2)，两组态分别满足引理\ref{lem:conditional}的全部假设。
```

### prop:twoextend

```latex
\label{prop:twoextend}
设 $\{\phi_e:1\le e\le K\}$ 为 $n$ 个二维方上的向量族，$P$ 为其张成空间的正交投影。若存在两个不同位置 $i,j$，使得
\begin{equation}\label{eq:pairzero}
 PZ_iZ_jP=0,
\end{equation}
则在 $n+2$ 个二维方上存在大小为 $4K$ 的向量族，其张成空间的正交投影 $P'$ 仍满足 $P' Z_iZ_jP'=0$。此扩张可反复应用。
设已知向量族为 $\{\phi_e:1\le e\le K\}$。由假设，任意非恒同单方 Pauli 算子 $E$ 均满足 $PEP=0$，且式\eqref{eq:pairzero}成立。令 $a,b$ 为新增的两个二维方，取
\[
 \ket g=\tfrac12(\ket{00}+\ket{01}+\ket{10}-\ket{11}),\qquad
 \ket{g_{s,t}}=Z_a^sZ_b^t\ket g,\quad s,t\in\F_2.
\]
四个 $g_{s,t}$ 构成标准正交基，且每个单方非恒同 Pauli 算子均将其指标改变为另一个指标，至多附加整体相位。对任意 $1\le e\le K$、$s,t\in\F_2$，定义
\[
 \ket{w_{e,s,t}}=Z_i^sZ_j^t\ket{\phi_e}\otimes\ket{g_{s,t}}.
\]
因 $g_{s,t}$ 正交归一，且固定 $s,t$ 后 $Z_i^sZ_j^t$ 为酉算子，故 $\langle w_{f,s',t'}\mid w_{e,s,t}\rangle=\delta_{ef}\delta_{ss'}\delta_{tt'}$。令 $P'$ 为这 $4K$ 个向量的张成空间的投影。下证该空间满足相应的误差检测条件，并具有由二均匀态组成的标准正交基。

\noindent (1) 首先验证单方误差检测及式\eqref{eq:pairzero}的保持性。
记 $\lambda=(s,t)$，$U_\lambda=Z_i^sZ_j^t$，$\mu=(s',t')$。
若非恒同 Pauli 算子 $E$ 作用于旧方，则
\[
 \langle w_{f,\mu}|E|w_{e,\lambda}\rangle
 =\delta_{\lambda\mu}\langle\phi_f|U_\lambda^\dagger E U_\lambda|\phi_e\rangle=0,
\]
因为同指标时共轭后仍为非恒同单方 Pauli 算子（至多相差符号）。
若 $E$ 作用于新方，则矩阵元为
\[
 \langle\phi_f|Z_i^{s+s'}Z_j^{t+t'}|\phi_e\rangle
 \langle g_\mu|E|g_\lambda\rangle .
\]
当 $\lambda=\mu$ 时，第二因子为零（$g_\lambda$ 单方边缘最大混合）；不同时，第一因子为 $Z_i,Z_j,Z_iZ_j$ 中某一算子的矩阵元，由旧族单方误差检测及式\eqref{eq:pairzero}知为零。故新空间仍具单方误差检测条件。又
\[
 \langle w_{f,\mu}|Z_i Z_j|w_{e,\lambda}\rangle
 =\delta_{\lambda\mu}\langle\phi_f|Z_iZ_j|\phi_e\rangle=0
\]
（$U_\lambda$ 与 $Z_iZ_j$ 对易），所以新投影仍满足式\eqref{eq:pairzero}。

\noindent (2) 其次在 $P'$ 的像空间中构造二均匀正交基。
对每个固定的 $e$ 作酉换基：
\begin{equation}\label{eq:twoextend}
 \ket{\chi_{e,\epsilon,\eta}}=
 \frac{(I+\mathrm{i}(-1)^\epsilon Z_iZ_a)(I+\mathrm{i}(-1)^\eta Z_jZ_b)}{2}
 (\ket{\phi_e}\otimes\ket g),\qquad \epsilon,\eta\in\F_2.
\end{equation}
将式\eqref{eq:twoextend}按 $w_{e,s,t}$ 展开，其系数为 $\tfrac12[i(-1)^\epsilon]^s[i(-1)^\eta]^t$。固定 $e$ 时，系数矩阵为下列矩阵的二重张量积：
\[
2^{-1/2}\begin{pmatrix}1&i\\1&-i\end{pmatrix}.
\]
故系数矩阵为酉矩阵。不同 $e$ 对应的四维空间相互正交，因而所构造的 $4K$ 个向量仍为 $P'$ 的像空间的一组标准正交基。

记 $W=\mathrm{CZ}_{i,a}\mathrm{CZ}_{j,b}$，其中 $\mathrm{CZ}$ 为受控相位 $\operatorname{diag}(1,1,1,-1)$。由于
\[
 \frac{I+\mathrm{i}t Z\otimes Z}{\sqrt2}
 =e^{\mathrm{i}t\pi/4}\bigl(\operatorname{diag}(1,-\mathrm{i}t)\bigr)^{\otimes2}\mathrm{CZ},\quad t=\pm1,
\]
每个 $\chi_{e,\epsilon,\eta}$ 均与 $W(\phi_e\otimes g)$ 局部酉等价。欲证后者为二均匀态，只需证明所有重量为1或2的非恒同 Pauli 算子的期望为0，因为任意二方上的 Pauli 算子组成矩阵空间的一组正交基。由受控相位门的共轭规则，每个 $X$ 或 $Y$ 在相邻位置附加 $Z$，而 $Z$ 不变。任取这样的 Pauli 算子 $E$，在 $\phi_e\otimes g$ 上考察 $W^\dagger E W$，其期望为旧方因子与新方因子的期望的乘积（至多相差整体符号）。分三种情形。

\noindent 情形1. 若 $E$ 仅作用于旧方，则共轭后旧方因子为原算子，仍非恒同且重量不超过2，由 $\phi_e$ 的二均匀性其期望为0。

\noindent 情形2. 若 $E$ 仅作用于新方，且至少一个因子为 $X$ 或 $Y$，则共轭后旧方因子为 $Z_i,Z_j,Z_iZ_j$ 中的一个，由 $\phi_e$ 的二均匀性其期望为0。若 $E$ 的非恒同因子均为 $Z$，则共轭不改变 $E$。因 $g$ 的四个计算基系数模相等，任意非恒同纯 $Z$ 算子的期望为0。

\noindent 情形3. 若 $E$ 分别作用于一个旧方 $k$ 和一个新方 $c$，设与 $c$ 相连的旧方为 $k_c$（$k_a=i,k_b=j$）。共轭后旧方因子为原 Pauli 算子乘 $Z_{k_c}$（原新方为 $X$ 或 $Y$ 时）或保持不变（原新方为 $Z$ 时），因而重量不超过二。若非恒同，其在 $\phi_e$ 上的期望为零；若恒同，则只能是 $k=k_c$、原旧方为 $Z$、原新方为 $X$ 或 $Y$，此时旧方的 $Z$ 不会附加任何新方算子，故新方因子仍为原 $X$ 或 $Y$。它在 $g$ 上的期望也为零。故全部重量一、二的非恒同 Pauli 期望均为零。

由(2)，所构造的 $4K$ 个态均二均匀且正交归一。由(1)及换基不改变张成空间，它们满足单方交叉偏迹条件，且 $P' Z_iZ_jP'=0$。因此可反复应用此构造。
```

### lem:gram

```latex
\label{lem:gram}
设 $H\le(F,+)$，$\iota:A\to H$ 为加法同构。对每个 $(\gamma,b)$，其中 $b$ 为 $F/H$ 的陪集代表，选一组等模单位向量 $w_e$，标号 $e=(\gamma,b,\ell)$。
在同一 $(\gamma,b)$ 内，要求 $w_e=W_\ell w$，其中 $w$ 固定且等模，$W_\ell=\bigotimes_i Z_{\lambda_{\ell,i}}X_{a_{\ell,i}}$，并且对每个 $i$，映射 $\ell\mapsto(a_{\ell,i},\lambda_{\ell,i})$ 单射。这里 $X_a|v\rangle=|v+a\rangle$，$Z_\lambda|v\rangle=\lambda(v)|v\rangle$。令 $a_\ell=(a_{\ell,i})_i$，共选 $m$ 个标号。
构造
\begin{equation}\label{eq:ind-state}
 \Psi=\frac1{\sqrt m}\sum_e\sum_{v\in A}(w_e)_v
  \ket e\,g_{\gamma,b+\iota(v-a_\ell)}\ket v ,
\end{equation}
其中求和的 $e$ 遍历选定标号，$v$ 遍历 $A$。
令 $G_\gamma=\sum_{e:\gamma(e)=\gamma}\proj{w_e}$。若对任意 $|T|=k$ 和任意 $v\ne v'$、$v_i=v_i'$（$i\notin J(T)$），有
\begin{equation}\label{eq:gramcriterion}
 \sum_\gamma (G_\gamma)_{vv'} K_{\gamma,T}(\iota(v-v'))=0,
\end{equation}
则上述向量为 $k$ 均匀态，因而存在所需 QMOA。
对每个 $e=(\gamma,b,\ell)$，令
\[
 \phi_e=\sum_{v\in A}(w_e)_v\ket e
 g_{\gamma,b+\iota(v-a_\ell)}\ket v .
\]
由 $\sum_v|(w_e)_v|^2=1$，有 $\|\phi_e\|=1$。式~\eqref{eq:ind-state} 即 $m^{-1/2}\sum_e\phi_e$。

任取 $k$ 个合并后的子系统构成 $S$。以下以 $T$ 表示 $S$ 中所含的原 $Q$ 维因子，令 $J=\{i:Y_i\in T\}$，$s_J=\prod_{i\in J}s_i$，并记
$T_{ee'}=\Tr_{S^c}(\dy{\phi_e}{\phi_{e'}})$。

\noindent\textbf{情形1.} 若保留第一子系统，则 $|T|=k-1$。令 $e'=(\gamma',b',\ell')$。由引理~\ref{lem:cauchy}，
\begin{align*}
 T_{ee'}={\delta_{\gamma,\gamma'}\delta_{b,b'}\over Q^{k-1}}
 \dy{e}{e'}\otimes I_{Q^{k-1}}
 \otimes\sum_{\substack{v_{J^c}=v'_{J^c}\\
                         v-a_\ell=v'-a_{\ell'}}}
 (w_e)_v\overline{(w_{e'})_{v'}}\dy{v_J}{v'_J}.
\end{align*}
上式各项满足：若 $i\notin J$，则 $a_{\ell,i}=a_{\ell',i}$。若 $\ell\ne\ell'$，取 $i\notin J$，由 Weyl 指标单射，$\lambda_{\ell,i}\ne\lambda_{\ell',i}$。固定其余坐标，对 $v_i\in A_i$ 求和：
\[
 \sum_{v_i\in A_i}(w_e)_v\overline{(w_{e'})_{v'}}
 =\frac{\eta}{M}\sum_{v_i\in A_i}
 \lambda_{\ell,i}(v_i)\overline{\lambda_{\ell',i}(v_i)}=0,
\]
其中 $|\eta|=1$ 不依赖于 $v_i$。若 $\ell=\ell'$，则 $v=v'$，且 $|(w_e)_v|^2=1/M$。因而
\begin{align*}
 T_{ee'}&=\delta_{ee'}\proj{e}\otimes\frac{I_{Q^{k-1}}}{Q^{k-1}}
 \otimes\frac1M\sum_{v\in A}\proj{v_J}\\
 &=\delta_{ee'}\proj{e}\otimes\frac{I_{Q^{k-1}}\otimes I_{s_J}}{Q^{k-1}s_J},\\
 d_S\sum_{e,e'}T_{ee'}&=mI_S.
\end{align*}

\noindent\textbf{情形2.} 若迹去第一子系统，则 $|T|=k$ 且 $T_{ee'}=0$ 对 $e\ne e'$ 成立。固定 $v,v'$，$v_{J^c}=v'_{J^c}$，由同组偏迹仅依赖组内标号之差，
\begin{equation}\label{eq:ind-gram}
 \frac1m\sum_\gamma (G_\gamma)_{vv'}K_{\gamma,T}(\iota(v-v'))
\end{equation}
为 $m^{-1}\sum_e T_{ee}$ 中对应于 $\dy{v_J}{v'_J}$ 的一项矩阵系数。对 $v\ne v'$，由式~\eqref{eq:gramcriterion} 此项为零；对 $v=v'$，由 $K_{\gamma,T}(0)=I_{Q^k}/Q^k$ 以及 $\sum_\gamma (G_\gamma)_{vv}=m/M$，它等于 $I_{Q^k}/(MQ^k)$。
所以
\begin{align*}
 \sum_{e,e'}T_{ee'}&=\frac{m}{MQ^k} I_{Q^k}\otimes\sum_{v\in A}\proj{v_J}
 =\frac{m}{Q^k s_J}I_S,\\
 d_S\sum_{e,e'}T_{ee'}&=mI_S.
\end{align*}
由定义，$\{\phi_e\}$ 为 $m$ 行 QMOA；其归一化和为所需的 $k$ 均匀态。
```

### lem:tracephase

```latex
\label{lem:tracephase}
对每个素因子 $p\mid M$，设其中一个有限域为 $\F_{p^{e_p}}$，$d_p=\lceil\log_p(2k)\rceil\le e_p$，并取一个次数为 $e_p$ 的生成元 $\xi_p$。记 $W_p=\langle 1,\xi_p,\ldots,\xi_p^{d_p-1}\rangle_{\F_p}$，在 $W_p$ 中选择 $2k$ 个求值点。若 $H_p$ 为前 $h_p$ 个幂的张成（$1\le h_p\le e_p$），令 $U_p=(\langle H_pW_p\rangle)^\perp$，正交补按域迹配对取。在其余域中令 $H_p=0$、$U_p$ 为整个域。以 $H$、$U$ 表示相应直积。则
\[
 |U_p|\ge p^{e_p-h_p-d_p+1},\qquad
 K_{\gamma,T}(\delta)=K_{\gamma',T}(\delta)
 \quad(\gamma-\gamma'\in U,\ \delta\in H).
\]
更一般地，只要指标差与 $\delta W_p$ 迹正交，各域的同组交叉偏迹就相等。
由式~\eqref{eq:k-move}，某个矩阵元若非零，则 $\sum_{j\in J}\Delta y_j$ 等于 $-\delta$ 与求值点之和差的乘积，后者属于 $W_p$。将指标从 $\gamma'$ 改为 $\gamma$ 只乘上特征标
$\chi((\gamma-\gamma')\sum_{j\in J}\Delta y_j)$。
矩阵元的零点条件与指标无关。若指标差与 $\delta W_p$ 的迹配对为零，则上述单位根的值为1，故整个交叉偏迹相等。逐域取张量即得直积结论。
由于 $H_pW_p$ 的张成由次数至多 $h_p+d_p-2$ 的幂生成，其维数至多 $h_p+d_p-1$，域迹配对非退化，故得所列基数界。
```

### lem:matching

```latex
\label{lem:matching}
设 $X$ 是 $M$ 阶 Hermitian 矩阵，对角元为零。若其非零元所对应的无向边可分成至多 $d$ 组匹配，且 $|X_{vv'}|\le2b$，其中 $b,d$ 为正整数，则存在 $2dbM$ 个等模单位向量，其投影和为
\[
 2db I_M+X .
\]
先证 $d=b=1$。将 $X$ 记为 $\mathcal R'$。若 $\mathcal R'$ 的边是一组匹配且 $|\mathcal R'_{vv'}|\le2$，给每条边的两个端点分配相同的 $M$ 阶 Fourier 列。不同边及孤立点分配不同的列。取两份这样的矩阵，并在每一份中对各顶点所对应的列位置独立乘相位（即使两位置取自同一 Fourier 列，仍允许相位不同）。两份中同一边的相位比可选为两个和为 $\mathcal R'_{vv'}$ 的单位复数。具体地，令 $F_{jt}=\omega_M^{jt}$，为每个顶点 $v$ 指定列号 $t(v)$，仅同一条边的两个端点取相同列号；令两份矩阵的行向量为
\[
 (w_j^{(b)})_v=M^{-1/2}\eta_v^{(b)}F_{j,t(v)},
 \qquad j=0,\ldots,M-1,\quad b=1,2 ,
\]
其中 $|\eta_v^{(b)}|=1$。由单位根求和公式得
\[
 \left(\sum_j\proj{w_j^{(b)}}\right)_{vv'}
 =\eta_v^{(b)}\overline{\eta_{v'}^{(b)}}\,1_{t(v)=t(v')}.
\]
对每条边独立选择两份相位比，其和等于 $\mathcal R'_{vv'}$（任一模不超过 $2$ 的复数是两个单位复数之和）。因各边互不相交，这些选择互不冲突。由此得到 $2M$ 个等模单位向量，投影和恰为 $2I_M+\mathcal R'$。若边为空，两份取标准 Fourier 便给出 $2I_M$。
一般地，将 $X$ 按匹配分解为 $X=X_1+\cdots+X_d$（允许空匹配）。由于 $|(X_i)_{vv'}|/b\le2$，由已证情形，对每个 $X_i/b$ 取 $2M$ 个等模单位向量的投影和 $2I_M+X_i/b$，并重复 $b$ 次。故所取 $2dbM$ 个投影的和为
\[
 \sum_{i=1}^d b(2I_M+X_i/b)=2dbI_M+X.
\]
结论成立。
```

### lem:phaseplane

```latex
\label{lem:phaseplane}
设 $k\ge3$，$K$ 为有限域。给定 $\lambda=(\lambda_1,\ldots,\lambda_k)\in K^k$，可取一个二维线性子空间 $E\subset K^k$ 和线性映射 $B:E\to K^k$，使 $B$ 单射、$\lambda^{\mathsf T}B=0$。此外，若 $(La)_i=\sum_{j\ne i}a_j$，则对每个 $i$，映射 $a\mapsto(a_i,(B+L)a|_i)$ 是 $E\to K^2$ 的同构。
以行向量 $b_i,c_i\in K^2$ 参数化 $a_i=b_i x$、$(Ba)_i=c_i x$。令 $S=\sum_i b_i$。所需条件是两组行均张成二维，且
\[
 b_i\ne0,\quad c_i\notin -S+K b_i,\quad \sum_i\lambda_i c_i=0 .
\]
若 $K$ 的阶为奇数，取 $b_i$ 的前三行为 $e,f$ 中的 $e,e,f$；当 $k$ 偶时加一个 $f$。其余成对加 $e,-e$，因而 $S=(2,1)$ 或 $(2,2)$，不平行于 $e,f$。令 $c_i=0$（$i>3$）。前三个 $\lambda_i$ 至多一个非零时，把非零系数所对应的 $c_i$ 设为零；在两个零系数位置选独立的允许行。这里任一所排除的仿射直线不含零，若先选一个非零允许向量，其张成的直线与另一禁线的并集至多含 $2|K|$ 个点，仍有可选的独立向量（$|K|\ge3$）。
若恰两个非零，设下标为 $i,j$，要求 $c_j=-(\lambda_i/\lambda_j)c_i$。选择 $c_i$ 时至多禁止两条不含零的仿射直线及零点，共至多 $2|K|+1<|K|^2$ 个点。再从第三位置的禁线及 $Kc_i$ 的并集之外选择 $c_h$。于是两行独立且方程成立。若三个均非零，取 $c_1=x_1e,c_2=x_2f$，让 $c_3$ 由方程确定。$x_1,x_2$ 均非零，$c_1$ 自动允许，$c_2$ 的限制至多排除一个 $x_2$；$c_3$ 的第一坐标至多再排除一个 $x_1$。因 $|K|\ge3$，可完成选择。

若 $|K|$ 为偶数且至少四，奇数 $k$ 以 $e,f,\alpha e+\beta f$ 开头，取互异 $\alpha,\beta\notin\{0,1\}$；偶数 $k$ 以 $e,\alpha e,f,\alpha f$ 开头。余下位置每两个均取 $e,e$；在特征二中这些行的和为零，故不改变 $S$。奇数情形 $S=(1+\alpha,1+\beta)$，其两坐标均非零，且因 $\alpha\ne\beta$ 而不平行于 $\alpha e+\beta f$；偶数情形 $S=(1+\alpha,1+\alpha)$，也不平行于 $e,f$。因此 $S$ 不在任一 $Kb_i$ 中，包括所有新增行。在前三个位置取方程 $\sum_i\lambda_i c_i=0$ 的两个独立解作为两列，其余行零。右乘一个均匀的 $\mathrm{GL}(2,K)$ 元素，任一非零行均匀遍历所有非零行。落入其所排除的直线的概率至多为 $|K|/(|K|^2-1)$。至多三行需检查，故存在一个允许的右乘矩阵。

在 $\F_2$ 上，令 $g=e+f$。把非零系数置于最前，三行或四行的低维情形如下，表中 $w$ 为非零系数个数。
\[
\begin{array}{c|c|c|c}
 k&w&(b_i)&(c_i)\\\hline
 3&1&(e,e,f)&(0,e,g)\\
 3&2&(e,e,f)&(e,e,g)\\
 3&3&(e,f,g)&(f,g,e)\\
 4&1&(e,e,e,f)&(0,e,0,f)\\
 4&2,3&(e,e,e,f)&(e,e,0,f)\\
 4&4&(e,e,f,f)&(f,f,e,e)
\end{array}
\]
表中 $b_i$ 与 $c_i$ 各自均含有两个不同的非零行，故两组行的秩均为二。对表中六种情形，$S$ 依次为 $f,f,0,g,g,0$，而 $c_i+S$ 的各行依次为
\[
 (f,g,e),\ (g,g,e),\ (f,g,e),\
 (g,f,g,e),\ (f,f,g,e),\ (f,f,e,e).
\]
将其与对应的 $(b_i)$ 比较，可见每个 $c_i+S$ 都非零且不等于 $b_i$，即不属于 $\F_2 b_i$。此外，前 $w$ 行 $c_i$ 之和均为零（$w=2,3$ 的四行情形分别为 $e+e$、$e+e+0$）。故表中各构造均满足所列三个条件。若 $\lambda=0$，可先对任意非零系数向量进行构造，所得 $B$ 也满足 $\lambda^{\mathsf T}B=0$。对较大 $k$，先选与 $k$ 同奇偶的行数，使剩下的非零系数与零系数位置数均为偶数。奇数 $k$ 时，按非零数及零数的奇偶，可保留 $(1,2),(2,1),(3,0)$。偶数 $k$ 时可保留 $(1,3),(3,1),(2,2),(4,0)$。每次从低维情形中任选一对行 $(b_i,c_i)$，将其复制两次，置于两个非零系数位置或两个零系数位置。因为在 $\F_2$ 上两次相同的行相加为零，$S$ 与 $\sum_i\lambda_i c_i$ 均不改变；新增的行仍满足行向量的线性条件，而原有两组行的秩仍为二。故得到任意所需长度。
```

### lem:lowbatch

```latex
\label{lem:lowbatch}
沿用式~\eqref{eq:ind-state} 的构造，设 $s\mid s_i$ 对所有 $i$ 成立，$(M/s)^2\mid Q$，且 $Q$ 的每个极大素数幂因子均不小于 $2k$。
记 $D_p=v_p(M)$、$a_p=v_p(s)$，在 $\F_{p^{v_p(Q)}}$ 中任选一个 $D_p$ 维的 $\F_p$ 子空间 $H_p$，令 $H=\prod_{p\mid M}H_p$（其余域分量取零），并选各素数分量上的线性同构 $\iota:A\to H$。在固定指标 $\gamma$ 下，将 $M/s^2$ 个互异的 $H$ 陪集所对应的块称为一个向量组。
存在一组固定的等模正交基 $(\psi_z)_{z\in A}$，令 $P_z=\proj{\psi_z}$，则：
\begin{enumerate}[label=(\roman*)]
\item 每个向量组含 $M$ 个第一列符号，可使相应投影和等于 $I_M=\sum_zP_z$；
\item 对任意非空素数集 $J\subseteq\{p:p\mid M\}$、非零方向 $n_p\in A_p$ 及模一函数 $f_p:\F_p\to\C$，可使一个向量组的投影和为
\[
 \sum_{z\in A}\prod_{p\in J}p|\widehat f_p(\langle n_p,z_p\rangle_p)|^2 P_z,
 \qquad
 \widehat f_p(t)=p^{-1}\sum_{j\in\F_p} f_p(j)\omega_p^{-tj}.
\]
\end{enumerate}
两种构造均满足式~\eqref{eq:ind-state} 中的逐坐标 Weyl 指标单射条件。
\noindent\textbf{情形1. 投影算子之和为单位矩阵。}
使用题设的同构 $\iota:A\to H$。在 $A_p$ 上取非退化的 $\F_p$ 配对，在共同分量上用 $\F_{p^{a_p}}/\F_p$ 的迹配对，其他分量用标准点积。记 $\chi(z,x)=\prod_p\omega_p^{\langle z_p,x_p\rangle_p}$，其中 $\langle\cdot,\cdot\rangle_p$ 为上述配对。由单位根求和公式，$\sum_{z\in A}\chi(z,x)=M\delta_{x,0}$。在共同分量取二次型确定的相位
\[
 c(x)=\prod_{p:a_p>0}\omega_p^{\Tr_{\F_{p^{a_p}}/\F_p}(\sum_{i<j}x_{i,p}^0 x_{j,p}^0)}.
\]
记 $\psi_z=M^{-1/2}\sum_x c(x)\chi(z,x)|x\rangle$、$P_z=\proj{\psi_z}$，并定义 $D_a=\sum_z\chi(-a,z)P_z$。由单位根求和公式得
\begin{equation}\label{eq:density}
 (D_a)_{xx'}=c(x)\overline{c(x')}\,1_{x-x'=a},
 \qquad
 P_z=\frac1M\sum_a\chi(a,z)D_a .
\end{equation}
对 $a_p=v_p(s)>0$ 的素数分量，在共同域的 $k$ 个坐标上取二维线性子空间 $E_p$；没有共同分量的层令 $E_p=\{0\}$，不引入阶为一的有限域。以下二维映射只在非零共同分量上定义，并在其他坐标上延拓为零。在块内对所有 $a\in\prod E_p$ 施加
$W_a|x\rangle=\chi(Ca,x+a)|x+a\rangle$，
使每一共同坐标上的平移参数映射 $a|_p\mapsto(a_{i,p},(Ca)_{i,p})$ 为同构。于是块内有 $s^2$ 个编号，且到每个 $A_i$ 上的 Weyl 指标的映射都是单射。对 $k\ge3$，取引理~\ref{lem:phaseplane} 中的 $C=B+L$。这里的极化公式可直接核对：在共同分量记二次型为 $q_0(x)=\sum_{i<j}x_ix_j$，则 $q_0(x-a)=q_0(x)+q_0(a)-\sum_i(La)_ix_i$。在 $W_a\psi_z$ 的第 $x$ 个坐标，$c(x-a)\chi(z,x-a)\chi(Ca,x)$ 因而等于 $c(x)\chi(z+(C-L)a,x)$ 乘以与 $x$ 无关的相位。于是 $W_a\psi_z$ 是 $\psi_{z+Ba}$ 的单位相位倍数，在特征二时同样成立。当 $k=2$ 时，取共同坐标的整个二维线性子空间。在情形1 中取 $B=I$，此时 $C=I+L$，每一坐标与其 $C$ 像共同确定原来的两个坐标；在下面的情形2 中取 $B=0$，此时 $C=L$，同样满足该同构条件。特别地，情形1 所取的 $B$ 为单射。

保持式~\eqref{eq:ind-state} 不变，只把施加 Weyl 变换前的向量和 $W_a$ 换成上述取法。单方编号单射仍保证含第一子系统的边缘最大混合。一个向量组由 $M/s^2$ 个块组成，共有 $M$ 个第一子系统编号。此处各非零共同分量上的 $B$ 都是单射。令 $\mathcal B=\prod_p B(E_p)$，取 $A/\mathcal B$ 的一组陪集代表 $\mathcal Z$。在 $M/s^2$ 个块中分别选取 $\psi_z$，$z\in\mathcal Z$，为施加 Weyl 变换前的向量。由前面所得 Weyl 变换公式，
\[
 \sum_{z\in\mathcal Z}\sum_{a\in\prod_p E_p}
 \proj{W_a\psi_z}=\sum_{z\in\mathcal Z}\sum_{u\in\mathcal B}P_{z+u}
 =\sum_{x\in A}P_x=I_M.
\]
最后一个等式是因为 $\psi_z$ 构成正交基，且每个 $x\in A$ 恰有一种分解 $x=z+u$。因为 $k\ge2$ 且 $s\mid s_i$，有 $s^2\mid M$。又由 $v_p(Q)\ge2(D_p-a_p)$，得 $M^2/s^2\mid Q$。故每个 $\gamma$ 的 $Q/M$ 个 $H$ 陪集恰分为
\[
 L_{\rm batch}=\frac{Qs^2}{M^2}\in\Z,\quad L_{\rm batch}\ge1
\]
个向量组；全体组有 $Q L_{\rm batch}$ 个向量组，总编号数为 $MQ L_{\rm batch}=Q^2s^2/M$。

\noindent\textbf{情形2：按给定系数构造的投影算子之和。}
选非空素数集 $J$，并对 $p\in J$ 取非零方向 $n_p\in A_p$，令 $L_0=\prod_{p\in J}\F_pn_p$（其他分量为零）。记 $\lambda_p(z)=\langle n_p,z_p\rangle_p$。给定每个 $p\in J$ 上的等模函数 $f_p:\F_p\to\C$，$|f_p|=1$，令
\[
 \rho_p(\tau)=p|\widehat f_p(\tau)|^2,\qquad
 \widehat f_p(\tau)=p^{-1}\sum_{j\in\F_p} f_p(j)\omega_p^{-\tau j}.
\]
一个向量组可以给出如下 $\C^A$ 上的投影和：
\begin{equation}\label{eq:spectralbatch}
 \sum_z\prod_{p\in J}\rho_p(\lambda_p(z))P_z .
\end{equation}
当 $k\ge3$ 时，对 $a_p>0$ 应用引理~\ref{lem:phaseplane} 选取 $B$。若 $p\in J$，在共同分量上将 $\lambda_p$ 写成 $\Tr(\sum_i n^0_{i,p}z^0_{i,p})$，令 $\sum_i n^0_{i,p}(Ba)_i=0$。若该泛函在共同分量上恒为零，或 $p\notin J$，只需满足引理中的单射和线性同构条件。若 $a_p=0$，令 $B(E_p)=\{0\}$。于是
\[
 U=\prod_p B(E_p)\subseteq V=\bigcap_{p\in J}\ker\lambda_p,
 \qquad |U|=s^2,\quad |V|=M/P_J,\quad P_J=\prod_{p\in J}p.
\]
取 $V/U$ 的陪集代表集 $Z$，并对每个 $p\in J$ 取 $\eta_p\in A_p$ 使 $\lambda_p(\eta_p)=1$。对 $z_0\in Z$ 及 $v=(v_p)_{p\in J}$，定义
\[
 \varphi_{z_0,v}=\sum_{\tau\in\prod_{p\in J}\F_p}
 \left(\prod_{p\in J}\widehat f_p(\tau_p)\omega_p^{\tau_pv_p}\right)
 \psi_{z_0+\sum_{p\in J}\tau_p\eta_p}.
\]
由 Fourier 反演公式，每一计算基系数为 $M^{-1/2}c(x)\chi(z_0,x)\prod_{p\in J} f_p(v_p+\langle\eta_p,x_p\rangle_p)$，故其模均为 $M^{-1/2}$。酉算子 $W_a$ 作用后，将 $z_0$ 替换为 $z_0+Ba$，且叠加项仅多出模为一的相位。直接对 $v$ 求和，利用 $\sum_{v_p}\omega_p^{(\tau_p-\tau_p')v_p}=p\delta_{\tau_p,\tau_p'}$，得到
\[
 \sum_v\proj{W_a\varphi_{z_0,v}}
 =\sum_\tau\left(\prod_{p\in J}p|\widehat f_p(\tau_p)|^2\right)
 P_{z_0+\sum_{p\in J}\tau_p\eta_p+Ba}.
\]
对 $a\in\prod_p E_p$ 及 $z_0\in Z$ 求和，每个 $z\in A$ 恰出现一次，且相应的 $\tau_p=\lambda_p(z)$。故所得投影算子之和为式~\eqref{eq:spectralbatch}。所选向量数为 $|Z|P_J=M/s^2$，所构造的向量总数为 $|Z|P_Js^2=M$。

当 $k=2$ 时取 $B=0$，即 $C=L$。为说明投影算子之和，逐层选 $E_p^\perp$ 的 $\F_p$ 线性补空间 $V_p$（$a_p>0$）。其维数为 $2a_p$，且 $V_p$ 与 $E_p$ 的迹配对非退化。如果 $p\in J$，可以使 $\lambda_p|_{V_p}\ne0$：若原补空间上恒零，则在某一基向量上加一个属于 $E_p^\perp$ 且 $\lambda_p$ 非零的向量，仍为补空间。再取基 $v_1,\ldots,v_{2a_p}$，其中 $\lambda_p(v_1)=1$，余下基向量均在核内。
对 $a_p=0$ 的相应分量选一条 $\lambda_p$ 非零的直线 $V_p$ 并同样归一化其生成元；其他层取零空间。

在 $V=\prod V_p$ 的每个陪集 $z_0+V$ 内，规定 Fourier 系数为一维系数的乘积。对所选方向 $v_1$ 的系数取
$\widehat f_p(t+\lambda_p(z_0))$，从而其模平方等于 $\rho_p(\lambda_p(z_0+tv_1))/p$；对其他基方向取模为 $p^{-1/2}$ 的 Fourier 系数，具体可从一维模一函数 $h_p(t)$ 得到：
\[
 h_2(0)=1,\quad h_2(1)=i;\qquad
 h_p(t)=\omega_p^{t^2}\quad(p\text{ 为奇素数}).
\]
令 $\widehat h_p(u)=p^{-1}\sum_t h_p(t)\omega_p^{-ut}$。当 $p=2$ 时直接有 $|\widehat h_p(u)|=p^{-1/2}$；当 $p$ 为奇素数时，
\[
 \begin{aligned}
 p^2|\widehat h_p(u)|^2
 &=\sum_{t,t'}\omega_p^{t^2-t'^2-u(t-t')}\\
 &=\sum_{d\in\F_p}\omega_p^{d^2-ud}
       \sum_{t'\in\F_p}\omega_p^{2dt'}=p.
 \end{aligned}
\]
故两种情形均满足所需条件，并且逆 Fourier 变换的各值模为一。这样的系数在每一方向的逆 Fourier 变换均为模一函数，所以叠加 $\psi_{z_0+v}$ 得到等模单位向量。
在 $a_p>0$ 时，$W_a\psi_z$ 为 $\psi_z$ 的相位倍数，不同 $z,z'$ 的相位比为 $\chi(z'-z,a)$（只差与 $z$ 无关的共同相位）。因 $V_p\cap E_p^\perp=\{0\}$，在该层对 $a\in E_p$ 求和，所有 $z_p\ne z'_p$ 的项精确消失。对于 $a_p=0$ 的相应分量，在 Fourier 系数上另外乘 $\omega_p^{tv}$ 并让 $v$ 取遍 $\F_p$，同样由单位根求和公式消去交叉项。
设 $J_0=\{p\in J:a_p=0\}$，则 $|V|=s^2\prod_{p\in J_0}p$。每个陪集共选取 $\prod_{p\in J_0}p$ 个施加 Weyl 变换前的向量，所选向量总数为 $M/s^2$。对每个 $z$，求和后的系数等于
\[
 s^2\prod_{p\in J_0}p\,
 \frac{1}{|V|}\prod_{p\in J}\rho_p(\lambda_p(z))
 =\prod_{p\in J}\rho_p(\lambda_p(z)).
\]
故确得式~\eqref{eq:spectralbatch}，包括 $k=2$ 及无共同分量的素数分量。
```

## 标签上下文
### lem:conditional

```latex
 d_T^2\le D\qquad(|T|=k).
\]
上述不等式仅为存在性的必要条件；其充分性须另行证明。

\begin{lemma}\label{lem:conditional}
设 $g_1,\ldots,g_m$ 为 $n$ 个其余子系统上的单位向量。若各 $g_j$ 均为 $k$ 均匀态，且
\[
 (\dy{g_j}{g_l})_T=\delta_{jl}I_T/d_T
 \qquad (|T|\le k-1),
\]
则 $\Psi=m^{-1/2}\sum_j\ket{j}g_j$ 在 $n+1$ 方上为 $k$ 均匀态。若各 $g_j$ 在同一乘积基下等模，则 $\Psi$ 也等模。
```

### lem:mds

```latex
\]
则称这些向量满足引理~\ref{lem:conditional}的条件。该等式取迹还给出 $\langle g_l|g_j\rangle=\delta_{jl}$。下文强度为2部分所称向量族，均指满足上述两个条件的向量，除非另有说明。

\section{利用线性码构造 QMOA}
\begin{lemma}\label{lem:mds}
设 $Q$ 为素数幂，$P_1,\ldots,P_n\in\F_Q[X]$ 为两两互素的首一多项式，$\deg P_i=e_i\ge1$，记 $L=\sum_i e_i$。设 $0\le t\le s$、$1\le s$、$2s\le L$。在 $\bigotimes_{i=1}^n\C^{Q^{e_i}}$ 上存在 $Q^{L-2t}$ 个单位向量，满足下列条件。
\begin{enumerate}[label=(\roman*)]
 \item 若 $\sum_{i\in T}e_i\le s$，则每个向量在 $T$ 上的约化态为最大混合态。
 \item 若 $\sum_{i\in T}e_i\le t$，则任意两个不同向量在 $T$ 上的交叉偏迹为零。
 \item 各向量在同一乘积基下的全部系数等模。
\end{enumerate}
```

### th:mds

```latex
最后，在 $A$ 的生成矩阵中取 $s$ 个线性无关的标量坐标作为信息坐标。每个 $a+A$ 在给定信息坐标后恰有一个向量。在其余 $L-s$ 个标量坐标上作归一化 Fourier 变换，则每个新系数的模均为 $Q^{-s/2}Q^{-(L-s)/2}=Q^{-L/2}$。这些变换均在各原物理方内部进行，故偏迹矩阵只作局部酉共轭，不改变上述两种情形的结论。由此得到满足 (i)--(iii) 的全部向量。
\end{proof}

\Needspace{8\baselineskip}
\begin{theorem}\label{th:mds}
设 $R,k,n$ 为正整数，$k\ge2$，$n\ge2k$。设
$d_i=\prod_{\lambda}Q_\lambda^{e_{\lambda i}}\ge2$，$1\le i\le n$，
其中 $Q_\lambda$ 为素数幂，$e_{\lambda i}$ 为非负整数。略去全零的层，并记
\[
 L_\lambda=\sum_i e_{\lambda i},\qquad
 s_\lambda=\sum_{j=1}^{k}e_{\lambda,(j)},\qquad
```

### th:herm

```latex
\end{align*}
逐个代入 $0,1,2$ 可验证这些多项式均无根，故它们不可约且两两互素。此时 $(L,s,t)=(18,9,6)$，任意两个 $27$ 维方达到 $t$。第一子系统的局部维数满足 $2\le m\le729$。

\section{利用均匀态构造 QMOA}
\begin{theorem}\label{th:herm}
设 $R,k,q$ 为正整数，$k\ge2$，$q\ge2$。将 $q$ 分解为极大素数幂的乘积 $q=\prod_\lambda q_\lambda$。若对每个 $q_\lambda$，下列两个条件至少有一个成立：
\[
 q_\lambda\ge2k-1;\qquad
 q_\lambda\text{ 为奇数且 }k\le q_\lambda-1.
\]
则对整数 $m\ge2$，
```

### lem:cauchy

```latex




\begin{lemma}\label{lem:cauchy}
设 $Q$ 为素数幂，$k\ge2$、$\nu\ge0$ 为整数，且 $2k+\nu\le Q$。在 $2k+\nu$ 个 $Q$ 维因子上有一族等模 $k$ 均匀向量 $g_{\gamma,h}$。若 $\nu=0$，$\gamma,h$ 各遍历 $\F_Q$。若 $\nu>0$，$\gamma$ 遍历 $\F_Q^2$，$h$ 遍历 $\F_Q^\nu$。指标不同的向量在任意至多 $k-1$ 方上的交叉偏迹为零。固定 $\gamma$ 时，在至多 $k$ 方上的交叉偏迹仅依赖于 $h-h'$。当 $\nu>0$ 时，同一组内不同 $h$ 的交叉偏迹在至多 $k$ 方上均为零。
\end{lemma}
\begin{proof}
固定 $2k+\nu$ 个互异域元素 $a_1,\ldots,a_k,b_1,\ldots,b_{k+\nu}$，令 $C_{ij}=(a_i-b_j)^{-1}$。对特征为 $p$ 的 $\F_Q$，固定非平凡加法特征标 $\chi(z)=\omega_p^{\Tr_{\F_Q/\F_p}(z)}$。对 $\alpha\in\F_Q$、次数至多 $\nu$ 的多项式 $f$，取
\begin{equation}\label{eq:cauchy}
 g_{\alpha,f}=Q^{-(2k+\nu)/2}\sum_{x,y}
```

### eq:cauchy

```latex
设 $Q$ 为素数幂，$k\ge2$、$\nu\ge0$ 为整数，且 $2k+\nu\le Q$。在 $2k+\nu$ 个 $Q$ 维因子上有一族等模 $k$ 均匀向量 $g_{\gamma,h}$。若 $\nu=0$，$\gamma,h$ 各遍历 $\F_Q$。若 $\nu>0$，$\gamma$ 遍历 $\F_Q^2$，$h$ 遍历 $\F_Q^\nu$。指标不同的向量在任意至多 $k-1$ 方上的交叉偏迹为零。固定 $\gamma$ 时，在至多 $k$ 方上的交叉偏迹仅依赖于 $h-h'$。当 $\nu>0$ 时，同一组内不同 $h$ 的交叉偏迹在至多 $k$ 方上均为零。
\end{lemma}
\begin{proof}
固定 $2k+\nu$ 个互异域元素 $a_1,\ldots,a_k,b_1,\ldots,b_{k+\nu}$，令 $C_{ij}=(a_i-b_j)^{-1}$。对特征为 $p$ 的 $\F_Q$，固定非平凡加法特征标 $\chi(z)=\omega_p^{\Tr_{\F_Q/\F_p}(z)}$。对 $\alpha\in\F_Q$、次数至多 $\nu$ 的多项式 $f$，取
\begin{equation}\label{eq:cauchy}
 g_{\alpha,f}=Q^{-(2k+\nu)/2}\sum_{x,y}
 \chi\left(x^{\mathsf T}Cy+\alpha\sum_i x_i+\sum_j f(b_j)y_j\right)
 \ket{x,y}.
\end{equation}
其中 $x\in\F_Q^k$、$y\in\F_Q^{k+\nu}$，故 $\|g_{\alpha,f}\|^2=Q^{-(2k+\nu)}Q^{2k+\nu}=1$。任取 $I\subseteq[k]$、$J\subseteq[k+\nu]$，$|I|+|J|\le k$，保留相应的 $x$ 列与 $y$ 列。记 $\Delta x_i=x_i-x'_i$、$\Delta y_j=y_j-y'_j$、$\Delta\alpha=\alpha-\alpha'$、$\Delta f=f-f'$。将式~\eqref{eq:cauchy} 代入偏迹公式，利用被迹去坐标的计算基内积，把对应的变量取为相同值。保留部分的矩阵元为
\[
```

### eq:cauchy-id

```latex

\smallskip
\noindent\textbf{情形 $\nu=0$（同组平移不变性）。}
改用 $\alpha=h$、$f=\gamma+h$。对等大小的下标集 $U,V$，有
\begin{equation}\label{eq:cauchy-id}
 {\bf1}^{\mathsf T} C_{U,V}^{-1}{\bf1}=\sum_{i\in U}a_i-\sum_{j\in V}b_j .
\end{equation}
事实上，若 $v=C_{U,V}^{-1}{\bf1}$，则
$1-\sum_{j\in V} v_j/(z-b_j)=\prod_{i\in U}(z-a_i)/\prod_{j\in V}(z-b_j)$。
比较无穷远处 $z^{-1}$ 的系数即得该式。可逆性由同一零点论证得到，空矩阵的求和取零。设
$\kappa=\sum_{i=1}^k a_i-\sum_{j=1}^k b_j$。在固定 $\gamma$、保留恰好 $k$ 方时，两个方形 Cauchy 子块分别作用于 $\Delta x,\Delta y$。由式~\eqref{eq:cauchy-id}，
```

### eq:k-move

```latex
事实上，若 $v=C_{U,V}^{-1}{\bf1}$，则
$1-\sum_{j\in V} v_j/(z-b_j)=\prod_{i\in U}(z-a_i)/\prod_{j\in V}(z-b_j)$。
比较无穷远处 $z^{-1}$ 的系数即得该式。可逆性由同一零点论证得到，空矩阵的求和取零。设
$\kappa=\sum_{i=1}^k a_i-\sum_{j=1}^k b_j$。在固定 $\gamma$、保留恰好 $k$ 方时，两个方形 Cauchy 子块分别作用于 $\Delta x,\Delta y$。由式~\eqref{eq:cauchy-id}，
\begin{equation}\label{eq:k-move}
 \sum_{i\in I}\Delta x_i+\sum_{j\in J}\Delta y_j=-\kappa(h-h'),
 \qquad
 \sum_{j\in J}\Delta y_j=-(h-h')\left(\sum_{i\notin I}a_i-\sum_{j\in J}b_j\right).
\end{equation}
同时平移 $h,h'$ 一个值 $z$，式~\eqref{eq:cauchy} 的交叉偏迹矩阵元乘以 $\chi(-\kappa z(h-h'))$。可取单位模函数 $\theta$ 满足
$\theta(h+z)=\theta(h)\theta(z)\chi(\kappa hz)$。
```

### th:overlap

```latex
\]
二元坐标相加后，对角项给出因子 $(-1)^{b_{ii}h_i z_i}$，交叉项给出 $(-1)^{b_{ij}(h_i z_j+h_j z_i)}$，故所需恒等式成立。令 $g_{\gamma,h}=\theta(h)g_{h,\gamma+h}$，则交叉偏迹不随共同平移变化。对少于 $k$ 方再取偏迹即可。
\end{proof}

\begin{theorem}\label{th:overlap}
设 $R,n,k$ 为正整数，$n\ge2k$、$k\ge2$。设 $I_\lambda\subseteq[n]$，$q_\lambda$ 为素数幂，且 $2k\le|I_\lambda|\le q_\lambda$。令 $\nu_\lambda=|I_\lambda|-2k$，置
\[
 V=\prod_\lambda V_\lambda,\qquad
 V_\lambda=
 \begin{cases}\F_{q_\lambda},&\nu_\lambda=0,\\
 \F_{q_\lambda}^{\nu_\lambda},&\nu_\lambda>0,\end{cases}
```

### eq:overlap-int

```latex
\alpha(u)\ne\alpha(u'),&1\le d_H(u,u')\le k-1,\\
\beta(u)\ne\beta(u'),&1\le d_H(u,u')\le k.
\end{array}
\]若 $V$ 中某 $P$ 元集合有 $B$ 个互不相交的平移集合，则对任意满足
\begin{equation}\label{eq:overlap-int}
 gM\le m\le gB,\qquad m\ge2,\qquad 1\le g\le G
\end{equation}
的整数 $g,m$，均存在
\[
 \operatorname{QMOA}(R,n+1,(m,d_1,\ldots,d_n),k).
\]
```

### eq:overlap-state

```latex
 g_{\gamma,v_j+a_{\alpha(u)}}\ket u,
 \quad 1\le\gamma\le g,\quad 0\le j<r_\gamma .
\]
将第 $i$ 个 $s_i$ 维因子并入原第 $i$ 列。对于固定的 $(\gamma,j)$，各 $\ket u$ 两两正交，且 $\|g_{\gamma,v_j+a_{\alpha(u)}}\|=1$，故 $\|\phi_{\gamma j}\|^2=|\mathcal A|^{-1}\sum_u1=1$。以上 $m$ 个向量的归一化和为
\begin{equation}\label{eq:overlap-state}
 \Psi=\frac1{\sqrt{m|\mathcal A|}}\sum_{\gamma,j,u}
 \omega_{r_\gamma}^{j\beta(u)}\ket{\gamma,j}
 g_{\gamma,v_j+a_{\alpha(u)}}\ket u .
\end{equation}

任取 $k$ 列的下标集 $S$，其中第一列下标为 $0$。令
```

### th:long

```latex
 L_j(u)=\left(\sum_i z_i^b u_i\right)_{0\le b<j}
\]
区分任意相差一至 $j$ 个位置的两个向量，因为对应的 Vandermonde 列线性无关。因此可取 $\alpha$ 为 $L_{k-1}$ 的编号，$\beta$ 为 $L_k$ 的编号。

\begin{corollary}\label{th:long}
设 $R,k,\nu,n$ 为正整数，$k\ge2$、$\nu\ge1$、$n\ge2k+\nu$。设 $I\subseteq[n]$，$|I|=2k+\nu$。设 $s_i\ge1$，$d_i=q^{\mathbf1_{i\in I}}s_i\ge2$。若素数幂 $r\ge\max(n,s_1,\ldots,s_n)$，素数 $q\ge r^k+r^{k-1}$，则对满足下式的每个整数 $m$，均存在
$\operatorname{QMOA}(R,n+1,(m,d_1,\ldots,d_n),k)$：
\begin{equation}\label{eq:long-int}
 2\le m\le q^{\nu+1}\left\lfloor q/r^{k-1}\right\rfloor .
\end{equation}
\end{corollary}
```

### eq:long-int

```latex

\begin{corollary}\label{th:long}
设 $R,k,\nu,n$ 为正整数，$k\ge2$、$\nu\ge1$、$n\ge2k+\nu$。设 $I\subseteq[n]$，$|I|=2k+\nu$。设 $s_i\ge1$，$d_i=q^{\mathbf1_{i\in I}}s_i\ge2$。若素数幂 $r\ge\max(n,s_1,\ldots,s_n)$，素数 $q\ge r^k+r^{k-1}$，则对满足下式的每个整数 $m$，均存在
$\operatorname{QMOA}(R,n+1,(m,d_1,\ldots,d_n),k)$：
\begin{equation}\label{eq:long-int}
 2\le m\le q^{\nu+1}\left\lfloor q/r^{k-1}\right\rfloor .
\end{equation}
\end{corollary}
\begin{proof}
取引理~\ref{lem:cauchy} 中 $\nu>0$ 的情形，在 $I$ 上构造向量
$g_{\gamma,h}$，其中 $1\le\gamma\le q^2$，$h\in\F_q^\nu$；在 $I$ 外补入一维因子。
```

### th:tight

```latex
$\alpha=x+y+z\bmod3$，
$\beta=(x+z\bmod2,y+z\bmod3)$。
固定其中任一 $s_i$ 维张量坐标时，由 $\beta$ 可恢复其余两位，所以 $P=3,M=6$。组内群为 $\Z_{35}$，故 $B=11,G=35$。第三例在前五个其余子系统取 $\F_{59}$，令 $(s_i)=(1,2,3,4,5,7)$，应用式~\eqref{eq:long-int}，取 $r=7$、$\nu=1$。

\begin{theorem}\label{th:tight}
设 $R,\ell,q$ 为正整数，$a_i\ge2$（$1\le i\le\ell$）为整数，令 $h=\prod_{i=1}^\ell a_i$。若 $q\ge\max_{1\le i\le\ell}a_i^2$，则存在
\[
 \operatorname{QMOA}(R,\ell+4,(a_1,\ldots,a_\ell,q,q,q,qh),2).
\]
\end{theorem}
\begin{proof}
```

### eq:tightblock

```latex
\end{aligned}
\]

设 $\Omega=q^{-1/2}\sum_{j=0}^{q-1}\ket j_B\ket{g_j}_{CDE}$。由 $\Omega$ 的二均匀性，对任意 $U\in\{C,D,E\}$，有
\begin{equation}\label{eq:tightblock}
 \Tr_{\{C,D,E\}\setminus\{U\}}(\dy{g_j}{g_{j'}})=\delta_{jj'}I_U/q .
\end{equation}
特别地，$\langle g_{j'}|g_j\rangle=\delta_{jj'}$。令
\[
 \Psi=q^{-1/2}\sum_{j=0}^{q-1}\ket j_B\ket{g_j}_{CDE}
 \bigotimes_{i=1}^{\ell}\ket{\beta_{i,j}} .
```

### eq:cross

```latex
 \ket\psi=m^{-1/2}\sum_{j=1}^m\ket j_A\ket{\phi_j}.
\]
则 $\psi$ 为二均匀态，当且仅当对任意 $i,j,k$ 及任意两个子系统组成的 $T$ 有
\begin{align}
 \Tr_{B_i^c}(\ket{\phi_j}\bra{\phi_k})&=\delta_{jk} I_{B_i}/q,\label{eq:cross}\\
 \frac1m\sum_{j=1}^m\Tr_{T^c}\ket{\phi_j}\bra{\phi_j}&=I_T/q^2.\label{eq:avg}
\end{align}
事实上，保留 $A,B_i$ 时，
\[
 \rho_{AB_i}=\frac1m\sum_{j,k=1}^m
 \ket j\bra k\otimes\Tr_{B_i^c}
```

### eq:avg

```latex
\]
则 $\psi$ 为二均匀态，当且仅当对任意 $i,j,k$ 及任意两个子系统组成的 $T$ 有
\begin{align}
 \Tr_{B_i^c}(\ket{\phi_j}\bra{\phi_k})&=\delta_{jk} I_{B_i}/q,\label{eq:cross}\\
 \frac1m\sum_{j=1}^m\Tr_{T^c}\ket{\phi_j}\bra{\phi_j}&=I_T/q^2.\label{eq:avg}
\end{align}
事实上，保留 $A,B_i$ 时，
\[
 \rho_{AB_i}=\frac1m\sum_{j,k=1}^m
 \ket j\bra k\otimes\Tr_{B_i^c}
 (\ket{\phi_j}\bra{\phi_k}).
```

### eq:graph

```latex
\paragraph{图态的二体约化态与单方交叉偏迹。}
令 $\F$ 为特征为 $p$ 的有限域，$|\F|=Q$。固定 $\alpha\in\F^\times$，令 $\chi(x)=\exp(2\pi i\operatorname{Tr}_{\F/\F_p}(\alpha x)/p)$。以下使用单位根求和公式 $\sum_{x\in\F}\chi(ax)=Q\delta_{a,0}$。设 $\Gamma$ 为无自环的对称图矩阵，顶点编号为 $1,\ldots,n$。令 $e_i$ 为第 $i$ 个坐标向量。对每个 $c\in\F^n$ 定义
\begin{equation}
 \ket{G_c}=Q^{-n/2}\sum_{x\in\F^n}\chi\left(\sum_{i<j}\Gamma_{ij}x_i x_j+c\cdot x\right)\ket x.
 \label{eq:graph}
\end{equation}
记 $Q_\Gamma(x)=\sum_{i<j}\Gamma_{ij}x_ix_j$，可知
\[
 \langle G_{c'}\mid G_c\rangle
 =Q^{-n}\sum_x\chi((c-c')\cdot x)=\delta_{cc'} .
\]
```

### eq:error

```latex
$c+te_i-s\Gamma e_i$，整体相位为 $\chi(-s(c_i+t))$。令
\begin{equation}
 E_i=\spanF_{\F}\{e_i,\Gamma e_i\},\qquad
 (C-C)\cap E_i=\{0\}\quad(1\le i\le n).
 \label{eq:error}
\end{equation}
设 $e_i,\Gamma e_i$ 线性无关。对 $c,c'\in C$ 及 $a,b\in\F$，由式\eqref{eq:graph}，
\[
 \begin{aligned}
 &\bra a\Tr_{i^c}\ket{G_c}\bra{G_{c'}}\ket b\\
 &\quad=Q^{-n}\chi(c_i a-c'_i b)
```

### eq:graphcross

```latex
 \end{aligned}
\]
若 $c\ne c'$，由式\eqref{eq:error}知不可能有
$c-c'=u e_i-(a-b)\Gamma e_i$，故求和中至少一个 $z_j$ 的系数非零，该和为零。若 $c=c'$ 而 $a\ne b$，因为 $\Gamma e_i\ne0$，该和仍为零。若 $c=c'$ 且 $a=b$，上式等于 $Q^{-1}$。因此
\begin{equation}\label{eq:graphcross}
 \Tr_{i^c}\ket{G_c}\bra{G_{c'}}=\delta_{cc'}I_Q/Q.
\end{equation}
若任意 $|T|=2$ 时 $\Gamma_{T^c,T}$ 的列秩均为2，则 $\{G_c:c\in C\}$ 满足引理\ref{lem:conditional}。

此外，前面的指标变换公式说明，非恒同单方 Weyl 算子 $X_i(s)Z_i(t)$ 在这些图态张成空间中的任意两个向量之间的矩阵元均为零。Weyl 算子构成单方矩阵空间的一组正交基：不同位移的迹内积为零，同一位移时由单位根之和得到正交性。因此单方交叉偏迹式\eqref{eq:graphcross}也等价于该空间的单方 Weyl 误差检测条件。二元及非二元图码的此类指标规则参见\cite{Cross09,Chen08}。

```

### thm:three

```latex
此外，前面的指标变换公式说明，非恒同单方 Weyl 算子 $X_i(s)Z_i(t)$ 在这些图态张成空间中的任意两个向量之间的矩阵元均为零。Weyl 算子构成单方矩阵空间的一组正交基：不同位移的迹内积为零，同一位移时由单位根之和得到正交性。因此单方交叉偏迹式\eqref{eq:graphcross}也等价于该空间的单方 Weyl 误差检测条件。二元及非二元图码的此类指标规则参见\cite{Cross09,Chen08}。

\paragraph{等距替换。}
等距映射用于均匀态及子空间的构造参见\cite{Antipin24}。下面证明保持二均匀性及单方交叉偏迹条件的构造。
\begin{lemma}\label{thm:three}
设 $n_0\ge4$、$q\ge2$。若在 $n_0$ 个 $q$ 维子系统上存在满足引理~\ref{lem:conditional}（$k=2$）条件的 $K$ 个二均匀态，在四个 $q$ 维子系统 $B,X_1,X_2,X_3$ 上存在满足同样条件的 $L$ 个二均匀态，则在 $n_0+2$ 个 $q$ 维子系统上存在满足同样条件的 $KL$ 个二均匀态。
\end{lemma}
\begin{proof}
设 $\{\phi_e:1\le e\le K\}$ 和 $\{\eta_v:1\le v\le L\}$ 分别为已知的两个向量族。记 $X=X_1X_2X_3$，将 $\eta_v$ 在计算基下的系数记为 $\eta_v(b,x)$，其中 $0\le b<q$，$x\in\{0,\ldots,q-1\}^3$。定义线性映射 $V_v:\C^q\to(\C^q)^{\otimes3}$：
\[
 V_v\ket b=\sqrt q\sum_x\eta_v(b,x)\ket x,
```

### eq:Vorth

```latex
$q^{-1}\langle b'\mid V_w^\dagger V_v\mid b\rangle$；
迹去 $B$ 后为 $V_vV_w^\dagger/q$。
所以保留 $B$、保留 $X_i$ 的单方交叉偏迹条件分别给出
\begin{align}
 V_w^\dagger V_v&=\delta_{v,w}I_q,\label{eq:Vorth}\\
 \Tr_{X\setminus X_i}(V_vV_w^\dagger)&=\delta_{v,w}I_{X_i}.\label{eq:Vcross}
\end{align}
此外，由 $\eta_v$ 的二均匀性，秩 $q$ 投影 $P_v=V_vV_v^\dagger$ 满足
\begin{equation}
 \Tr_{X\setminus\{X_i,X_j\}}(P_v/q)=I_{X_iX_j}/q^2\qquad(i\ne j).
 \label{eq:Vpair}
```

### eq:Vcross

```latex
迹去 $B$ 后为 $V_vV_w^\dagger/q$。
所以保留 $B$、保留 $X_i$ 的单方交叉偏迹条件分别给出
\begin{align}
 V_w^\dagger V_v&=\delta_{v,w}I_q,\label{eq:Vorth}\\
 \Tr_{X\setminus X_i}(V_vV_w^\dagger)&=\delta_{v,w}I_{X_i}.\label{eq:Vcross}
\end{align}
此外，由 $\eta_v$ 的二均匀性，秩 $q$ 投影 $P_v=V_vV_v^\dagger$ 满足
\begin{equation}
 \Tr_{X\setminus\{X_i,X_j\}}(P_v/q)=I_{X_iX_j}/q^2\qquad(i\ne j).
 \label{eq:Vpair}
\end{equation}
```

### eq:Vpair

```latex
\end{align}
此外，由 $\eta_v$ 的二均匀性，秩 $q$ 投影 $P_v=V_vV_v^\dagger$ 满足
\begin{equation}
 \Tr_{X\setminus\{X_i,X_j\}}(P_v/q)=I_{X_iX_j}/q^2\qquad(i\ne j).
 \label{eq:Vpair}
\end{equation}

任取原 $n_0$ 个系统中的一个 $q$ 维方，记为 $b$，其余 $n_0-1$ 个方的集合记为 $O$。将 $b$ 与 $V_v$ 的输入空间识别，对 $1\le e\le K$、$1\le v\le L$ 定义
\[
 \ket{\phi'_{e,v}}=(V_v\otimes I_O)\ket{\phi_e}.
\]
```

### prop:endpoint

```latex
\]
由(1)、(2)知任意单方交叉偏迹均为所需的标量恒等算符，且每个向量为二均匀态。故 $\{\phi'_{e,v}:1\le e\le K,1\le v\le L\}$ 是大小为 $KL$ 的向量族。
\end{proof}

\begin{lemma}\label{prop:endpoint}
设 $q\ge2$。若局部维数为 $(a,q,d_3,\ldots,d_N)$ 的系统上存在二均匀纯态，则局部维数为下列维数组的系统上也存在二均匀纯态：
\[ (aq^2,q,q,q,d_3,\ldots,d_N). \]
\end{lemma}
\begin{proof}
设已知的二均匀态为 $\ket\phi=\sum_{\alpha,x,z}c_{\alpha xz}\ket{\alpha,x,z}$，其中 $0\le\alpha<a$，$x\in\Z_q$，$z$ 为其余 $N-2$ 个方的计算基指标。令 $A'$ 为维数 $aq^2$ 的新第一子系统，$Y_1,Y_2,Y_3$ 为三个 $q$ 维方。对 $u,v\in\Z_q$ 作如下构造：
\begin{equation}
```

### eq:endpoint

```latex
设已知的二均匀态为 $\ket\phi=\sum_{\alpha,x,z}c_{\alpha xz}\ket{\alpha,x,z}$，其中 $0\le\alpha<a$，$x\in\Z_q$，$z$ 为其余 $N-2$ 个方的计算基指标。令 $A'$ 为维数 $aq^2$ 的新第一子系统，$Y_1,Y_2,Y_3$ 为三个 $q$ 维方。对 $u,v\in\Z_q$ 作如下构造：
\begin{equation}
 \ket\Psi=\frac1q\sum_{\alpha,x,z}\sum_{u,v\in\Z_q}
 c_{\alpha xz}\ket{\alpha,u,v}_{A'}\ket{x+u,x+u+v,x+v}_{Y_1Y_2Y_3}\ket z.
 \label{eq:endpoint}
\end{equation}
为证式\eqref{eq:endpoint}是归一化二均匀态，先将其视为在 $\phi$ 上添入两对 $q$ 维 Bell 态，各取一方并入第一子系统。令 $U$ 为三元置换 $(x,u,v)\mapsto(x+u,x+u+v,x+v)$ 诱导的算子。由
\[
 x=y_1-y_2+y_3,\qquad u=y_2-y_3,\qquad v=y_2-y_1
\]
可知上述映射为 $\Z_q^3$ 上的双射，故 $U$ 为酉算子；原态及两对 Bell 态均归一化，因而 $\langle\Psi\mid\Psi\rangle=1$。该论证不要求 $q$ 为素数幂。
```

### eq:channelunit

```latex
 &\Tr_{Y\setminus Y_i}\left[
 U\left(\frac{I_q}{q}\otimes\ket{u,v}\bra{u',v'}\right)U^\dagger
 \right] \notag\\
 &\hspace{30mm}=\delta_{u,u'}\delta_{v,v'}\frac{I_{Y_i}}q.
 \label{eq:channelunit}
\end{align}
事实上，展开 $I_q/q=q^{-1}\sum_x\ket x\bra x$ 后，每一项在两侧具有相同的 $x$。部分迹非零要求两侧两个被迹去的坐标相同，由上述唯一性知第三个坐标也相同。逆置换遂推出 $u=u',v=v'$。当这两个等式成立时，随着 $x$ 遍历 $\Z_q$，$Y_i$ 的坐标 $x+u$、$x+u+v$ 或 $x+v$ 遍历 $\Z_q$ 一次，所以得到 $I_{Y_i}/q$。由线性性，对 $u,v$ 上任意算子 $R_0$，
\begin{equation}
 \Tr_{Y\setminus Y_i}\left[U\left(\frac{I_q}{q}\otimes R_0\right)U^\dagger\right]
 =\Tr(R_0)\frac{I_{Y_i}}q.
 \label{eq:channel}
```

### eq:channel

```latex
事实上，展开 $I_q/q=q^{-1}\sum_x\ket x\bra x$ 后，每一项在两侧具有相同的 $x$。部分迹非零要求两侧两个被迹去的坐标相同，由上述唯一性知第三个坐标也相同。逆置换遂推出 $u=u',v=v'$。当这两个等式成立时，随着 $x$ 遍历 $\Z_q$，$Y_i$ 的坐标 $x+u$、$x+u+v$ 或 $x+v$ 遍历 $\Z_q$ 一次，所以得到 $I_{Y_i}/q$。由线性性，对 $u,v$ 上任意算子 $R_0$，
\begin{equation}
 \Tr_{Y\setminus Y_i}\left[U\left(\frac{I_q}{q}\otimes R_0\right)U^\dagger\right]
 =\Tr(R_0)\frac{I_{Y_i}}q.
 \label{eq:channel}
\end{equation}

设原第一子系统为 $A$，两对新增 Bell 态的参照方为 $U_0,V_0$，则 $A'=AU_0V_0$，另一侧的计算基指标为 $u,v$。Bell 态记作 $\ket{\beta}=q^{-1/2}\sum_{t\in\Z_q}\ket{t,t}$。任取 $S\subseteq\{A',Y_1,Y_2,Y_3\}\cup O$，$|S|=2$，令 $\rho_S=\Tr_{S^c}\ket\Psi\bra\Psi$。按两方所属的集合分类讨论。
\begin{enumerate}[label=(\roman*),leftmargin=2em,itemsep=2pt]
\item $S=\{J,J'\}\subseteq O$。由于 $U$ 的作用系统全部被迹去，
\[
```

### eq:det

```latex
\]
于是保留子系统与其余子系统之间的邻接子矩阵 $\Gamma_{\{i,j\}^c,\{i,j\}}$ 含有二阶单位子式，其列秩为2。由式~\eqref{eq:graph}后给出的秩判据，全部图态均为二均匀态。给定 $2\times n$ 矩阵 $H=(h_1,\ldots,h_n)$，取 $C=\ker H$。只要
\begin{equation}
 \det(h_i,h_{i-1}+h_{i+1})\ne0\quad(1\le i\le n)
 \label{eq:det}
\end{equation}
成立，则 $H$ 在 $E_i=\spanF\{e_i,e_{i-1}+e_{i+1}\}$ 上单射；故 $C\cap E_i=\{0\}$。又因为任意一个这样的二阶行列式非零，$H$ 的秩为2，由秩-零化度定理有 $|C|=Q^{n-2}$。以下列指标均按环排列。

取 $u=(1,0)^T$、$v=(0,1)^T$。以下按 $n$ 的奇偶性构造矩阵 $H$。

\noindent 情形1. $n=2h$。从 $u,v,u+v$ 中取 $h$ 个环排向量，使相邻者不同。$h$ 为偶数时交替使用 $u,v$。$h$ 为奇数时，先交替使用 $u,v$ 排满前 $h-1$ 位，最后一位取 $u+v$。把每个向量重复两次作为 $H$ 的列。设位于某一对的列为 $h_i=a$，其一侧邻列为 $a$，另一侧为 $b\ne a$。三个候选向量任意两个线性无关，故
```

### eq:bellentry

```latex
 1&1&2&0&3&5\\5&3&2&3&2&5\\4&4&1&5&5&1
 \end{pmatrix}.
\]
Bell 向量的整体相位不影响投影。定义 $H_{bc,jx}=\langle b,c\mid H\mid j,x\rangle$。直接按 Bell 基展开得到
\begin{equation}\label{eq:bellentry}
 H_{bc,jx}=\frac{1}{6}\mathbf1_{b-c=j-x}\sum_{p=0}^{5}
 \omega^{M_{p,-(j-x)}+p(c-x)} .
\end{equation}
Rather 的构造保证该矩阵为二酉矩阵（参见文献\cite{Rather24}的六维完美张量构造及式(30)）。为避免不同 Bell 指标和下标约定造成误用，本文在补充材料B列出直接基于\eqref{eq:bellentry}的精确 Gram 核验。该核验确认 $H$ 的四个下标按 $bc|jx$、$bj|cx$、$bx|cj$ 三种方式两两分组后均给出酉矩阵。于是以 $j,x$ 为输入、$B,C$ 为输出时，$q^{-1}\sum_{j,x}\ket{j,x}H\ket{j,x}$ 是四体二均匀态。令
\begin{equation}
 T\ket{j,u,v}=q^{-1/2}\sum_x(H\ket{j,x})_{BC}\ket{x+u,x+u+v,x+v}_{Y_1Y_2Y_3}.
```

### eq:T

```latex
\end{equation}
Rather 的构造保证该矩阵为二酉矩阵（参见文献\cite{Rather24}的六维完美张量构造及式(30)）。为避免不同 Bell 指标和下标约定造成误用，本文在补充材料B列出直接基于\eqref{eq:bellentry}的精确 Gram 核验。该核验确认 $H$ 的四个下标按 $bc|jx$、$bj|cx$、$bx|cj$ 三种方式两两分组后均给出酉矩阵。于是以 $j,x$ 为输入、$B,C$ 为输出时，$q^{-1}\sum_{j,x}\ket{j,x}H\ket{j,x}$ 是四体二均匀态。令
\begin{equation}
 T\ket{j,u,v}=q^{-1/2}\sum_x(H\ket{j,x})_{BC}\ket{x+u,x+u+v,x+v}_{Y_1Y_2Y_3}.
 \label{eq:T}
\end{equation}
将前述四体态代入式\eqref{eq:endpoint}，所得端点态恰为 $q^{-3/2}\sum_{j,u,v}\ket{j,u,v}T\ket{j,u,v}$。引理\ref{prop:endpoint}表明它在维数 $(q^3,q,q,q,q,q)$ 上二均匀。将第一子系统标准基的指标记作 $\mu=(j,u,v)$，第一子系统边缘的 $(\mu,\nu)$ 块为 $q^{-3}\langle T\nu\mid T\mu\rangle$。因第一子系统最大混合，$T^\dagger T=I$。再据式\eqref{eq:cross}，对任意固定子系统 $i$，有
\[
 \Tr_{i^c}\ket{T\mu}\bra{T\nu}=\delta_{\mu\nu}I_q/q.
\]
用任意单方算子 $E_i$ 作迹配对得到
```

### eq:Tcross

```latex
用任意单方算子 $E_i$ 作迹配对得到
\begin{equation}
 T^\dagger E_i T=\frac{\Tr E_i}{q}I_{q^3}
 \quad(i=B,C,Y_1,Y_2,Y_3),
 \label{eq:Tcross}
\end{equation}
其中 $E_i$ 在其余四方上按恒同延拓。故 $T$ 的任一正交输入族都满足式\eqref{eq:cross}。接下来选取一组输入，使每个输出本身也有全部二体最大混合边缘。

\paragraph{五体等模向量的构造。}
记 $c(u)=\exp(\pi i u^2/q)$。由于 $q=6$ 为偶数，此函数以 $q$ 为周期。对 $a,s,t\in\Z_q$ 令
\[
```

### eq:fivecoef

```latex
 \braket{b,c_0,k,y,z}{\phi_{a,s,t}}
 &=q^{-5/2}c(y-z)\lambda_{k-t,a-z}\\[-2pt]
 &\quad\cdot\omega^{s(y-z)+ty+b(c_0+a-z)+(k-t)(c_0+y-z)}.
 \end{split}
 \label{eq:fivecoef}
\end{equation}
所以所有向量在同一乘积基下全支撑等模。又因 $c(y-z)=c(y)c(z)\omega^{-yz}$，略去各方的对角酉因子后，式\eqref{eq:fivecoef}的相位为
\begin{equation}
 \omega^{bc_0+c_0k+ky-yz-zb}h(k,z),\qquad
 h(k,z)=\omega^{-kz}\lambda_{k-t,a-z},\quad |h(k,z)|=1.
 \label{eq:fivephase}
```

### eq:fivephase

```latex
所以所有向量在同一乘积基下全支撑等模。又因 $c(y-z)=c(y)c(z)\omega^{-yz}$，略去各方的对角酉因子后，式\eqref{eq:fivecoef}的相位为
\begin{equation}
 \omega^{bc_0+c_0k+ky-yz-zb}h(k,z),\qquad
 h(k,z)=\omega^{-kz}\lambda_{k-t,a-z},\quad |h(k,z)|=1.
 \label{eq:fivephase}
\end{equation}
\begin{lemma}\label{lem:phase}
设 $q\ge2$ 为整数，$\omega=\exp(2\pi i/q)$，$h:\Z_q^2\to\C$ 满足 $|h(\tau,z)|=1$。令
\[
 \ket{\varphi}=q^{-5/2}\sum_{b,c_0,\tau,y,z\in\Z_q}
 \omega^{bc_0+c_0\tau+\tau y-yz-zb}h(\tau,z)
```

### lem:phase

```latex
 \omega^{bc_0+c_0k+ky-yz-zb}h(k,z),\qquad
 h(k,z)=\omega^{-kz}\lambda_{k-t,a-z},\quad |h(k,z)|=1.
 \label{eq:fivephase}
\end{equation}
\begin{lemma}\label{lem:phase}
设 $q\ge2$ 为整数，$\omega=\exp(2\pi i/q)$，$h:\Z_q^2\to\C$ 满足 $|h(\tau,z)|=1$。令
\[
 \ket{\varphi}=q^{-5/2}\sum_{b,c_0,\tau,y,z\in\Z_q}
 \omega^{bc_0+c_0\tau+\tau y-yz-zb}h(\tau,z)
 \ket{b,c_0,\tau,y,z}.
\]
```

### lem:four6

```latex
\end{proof}

由式\eqref{eq:Tcross}及上面的相位引理，$\{\phi_{a,s,t}\}$ 构成大小 $6^3$ 的向量族。此处的 $T$ 定义及误差检测证明适用于任一二酉矩阵 $H$，不依赖 $q=6$。

\begin{lemma}\label{lem:four6}
在局部维数为 $(6,6,6,6)$ 的系统上，存在满足引理~\ref{lem:conditional}（$k=2$）条件的 $36$ 个二均匀态。
\end{lemma}
\begin{proof}
令 $q=6$。取前面的六维构造的 Bell 基 $\{\beta_{p,g}:p,g\in\Z_6\}$ 及相位 $\lambda_{p,g}=\omega^{M_{p,-g}}$，对任意 $s,t\in\Z_6$ 定义四体向量
\[
 \ket{\theta_{s,t}}=\frac1q\sum_{p,g}\lambda_{p,g}\omega^{sp+tg}
```

### eq:balance2p

```latex
\begin{equation}
 \{u_j:j\in G\},\qquad
 \{u_j-a:j\in G\},\qquad
 \{u_j+\iota a:j\in G\}
 \label{eq:balance2p}
\end{equation}
中，$\F_p$ 的每个元素均恰出现两次。

\noindent\textbf{(b) 配对条件.} 对 $k\in\{0,1\}$，令 $\kappa=\alpha\oplus k$。按下表的 $\nu$ 值把 $2p$ 个下标分成 $p$ 对。每一对的两个 $g$ 值之差均须为2（模4）。
\begin{equation}
\begin{array}{c|c|c}
```

### eq:pair2p

```latex
12&a+\kappa&B_j+C_j\kappa\\
13&u_j&A_j+C_j\kappa\\
14&u_j-a&A_j+(1-2k)B_j+(1-k)C_j
\end{array}
\label{eq:pair2p}
\end{equation}
对第一行，固定 $k$ 时 $a+\kappa$ 在每个 $\alpha$ 层上为 $\F_p$ 的排列；后两行由(a)保证每个剩余类恰有两个下标。因此(b)确实是一组 $6p$ 个模4线性同余式。

\begin{lemma}\label{lem:seed10}
设 $p\ge5$ 为奇素数，$q=2p$，且相位参数满足式\eqref{eq:balance2p}和式\eqref{eq:pair2p}。记 $x=(\alpha,a),y=(\beta,b),z=(\gamma,c)\in G$，$j=(\alpha,a)$，定义
\begin{equation}
```

### lem:seed10

```latex
\label{eq:pair2p}
\end{equation}
对第一行，固定 $k$ 时 $a+\kappa$ 在每个 $\alpha$ 层上为 $\F_p$ 的排列；后两行由(a)保证每个剩余类恰有两个下标。因此(b)确实是一组 $6p$ 个模4线性同余式。

\begin{lemma}\label{lem:seed10}
设 $p\ge5$ 为奇素数，$q=2p$，且相位参数满足式\eqref{eq:balance2p}和式\eqref{eq:pair2p}。记 $x=(\alpha,a),y=(\beta,b),z=(\gamma,c)\in G$，$j=(\alpha,a)$，定义
\begin{equation}
 f_p(x,y,z)=i^{A_j\beta+B_j\gamma+C_j\beta\gamma}
 \xi^{u_j b+(a+\beta)c+(a-u_j)\beta}.
 \label{eq:fp}
\end{equation}
```

### eq:fp

```latex
设 $p\ge5$ 为奇素数，$q=2p$，且相位参数满足式\eqref{eq:balance2p}和式\eqref{eq:pair2p}。记 $x=(\alpha,a),y=(\beta,b),z=(\gamma,c)\in G$，$j=(\alpha,a)$，定义
\begin{equation}
 f_p(x,y,z)=i^{A_j\beta+B_j\gamma+C_j\beta\gamma}
 \xi^{u_j b+(a+\beta)c+(a-u_j)\beta}.
 \label{eq:fp}
\end{equation}
二元变量进入指数时取整数0或1。则四体态
\begin{equation}
 \ket{\Theta_p}=q^{-3/2}\sum_{x,y,z\in G}f_p(x,y,z)\ket{x,y,z,-x-y-z}
 \label{eq:theta10}
\end{equation}
```

### eq:theta10

```latex
\end{equation}
二元变量进入指数时取整数0或1。则四体态
\begin{equation}
 \ket{\Theta_p}=q^{-3/2}\sum_{x,y,z\in G}f_p(x,y,z)\ket{x,y,z,-x-y-z}
 \label{eq:theta10}
\end{equation}
为二均匀态，并且在四个 $q$ 维方上可由此构造大小为 $q^2$ 的向量族。
\end{lemma}
\begin{proof}
\noindent (1) 首先证明式\eqref{eq:theta10}所给态为二均匀态。
将式\eqref{eq:theta10}的四个位置依次编号为 $1,2,3,4$，第四坐标记为 $w=-x-y-z$。各系数的模为 $q^{-3/2}$，恰有 $q^3$ 个支撑点，故该态归一化。令 $\rho_S=\Tr_{S^c}\ket{\Theta_p}\bra{\Theta_p}$，$|S|=2$。由于四方维数相同，任意互补二方划分的两边维数均为 $q^2$，且纯态 Schmidt 分解给出相同的边缘谱。故若一侧为 $I/q^2$，另一侧也为 $I/q^2$。六个保留位置对可分成三对互补位置，只需验证 $12,13,14$。
```

### lem:sum10

```latex
\]
故对任意单方 $J$，有 $\Tr_{J^c}\ket{\Theta_{s,t}}\bra{\Theta_{s',t'}}=\delta_{ss'}\delta_{tt'} I_J/q$。结合(1)及局部酉不改变二均匀性，可知 $\{\Theta_{s,t}:s,t\in\Z_q\}$ 是大小为 $q^2$ 的向量族。
\end{proof}

\begin{lemma}\label{lem:sum10}
设引理\ref{lem:seed10}的假设成立。任取 $\ell,P\in\Z_q$，定义 $G\times G$ 上的两个函数
\[
 h^B_P(r,v)=f_p(-P,\ell+v,r-v),\qquad
 h^C_P(r,v)=f_p(P-\ell-r,\ell+v,r-v).
\]
则对于任意 $E\in\{2,3\}$、$d\in\Z_q\setminus\{0\}$，取 $h=h^B_P$ 或 $h=h^C_P$ 均有
```

### eq:sum10

```latex
\]
则对于任意 $E\in\{2,3\}$、$d\in\Z_q\setminus\{0\}$，取 $h=h^B_P$ 或 $h=h^C_P$ 均有
\begin{equation}
 \sum_{r,v\in G}h(r,v)\overline{h(r,v-d)}\omega^{-Edr}=0.
 \label{eq:sum10}
\end{equation}
\end{lemma}
\begin{proof}
任取满足假设的 $\ell,P,E,d$，将非零位移 $d$ 记为 $(\epsilon,\delta)\in\F_2\times\F_p$。首先计算 $f_p$ 在固定第一坐标、对其余两坐标作相反平移时的相位比。
在 $f_p(x,y,z)\overline{f_p(x,y-d,z+d)}$ 中，$x$ 固定，关于 $p$ 次单位根的指数差对 $b$ 的系数为零，对 $c$ 的系数为 $\beta-\beta'$，其中 $\beta'=\beta\oplus\epsilon$。更详细地，令 $b'=b-\delta,c'=c+\delta$，$\beta'=\beta\oplus\epsilon,\gamma'=\gamma\oplus\epsilon$。两项 $p$ 次相位指数之差为
\[
```

### thm:2pcriterion

```latex


\end{proof}

\begin{lemma}\label{thm:2pcriterion}
设 $p\ge5$ 为奇素数，$q=2p$。若存在满足式\eqref{eq:balance2p}和式\eqref{eq:pair2p}的相位参数，则在五个 $q$ 维方上存在大小为 $q^3$ 的向量族。
\end{lemma}
\begin{proof}
\noindent (1) 构造。由引理\ref{lem:seed10}的四体二均匀态定义矩阵
\begin{equation}
 H_{BC,jx}=q^{-1/2}\mathbf1_{B+C=j+x}f_p(-B,j,x).
```

### eq:H10

```latex
\begin{proof}
\noindent (1) 构造。由引理\ref{lem:seed10}的四体二均匀态定义矩阵
\begin{equation}
 H_{BC,jx}=q^{-1/2}\mathbf1_{B+C=j+x}f_p(-B,j,x).
 \label{eq:H10}
\end{equation}
因为支撑条件 $B+C=j+x$ 等价于 $(-B)+j+x-C=0$，故 $q^{-1}\sum_{BC,jx}H_{BC,jx}\ket{B,C,j,x}$ 与式\eqref{eq:theta10}仅相差局部置换和方的重排。因此 $H$ 的三种二方分组均为酉矩阵。将 $H$ 代入式\eqref{eq:T}定义 $T$。由于所用四体态为二均匀态，引理\ref{prop:endpoint}的证明仍适用，故 $T^\dagger T=I$，且满足式\eqref{eq:Tcross}。因而 $T$ 将任意正交归一输入族变为满足单方交叉偏迹条件的正交归一族。

取 $\ell,s,t\in\Z_q$，定义输入向量
\begin{equation}
 \ket{\chi_{\ell,s,t}}=q^{-1}\sum_{u,v\in\Z_q}
```

### eq:input10

```latex
\begin{equation}
 \ket{\chi_{\ell,s,t}}=q^{-1}\sum_{u,v\in\Z_q}
 g(u,v)\omega^{su+tv}\ket{\ell+v,u,v},\qquad
 g(u,v)=e^{\pi i u^2/q}\omega^{-v^2+2uv}.
 \label{eq:input10}
\end{equation}
因为 $q=2p$ 为偶数，$g$ 在两个变量上均以 $q$ 为周期，且模为1。对任意 $\ell,s,t,\ell',s',t'\in\Z_q$，由于 $|g(u,v)|=1$，展开内积得
\[
 \langle\chi_{\ell',s',t'}\mid\chi_{\ell,s,t}\rangle
 =\frac{\delta_{\ell\ell'}}{q^2}\sum_{u,v\in\Z_q}\omega^{(s-s')u+(t-t')v}
 =\delta_{\ell\ell'}\delta_{ss'}\delta_{tt'}.
```

### eq:sparse10

```latex
所以 $T\ket{\chi_{\ell,s,t}}$ 的系数为
\begin{equation}
 q^{-2}\mathbf 1_{B+C=\ell+r}\, f_p(-B,\ell+v,r-v)
 g(y-r,y-w)\omega^{s(y-r)+t(y-w)}.
 \label{eq:sparse10}
\end{equation}
由于 $\omega^{s(y-r)+t(y-w)}=\omega^{(s+t)y}\omega^{-sr}\omega^{-tw}$ 是三个单方相位因子的乘积，各输出与同一 $\ell$ 下 $s=t=0$ 的输出局部酉等价。又由 $T$ 的等距性，输出均归一化。

\noindent (2) 二体约化。下证 $\ket{\Phi_\ell}=T\ket{\chi_{\ell,0,0}}$ 为二均匀态。记
\[
 F_r(B,v)=f_p(-B,\ell+v,r-v),\qquad
```

### eq:five-reduction

```latex
 F_r(B,v)=f_p(-B,\ell+v,r-v),\qquad
 A(B,C,w,y,r)=\mathbf1_{B+C=\ell+r}F_r(B,y-w)g(y-r,y-w).
\]
对任意 $S\subseteq\{B,C,w,y,r\}$、$|S|=2$，设 $a,a'$ 为 $S$ 上的坐标组，$z$ 为 $S^c$ 上的坐标组，则
\begin{equation}\label{eq:five-reduction}
 (\rho_S)_{a,a'}=q^{-4}\sum_{z\in\Z_q^3}
 A(a,z)\overline{A(a',z)}.
\end{equation}
当 $a=a'$ 时，$B,C,r$ 中至少有一个坐标未固定。由于支撑方程 $B+C=\ell+r$ 在该坐标上的系数为 $1$ 或 $-1$，任选其余两个未固定坐标后，该坐标唯一确定。又因 $|f_p|=|g|=1$，故恰有 $q^2$ 项各贡献 $q^{-4}$，即 $(\rho_S)_{a,a}=q^{-2}$。

由式\eqref{eq:H10}的酉性，在固定 $r$ 时有
```

### eq:five-row

```latex
当 $a=a'$ 时，$B,C,r$ 中至少有一个坐标未固定。由于支撑方程 $B+C=\ell+r$ 在该坐标上的系数为 $1$ 或 $-1$，任选其余两个未固定坐标后，该坐标唯一确定。又因 $|f_p|=|g|=1$，故恰有 $q^2$ 项各贡献 $q^{-4}$，即 $(\rho_S)_{a,a}=q^{-2}$。

由式\eqref{eq:H10}的酉性，在固定 $r$ 时有
\begin{align}
 \sum_v F_r(B,v)\overline{F_r(B',v)}&=q\delta_{BB'},\label{eq:five-row}\\
 \sum_B F_r(B,v)\overline{F_r(B,v')}&=q\delta_{vv'}.\label{eq:five-col}
\end{align}
用 $C$ 代替 $B$ 作行编号，相当于置换各行（$B=\ell+r-C$），因此同样成立。
为计算下面的非对角元，记
\[
 Q(u,v)=u^2-2v^2+4uv,\qquad g(u,v)=\exp(\pi i Q(u,v)/q).
```

### eq:five-col

```latex

由式\eqref{eq:H10}的酉性，在固定 $r$ 时有
\begin{align}
 \sum_v F_r(B,v)\overline{F_r(B',v)}&=q\delta_{BB'},\label{eq:five-row}\\
 \sum_B F_r(B,v)\overline{F_r(B,v')}&=q\delta_{vv'}.\label{eq:five-col}
\end{align}
用 $C$ 代替 $B$ 作行编号，相当于置换各行（$B=\ell+r-C$），因此同样成立。
为计算下面的非对角元，记
\[
 Q(u,v)=u^2-2v^2+4uv,\qquad g(u,v)=\exp(\pi i Q(u,v)/q).
\]
```

### thm:allprimes

```latex
\end{array}
\]
每格的两个 $g$ 值相差2（模4），故满足正文的充分判据。十维参数表给出 $p=5$ 的构造，不另列为独立的存在性结论。

\begin{lemma}\label{thm:allprimes}
对任意奇素数 $p\ge7$，均存在满足式\eqref{eq:balance2p}和式\eqref{eq:pair2p}的相位参数，且可由有限域运算与沿圈递推给出，无需搜索同余方程的解。
\end{lemma}
\begin{proof}
设 $p\ge7$ 为奇素数。下证可选取 $u_j\in\F_p$ 与 $A_j,B_j,C_j\in\Z_4$（$j\in\F_2\times\F_p$）使平衡条件及配对条件同时成立。为此，先构造 $u_j$，再通过模4变量 $D_j,Z_j,X_j$ 确定 $A_j,B_j,C_j$。以下涉及 $D_j,Z_j,X_j$ 的等式均在 $\Z_4$ 中计算，另有说明者除外。

\noindent\textbf{第一步：确定平衡参数与配对结构。}
```

### eq:primitiveu

```latex
当 $p=7$ 时，$3^2=2$、$3^3=-1$（模7），故3为本原元；取 $\gamma=3$。当 $p\ge11$ 时，$\varphi(p-1)\ge4$。事实上，由欧拉函数的乘积公式，若 $\varphi(t)\le2$，则 $t$ 不含大于3的素因子；对 $t=2^a3^b$ 代入该公式，只有 $t=1,2,3,4,6$ 满足条件。由于此时 $p-1\ge10$，至少有4个本原元，可避开2、6。因为 $p\ge7$，$c_1=2$ 不属于 $\{0,1,-2^{-1}\}$；又 $\gamma\ne2$，故 $c_2$ 有定义且非零。若 $c_2=1,-2^{-1},c_1$，由定义依次推出 $\gamma=0,6,1$，均与 $\gamma$ 的选取矛盾。故两个斜率均不属于 $\{0,1,-2^{-1}\}$，且 $c_1\ne c_2$。

对 $a\in\F_p$ 定义两个指标 $L(a),R(a)\in\F_2\times\F_p$：当 $a\ne1$ 时，$L(a)=(0,a)$、$R(a)=(1,a)$；当 $a=1$ 时，$L(1)=(1,1)$、$R(1)=(0,1)$。令
\begin{equation}
 u_{L(a)}=c_1a,\qquad u_{R(a)}=c_2a.\label{eq:primitiveu}
\end{equation}
即仅在位置 $a=1$ 交换两条直线的取值。由于 $c_i+t\ne0$ 对 $t=0,-1,2^{-1}$ 均成立，$u_j+ta$ 在每条直线上各遍历 $\F_p$ 一次，故平衡条件\eqref{eq:balance2p}成立。

把具有相同 $u$ 值的两个指标配为一对，记为配对 $U$；把具有相同 $u-a$ 值的两个指标配为一对，记为配对 $V$。二者都是指标集合上的完美配对。由 $c_1,c_2$ 的定义，先经 $U$ 再经 $V$，从 $L(a)$ 出发得到
\[
 L(a)\ \xrightarrow{\ U\ }\ R(c_1c_2^{-1}a)
```

### eq:DXZ

```latex
\noindent\textbf{第二步：选取 $D_j,Z_j$。}

为确定 $A_j,B_j,C_j$，先将式\eqref{eq:pair2p}中的六类同余式化为等价条件。对指标 $j=(\alpha,a)$ 引入三个模4变量
\begin{equation}
 D_j=(-1)^\alpha C_j,\qquad Z_j=B_j+\alpha C_j,\qquad X_j=A_j+\alpha C_j.\label{eq:DXZ}
\end{equation}
此变换可逆。位置对12、$k=0,1$ 的两个条件分别等价于（下标 $a$ 按模 $p$ 计算）
\begin{align}
 Z_{1,a}&=Z_{0,a+1}-2,\notag\\
 Z_{0,a+2}-Z_{0,a}&=D_{0,a}-D_{1,a+1}.\label{eq:Zrec}
\end{align}
```

### eq:Zrec

```latex
\end{equation}
此变换可逆。位置对12、$k=0,1$ 的两个条件分别等价于（下标 $a$ 按模 $p$ 计算）
\begin{align}
 Z_{1,a}&=Z_{0,a+1}-2,\notag\\
 Z_{0,a+2}-Z_{0,a}&=D_{0,a}-D_{1,a+1}.\label{eq:Zrec}
\end{align}
这里两式均在模4下成立。当 $k=0$ 时，配对为 $(0,a+1)$ 与 $(1,a)$，相位值分别为 $Z_{0,a+1}$ 和 $Z_{1,a}$。当 $k=1$ 时，配对为 $(0,a)$ 与 $(1,a+1)$，相位值分别为 $Z_{0,a}+D_{0,a}$ 和 $Z_{1,a+1}+D_{1,a+1}$。两对相位差均为2，消去 $Z_{1,a+1}$ 即得第二式。位置对13的两个条件等价于对每一对 $j,j'$ 属于 $U$ 有
\begin{equation}
 X_j-X_{j'}=2,\qquad D_j=D_{j'}.\label{eq:Ueq}
\end{equation}
事实上，$k=0,1$ 的两个相位值分别为 $X_j,X_j+D_j$。位置对14的两个条件等价于对每一对 $j,j'$ 属于 $V$ 有
```

### eq:Ueq

```latex
 Z_{0,a+2}-Z_{0,a}&=D_{0,a}-D_{1,a+1}.\label{eq:Zrec}
\end{align}
这里两式均在模4下成立。当 $k=0$ 时，配对为 $(0,a+1)$ 与 $(1,a)$，相位值分别为 $Z_{0,a+1}$ 和 $Z_{1,a}$。当 $k=1$ 时，配对为 $(0,a)$ 与 $(1,a+1)$，相位值分别为 $Z_{0,a}+D_{0,a}$ 和 $Z_{1,a+1}+D_{1,a+1}$。两对相位差均为2，消去 $Z_{1,a+1}$ 即得第二式。位置对13的两个条件等价于对每一对 $j,j'$ 属于 $U$ 有
\begin{equation}
 X_j-X_{j'}=2,\qquad D_j=D_{j'}.\label{eq:Ueq}
\end{equation}
事实上，$k=0,1$ 的两个相位值分别为 $X_j,X_j+D_j$。位置对14的两个条件等价于对每一对 $j,j'$ 属于 $V$ 有
\begin{equation}
 (X_j-Z_j)-(X_{j'}-Z_{j'})=2,\qquad
 2Z_j+D_j=2Z_{j'}+D_{j'}.\label{eq:Veq}
\end{equation}
```

### eq:Veq

```latex
\end{equation}
事实上，$k=0,1$ 的两个相位值分别为 $X_j,X_j+D_j$。位置对14的两个条件等价于对每一对 $j,j'$ 属于 $V$ 有
\begin{equation}
 (X_j-Z_j)-(X_{j'}-Z_{j'})=2,\qquad
 2Z_j+D_j=2Z_{j'}+D_{j'}.\label{eq:Veq}
\end{equation}
这是因为 $k=1$ 的相位值为 $A_j-B_j=X_j-Z_j$，$k=0$ 的相位值为 $A_j+B_j+C_j=(X_j-Z_j)+(2Z_j+D_j)$。于是第二步须构造满足下列三个条件的 $D_j,Z_j$：
\begin{enumerate}[label=(\alph*),leftmargin=2em,itemsep=1pt]
\item 式\eqref{eq:Zrec} 成立，且每条 $U$ 边的两端具有相同的 $D$ 值；
\item 每条 $V$ 边的两端具有相同的 $2Z+D$ 值；
\item $Z_{L(0)}=Z_{R(0)}$，且 $\sum_{a\ne0}(Z_{L(a)}-Z_{R(a)})=0$。
```

### thm:main

```latex
\end{array}
\]
例如位置对13、$k=0$ 有 $u_0=u_7=0$，对应的 $g_0=0,g_7=3+3\equiv2\pmod4$，相差2；位置对12、$k=0$ 的 $\nu=0$ 配对为 $(0,13)$，两个 $g$ 为 $0,2$。其余各对由引理\ref{thm:allprimes}的递推验证。

\begin{theorem}\label{thm:main}
设 $n,q,m,R$ 为整数，$n\ge5$、$q\ge2$、$m\ge2$、$R\ge1$，且 $q\ge3$ 或 $n$ 为偶数。则
\[
 \QMOA(R,n+1;(m,q^{[n]}),2)
\]
存在的充要条件为 $2\le m\le q^{n-2}$。
\end{theorem}
```

### eq:binary

```latex

对给定图，构造一个满射 $L:\F_2^n\to\F_2^5$，记其第 $i$ 列为 $a_i$。若对每个顶点 $i$，
\begin{equation}
 a_i,\quad b_i=\sum_{j\sim i}a_j,\quad a_i+b_i\quad\text{均不在 }C_5-C_5\text{ 中},
 \label{eq:binary}
\end{equation}
则取 $C=L^{-1}(C_5)$ 后，式\eqref{eq:error}成立。这直接来自三种非零单方误差在 $L$ 下的像。并且
\[
 |C|=6\cdot2^{n-5}=3\cdot2^{n-4}.
\]
下面给出满足式\eqref{eq:binary}且每个图态二均匀的图。五维空间的标准基以 $e_1,\ldots,e_5$ 表示。
```

### tab:binary

```latex
 (a_1,\ldots,a_7)=(e_1,e_2,e_3,e_4,e_5,e_1,e_3).
\]
三种像列于表\ref{tab:binary}。各 $a_i$ 都是重量一的词。$b_i$ 在 $i=1,2,3,4,5$ 时均为间隔一位的双1词，在 $i=6,7$ 时分别是循环意义下连续三个1的词。$a_i+b_i$ 在 $i=1,3$ 时重量为一，在 $i=2,4,5$ 时为连续三个1的词，在 $i=6,7$ 时为间隔一位的双1词。因此全部属于 $C_5-C_5$ 的补集，式\eqref{eq:binary}成立。
\begin{table}[htbp]\centering
\caption{七顶点图的单方 Weyl 误差的像}\label{tab:binary}
\begin{tabular}{cccc}\toprule
顶点 $i$&$a_i$&$b_i$&$a_i+b_i$\\\midrule
1&10000&10100&00100\\
2&01000&10100&11100\\
3&00100&10100&10000\\
4&00010&00101&00111\\
```

### thm:binarylarge

```latex
Rigby、Olivier 和 Jarvis\cite{Rigby19} 已构造九比特100维及十一比特416维的距离二码。本节取其公开补充文件中的两组原图与码字（补充材料A列出记录标识及逐项对照）。100维及416维距离二码参数已知，不作为本文新的存在性结果。九比特部分核验原图态基的二体边缘；十一比特部分在同一距离二码空间内换基，验证所得基逐个二均匀。下文的递推命题进一步证明条件 $PZ_iZ_jP=0$ 在递推中保持。

以下以二进制整数表示 $\F_2^n$ 的向量，第一个坐标为最高位，$\oplus$ 表示逐位异或。若图 $G$ 的第 $i$ 个邻接向量为 $b_i$，单位向量为 $e_i$，则需检验非零单方 Pauli 误差的经典像 $e_i,b_i,e_i\oplus b_i$ 均不在 $C\oplus C$ 中。这保证该码空间上的式\eqref{eq:cross}，且该性质在其任意正交归一基之间保持。对二元图态，二方与其余各方的划分秩为2等价于删去两点本身后两点的邻接向量非零且不同。

\begin{lemma}\label{thm:binarylarge}
在九个二维子系统上存在 $100$ 个二均匀态，在十一个二维子系统上存在 $416$ 个二均匀态，两组向量分别满足引理~\ref{lem:conditional}（$k=2$）的条件。
\end{lemma}
\begin{proof}
\noindent (1) 当系统个数为9时，考虑文献\cite{Rigby19}所研究的100维图码。以下直接以所列邻接向量及补充材料A的整数表进行构造与核验。图的邻接向量按整数表示为
\[
 (6,5,48,72,67,35,387,285,158).
```

### eq:binarychange

```latex
\[
 (1,1,3,17,9,5,130,66,34,284,2016).
\]
该图对若干二元集合 $T$ 有 $\operatorname{rank}\Gamma_{T^c,T}<2$，因此原图态基不能直接使用。将码字集 $C$ 分成104个互不相交的四元组，每组形如 $\{a,a\oplus u,a\oplus v,a\oplus u\oplus v\}$，其中 $u,v$ 是线性无关的二元向量。补充材料A给出本文所选的104个三元组 $(a,b,c)$，其第四项为 $a\oplus b\oplus c$。依补充材料A的判据核验四元组两两不交，所得的416个码字满足单方误差条件。记 $Z^u=\bigotimes_i Z_i^{u_i}$。在每个四维子空间中取如下四个向量：
\begin{equation}\label{eq:binarychange}
 \ket{\chi_{\epsilon,\eta}}=\tfrac12(I+i(-1)^\epsilon Z^u)(I+i(-1)^\eta Z^v)\ket{G_a},\qquad \epsilon,\eta\in\{0,1\}.
\end{equation}
由于 $Z^u\ket{G_a}=\ket{G_{a\oplus u}}$，以 $Z^{su+tv}\ket{G_a}$（此处二元指数按 $\F_2$ 计算）为基，$(s,t)\in\F_2^2$ 的系数为 $\tfrac12[i(-1)^\epsilon]^s[i(-1)^\eta]^t$。它们是两个矩阵
$2^{-1/2}\begin{pmatrix}1&i\\1&-i\end{pmatrix}$ 的张量积的各行。该二阶矩阵两行正交且范数为1，故四个向量构成该四维空间的正交归一基。由于仍在同一码空间内，式\eqref{eq:cross}保持。

为验证逐态二均匀性，记 $x\in\F_2^{11}$。对 $t=(-1)^\epsilon$ 有
```

### prop:twoextend

```latex

\paragraph{增加两个二维子系统的构造。}
一般距离二码的长度增加二、维数乘四的递推已有文献\cite[引理5]{Rains99}。本文需要同时保持逐态二均匀性。以下在条件 $PZ_iZ_jP=0$ 下证明这种递推，其中 $P$ 为相应空间的正交投影。

\begin{proposition}\label{prop:twoextend}
设 $\{\phi_e:1\le e\le K\}$ 为 $n$ 个二维方上的向量族，$P$ 为其张成空间的正交投影。若存在两个不同位置 $i,j$，使得
\begin{equation}\label{eq:pairzero}
 PZ_iZ_jP=0,
\end{equation}
则在 $n+2$ 个二维方上存在大小为 $4K$ 的向量族，其张成空间的正交投影 $P'$ 仍满足 $P' Z_iZ_jP'=0$。此扩张可反复应用。
\end{proposition}
```

### eq:pairzero

```latex
一般距离二码的长度增加二、维数乘四的递推已有文献\cite[引理5]{Rains99}。本文需要同时保持逐态二均匀性。以下在条件 $PZ_iZ_jP=0$ 下证明这种递推，其中 $P$ 为相应空间的正交投影。

\begin{proposition}\label{prop:twoextend}
设 $\{\phi_e:1\le e\le K\}$ 为 $n$ 个二维方上的向量族，$P$ 为其张成空间的正交投影。若存在两个不同位置 $i,j$，使得
\begin{equation}\label{eq:pairzero}
 PZ_iZ_jP=0,
\end{equation}
则在 $n+2$ 个二维方上存在大小为 $4K$ 的向量族，其张成空间的正交投影 $P'$ 仍满足 $P' Z_iZ_jP'=0$。此扩张可反复应用。
\end{proposition}
\begin{proof}
设已知向量族为 $\{\phi_e:1\le e\le K\}$。由假设，任意非恒同单方 Pauli 算子 $E$ 均满足 $PEP=0$，且式\eqref{eq:pairzero}成立。令 $a,b$ 为新增的两个二维方，取
```

### eq:twoextend

```latex
（$U_\lambda$ 与 $Z_iZ_j$ 对易），所以新投影仍满足式\eqref{eq:pairzero}。

\noindent (2) 其次在 $P'$ 的像空间中构造二均匀正交基。
对每个固定的 $e$ 作酉换基：
\begin{equation}\label{eq:twoextend}
 \ket{\chi_{e,\epsilon,\eta}}=
 \frac{(I+\mathrm{i}(-1)^\epsilon Z_iZ_a)(I+\mathrm{i}(-1)^\eta Z_jZ_b)}{2}
 (\ket{\phi_e}\otimes\ket g),\qquad \epsilon,\eta\in\F_2.
\end{equation}
将式\eqref{eq:twoextend}按 $w_{e,s,t}$ 展开，其系数为 $\tfrac12[i(-1)^\epsilon]^s[i(-1)^\eta]^t$。固定 $e$ 时，系数矩阵为下列矩阵的二重张量积：
\[
```

### thm:binarymain

```latex

由(2)，所构造的 $4K$ 个态均二均匀且正交归一。由(1)及换基不改变张成空间，它们满足单方交叉偏迹条件，且 $P' Z_iZ_jP'=0$。因此可反复应用此构造。
\end{proof}

\begin{theorem}\label{thm:binarymain}
设 $n\ge5$ 为奇数，$m,R$ 为整数，$m\ge2$、$R\ge1$。则
\[
 \QMOA(R,n+1;(m,2^{[n]}),2)
\]
对任意 $m$ 满足 $2\le m\le L_n$ 均存在，其中
\[
```

### eq:exact

```latex
\]
以下两个存在性定理均针对 $(m,Q^{[k]},Qs_1,\ldots,Qs_k)$。先建立必要条件与共同构造，随后分别证明不同参数条件下的充分性。

总维数为 $mQ^{2k}M$。不含第一子系统的 $k$ 方中最大维数乘积为 $Q^k M$；含第一子系统的 $k$ 方中最大维数乘积为 $mQ^{k-1}M/s$。由 Schmidt 秩界，两种情形分别给出
\begin{equation}\label{eq:exact}
 M\le m\le Q^2s^2/M.
\end{equation}
因此只须证明该区间中的每个整数均能实现。

设 $Q$ 分解为若干至少为 $2k$ 的素数幂，记这些有限域的直积为 $F$。各层应用引理~\ref{lem:cauchy} 的 $\nu=0$ 情形，逐方张量后取得 $g_{\gamma,h}$，$\gamma,h\in F$。将 $2k$ 个 $Q$ 维因子记为 $X_1,\ldots,X_k,Y_1,\ldots,Y_k$。对 $|T|=k$ 的保留集，记
\[
```

### lem:gram

```latex
零维空间仅含零元。交换直积因子的次序，将
$A=\prod_{i=1}^k A_i$ 与 $\prod_{p\in\mathcal P}A_p$ 自然等同。于是 $|A_i|=s_i$，$|A_p|=p^{D_p}$，$|A|=M$。
把 $Y_i$ 与以 $A_i$ 为基标号的因子合并为 $Qs_i$ 维方。若 $T$ 为一组原 $Q$ 维因子，记 $J(T)=\{i:Y_i\in T\}$；合并后保留 $T$ 即同时保留 $J(T)$ 上的 $A_i$ 因子。

\begin{construction}\label{lem:gram}
设 $H\le(F,+)$，$\iota:A\to H$ 为加法同构。对每个 $(\gamma,b)$，其中 $b$ 为 $F/H$ 的陪集代表，选一组等模单位向量 $w_e$，标号 $e=(\gamma,b,\ell)$。
在同一 $(\gamma,b)$ 内，要求 $w_e=W_\ell w$，其中 $w$ 固定且等模，$W_\ell=\bigotimes_i Z_{\lambda_{\ell,i}}X_{a_{\ell,i}}$，并且对每个 $i$，映射 $\ell\mapsto(a_{\ell,i},\lambda_{\ell,i})$ 单射。这里 $X_a|v\rangle=|v+a\rangle$，$Z_\lambda|v\rangle=\lambda(v)|v\rangle$。令 $a_\ell=(a_{\ell,i})_i$，共选 $m$ 个标号。
构造
\begin{equation}\label{eq:ind-state}
 \Psi=\frac1{\sqrt m}\sum_e\sum_{v\in A}(w_e)_v
  \ket e\,g_{\gamma,b+\iota(v-a_\ell)}\ket v ,
```

### eq:ind-state

```latex
\begin{construction}\label{lem:gram}
设 $H\le(F,+)$，$\iota:A\to H$ 为加法同构。对每个 $(\gamma,b)$，其中 $b$ 为 $F/H$ 的陪集代表，选一组等模单位向量 $w_e$，标号 $e=(\gamma,b,\ell)$。
在同一 $(\gamma,b)$ 内，要求 $w_e=W_\ell w$，其中 $w$ 固定且等模，$W_\ell=\bigotimes_i Z_{\lambda_{\ell,i}}X_{a_{\ell,i}}$，并且对每个 $i$，映射 $\ell\mapsto(a_{\ell,i},\lambda_{\ell,i})$ 单射。这里 $X_a|v\rangle=|v+a\rangle$，$Z_\lambda|v\rangle=\lambda(v)|v\rangle$。令 $a_\ell=(a_{\ell,i})_i$，共选 $m$ 个标号。
构造
\begin{equation}\label{eq:ind-state}
 \Psi=\frac1{\sqrt m}\sum_e\sum_{v\in A}(w_e)_v
  \ket e\,g_{\gamma,b+\iota(v-a_\ell)}\ket v ,
\end{equation}
其中求和的 $e$ 遍历选定标号，$v$ 遍历 $A$。
令 $G_\gamma=\sum_{e:\gamma(e)=\gamma}\proj{w_e}$。若对任意 $|T|=k$ 和任意 $v\ne v'$、$v_i=v_i'$（$i\notin J(T)$），有
\begin{equation}\label{eq:gramcriterion}
```

### eq:gramcriterion

```latex
  \ket e\,g_{\gamma,b+\iota(v-a_\ell)}\ket v ,
\end{equation}
其中求和的 $e$ 遍历选定标号，$v$ 遍历 $A$。
令 $G_\gamma=\sum_{e:\gamma(e)=\gamma}\proj{w_e}$。若对任意 $|T|=k$ 和任意 $v\ne v'$、$v_i=v_i'$（$i\notin J(T)$），有
\begin{equation}\label{eq:gramcriterion}
 \sum_\gamma (G_\gamma)_{vv'} K_{\gamma,T}(\iota(v-v'))=0,
\end{equation}
则上述向量为 $k$ 均匀态，因而存在所需 QMOA。
\end{construction}
\begin{proof}
对每个 $e=(\gamma,b,\ell)$，令
```

### eq:ind-gram

```latex
 d_S\sum_{e,e'}T_{ee'}&=mI_S.
\end{align*}

\noindent\textbf{情形2.} 若迹去第一子系统，则 $|T|=k$ 且 $T_{ee'}=0$ 对 $e\ne e'$ 成立。固定 $v,v'$，$v_{J^c}=v'_{J^c}$，由同组偏迹仅依赖组内标号之差，
\begin{equation}\label{eq:ind-gram}
 \frac1m\sum_\gamma (G_\gamma)_{vv'}K_{\gamma,T}(\iota(v-v'))
\end{equation}
为 $m^{-1}\sum_e T_{ee}$ 中对应于 $\dy{v_J}{v'_J}$ 的一项矩阵系数。对 $v\ne v'$，由式~\eqref{eq:gramcriterion} 此项为零；对 $v=v'$，由 $K_{\gamma,T}(0)=I_{Q^k}/Q^k$ 以及 $\sum_\gamma (G_\gamma)_{vv}=m/M$，它等于 $I_{Q^k}/(MQ^k)$。
所以
\begin{align*}
 \sum_{e,e'}T_{ee'}&=\frac{m}{MQ^k} I_{Q^k}\otimes\sum_{v\in A}\proj{v_J}
```

### lem:tracephase

```latex
\end{proof}

特别地，若每个 $G_\gamma$ 都是标量单位阵，则式~\eqref{eq:gramcriterion} 成立。若某些组在指定的 $\iota(v-v')$ 上有相同的 $K_{\gamma,T}$，则这些组在式~\eqref{eq:ind-gram} 中可以先求和，再消去对应的非对角元。

\begin{construction}\label{lem:tracephase}
对每个素因子 $p\mid M$，设其中一个有限域为 $\F_{p^{e_p}}$，$d_p=\lceil\log_p(2k)\rceil\le e_p$，并取一个次数为 $e_p$ 的生成元 $\xi_p$。记 $W_p=\langle 1,\xi_p,\ldots,\xi_p^{d_p-1}\rangle_{\F_p}$，在 $W_p$ 中选择 $2k$ 个求值点。若 $H_p$ 为前 $h_p$ 个幂的张成（$1\le h_p\le e_p$），令 $U_p=(\langle H_pW_p\rangle)^\perp$，正交补按域迹配对取。在其余域中令 $H_p=0$、$U_p$ 为整个域。以 $H$、$U$ 表示相应直积。则
\[
 |U_p|\ge p^{e_p-h_p-d_p+1},\qquad
 K_{\gamma,T}(\delta)=K_{\gamma',T}(\delta)
 \quad(\gamma-\gamma'\in U,\ \delta\in H).
\]
```

### lem:matching

```latex
矩阵元的零点条件与指标无关。若指标差与 $\delta W_p$ 的迹配对为零，则上述单位根的值为1，故整个交叉偏迹相等。逐域取张量即得直积结论。
由于 $H_pW_p$ 的张成由次数至多 $h_p+d_p-2$ 的幂生成，其维数至多 $h_p+d_p-1$，域迹配对非退化，故得所列基数界。
\end{proof}

\begin{construction}\label{lem:matching}
设 $X$ 是 $M$ 阶 Hermitian 矩阵，对角元为零。若其非零元所对应的无向边可分成至多 $d$ 组匹配，且 $|X_{vv'}|\le2b$，其中 $b,d$ 为正整数，则存在 $2dbM$ 个等模单位向量，其投影和为
\[
 2db I_M+X .
\]
\end{construction}
\begin{proof}
```

### th:indep

```latex
结论成立。
\end{proof}

\Needspace{18\baselineskip}
\begin{theorem}\label{th:indep}
设 $k\ge2$、$s_1,\ldots,s_k\ge2$，记 $M=\prod_i s_i$、$s=\min_i s_i$。设正整数 $Q$ 满足：
\begin{enumerate}[label=(\roman*)]
\item $M^2\mid Q$；
\item $Q$ 的每个极大素数幂因子均不小于 $2k$；
\item
\begin{equation}\label{eq:cap}
```

### eq:cap

```latex
\begin{enumerate}[label=(\roman*)]
\item $M^2\mid Q$；
\item $Q$ 的每个极大素数幂因子均不小于 $2k$；
\item
\begin{equation}\label{eq:cap}
 Q^2\ge M^3 C(k,M)\left(1+12\left\lceil s^2/4\right\rceil(M^2-M)\right).
\end{equation}
\end{enumerate}
则对任意正整数 $R$ 和整数 $m\ge2$，
\[
 \operatorname{QMOA}(R,2k+1,(m,Q^{[k]},Qs_1,\ldots,Qs_k),k)
```

### lem:phaseplane

```latex
\Needspace{18\baselineskip}



\begin{lemma}\label{lem:phaseplane}
设 $k\ge3$，$K$ 为有限域。给定 $\lambda=(\lambda_1,\ldots,\lambda_k)\in K^k$，可取一个二维线性子空间 $E\subset K^k$ 和线性映射 $B:E\to K^k$，使 $B$ 单射、$\lambda^{\mathsf T}B=0$。此外，若 $(La)_i=\sum_{j\ne i}a_j$，则对每个 $i$，映射 $a\mapsto(a_i,(B+L)a|_i)$ 是 $E\to K^2$ 的同构。
\end{lemma}
\begin{proof}
以行向量 $b_i,c_i\in K^2$ 参数化 $a_i=b_i x$、$(Ba)_i=c_i x$。令 $S=\sum_i b_i$。所需条件是两组行均张成二维，且
\[
 b_i\ne0,\quad c_i\notin -S+K b_i,\quad \sum_i\lambda_i c_i=0 .
```

### lem:lowbatch

```latex
\]
将其与对应的 $(b_i)$ 比较，可见每个 $c_i+S$ 都非零且不等于 $b_i$，即不属于 $\F_2 b_i$。此外，前 $w$ 行 $c_i$ 之和均为零（$w=2,3$ 的四行情形分别为 $e+e$、$e+e+0$）。故表中各构造均满足所列三个条件。若 $\lambda=0$，可先对任意非零系数向量进行构造，所得 $B$ 也满足 $\lambda^{\mathsf T}B=0$。对较大 $k$，先选与 $k$ 同奇偶的行数，使剩下的非零系数与零系数位置数均为偶数。奇数 $k$ 时，按非零数及零数的奇偶，可保留 $(1,2),(2,1),(3,0)$。偶数 $k$ 时可保留 $(1,3),(3,1),(2,2),(4,0)$。每次从低维情形中任选一对行 $(b_i,c_i)$，将其复制两次，置于两个非零系数位置或两个零系数位置。因为在 $\F_2$ 上两次相同的行相加为零，$S$ 与 $\sum_i\lambda_i c_i$ 均不改变；新增的行仍满足行向量的线性条件，而原有两组行的秩仍为二。故得到任意所需长度。
\end{proof}

\begin{construction}\label{lem:lowbatch}
沿用式~\eqref{eq:ind-state} 的构造，设 $s\mid s_i$ 对所有 $i$ 成立，$(M/s)^2\mid Q$，且 $Q$ 的每个极大素数幂因子均不小于 $2k$。
记 $D_p=v_p(M)$、$a_p=v_p(s)$，在 $\F_{p^{v_p(Q)}}$ 中任选一个 $D_p$ 维的 $\F_p$ 子空间 $H_p$，令 $H=\prod_{p\mid M}H_p$（其余域分量取零），并选各素数分量上的线性同构 $\iota:A\to H$。在固定指标 $\gamma$ 下，将 $M/s^2$ 个互异的 $H$ 陪集所对应的块称为一个向量组。
存在一组固定的等模正交基 $(\psi_z)_{z\in A}$，令 $P_z=\proj{\psi_z}$，则：
\begin{enumerate}[label=(\roman*)]
\item 每个向量组含 $M$ 个第一列符号，可使相应投影和等于 $I_M=\sum_zP_z$；
\item 对任意非空素数集 $J\subseteq\{p:p\mid M\}$、非零方向 $n_p\in A_p$ 及模一函数 $f_p:\F_p\to\C$，可使一个向量组的投影和为
```

### eq:density

```latex
\[
 c(x)=\prod_{p:a_p>0}\omega_p^{\Tr_{\F_{p^{a_p}}/\F_p}(\sum_{i<j}x_{i,p}^0 x_{j,p}^0)}.
\]
记 $\psi_z=M^{-1/2}\sum_x c(x)\chi(z,x)|x\rangle$、$P_z=\proj{\psi_z}$，并定义 $D_a=\sum_z\chi(-a,z)P_z$。由单位根求和公式得
\begin{equation}\label{eq:density}
 (D_a)_{xx'}=c(x)\overline{c(x')}\,1_{x-x'=a},
 \qquad
 P_z=\frac1M\sum_a\chi(a,z)D_a .
\end{equation}
对 $a_p=v_p(s)>0$ 的素数分量，在共同域的 $k$ 个坐标上取二维线性子空间 $E_p$；没有共同分量的层令 $E_p=\{0\}$，不引入阶为一的有限域。以下二维映射只在非零共同分量上定义，并在其他坐标上延拓为零。在块内对所有 $a\in\prod E_p$ 施加
$W_a|x\rangle=\chi(Ca,x+a)|x+a\rangle$，
```

### eq:spectralbatch

```latex
 \rho_p(\tau)=p|\widehat f_p(\tau)|^2,\qquad
 \widehat f_p(\tau)=p^{-1}\sum_{j\in\F_p} f_p(j)\omega_p^{-\tau j}.
\]
一个向量组可以给出如下 $\C^A$ 上的投影和：
\begin{equation}\label{eq:spectralbatch}
 \sum_z\prod_{p\in J}\rho_p(\lambda_p(z))P_z .
\end{equation}
当 $k\ge3$ 时，对 $a_p>0$ 应用引理~\ref{lem:phaseplane} 选取 $B$。若 $p\in J$，在共同分量上将 $\lambda_p$ 写成 $\Tr(\sum_i n^0_{i,p}z^0_{i,p})$，令 $\sum_i n^0_{i,p}(Ba)_i=0$。若该泛函在共同分量上恒为零，或 $p\notin J$，只需满足引理中的单射和线性同构条件。若 $a_p=0$，令 $B(E_p)=\{0\}$。于是
\[
 U=\prod_p B(E_p)\subseteq V=\bigcap_{p\in J}\ker\lambda_p,
 \qquad |U|=s^2,\quad |V|=M/P_J,\quad P_J=\prod_{p\in J}p.
```

### th:lowcap

```latex
故确得式~\eqref{eq:spectralbatch}，包括 $k=2$ 及无共同分量的素数分量。

\end{proof}

\begin{theorem}\label{th:lowcap}
设 $k\ge2$、$s_1,\ldots,s_k\ge2$，记 $s=\min_i s_i$、$M=\prod_i s_i$，并假设 $s\mid s_i$ 对所有 $i$ 成立。令 $p_*$ 为 $M$ 的最小素因子，记
\[
 C_*=\prod_{p\mid M,\ p\ne p_*}\frac p{p-1}.
\]
假设正整数 $Q$ 满足下列条件：
\begin{enumerate}[label=(\roman*)]
```

### eq:lowcap

```latex
\begin{enumerate}[label=(\roman*)]
\item $(M/s)^2\mid Q$；
\item $Q$ 的每个极大素数幂因子均不小于 $2k$，且对每个 $p\mid M$ 有 $p^{v_p(Q)}\ge2kp$；
\item
\begin{equation}\label{eq:lowcap}
 Q\ge\max\left\{sM,\ \frac{M^2}{s^2}C_*,\
 \frac{M}{s}\sqrt{(2M-1)C(k,M)}\right\}.
\end{equation}
\end{enumerate}
则对任意正整数 $R$ 和整数 $m\ge2$，
\[
```

### cor:lowpowers

```latex
\]
于是得到所需的 $m$ 行 QMOA，再由第二节得到任意 $R$ 行的结论。
\end{proof}

\begin{corollary}\label{cor:lowpowers}
设 $R,k$ 为正整数，$k\ge3$，$p$ 为素数，$a_i$ 为正整数（$1\le i\le k$）。令 $s_i=p^{a_i}$，$D=\sum_i a_i$、$a=\min_i a_i$、$d=\lceil\log_p(2k)\rceil$。若下列两个条件之一成立：
\begin{enumerate}[label=(\roman*)]
 \item $p=2$，$Q=2^t$，且
 \[
 t\ge\max\{2(D-a),\lceil(3D-2a+d)/2\rceil\};
 \]
```

### cor:16end

```latex
 \operatorname{QMOA}(R,9,(m,256,256,256,256,512,512,512,1024),4)
\]
存在当且仅当 $32\le m\le8192$。表中其余各行亦按同一方式代入定理。

\begin{corollary}\label{cor:16end}
设 $R,t$ 为正整数，$t\ge4$，令 $Q=2^t$、$B=Q^2/16$。对整数 $0\le r\le7$，按下表定义 $h_r$。
\[
 \begin{array}{c|rrrrrrrr}
 r&0&1&2&3&4&5&6&7\\ \hline
 h_r&0&7&3&7&1&7&3&7
 \end{array}
```

### eq:binary-intervals

```latex
 h_r&0&7&3&7&1&7&3&7
 \end{array}
\]
在 $(m,Q,Q,Q,2Q,2Q,2Q)$ 上，若整数 $m,j$ 满足
\begin{equation}\label{eq:binary-intervals}
 m=8(h_r+j+1)-r,\qquad 0\le j\le B-1-h_r ,
\end{equation}
则存在
\[
 \operatorname{QMOA}(R,7,(m,Q,Q,Q,2Q,2Q,2Q),3).
\]
```

## 附证数表
```latex
\begin{tabular}{r l l}
\toprule
$Q$ & $(s_i)$ & 由文献方法推出的第一子系统的局部维数 $m$\\
\midrule
16 & $(2,2,2)$ & $8,32,64,128$\\
32 & $(2,2,2)$ & $2^j,\ 3\le j\le 9$\\
64 & $(2,2,2)$ & $2^j,\ 3\le j\le 11$\\
256 & $(2,2,2,4)$ & $2^j,\ 5\le j\le 13$\\
729 & $(3,3,3,3)$ & $3^j,\ 4\le j\le 10$\\
432 & $(2,2,6)$ & $2^a3^b,\ a\in\{3,5,6,7\},\ 1\le b\le5$\\
\bottomrule
\end{tabular}
\begin{array}{c|r|r|r}
 n&K_n&L_n&L_n-K_n\\\hline
 11&386&416&30\\
 13&1586&1664&78\\
 15&6476&6656&180\\
 17&26333&26624&291\\
 19&106762&106496&-266\\
 21&431910&425984&-5926
\end{array}
\begin{array}{c|r|r|r|r}
 n&K_n&408\cdot4^{(n-11)/2}&L_n&L_n-\max\{K_n,408\cdot4^{(n-11)/2}\}\\\hline
 11&386&408&416&8\\
 13&1586&1632&1664&32\\
 15&6476&6528&6656&128\\
 17&26333&26112&26624&291\\
 19&106762&104448&106496&-266
\end{array}
\begin{tabular}{cccc}\toprule
码长 & 维数 & 距离 & graph6 图标识\\\midrule
9 & 100 & 2 & \verb|H@GUC\N|\\
11 & 416 & 2 & \verb|J???_OCG~w?|\\
11 & 408 & 2 & \verb|J?D?_ObhEE?|\\\bottomrule
\end{tabular}
\begin{array}{rrrrrrrrrr}
0 & 7 & 9 & 10 & 17 & 18 & 29 & 38 & 40 & 47\\
53 & 59 & 60 & 70 & 77 & 80 & 87 & 91 & 92 & 99\\
100 & 105 & 106 & 113 & 114 & 126 & 129 & 134 & 155 & 156\\
160 & 167 & 169 & 174 & 179 & 180 & 186 & 189 & 192 & 199\\
203 & 204 & 209 & 214 & 218 & 221 & 226 & 229 & 248 & 255
\end{array}
\begin{tabular}{rrr|rrr|rrr|rrr}\toprule
$a$&$b$&$c$&$a$&$b$&$c$&$a$&$b$&$c$&$a$&$b$&$c$\\\midrule
0 & 1005 & 1194 & 137 & 744 & 1262 & 258 & 686 & 1097 & 377 & 603 & 1173\\
13 & 699 & 1287 & 142 & 531 & 1312 & 260 & 584 & 1250 & 383 & 972 & 1432\\
20 & 581 & 1277 & 144 & 650 & 1034 & 265 & 612 & 1379 & 389 & 723 & 1165\\
25 & 636 & 1451 & 151 & 878 & 1291 & 271 & 991 & 1234 & 392 & 625 & 1085\\
33 & 836 & 1133 & 154 & 898 & 1516 & 272 & 570 & 1418 & 401 & 617 & 1479\\
39 & 911 & 1453 & 157 & 676 & 1102 & 278 & 752 & 1253 & 412 & 847 & 1461\\
42 & 793 & 1485 & 160 & 552 & 1042 & 283 & 741 & 1159 & 418 & 567 & 1356\\
44 & 919 & 1145 & 173 & 715 & 1364 & 285 & 886 & 1281 & 420 & 849 & 1483\\
51 & 775 & 1065 & 180 & 872 & 1222 & 291 & 813 & 1438 & 425 & 869 & 1117\\
53 & 546 & 1459 & 185 & 759 & 1441 & 293 & 858 & 1299 & 431 & 671 & 1384\\
56 & 592 & 1061 & 194 & 1013 & 1471 & 296 & 947 & 1058 & 432 & 780 & 1344\\
62 & 598 & 1030 & 197 & 953 & 1130 & 302 & 834 & 1311 & 438 & 841 & 1246\\
65 & 542 & 1141 & 200 & 824 & 1426 & 305 & 590 & 1270 & 443 & 765 & 1447\\
70 & 751 & 1105 & 207 & 694 & 1274 & 311 & 992 & 1265 & 445 & 961 & 1082\\
75 & 549 & 1138 & 209 & 734 & 1392 & 314 & 788 & 1414 & 451 & 800 & 1150\\
76 & 681 & 1336 & 214 & 658 & 1473 & 316 & 929 & 1420 & 452 & 922 & 1093\\
82 & 970 & 1497 & 219 & 605 & 1391 & 327 & 891 & 1524 & 457 & 560 & 1070\\
85 & 939 & 1491 & 220 & 647 & 1404 & 330 & 855 & 1090 & 462 & 940 & 1073\\
88 & 893 & 1324 & 225 & 778 & 1163 & 339 & 573 & 1121 & 464 & 948 & 1428\\
95 & 762 & 1202 & 230 & 880 & 1403 & 350 & 769 & 1171 & 471 & 1016 & 1380\\
98 & 518 & 1528 & 235 & 985 & 1493 & 352 & 579 & 1368 & 474 & 821 & 1114\\
111 & 700 & 1177 & 236 & 958 & 1465 & 358 & 980 & 1153 & 477 & 799 & 1332\\
118 & 523 & 1503 & 242 & 978 & 1504 & 363 & 559 & 1214 & 487 & 786 & 1408\\
123 & 653 & 1301 & 245 & 664 & 1257 & 365 & 934 & 1054 & 490 & 738 & 1110\\
131 & 689 & 1126 & 248 & 867 & 1183 & 370 & 661 & 1078 & 499 & 710 & 1293\\
132 & 967 & 1399 & 255 & 675 & 1226 & 372 & 640 & 1190 & 510 & 860 & 1305\\\bottomrule
\end{tabular}
\begin{tabular}{ccc}\toprule
划分 & 全部对角项 & 全部非对角项\\\midrule
$bc\mid jx$ & $(36,0)$ & $(0,0)$\\
$bj\mid cx$ & $(36,0)$ & $(0,0)$\\
$bx\mid cj$ & $(36,0)$ & $(0,0)$\\\bottomrule
\end{tabular}
```