# 七体 V8 正面存在性证据提取

仅保存强化存在性和依赖公式；不含完整论文、受限模型的非存在性证书或讨论。

### thm:main

```latex
\begin{theorem}[等模陪集存在性]\label{thm:main}
设 $q\ge5$ 为奇数，$4\le d\le q$，并令
\begin{align}
 L(d)&=\max\bigl(\{2\}\cup\{r\in\Z:2\le r\le\sqrt d,\ r\mid d\}\bigr),\label{eq:L}\\
 L_*(d)&=\max_{\substack{d=d_1+\cdots+d_s,\ s\ge1\\d_i\in\Z,\ d_i\ge4}}\min_{1\le i\le s} L(d_i).\label{eq:Lstar}
\end{align}
则对任意整数 $2\le m\le L_*(d)dq^2$，存在
\begin{equation}\label{eq:main}
 \boxed{\QMOA\bigl(md^2q^4,7;(m,d,d,q,q,q,q),2;S+C+O+H\bigr).}
\end{equation}
各行及归一化行和在同一乘积基下全支撑等模，且各行构成完整正交基。
特别地，$r\ge2$ 为整数且 $d\ge3r^2+r-1$ 时，$L_*(d)\ge r$。
\end{theorem}
```

### thm:ordinary

```latex
\begin{theorem}[普通存在性的精确区间与等模整除分支]\label{thm:ordinary}
设 $q\ge3$ 为奇数，$2\le d\le q$，$m\ge2$。在 $(m,d,d,q,q,q,q)$ 上存在二均匀态，当且仅当
\[
 2\le m\le d^2q^2.
\]
这一条件也等价于存在逐行真正多体纠缠的 $S+C+O$ 完整正交基。若 $d^2\mid m$，则可取等模 $S+C+O+H$ 完整基。
\end{theorem}
```

### lem:phase

```latex
\begin{lemma}\label{lem:phase}
在定理\ref{thm:main}的条件下，存在 $P\subseteq\Z_q$ 及 $w_p\in\T^d$（$p\in P$），使 $|P|=L(d)$，且对任意不同 $p,p'\in P$，有
\begin{align}
 S_0(p,p')&:=\sum_{b=0}^{d-1}\overline{w_p(b)}w_{p'}(b)=0,\label{eq:S0}\\
 S_1(p,p')&:=\sum_{b=0}^{d-1}\overline{w_p(b)}w_{p'}(b)\omega^{(p'-p)b}=0.\label{eq:S1}
\end{align}
\end{lemma}
\begin{proof}
分两种构造。

若 $d=rt$，其中 $2\le r\le t$，取 $P=\{0,\ldots,r-1\}$。将 $b$ 唯一表示为 $b=i+rh$，$0\le i<r$、$0\le h<t$，定义
\begin{equation}\label{eq:productphase}
 w_p(i+rh)=\zeta_r^{pi}\zeta_t^{ph}\omega^{-prh}.
\end{equation}
设 $\delta=p'-p$，则 $0<|\delta|<r\le t$。两组和分别为
\begin{align*}
 S_0(p,p')&=\left(\sum_{i=0}^{r-1}\zeta_r^{\delta i}\right)
 \left(\sum_{h=0}^{t-1}\zeta_t^{\delta h}\omega^{-\delta rh}\right)=0,\\
 S_1(p,p')&=\left(\sum_{i=0}^{r-1}\zeta_r^{\delta i}\omega^{\delta i}\right)
 \left(\sum_{h=0}^{t-1}\zeta_t^{\delta h}\right)=0.
\end{align*}
其中第一式由 $r$ 阶字符和消失，第二式由 $t$ 阶字符和消失。此构造适用于所有具有上述因子分解的 $d$，不局限于偶数；字符消去也不要求 $q$ 为奇数。

若 $d=2h+1$ 为奇数，则另有一个始终可行的双陪集构造。取 $P=\{0,1\}$，暂以 $-h\le k\le h$ 编号，令
\begin{equation}\label{eq:polygonphase}
 w_0(k)=1,\qquad w_1(k)=\e^{-\pi\ii k/q}c_{|k|},\qquad c_j\in\T.
\end{equation}
将 $k$ 与 $-k$ 配对后，$S_0(0,1)$ 与 $S_1(0,1)$（使用中心化下标时）均等于
\begin{equation}\label{eq:polygon}
 c_0+2\sum_{k=1}^{h}\cos(\pi k/q)c_k.
\end{equation}
设 $\theta=\pi/q$。因为 $5\le d\le q$，有 $h\ge2$ 且 $h\theta<\pi/2$，上述各长度均为正，最大长度为 $2\cos\theta$。又有
\[
 2\cos\theta-2\cos(2\theta)=4\sin(3\theta/2)\sin(\theta/2)\le1,
\]
其中右侧在 $0\le\theta\le\pi/5$ 上递增，并在 $\pi/5$ 处取值 $1$。因此最大长度不超过其余长度之和。由平面多边形闭合条件，存在单位复数 $c_j$ 使\eqref{eq:polygon}为零。为完整起见，给定非负长度 $l_1,\ldots,l_n$，可取到的合向量长度恰为区间 $[\max(0,2\max_j l_j-\sum_j l_j),\sum_j l_j]$。这是从一个长度出发逐次添加向量得到的：若已有合长度范围为 $[a,b]$，添加长度 $l$ 后，新的最大值为 $b+l$，最小值为 $\max(0,a-l,l-b)$，中间值由相位的连续变化取得。归纳即得上述区间。取合长度为零便得到所需相位。恢复 $b=k+h$ 的编号后，$S_0$ 不变，$S_1$ 仅乘以 $\omega^h$，故仍然为零。交换 $p,p'$ 时，两式取共轭即可。

若 $d$ 存在满足\eqref{eq:L}的因子 $r=L(d)$，用第一种构造；否则 $d$ 为奇数且 $L(d)=2$，用第二种构造。由于 $L(d)\le q$，所选陪集标签互异。\end{proof}
```

