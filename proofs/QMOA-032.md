# QMOA-032 · 降低一般参数构造的维数门槛

来源：III24:th:lowcap。

归属：部分重合／其余范围候选。

文献覆盖：与31号重合处不重复计数。Feng 逐素数层要求 M|m；五个原稿实例仅7、9、9、7、25个m满足层平衡，其中7、9、9、7、20个通过AG或定理20测试。非整除连续范围是优先原创候选，非全球首创认证。

证明状态：V24 全证明链逐式复核通过：低段核、phaseplane、谱批次（k=2和k≥3）、Gauss系数、方向回填与容量分配。五种群的30个删项集合精确有理数复算；有限测试不替代一般证明。未形式化、未外审。

[证明依赖](support-III24.md) · [第31、32号专项复核](../audit-31-32-v106.md) · [审查](../audit-v106.md)。

## 定理陈述

```latex
设 $k\ge2$、$s_1,\ldots,s_k\ge2$，记 $s=\min_i s_i$、$M=\prod_i s_i$，并假设 $s\mid s_i$ 对所有 $i$ 成立。令 $p_*$ 为 $M$ 的最小素因子，记
\[
 C_*=\prod_{p\mid M,\ p\ne p_*}\frac p{p-1}.
\]
假设正整数 $Q$ 满足下列条件：
\begin{enumerate}[label=(\roman*)]
\item $(M/s)^2\mid Q$；
\item $Q$ 的每个极大素数幂因子均不小于 $2k$，且对每个 $p\mid M$ 有 $p^{v_p(Q)}\ge2kp$；
\item
\begin{equation}
 Q\ge\max\left\{sM,\ \frac{M^2}{s^2}C_*,\
 \frac{M}{s}\sqrt{(2M-1)C(k,M)}\right\}.
\end{equation}
\end{enumerate}
则对任意正整数 $R$ 和整数 $m\ge2$，
\[
 \operatorname{QMOA}(R,2k+1,(m,Q^{[k]},Qs_1,\ldots,Qs_k),k)
\]
存在当且仅当 $M\le m\le Q^2s^2/M$。
```

## 原有证明

