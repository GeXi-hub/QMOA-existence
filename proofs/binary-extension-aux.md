# III22:prop:twoextend 条件扩张

归 QMOA-023。Rains 已给出普通距离二码的四倍维数扩张，但原命题保持逐态二均匀和指定双点压缩条件。

```latex
\begin{proposition}\label{prop:twoextend}
设 $\{\phi_e:1\le e\le K\}$ 为 $n$ 个二维方上的向量族，$P$ 为其张成空间的正交投影。若存在两个不同位置 $i,j$，使得
\begin{equation}\label{eq:pairzero}
 PZ_iZ_jP=0,
\end{equation}
则在 $n+2$ 个二维方上存在大小为 $4K$ 的向量族，其张成空间的正交投影 $P'$ 仍满足 $P' Z_iZ_jP'=0$。此扩张可反复应用。
\end{proposition}
\begin{proof}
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
\end{proof}
```