### lem:stitch

```latex
\begin{lemma}[相位拼接]\label{lem:stitch}
设 $q\ge5$ 为奇数。若 $d=d_1+\cdots+d_s\le q$，每个 $d_\nu\ge4$，则可以取连续陪集标签 $P=\{0,\ldots,r-1\}$ 并构造满足\eqref{eq:S0}--\eqref{eq:S1}的相位，其中 $r=\min_\nu L(d_\nu)$。因此 $L_*(d)$ 个陪集可同时达到。
\end{lemma}
\begin{proof}
对第 $\nu$ 块调用引理\ref{lem:phase}，并截取其前 $r$ 个连续标签，记局部相位为 $w_p^{(\nu)}$。设 $b_\nu=\sum_{j<\nu}d_j$，定义
\[
 w_p(b_\nu+t)=w_p^{(\nu)}(t),\qquad 0\le t<d_\nu .
\]
对 $p\ne p'$，记 $\delta=p'-p$。第一组和为各块 $S_0^{(\nu)}(p,p')$ 之和；第二组和为
\[
 \sum_{\nu=1}^s\omega^{\delta b_\nu}S_1^{(\nu)}(p,p').
\]
每个局部和都为零，故全局两组和皆为零。取式\eqref{eq:Lstar}中达到最大值的分拆即可。
\end{proof}
```

### cor:uniformLayers

```latex
\begin{corollary}[无整除假设的陪集数下界]\label{cor:uniformLayers}
设 $r\ge2$ 为整数。若 $q\ge d\ge3r^2+r-1$，则可取至少 $r$ 个陪集，且 $L_*(d)\ge r$。
\end{corollary}
\begin{proof}
若 $r\mid d$，则 $d/r\ge r$，由矩形构造得 $L(d)\ge r$。否则，设 $b=d\bmod r\in\{1,\ldots,r-1\}$，取 $t=r+b$ 与 $a=(d-(r+1)t)/r$。由于 $t\equiv d\pmod r$，$a$ 为整数。又因 $t\le2r-1$，
\[
 a\ge\frac{3r^2+r-1-(r+1)(2r-1)}r=r.
\]
于是 $d=ra+(r+1)t$，第一块的两个因子均不小于 $r$，第二块的两个因子均不小于 $r+1$。由式\eqref{eq:Lstar}得 $L_*(d)\ge r$。在两个块上均使用式\eqref{eq:productphase}的矩形构造并截取前 $r$ 个标签，按引理\ref{lem:stitch}证明中的分块求和公式拼接，得到 $r$ 个陪集。此处两块的矩形相位及分块求和均不依赖 $q$ 的奇偶性，故推论也适用于偶数 $q$；这只涉及相位层数，并不放宽定理\ref{thm:main}中七体构造的奇数阶假设。
\end{proof}
```

### prop:uniform