```latex
必要性由式~\eqref{eq:exact} 得到。以下证明充分性。令 $D_p=v_p(M)$、$a_p=v_p(s)$、$\ell_p=D_p-a_p$、$d_p=\lceil\log_p(2k)\rceil$、$t_p=v_p(Q)$，写 $Q=u\prod_{p\mid M}p^{t_p}$，其中 $\gcd(u,M)=1$。由条件 (i)、(ii) 得
\[
 t_p\ge\max(2\ell_p,d_p+1),\qquad
 2\ell_p\ge D_p.
\]
后式来自 $D_p\ge k a_p$。因此可在各域选择引理~\ref{lem:tracephase} 中的 $H_p$（维数 $D_p$ 或 $\ell_p$）及 $W_p$。条件 (iii) 还给出
\[
 Q\ge sM,\quad \frac{Qs^2}{M^2}\ge C_*,\quad
 \frac{Q^2s^2}{M^2 C(k,M)}\ge2M-1.
\]
这些是以下构造的全部参数条件，并不需要定理~\ref{th:indep} 的假设。以下将 $s_i$ 维因子的坐标记为 $x$，以 $a$ 表示 Weyl 平移参数。

\noindent\textbf{(1) 第一子系统的局部维数较小时的构造。}
将各 $A_{i,p}$ 写成共同分量（$a_p>0$ 时为 $\F_{p^{a_p}}$，$a_p=0$ 时为零空间）与剩余向量空间之和，令 $\Delta$ 为所有共同分量的对角子群。$|\Delta|=s$，其每个非零元素在所有 $s_i$ 维张量因子上都非零。取逐素数分量线性满射 $\pi:A\to H'$，核为 $\Delta$，其中 $H'_p$ 取生成元的前 $\ell_p$ 个幂的张成。对每个 $p\mid M$，令 $U'_p$ 为 $W_pH'_p$ 的线性张成在迹配对下的正交补；在 $u$ 对应各域中取整个域。令 $U'$ 为这些加法群的直积，把 $\gamma$ 按 $F/U'$ 的陪集分组。若两个指标 $\gamma,\gamma'$ 属于同一陪集，则其差在 $U'$ 中，且当 $\delta\in H'$ 时有
\[
 K_{\gamma,T}(\delta)=K_{\gamma',T}(\delta).
\]
这是因为式~\eqref{eq:k-move} 中决定指标相位的乘积属于 $W_pH'_p$ 的线性张成，指标之差与之迹正交。故这一相等对全部保留集 $T$ 同时成立。每个 $\gamma$ 以 $F/H'$ 的陪集代表 $b$ 编号。每组可取的 $(\gamma,b)$ 的个数至少为
$B=u^2\prod_p p^{2t_p-2\ell_p-d_p+1}$，且所有组可选向量的总数恰为 $Q^2s/M$：事实上 $|H'|=M/s$，每个 $\gamma$ 有 $Qs/M$ 个陪集代表；而 $|U'|\ge u\prod_{p\mid M}p^{t_p-\ell_p-d_p+1}$，乘以每个指标的陪集数，正好得到所列的下界。在每个非空组中取 $M\le r$ 个不同的 $(\gamma,b)$，把 $A$ 的元素按 $0,\ldots,M-1$ 编号为 $\beta(x)$。设 $e$ 遍历所有选定的 $(\gamma,b)$，$j(e)$ 是该组内从 $0$ 到 $r(e)-1$ 的编号，$r(e)$ 是该组的选取数，$m$ 是各组选取数之和。定义
\[
 \Psi_{\rm low}=\frac1{\sqrt{mM}}
 \sum_{e,x}\omega_{r(e)}^{j(e)\beta(x)}
      \ket e\,g_{\gamma(e),b(e)+\pi(x)}\ket x.
\]
令 $\phi_e$ 为上式中固定 $e$ 的归一化向量，即
\[
 \phi_e=M^{-1/2}\sum_{x\in A}\omega_{r(e)}^{j(e)\beta(x)}
 \ket e\,g_{\gamma(e),b(e)+\pi(x)}\ket x .
\]
将 $Y_i$ 与 $A_i$ 合为一列。任取 $k$ 列的下标集 $S$，仍记 $T$ 为所含原 $Q$ 维因子，$J=\{i:Y_i\in T\}$，$s_J=\prod_{i\in J}s_i$，$T_{ee'}=\Tr_{S^c}(\dy{\phi_e}{\phi_{e'}})$。

若保留第一子系统，$|T|=k-1$。由引理~\ref{lem:cauchy}，非零项须满足 $e=e'$、$\pi(x-x')=0$、$x_{J^c}=x'_{J^c}$。由于 $x-x'\in\Delta$ 且 $J^c\ne\varnothing$，故 $x=x'$。于是
\begin{align*}
 T_{ee'}&=\delta_{ee'}\proj{e}\otimes
 \frac{I_{Q^{k-1}}}{MQ^{k-1}}\otimes\sum_x\proj{x_J}
 =\delta_{ee'}\proj{e}\otimes\frac{I_{Q^{k-1}s_J}}{Q^{k-1}s_J},\\
 d_S\sum_{e,e'}T_{ee'}&=mI_S.
\end{align*}
若不保留第一子系统，$|T|=k$，则 $T_{ee'}=0$ 对 $e\ne e'$ 成立。固定一个取了 $r$ 个标号的组 $C$，记其指标代表为 $\gamma_C$。对 $x_{J^c}=x'_{J^c}$，该组相应的矩阵系数之和为
\[
 \frac1M K_{\gamma_C,T}(\pi(x-x'))
 \sum_{j=0}^{r-1}\omega_r^{j(\beta(x)-\beta(x'))}
 =\frac{r\delta_{xx'}}{MQ^k}I_{Q^k}.
\]
最后一个等号由 $\beta$ 的单射性及 $r\ge M$ 得到。因各组选取数之和为 $m$，故
\[
 \sum_{e,e'}T_{ee'}=\frac{m}{MQ^k}I_{Q^k}\otimes\sum_x\proj{x_J}
 =\frac{m I_S}{Q^ks_J},
 \qquad d_S\sum_{e,e'}T_{ee'}=mI_S.
\]
故上述 $m$ 个向量构成所需的 $m$ 行 QMOA。设各组可选向量数分别为 $b_1,\ldots,b_l$，由题设及上述估计，每个 $b_i\ge2M-1$。取前 $j$ 组非空时，所得标号数遍历 $[jM,\sum_{i=1}^j b_i]$。当 $j<l$ 时，由
$\sum_{i=1}^j b_i+1\ge j(2M-1)+1\ge(j+1)M$，
知相邻整数区间相接。因此各组标号数之和遍历
$[M,\sum_{i=1}^l b_i]=[M,Q^2s/M]$。


\noindent\textbf{(2) 投影和的构造。}
在引理~\ref{lem:lowbatch} 中取 $H_p$ 为生成元的前 $D_p$ 个幂的张成，固定其中的 $\iota$、$P_z$、$D_a$ 及配对特征标 $\chi$，其中
$D_a=\sum_z\chi(-a,z)P_z$，满足式~\eqref{eq:density}。
每组可安排 $L_{\rm batch}=Qs^2/M^2$ 向量组，每个向量组含 $M$ 个第一列符号。
以下只使用该引理给出的两类投影和，不再改变式~\eqref{eq:ind-state} 的阵列构造。
\noindent\textbf{(3) 非对角元的消去。}
式~\eqref{eq:spectralbatch} 中可选系数 $p\,1_{\tau=\tau_0}$，也可以取
\[
 1+b(p\,1_{\tau=\tau_0}-1),\qquad 0\le b\le1 .
\]
令 $f(j)=\omega_p^{\tau_0j}$ 即得第一种系数。对第二种系数，平移指标后只须 $\tau_0=0$。$p=2$ 时用 $(1,b+i\sqrt{1-b^2})$。$p$ 奇时令 $A_0=1+(p-1)b$。对 $j\ne0$ 取 $f(j)=x+i\sqrt{1-x^2}\left(\frac{j}{p}\right)$，其中括号表示二次特征。若 $p\equiv1\pmod4$，取 $x=(\sqrt{pA_0}-1)/(p-1)$ 及 $f(0)=1$；若 $p\equiv3\pmod4$，取 $x=\sqrt{(pA_0-1)/(p^2-1)}$ 及 $f(0)=x+i\sqrt{1-x^2}$。记 $y=\sqrt{1-x^2}$，$G(t)=\sum_{j\ne0}(\frac jp)\omega_p^{-tj}$。则
\[
 p\widehat f(0)=f(0)+(p-1)x,\qquad
 p\widehat f(t)=f(0)-x+iyG(t)\quad(t\ne0).
\]
当 $p\equiv1\pmod4$ 时，$p\widehat f(0)=1+(p-1)x=\sqrt{pA_0}$，且 $G(t)$ 为实数。当 $p\equiv3\pmod4$ 时，$p\widehat f(0)=px+iy$，其模的平方为 $1+(p^2-1)x^2=pA_0$，且 $G(t)$ 为纯虚数。由乘法换元，$|G(t)|$ 对 $t\ne0$ 为常数。当 $p\equiv1\pmod4$ 时，两项 $f(0)-x$、$iyG(t)$ 分别为实数和纯虚数；当 $p\equiv3\pmod4$ 时，两项的位置恰好互换。故两种情形均有
$|p\widehat f(t)|^2=|f(0)-x|^2+y^2|G(t)|^2$（$t\ne0$），从而所有非零指标同模。由 Parseval 等式 $\sum_t p|\widehat f(t)|^2=p$，得
\[
 p|\widehat f(0)|^2=A_0,\qquad
 p|\widehat f(t)|^2=\frac{p-A_0}{p-1}=1-b\quad(t\ne0).
\]
这正是所需的系数。

在 $\gamma=0$ 的一个完整的向量组删去由 $\mathcal E\subseteq A$ 编号的投影 $P_z$，记 $|\mathcal E|=r$。对每个一维子空间的直积 $L_0$ 上，令
\[
 H_{L_0}(\tau)=\frac1M\sum_{z\in\mathcal E}
 \prod_{p\in J}\bigl(p\,1_{\tau_p=\lambda_p(z)}-1\bigr).
\]
为核对 Fourier 系数，记
\[
 L_0^\times=\{a\in L_0:a_p\ne0\text{ 对每个 }p\in J\}.
\]
由 $p1_{\lambda_p(x)=\lambda_p(z)}-1=\sum_{t\in\F_p^\times}\omega_p^{t(\lambda_p(x)-\lambda_p(z))}$，有
\[
 H_{L_0}((\lambda_p(x)))=\frac1M\sum_{z\in\mathcal E}
   \sum_{a\in L_0^\times}\chi(a,x-z).
\]
因此结合 $D_a$ 的定义，利用 $L_0^\times=-L_0^\times$，确切地得到
\[
 \begin{aligned}
 \sum_x H_{L_0}((\lambda_p(x)))P_x
 &=\frac1M\sum_{z\in\mathcal E}\sum_{a\in L_0^\times}
      \chi(-a,z)D_{-a}\\
 &=\frac1M\sum_{z\in\mathcal E}\sum_{a\in L_0^\times}
      \chi(a,z)D_a .
 \end{aligned}
\]
每个 $a\ne0$ 都由其非零素数分量及这些分量张成的直线唯一确定一个 $L_0$，故各 $L_0^\times$ 分割 $A\setminus\{0\}$，对各式求和即得所删投影算子之和减去 $(r/M)I_M$ 后的矩阵。

令 $p_0=\min J$、$P'=\prod_{p\in J\setminus\{p_0\}}p$。固定其他截面 $\tau'$, 将 $H_{L_0}(\tau_0,\tau')/P'$ 记为 $h(\tau_0)$。其在 $\F_{p_0}$ 上的和为零，且极差至多为 $p_0$，因为固定其余截面后，任取两值的第一因子之差的模至多为 $p_0$，其余乘积的模至多为 $P'$，且 $r\le M$。在除一个达到最小值的截面之外的 $p_0-1$ 个截面分别使用一个向量组：其余素数取指定的系数，$p_0$ 取上述第二种系数，参数为 $(h(\tau_0)-\min h)/p_0$。为核实标量项，固定 $\tau'$，记 $b_t=(h(t)-\min h)/p_0$，则
\[
 \sum_{t\in\F_{p_0}} b_t=-\min h,qquad
 \sum_t b_t(p_0 1_{\tau_0=t}-1)=h(\tau_0).
\]
由于至少一个 $b_t=0$，每个截面可固定使用 $p_0-1$ 个向量组（未使用的系数取零）。其余素数的形如 $p1_{\tau=t}$ 的系数乘积为 $P'1_{\lambda'=\tau'}$，于是该截面的修正恰为 $H_{L_0}(\tau_0,\tau')$，常数项为 $(p_0-1)P'1_{\lambda'=\tau'}$。对所有截面求和后，常数项为 $(p_0-1)P'$，这与非对角修正无关。因此由 $(p_0-1)P'$ 个向量组完成方向 $L_0$ 的修正。所有向量组的除单位矩阵项外的部分均只支持在 $L_0$ 上，求和后只剩在每个 $p\in J$ 上非零的那些指标。

\noindent\textbf{(4) 向量的选取及第一子系统的局部维数。}
每个 $p\mid M$ 对应的有限域取 $\epsilon_p\ne0$ 且 $\epsilon_p\in W_p^\perp$。对非零 $n\in A$ 选指标 $\gamma(n)$，其 $p$ 分量为 $\epsilon_p/\iota_p(n_p)$（$n_p\ne0$）或零，其余有限域全取零。指标互异。若 $n$ 生成 $L_0$，则对任意 $v\in L_0$ 和 $k$ 个 $Q$ 维张量因子的保留集 $T$，有
$K_{\gamma(n),T}(\iota(v))=K_{0,T}(\iota(v))$，
因为每个 $\gamma(n)_p\iota_p(v_p)$ 是 $\epsilon_p$ 的素域倍数。故可在这些指标下选取相应向量组。方向 $L_0$ 有 $\prod_{p\in J}(p-1)$ 个对应指标，恰是该方向中每一分量均非零的向量数。所需向量组数与指标数之比为
\[
 \frac{(p_0-1)P'}{\prod_{p\in J}(p-1)}
 =\prod_{p\in J\setminus\{p_0\}}\frac p{p-1}\le C_*.
\]
每个指标下可选的向量组数 $Qs^2/M^2$ 是整数且不小于 $C_*$，所以允许将整数个所添加的向量组分配至上述各组。不同方向的全非零分量向量互不相交，而 $n\mapsto\gamma(n)$ 单射，故所选指标无重复；组零单独保留作删项。虽然所添加的各向量组可能分布于不同指标，仍可逐方向在式~\eqref{eq:ind-gram} 中合并：每个向量组的投影算子之和在正交基下的系数仅依赖 $\lambda_p$，故其非零矩阵元素满足 $\iota(x-x')\in\iota(L_0)$（由式~\eqref{eq:density} 及特征标展开）。对这些元素，所有分配指标的交叉偏迹与组零完全相同。因此把该方向各向量组的投影和相加，除单位矩阵项外的部分恰为前面计算出的方向投影；再对所有方向求和，便精确消去被删除的全部非对角元。非对角元为零的标量部分无需这一等式。这就得到所需的交叉偏迹等式。

对每个非空 $J\subseteq\mathcal P$，记 $p_J=\min J$。素数分量 $A_p$ 的一维 $\F_p$ 子空间共有 $(p^{D_p}-1)/(p-1)$ 个，故具有非零分量集合 $J$ 的方向共有 $\prod_{p\in J}(p^{D_p}-1)/(p-1)$ 个。每个方向固定用 $(p_J-1)\prod_{p\in J\setminus\{p_J\}}p$ 个向量组（系数为零时也保留相应向量组）。因此可取固定的所添加的向量组数
\[
 N_0=\sum_{\varnothing\ne J\subseteq\mathcal P}
 \left(\prod_{p\in J}\frac{p^{D_p}-1}{p-1}\right)
 (p_J-1)\prod_{p\in J\setminus\{p_J\}}p .
\]
此数不依赖于删去的向量数 $r$ 或删去的投影集合。每个方向所用向量组数与该方向全非零分量的向量数之比不超过 $C_*$，而这些向量恰好分割 $A\setminus\{0\}$，所以
$N_0\le C_*(M-1)\le (Qs^2/M^2)(M-1)$。
预先选取 $N_0$ 个向量组及另一个向量组，从后者删去 $r$ 个向量，再按所删向量确定前 $N_0$ 组的系数。其余完整的向量组可任意选取。记 $N=QL_{\rm batch}$。取 $N_0$ 个所添加的向量组、一个删去 $r$ 项的向量组及 $j$ 个其余完整的向量组，则
\[
 m=M(N_0+j+1)-r,\qquad 0\le r\le M,\quad 0\le j\le N-N_0-1.
\]
由上述向量组数的上界 $N_0\le L_{\rm batch}(M-1)<N$（$Q\ge sM$），可按所列范围选取 $j$。对于每个固定的 $j$，令 $r$ 从 $0$ 取到 $M$，则 $m$ 遍历
\[
 [M(N_0+j),M(N_0+j+1)].
\]
当 $j$ 从 $0$ 取到 $N-N_0-1$ 时，这些区间的右端点与下一区间的左端点相等，故其并为 $[MN_0,MN]$。
又 $MN_0\le Qs^2(M-1)/M<Qs^2\le Q^2s/M$，故两种构造合计给出所有满足 $M\le m\le Q^2s^2/M$ 的整数 $m$。
对以上两种构造所得的 $m$ 个单位向量 $\phi_e$，任取 $|S|=k$。当第一列属于 $S$ 时，由前述偏迹验证（第二种构造应用引理~\ref{lem:gram}），有
$T_{ee'}=\delta_{ee'}\proj e\otimes I_{S\setminus\{0\}}/d_{S\setminus\{0\}}$。
当第一列不属于 $S$ 时，对第一列取偏迹得 $T_{ee'}=0$（$e\ne e'$）。第一种构造的矩阵系数之和已由前文直接求得。对于第二种构造，由式~\eqref{eq:ind-gram} 及相应交叉偏迹的相等关系，当 $x\ne x'$ 时，
\[
 \sum_\gamma (G_\gamma)_{xx'}K_{\gamma,T}(\iota(x-x'))=0.
\]
当 $x=x'$ 时，由 $K_{\gamma,T}(0)=I_{Q^k}/Q^k$ 及 $\sum_\gamma(G_\gamma)_{xx}=m/M$，对应矩阵系数为 $mI_{Q^k}/(MQ^k)$。对 $x$ 求和即得 $\sum_e T_{ee}=mI_S/d_S$。因此在两种情形下，均有
\[
 d_S\sum_{e,e'}\Tr_{S^c}(\dy{\phi_e}{\phi_{e'}})=mI_S.
\]
于是得到所需的 $m$ 行 QMOA，再由第二节得到任意 $R$ 行的结论。
```


## V1.0.7 归属边界

与31号重合处不重复计数。Feng 逐素数层要求 M|m；五个原稿实例仅7、9、9、7、25个m满足层平衡，其中7、9、9、7、20个通过AG或定理20测试。非整除连续范围是优先原创候选，非全球首创认证。 V107边界：与031重叠处一次计；逐层已知测试通过者；剩余：优先非整除全区间，尤其较低Q且031不适用。
