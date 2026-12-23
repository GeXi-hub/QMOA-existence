# QMOA-003 · 五体三个相同局部维数

来源：I39:th:int。

归属：部分重合／其余范围候选。

文献及内部重叠：部分重合：q=b 内部第1号；q=ab≠6 由 Chen 2026 推论1(ii)，q=ab=6 可由四体六维二均匀态拆分推出；其余整除和比例族待查重。 V107边界：q=b归001；q=ab由Chen或四体六维母态拆分；q≥3且b=q归001；剩余：其余q=bt、b=2g/q=3g、整除子族扣除内部与文献交集。

证明状态：原稿证明已提取，完整独立数学复核未结束 V39 最新陈述与证明同步；改变条件的独立全证状态不自动升级。

[证明依赖](support-I39.md) · [本轮审查](../audit-v107.md) · [历史核查](../audit-v105.md)。

## 定理陈述

```latex
设 $a,b,q$ 为整数，$2\le a\le b\le q$。若下列条件之一成立：
\begin{enumerate}[label=(\alph*)]
\item $q=bt$，其中 $t$ 为整数且 $1\le t\le a$；
\item $b=2g,\ q=3g$，其中 $g\ge2$ 为整数；
\item $q\mid ab$，
\end{enumerate}
则存在参数为 $(a,b,q,q,q)$ 的 QMOA，且相应二均匀态可取为等模态。
```

## 原有证明

```latex
(a) 当 $t=1$ 时，由定理\ref{th:single}得结论。当 $t\ge3$ 或 $t=2,a\ge4$ 时，分别由引理\ref{lem:g}、\ref{lem:xi}在 $(b,b,b,b)$ 和 $(1,t,t,t)$ 上取 $a$ 个向量，再应用引理\ref{lem:combine}。当 $t=a=2$ 时，将四体 $2b$ 维二均匀态的一方拆成2维和 $b$ 维。余下的 $t=2,a=3$ 见附录\ref{app:ratio-three}。这些构造均得到等模态。

(b) 当 $a=2$ 时用引理\ref{pr:firsttwo}。当 $g=2$ 时，$a=3$ 由引理\ref{le:2c}取 $r=3,c=2$ 得到，$a=4$ 见附录\ref{app:four-proof}。

设 $g\ge3,a\ge3$。若 $a\le K(g)$，则取 $(g,g,g,g)$ 上的 $a$ 个向量，再由引理\ref{lem:xi}取 $(2,3,3,3)$ 上的 $a$ 个向量，应用引理\ref{lem:combine}即可。否则，写 $g=2h$，其中 $h\ge5$ 为奇数。此时 $a\le4h\le h^2$，改用 $(h,h,h,h)$ 和 $(4,6,6,6)$ 上的向量族，同样由这三个引理得结论。

(c) 若 $q$ 为奇数或四的倍数，应用引理\ref{le:diff}。否则写 $q=2r$，$r$ 为奇数。由于 $q\mid ab$，$a,b$ 至少有一个为偶数。若均为偶数，则 $r\mid(a/2)(b/2)$，将五比特圈图态与引理\ref{le:diff}给出的 $(a/2,b/2,r,r,r)$ 上的态逐方取张量积即可。

若恰有一个为偶数，分别以 $u,v$ 表示其中的奇数和偶数。置 $d=\gcd(v,q)$、$g=q/d$。因 $q\mid uv$，有 $g\mid u$，且 $g$ 奇、$d$ 偶。写 $u=g\alpha,v=d\beta$，则 $1\le\alpha\le d$、$1\le\beta\le g$。考虑
\[
 (\alpha,d,d,d,d),\qquad(g,\beta,g,g,g).
\]
第二组由定理\ref{th:single}（允许一维因子）得到，$g=1$ 时取一维态。第一组除 $d=2,\alpha=1$ 外也由该定理得到。将两态逐方取张量积，并按需交换前两方即可。

若 $d=2,\alpha=1$，则 $u=r\ge3$、$v=2\beta$。$\beta\ge2$ 时用引理\ref{le:2c}，$\beta=1$ 时将四体 $2r$ 维二均匀态的一方拆成 $r$ 维和2维即可。上述各构造均为等模二均匀态。
```


## V1.1.0 专项复核

分支(a)的t=1归001，t≥3或t=2,a≥4归006(a)交集；(b)g≥3,a≥3全由006(a)的一般母族推得。q=ab由Chen或四体六维母态拆分。其余比例特殊构造与q|ab非明文范围继续核查。

(a)全部t分支、三类比值附证，(b)小维及再分层，(c)环字符与奇偶分拆逐式复读；新增(4,4,6,6,6)全部十个约化矩阵精确验证。

[详细复核、证明补充及文献](../audit-foundations-v110.md) · [有限精确验证](../verify_foundations_v110.py)