```latex
\begin{proposition}\label{prop:uniform}
每个由\eqref{eq:psi}定义的六体条件态均为二均匀态。
\end{proposition}
\begin{proof}
固定 $p,j,u,v$，按保留的两个系统分三类讨论。

\emph{情形1：保留 $A,B$。} 迹去四个核心系统后，由\eqref{eq:z}的单射性，所得约化态是 $q^3$ 个辅助态投影的等权平均。其矩阵元为
\begin{align*}
 (\rho_{AB})_{(a,b),(a',b')}
 &=\frac{\zeta_d^{ab-a'b'+j(a-a')}w_p(b)\overline{w_p(b')}}{d^2q^2}\\
 &\qquad\times\sum_{x,y\in\Z_q}\omega^{(a-a')h_A+(b-b')h_B}.
\end{align*}
由\eqref{eq:h}，映射 $(x,y)\mapsto(h_A,h_B)$ 的线性部分为
$\begin{pmatrix}2&-1\\1&-1\end{pmatrix}$，行列式为 $-1$，故在 $\Z_q^2$ 上是双射。由于 $0\le a,a',b,b'<d\le q$，差 $a-a'$、$b-b'$ 在 $\Z_q$ 中同时为零，当且仅当 $a=a',b=b'$。于是字符正交性给出 $\rho_{AB}=I_{d^2}/d^2$。

\emph{情形2：保留 $A,Z_i$ 或 $B,Z_i$。} 在同一陪集中，固定三个核心坐标即可由校验式确定第四个。因此被迹去的三个核心坐标一致时，两个核心字符串必完全相同，$Z_i$ 上的非对角项消失。对于每个固定的 $Z_i$ 符号，$x,y$ 可自由选取，而 $s$ 唯一确定，故恰有 $q^2$ 个支撑项。利用\eqref{eq:bell}的辅助单体约化，得到
\[
 \rho_{AZ_i}=\frac1{q^3}\sum_{s,x,y}\frac{I_d}{d}\otimes\proj{z_i}
 =\frac{I_{dq}}{dq},\qquad \rho_{BZ_i}=\frac{I_{dq}}{dq}.
\]

\emph{情形3：保留 $Z_i,Z_j$。} 记 $X=(x,y)^{\mathsf T}$，令
\[
 r_1=(1,0),\quad r_2=(0,1),\quad r_3=(-1,1),\quad r_4=(0,0).
\]
则 $z_i=s+r_iX+p\mathbf1_{i=3}$。任意两个 $r_i,r_j$ 之差至少有一个单位分量，因而每个给定的核心符号对恰对应 $q$ 个支撑项。由归一性可得 $\rho_{Z_iZ_j}$ 的对角元为 $q^{-2}$。

下面证明非对角元为零。记被迹掉的核心位置为 $k,l$，固定保留的两个符号对 $(z_i,z_j)$ 与 $(z_i',z_j')$。任一贡献项均满足 $z_k'=z_k,z_l'=z_l$。于是参数差 $\Delta X=X'-X$、$\Delta s=s'-s$ 满足
\begin{equation}\label{eq:shift}
 (r_k-r_l)\Delta X=0,\qquad \Delta s=-r_k\Delta X.
\end{equation}
设 $J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$。由于 $r_k-r_l$ 至少有一个单位分量，其核为循环模 $\{\tau J(r_k-r_l)^{\mathsf T}:\tau\in\Z_q\}$。另外，给定两个保留符号对的差以及被迹去坐标的零差后，整个 $z'-z$ 已确定，故由\eqref{eq:z}可知 $\Delta X,\Delta s$ 与求和变量无关。若考虑的是非对角元，则\eqref{eq:shift}中的 $\tau\ne0$。

固定 $(z_i,z_j)$ 后，所有 $X$ 恰可写成
\begin{equation}\label{eq:fiber}
 X=X_0+\sigma J(r_i-r_j)^{\mathsf T},\qquad \sigma\in\Z_q,
\end{equation}
相应 $s$ 由 $z_i$ 唯一确定。每个这样的 $(s,X)$ 加上已确定的 $(\Delta s,\Delta X)$，得到满足第二个符号对及迹去坐标一致条件的参数。因此非对角矩阵元正是沿\eqref{eq:fiber}的 $q$ 项求和；若两侧符号差不满足校验式，则根本没有贡献项。

辅助态内积为
\[
 \langle B_{p,j}(z)\mid B_{p,j}(z')\rangle
 =\frac1{d^2}\sum_{a,b=0}^{d-1}\omega^{a\Delta h_A+b\Delta h_B},
\]
只依赖 $\Delta X$，与 $\sigma$ 无关。线性相位的差也只依赖参数差。二次相位差为
\begin{align*}
 Q(X+\Delta X)-Q(X)
 &=X^{\mathsf T}\Delta X+\tfrac12\Delta X^{\mathsf T}\Delta X\\
 &=\text{常数}+\sigma\tau(r_i-r_j)(r_k-r_l)^{\mathsf T}.
\end{align*}
三种互补配对的内积如下（交换一对的顺序只改变符号）。
\begin{center}
\begin{tabular}{cclc}
\toprule
保留核心对 & 迹去核心对 & 差向量内积 & 取值\\
\midrule
$12$ & $34$ & $(1,-1)\cdot(-1,1)$ & $-2$\\
$13$ & $24$ & $(2,-1)\cdot(0,1)$ & $-1$\\
$14$ & $23$ & $(1,0)\cdot(1,0)$ & $1$\\
\bottomrule
\end{tabular}
\end{center}
这些取值在奇数模 $q$ 下均为单位。于是 $\kappa=\tau(r_i-r_j)(r_k-r_l)^{\mathsf T}\ne0$ 于 $\Z_q$，并有
\[
 \sum_{\sigma\in\Z_q}\omega^{\kappa\sigma}=0.
\]
此处只需 $\kappa\not\equiv0\pmod q$，并不要求 $\kappa$ 本身为单位。因此即使 $q$ 为合数，纤维上的字符和仍为零。将所有与 $\sigma$ 无关的因子提出，得到非对角矩阵元为零。故 $\rho_{Z_iZ_j}=I_{q^2}/q^2$。

三类分别覆盖 $1,8,6$ 个二体集合，命题得证。
\end{proof}
```

### prop:cross

```latex
\begin{proposition}\label{prop:cross}
设 $\alpha=(p,j,u,v)$、$\beta=(p',j',u',v')$ 为条件态的两个标签。对任意单体 $T\in\{A,B,Z_1,Z_2,Z_3,Z_4\}$，有
\begin{equation}\label{eq:cross}
 \Tr_{T^c}\ket{\psi_\alpha}\bra{\psi_\beta}=\delta_{\alpha\beta}\frac{I_{n_T}}{n_T},
\end{equation}
其中 $n_T$ 为系统 $T$ 的局部维数。特别地，全部 $L_*(d)dq^2$ 个条件态两两正交。
\end{proposition}
\begin{proof}
为便于比较，以下可计算 $\Tr_{T^c}\ket{\psi_\beta}\bra{\psi_\alpha}$，再取伴随即可。分同一陪集和不同陪集讨论。

\emph{情形1：$p=p'$。} 若保留 $A$ 或 $B$，四个核心坐标全部被迹掉，故两侧参数 $(s,x,y)$ 必须一致。设
\[
 K_T(x,y)=\Tr_{\{A,B\}\setminus T}\ket{B_{p,j'}(z)}\bra{B_{p,j}(z)}.
\]
由\eqref{eq:h}--\eqref{eq:bell}知 $K_T$ 与 $s$ 无关。所求交叉偏迹为
\begin{equation*}
 \frac1{q^3}\sum_{x,y}\omega^{(u'-u)x+(v'-v)y}K_T(x,y)
 \sum_{s\in\Z_q}\omega^{(j'-j)s}.
\end{equation*}
若 $j'\ne j$，由于 $d\le q$，末项为零。若 $j'=j$，则 $K_T=I_d/d$，再由 $x,y$ 的字符正交性得到\eqref{eq:cross}。

若保留 $Z_i$，则另外三个核心坐标一致，校验式迫使两个核心字符串完全相同。辅助态内积为
\[
 \langle B_{p,j}(z)\mid B_{p,j'}(z)\rangle
 =\frac1d\sum_{a=0}^{d-1}\zeta_d^{(j'-j)a}=\delta_{jj'}.
\]
若 $j'\ne j$，交叉偏迹为零。若 $j'=j$，固定保留的符号 $z_i=t$，$x,y$ 遍历全域，$s$ 唯一确定。因此该交叉偏迹为对角矩阵，其 $t$ 处的对角元为
\[
 \frac1{q^3}\sum_{x,y\in\Z_q}\omega^{(u'-u)x+(v'-v)y}
 =\frac{\delta_{u,u'}\delta_{v,v'}}q.
\]
这给出\eqref{eq:cross}。

\emph{情形2：$p\ne p'$。} 若保留辅助系统，则四个核心坐标都被迹去。两个不同校验值对应的核心支撑不相交，所以交叉偏迹为零。

若保留 $Z_i$，迹去的三个核心坐标一致；写 $\delta=p'-p$，并令 $\Delta z=z'-z$，$\Delta h_A=h_A(z')-h_A(z)$，$\Delta h_B=h_B(z')-h_B(z)$。由校验式以及 $h_A=z_1-z_3$、$h_B=z_1-z_2$，得到下表。
\begin{center}
\begin{tabular}{cccc}
\toprule
保留位置 & 唯一可能非零的 $\Delta z_i$ & $\Delta h_A$ & $\Delta h_B$\\
\midrule
$Z_1$ & $\delta$ & $\delta$ & $\delta$\\
$Z_2$ & $-\delta$ & $0$ & $\delta$\\
$Z_3$ & $\delta$ & $-\delta$ & $0$\\
$Z_4$ & $-\delta$ & $0$ & $0$\\
\bottomrule
\end{tabular}
\end{center}
相应每个贡献项的辅助内积为
\begin{align*}
 &\langle B_{p,j}(z)\mid B_{p',j'}(z')\rangle\\
 &\quad=\frac1{d^2}\left(\sum_{a=0}^{d-1}\zeta_d^{(j'-j)a}\omega^{a\Delta h_A}\right)
 \left(\sum_{b=0}^{d-1}\overline{w_p(b)}w_{p'}(b)\omega^{b\Delta h_B}\right).
\end{align*}
由表可知，第二个因子恰为 $S_0(p,p')$ 或 $S_1(p,p')$，均由相位条件\eqref{eq:S0}--\eqref{eq:S1}（引理\ref{lem:phase}或\ref{lem:stitch}）消失。因此所有贡献项逐项为零，毋须对剩余参数再求和。这里不需要额外假设频率 $-\delta$ 的相位和为零。

综上，\eqref{eq:cross}对全部六个单体成立。再对任一单体取迹，即得条件态的正交性。
\end{proof}
```

### lem:flag

```latex
\begin{lemma}\label{lem:flag}
任取上述条件态中的 $m$ 个互异态，$2\le m\le L_*(d)dq^2$，记为 $\psi_0,\ldots,\psi_{m-1}$。则七体态
\begin{equation}\label{eq:flag}
 \ket\Psi=\frac1{\sqrt m}\sum_{\alpha=0}^{m-1}\ket\alpha_M\ket{\psi_\alpha}
\end{equation}
为二均匀态，且在 $Z_3$ 上施加归一化 Fourier 变换后，所得态在标准乘积基下全支撑等模。
\end{lemma}
\begin{proof}
归一性由标记基的正交性得到。对于不含 $M$ 的任意二体集合 $T$，迹去 $M$ 后，由命题\ref{prop:uniform}有
\[
 \Tr_{T^c}\proj\Psi=\frac1m\sum_\alpha\Tr_{T^c\setminus\{M\}}\proj{\psi_\alpha}=\frac{I_{n_T}}{n_T}.
\]
对于 $T=\{M,X\}$，其中 $X$ 为原六个系统之一，由命题\ref{prop:cross}，
\begin{align*}
 \rho_{MX}&=\frac1m\sum_{\alpha,\beta}\ket\alpha\bra\beta\otimes
 \Tr_{X^c}\ket{\psi_\alpha}\bra{\psi_\beta}\\
 &=\frac{I_m}{m}\otimes\frac{I_{n_X}}{n_X}.
\end{align*}
此处 $X^c$ 在六体系统中取补。故 $\Psi$ 二均匀。

取 Fourier 变换 $F_q\ket z=q^{-1/2}\sum_{k\in\Z_q}\omega^{kz}\ket k$，令 $\Phi=F_q^{(Z_3)}\Psi$。每个 $\alpha$ 的标签记为 $(p_\alpha,j_\alpha,u_\alpha,v_\alpha)$。给定 $(\alpha,a,b,z_1,z_2,k,z_4)$，令 $s=z_4,x=z_1-z_4,y=z_2-z_4$，则变换前的 $z_3=s-x+y+p_\alpha$ 唯一确定。由\eqref{eq:bell}和\eqref{eq:psi}，相应系数等于
\begin{equation}\label{eq:flat}
 \frac{\zeta_d^{ab+j_\alpha a}w_{p_\alpha}(b)}{\sqrt{md^2q^4}}
 \omega^{Q(x,y)+u_\alpha x+v_\alpha y+j_\alpha s+a h_A+b h_B+kz_3}.
\end{equation}
该式每项非零，模长均为 $(md^2q^4)^{-1/2}$。故 $\Phi$ 全支撑等模，并由局部酉不变性仍为二均匀态。
\end{proof}
```

### lem:lift

```latex
\begin{lemma}\label{lem:lift}
设 $G=\prod_{i=1}^N\Z_{n_i}$，$D=|G|$。若存在全支撑等模 $k$-均匀态
\[
 \ket\Phi=D^{-1/2}\sum_{g\in G}u(g)\ket g,\qquad |u(g)|=1,
\]
则存在一组完整正交基，各基态与归一化行和均为 $k$-均匀态，且在同一乘积基下全支撑等模。
\end{lemma}
\begin{proof}
以 $\widehat G$ 表示字符群。对 $\lambda=(\lambda_1,\ldots,\lambda_N)\in\widehat G$，记
\[
 \chi_\lambda(g)=\prod_{i=1}^N\e^{2\pi\ii\lambda_i g_i/n_i},\qquad
 \ket{\Phi_\lambda}=D^{-1/2}\sum_{g\in G}u(g)\chi_\lambda(g)\ket g.
\]
字符正交性给出
\[
 \langle\Phi_\lambda\mid\Phi_\mu\rangle
 =D^{-1}\sum_{g\in G}\overline{\chi_\lambda(g)}\chi_\mu(g)=\delta_{\lambda\mu}.
\]
共有 $D$ 个基态，故构成完整正交基。字符调制是乘积对角酉，因而各基态均为 $k$-均匀态且等模。

对每个正整数 $n$，令 $\varepsilon_n=n\bmod2$，并定义经典二次相位序列（参见\cite{Chu1972}）
\begin{equation}\label{eq:cazac}
 c_n(j)=\exp\left(\frac{\pi\ii}{n}j(j+\varepsilon_n)\right).
\end{equation}
由于 $c_n(j+n)/c_n(j)=\exp(\pi\ii(2j+n+\varepsilon_n))=1$，该式定义于 $\Z_n$。对 $h\in\Z_n$，直接计算得
\[
 \sum_{j\in\Z_n}c_n(j+h)\overline{c_n(j)}
 =\e^{\pi\ii(h^2+\varepsilon_nh)/n}\sum_{j\in\Z_n}\e^{2\pi\ii hj/n}=n\delta_{h,0}.
\]
由此，对于归一化 Fourier 变换 $\widehat c_n(t)=n^{-1/2}\sum_j c_n(j)\e^{2\pi\ii jt/n}$，有
\[
 |\widehat c_n(t)|^2=\frac1n\sum_{h\in\Z_n}\e^{2\pi\ii ht/n}
 \sum_{j\in\Z_n}c_n(j+h)\overline{c_n(j)}=1.
\]
现在取 $c(\lambda)=\prod_{i=1}^N c_{n_i}(\lambda_i)$，将基态重新定相为 $\phi_\lambda=c(\lambda)\Phi_\lambda$。归一化行和为
\begin{align*}
 D^{-1/2}\sum_{\lambda\in\widehat G}\ket{\phi_\lambda}
 &=D^{-1/2}\sum_{g\in G}u(g)\left(\frac1{\sqrt D}\sum_{\lambda\in\widehat G}c(\lambda)\chi_\lambda(g)\right)\ket g\\
 &=D^{-1/2}\sum_{g\in G}u(g)\prod_{i=1}^N\widehat c_{n_i}(g_i)\ket g.
\end{align*}
由 $|\widehat c_{n_i}(g_i)|=1$，最后一式是对 $\Phi$ 施加乘积对角酉得到的态，故仍为全支撑等模 $k$-均匀态。证毕。
\end{proof}
```

### cor:mub

```latex
\begin{corollary}[两组互相无偏的均匀基]\label{cor:mub}
在引理\ref{lem:lift}的条件下，存在两组互相无偏的 $k$-均匀完整正交基，两组均与标准乘积基互相无偏；两组各自的归一化行和也都是全支撑等模 $k$-均匀态。
\end{corollary}
\begin{proof}
采用引理\ref{lem:lift}的 $\ket{\phi_\lambda}$。对 $\mu\in G$ 定义
\[
 \ket{\widetilde\phi_\mu}=D^{-1/2}\sum_{\lambda\in\widehat G}
 \chi_\lambda(\mu)\ket{\phi_\lambda}.
\]
这是酉 Fourier 变换，故得到完整正交基，且
$|\langle\phi_\lambda\mid\widetilde\phi_\mu\rangle|^2=1/D$。
展开系数，有
\[
 \ket{\widetilde\phi_\mu}=D^{-1/2}\sum_{g\in G}u(g)
 \prod_{i=1}^N\widehat c_{n_i}(g_i+\mu_i)\ket g .
\]
每个因子为单位模，故每个向量由 $\Phi$ 经乘积对角酉作用得到。两组基与标准乘积基都互相无偏。再用字符正交性，
$D^{-1/2}\sum_{\mu\in G}\ket{\widetilde\phi_\mu}=\ket{\phi_0}$，
为等模 $k$-均匀态。
\end{proof}
```

### prop:rows

```latex
\begin{proposition}[行数的三个层次]\label{prop:rows}
设各局部维数 $n_i\ge2$，存在全支撑等模 $k$-均匀种子 $\Phi$，且 $k\ge1$。则：
\begin{enumerate}
 \item 每个 $1\le R\le D$ 均有全支撑等模、逐行 $k$-均匀的 $S+O$ 阵列；
 \item 若 $R\mid D$，则存在等模 $S+C+O+H$ 阵列；
 \item 每个 $1\le R\le D$ 均有全量子列 $S+C+O$ 阵列。若种子真正多体纠缠，可令各行真正多体纠缠；第3项不保证等模或逐行 $k$-均匀。
\end{enumerate}
\end{proposition}
\begin{proof}
第1项由引理\ref{lem:lift}的字符基中选取任意 $R$ 行得到。对于第2项，由 $R\mid\prod_i n_i$，可以逐素数分配指数而取 $r_i\mid n_i$ 使 $R=\prod_i r_i$。取字符标签 $\lambda_i=(n_i/r_i)t_i$，其中 $t_i\in\Z_{r_i}$，以 $c_{r_i}(t_i)$ 给行定相，$r_i=1$ 时定义 $c_1(0)=1$。所得 $R$ 行仍两两正交并逐行均匀。归一化行和的第 $g$ 个系数为
\[
 \frac{u(g)}{\sqrt D}\prod_i \widehat c_{r_i}(g_i\bmod r_i),
\]
仍与种子相差乘积对角酉。第2项得证。

对于第3项，从字符基中选取 $R$ 个向量 $v_0,\ldots,v_{R-1}$，其中 $v_0=\Phi$。对 $\eta\in\T$，令
\[
 \phi_j=\frac1{\sqrt R}\left(v_0+\eta\sum_{b=1}^{R-1}\zeta_R^{jb}v_b\right),\quad 0\le j<R .
\]
酉换基保持 $O$ 与投影和，故保持 $S$；归一化行和恰为 $v_0$，故满足 $C$。在每个需保持纠缠的二分上，$v_0$ 的展平矩阵有非零二阶子式。将同一子式用于 $\sqrt R\phi_j$，得到关于 $\eta$ 的多项式，常数项非零。排除所有行与所需切分给出的有限个根，即得第3项。$R=1$ 直接取种子。
\end{proof}
```

### lem:gme

```latex
\begin{lemma}[七体真正多体纠缠]\label{lem:gme}
局部维数均至少为2的任意七体二均匀纯态，必真正多体纠缠。
\end{lemma}
\begin{proof}
若该态在某二分下分解成两个纯态，较小一侧含至多3方。含1或2方时，该侧须整体最大混合，与纯性矛盾。含3方时，该三方纯态本身须二均匀。设其维数为 $a,b,c\ge2$，依次考虑三种二对一划分的 Schmidt 秩，有 $ab\le c,ac\le b,bc\le a$。相乘得 $abc\le1$，矛盾。
\end{proof}
```

### lem:grapherr

```latex
\begin{lemma}[单点错误方向]\label{lem:grapherr}
对不同图标签 $t,t'$，若
\[
 t'-t\notin E_i:=\{a e_i+b\Gamma e_i:a,b\in\Z_q\},
\]
则 $\Tr_{Z_i^c}\ket t_\Gamma\bra{t'}_\Gamma=0$。其中 $e_i$ 为第 $i$ 个标准坐标向量。
\end{lemma}
\begin{proof}
令局部 Weyl 算子 $X_i^b\ket{z_i}=\ket{z_i+b}$，
$Z_i^a\ket{z_i}=\omega^{az_i}\ket{z_i}$。将 $z_i$ 平移后，可直接从图基系数看出 $X_i^bZ_i^a\ket t_\Gamma$ 与 $\ket{t+a e_i-b\Gamma e_i}_\Gamma$ 只差全局相位。故其与 $\ket{t'}_\Gamma$ 的内积只有在 $t'-t\in E_i$ 时才可能非零。局部 Weyl 算子线性张成第 $i$ 方全部算子，迹配对非退化，得到所述交叉偏迹判据。
\end{proof}
```

## 条件态定义
```latex
\subsection{定义与归一化}
记六个系统为 $A,B,Z_1,Z_2,Z_3,Z_4$，其局部维数为 $d,d,q,q,q,q$。对 $p\in P$ 和 $s,x,y\in\Z_q$，定义
\begin{equation}\label{eq:z}
 z=z_p(s,x,y)=(s+x,\ s+y,\ s-x+y+p,\ s).
\end{equation}
于是 $z_1-z_2+z_3-z_4=p$。反过来，每个满足此校验式的 $z$ 唯一对应 $(s,x,y)$。记
\begin{equation}\label{eq:h}
 h_A=z_1-z_3=2x-y-p,\qquad h_B=z_1-z_2=x-y.
\end{equation}
对 $0\le j<d$，令
\begin{equation}\label{eq:bell}
 \ket{B_{p,j}(z)}=\frac1d\sum_{a,b=0}^{d-1}
 \zeta_d^{ab+ja}w_p(b)\omega^{a h_A+b h_B}\ket{a,b}.
\end{equation}
这是标准 Fourier 最大纠缠态经过两侧的对角酉变换得到的态，因而其两个单体约化均为 $I_d/d$。

对 $u,v\in\Z_q$，定义
\begin{equation}\label{eq:psi}
 \ket{\psi_{p,j,u,v}}=\frac1{q^{3/2}}\sum_{s,x,y\in\Z_q}
 \omega^{Q(x,y)+ux+vy+js}\ket{B_{p,j}(z)}\ket{z},
 \qquad Q(x,y)=\frac{x^2+y^2}{2}.
\end{equation}
这里 $1/2$ 为 $2$ 在 $\Z_q$ 中的逆元。由\eqref{eq:z}的单射性及\eqref{eq:bell}的归一性，\eqref{eq:psi}为单位向量。


```
## 图基与整除等模分支
```latex
\subsection{图基及两个互补标签空间}
本节直接给出图码分支的原尺度证明，以区分定理\ref{thm:main}的等模改进和普通存在性。记 $X=\Z_q^4$。在四个 $q$ 维方上，取
\[
 \Gamma=\begin{pmatrix}
 0&1&0&1\\1&0&1&0\\0&1&0&-1\\1&0&-1&0
 \end{pmatrix},\qquad
 Q_\Gamma(z)=z_1z_2+z_2z_3-z_3z_4+z_4z_1.
\]
图基以 $t\in X$ 标号：
\[
 \ket{t}_\Gamma=q^{-2}\sum_{z\in X}
 \omega^{Q_\Gamma(z)+t\cdot z}\ket z.
\]
由字符正交性，这 $q^4$ 个向量构成等模正交基。对任一二对二划分 $T|T^c$，保留侧两个不同符号的相位差关于补集坐标的线性系数为
$(z_T-z'_T)^{\mathsf T}\Gamma_{T,T^c}$。三种划分对应跨割矩阵的行列式为 $\pm1,\pm2,\pm1$，在奇数阶环 $\Z_q$ 中均为单位，故所有非对角元由字符和消去，对角元均为 $q^{-2}$。因此每个图基向量均二均匀。

以下单点错误方向是有限阿贝尔群图码错误检测判据\cite{SW2001} 在本图基上的具体形式，为自包含起见给出直接证明。

\begin{lemma}[单点错误方向]\label{lem:grapherr}
对不同图标签 $t,t'$，若
\[
 t'-t\notin E_i:=\{a e_i+b\Gamma e_i:a,b\in\Z_q\},
\]
则 $\Tr_{Z_i^c}\ket t_\Gamma\bra{t'}_\Gamma=0$。其中 $e_i$ 为第 $i$ 个标准坐标向量。
\end{lemma}
\begin{proof}
令局部 Weyl 算子 $X_i^b\ket{z_i}=\ket{z_i+b}$，
$Z_i^a\ket{z_i}=\omega^{az_i}\ket{z_i}$。将 $z_i$ 平移后，可直接从图基系数看出 $X_i^bZ_i^a\ket t_\Gamma$ 与 $\ket{t+a e_i-b\Gamma e_i}_\Gamma$ 只差全局相位。故其与 $\ket{t'}_\Gamma$ 的内积只有在 $t'-t\in E_i$ 时才可能非零。局部 Weyl 算子线性张成第 $i$ 方全部算子，迹配对非退化，得到所述交叉偏迹判据。
\end{proof}

定义
\[
 U=\{(a,a,b,b):a,b\in\Z_q\},\qquad
 V=\{(a,-a,b,-b):a,b\in\Z_q\}.
\]
因为 $2$ 可逆，所以 $X=U\oplus V$。分别以
\[
 f_U(t)=(t_1-t_2,t_3-t_4),\qquad
 f_V(t)=(t_1+t_2,t_3+t_4)
\]
为其校验映射。对每个 $i$，将 $e_i,\Gamma e_i$ 经 $f_U$ 或 $f_V$ 映射后所得两列组成的 $2\times2$ 矩阵行列式均为 $\pm1$。为明确复核，四列的符号如下：
\begin{center}
\begin{tabular}{c cc cc}
\toprule
$i$&$f_U(e_i)$&$f_U(\Gamma e_i)$&$f_V(e_i)$&$f_V(\Gamma e_i)$\\
\midrule
1&$(1,0)$&$(-1,-1)$&$(1,0)$&$(1,1)$\\
2&$(-1,0)$&$(1,1)$&$(1,0)$&$(1,1)$\\
3&$(0,1)$&$(-1,1)$&$(0,1)$&$(1,-1)$\\
4&$(0,-1)$&$(1,-1)$&$(0,1)$&$(1,-1)$\\
\bottomrule
\end{tabular}
\end{center}
故 $U\cap E_i=V\cap E_i=\{0\}$（所有 $i$）。当图标签的非零差落在 $U$ 或 $V$ 中时，其任意单方交叉偏迹均为零。以上证明不依赖于 $q$ 为素数幂。

\subsection{Bell 标签耦合及普通区间}
取 $U$ 中 $d^2$ 个互不相同的标签 $a_j$（$0\le j<d^2$），这是可行的，因为 $|U|=q^2\ge d^2$。在两个 $d$ 维辅助方上取等模最大纠缠基 $\{\beta_j\}$，例如将 $j$ 与 $(r,t)\in\Z_d^2$ 一一对应，并取
\[
 \ket{\beta_{r,t}}=d^{-1}\sum_{a,b\in\Z_d}\zeta_d^{ab+ra+tb}\ket{a,b}.
\]
最大纠缠性与正交性直接由 Fourier 矩阵及字符正交性得到。对 $v\in V$，置
\[
 \ket{g_{j,v}}=\ket{\beta_j}\otimes\ket{a_j+v}_\Gamma .
\]
这些向量在任意单方上的交叉偏迹为 $\delta_{j,j'}\delta_{v,v'} I/n_T$。事实上，保留辅助方时全部图标签被迹去；$U\oplus V$ 的唯一分解保证只有相同 $(j,v)$ 才有贡献。保留核心方时，迹去辅助两方先给出 $\delta_{j,j'}$，当 $v\ne v'$ 时利用引理\ref{lem:grapherr}消去贡献。相同标签时的单方约化恒为最大混合。

现在对固定的 $v$，在 $j$ 指标上作 Fourier 换基：
\[
 \ket{g'_{\ell,v}}=\frac1d\sum_{j=0}^{d^2-1}
 \zeta_{d^2}^{\ell j}\ket{g_{j,v}},\qquad0\le\ell<d^2 .
\]
酉换基保持单方交叉偏迹的 Kronecker 条件。每个新向量还二均匀，理由如下。
\begin{itemize}
 \item 保留两个辅助方：图标签正交，故边缘是全部 $d^2$ 个 Bell 投影的等权平均，为 $I_{d^2}/d^2$。
 \item 保留一个辅助方和一个核心方：不同 $j$ 的图标签差落在 $U\setminus\{0\}$，单方交叉偏迹为零；相同 $j$ 的边缘为两个最大混合态的张量积。
 \item 保留两个核心方：迹去完整 Bell 方后，不同 $j$ 由 Bell 基正交性消去；相同 $j$ 的图态二均匀。
\end{itemize}
由此得到 $d^2q^2$ 个二均匀、且所有单方交叉偏迹满足所需条件的六体正交向量。任取 $m$ 个，与首方的标准基作等幅相干标记，
\[
 \ket\Psi=m^{-1/2}\sum_{\alpha=0}^{m-1}\ket\alpha_M\ket{g'_{\ell_\alpha,v_\alpha}} .
\]
按引理\ref{lem:flag}的偏迹计算（这里不需 Fourier 等模化）即得七体二均匀态。反向，由保留首方和任一 $q$ 维方时的 Schmidt 秩不等式，
\[
 mq\le d^2q^3,\qquad m\le d^2q^2.
\]
故普通种子区间精确。

从种子 $v_0=\Psi$ 补成任意正交基 $v_0,\ldots,v_{D-1}$，采用命题\ref{prop:rows}第3项的带相位 Fourier 换基，取 $R=D$。此时由完备性而非逐行均匀性保证 $S$；行和为种子保证 $C$；由引理\ref{lem:gme}及有限根排除保证每一行真正多体纠缠。这正是定理\ref{thm:ordinary}的普通完整基。反向，$C$ 给出二均匀行和，故同一 Schmidt 上界仍成立。更一般地，任意 $1\le R\le D$ 都可以从种子补出 $C+O$ 真正多体纠缠行族。但是，在普通存在性区间中尚未证明等模存在性的参数上，这一补基方法不保证 $R<D$ 时的 $S$，也不保证逐行二均匀性。

\subsection{等模整除分支}
若 $m=d^2s$，$1\le s\le q^2$，则选取 $V$ 中 $s$ 个不同的 $v$，对每个选中的 $v$ 保留全部未换基的 $g_{j,v}$。这些向量全支撑等模，且单方交叉偏迹已验证。除了辅助对 $AB$，它们的所有二体约化本身最大混合；$AB$ 的平均约化由完整 Bell 标签组保证最大混合。与首方标准基相干标记后，全部二体约化因此均为最大混合；种子的等模性也立即成立。应用引理\ref{lem:lift}得完整等模基，应用推论\ref{cor:mub}及命题\ref{prop:rows}得到相应强化。至此定理\ref{thm:ordinary}完全得证。


```
