---
title: "楕円関数の代数的構造 — 零点・極と関数体"
summary: "Weierstrass関数の三次方程式、零点と極の配置条件、シグマ関数による因数分解と関数体を導く。"
publishedAt: 2026-11-30T00:41:00+09:00
updatedAt: 2026-11-30
area: "Mathematics"
field: mathematics
kind: theory
topics: ["elliptic functions","elliptic curves","complex analysis"]
status: growing
---

[周期格子から楕円関数へ](/notes/elliptic-period-lattice/) で構成した $\sigma,\zeta,\wp$ を用いる。周期格子を $\Lambda=\mathbb Z\omega_1+\mathbb Z\omega_2$ とし、$G_n=\sum_{\omega\in\Lambda\setminus\{0\}}\omega^{-n}$ と書く。$\wp$ は各格子点に二位の極を持つ偶関数である。

## 1. 極の位数と三次方程式

$\wp$ と $\wp'$ はそれぞれ二位、三位の極を持つ。その冪の位数が初めて一致するのは $\wp^3$ と $(\wp')^2$ である。そこで六位の極を相殺する組合せを探す。

$A=3G_4,\ B=5G_6$ とすれば、シグマ関数の展開から

$$
\wp=z^{-2}+Az^2+Bz^4+O(z^6),\qquad
\wp'=-2z^{-3}+2Az+4Bz^3+O(z^5).
$$

従って

$$
\begin{aligned}
(\wp')^2&=4z^{-6}-8Az^{-2}-16B+O(z^2),\\
4\wp^3&=4z^{-6}+12Az^{-2}+12B+O(z^2).
\end{aligned}
$$

差に $20A\wp$ を加えればすべての極が相殺される。二重周期的な整関数は定数なので

$$
(\wp')^2-4\wp^3+20A\wp=-28B.
$$

不変量 $g_2=60G_4,\ g_3=140G_6$ を用いると

$$
\boxed{(\wp')^2=4\wp^3-g_2\wp-g_3}.
$$

三次式の形は極の位数、偶奇性、定数項をゼロとする正規化から決まっている。シグマ関数に $e^{az^2}$ を掛けた場合は $\widetilde\wp=\wp-2a$ となるため、三次式に二次項が現れる。これは曲線の座標の平行移動に対応する。

$x=\wp(z),\ y=\wp'(z)$ とおけば $y^2=4x^3-g_2x-g_3$ という曲線を得る。正方格子では $G_6=0$、三角格子では $G_4=0$ となり、格子の回転対称性が三次式に現れる。

三次曲線と楕円積分の対応、およびJacobi関数との変数変換については [楕円関数の統一](/notes/elliptic-unification/) で扱う。

## 2. 楕円関数の因数分解

指定した零点と極を持つ楕円関数が存在するための必要十分条件を求める。

### 個数と位置の制約

非零の楕円関数 $f$ の基本領域 $D$ 内の零点を $a_1,\ldots,a_N$、極を $b_1,\ldots,b_M$ とする。位数に応じて重複して数え、境界には零点も極もないとする。$F=f'/f$ は二重周期的で、留数定理と対辺の相殺により

$$
N-M=\frac1{2\pi i}\oint_{\partial D}F(z)\,dz=0.
$$

位置の制約を得るためには $zF(z)$ を積分する。頂点を $c,c+\omega_1,c+\omega_1+\omega_2,c+\omega_2$ とすると

$$
\begin{aligned}
\sum_j a_j-\sum_j b_j
&=\frac1{2\pi i}\oint_{\partial D} zF(z)\,dz\\
&=\frac1{2\pi i}\left(
\omega_1\int_c^{c+\omega_2}F(z)dz
-\omega_2\int_c^{c+\omega_1}F(z)dz\right).
\end{aligned}
$$

各積分は $f$ の値が原点の周りを何周するかを表し、$2\pi i$ の整数倍になる。従って

$$
\boxed{N=M,\qquad \sum_j a_j-\sum_j b_j\in\Lambda}.
$$

種数1におけるAbelの定理の具体的な形である。零点と極が各二つの場合、代表点を適切に選べば両者の中点が一致する。

![零点と極の位置の総和条件](/figures/mathematics/elliptic-divisor.svg)

*総和が等しくなるように選んだ代表点の一例。*

周期格子 $\Lambda=\mathbb Z+i\mathbb Z$ を例に取る。零点と極を各一つずつ置く場合、$a-b\in\Lambda$ が必要である。これはトーラス上で同一点という意味なので、零点と極は相殺される。

一方、零点を $a_1=1/4,\ a_2=-1/4$、極を $b_1=i/4,\ b_2=-i/4$ とすると、両者の総和は0である。異なる位置に零点と極を持つ非定数の楕円関数を構成できる。

零点だけを $a_2=1/3$ に変更すれば、総和の差は $7/12$ となり格子に属さない。この配置を持つ楕円関数は存在しない。

### 十分性と一意性

この条件を満たす点の配置に対して

$$
Q(z)=\frac{\prod_{j=1}^N\sigma(z-a_j)}
{\prod_{j=1}^N\sigma(z-b_j)}
$$

を考える。準周期変換則を適用すると、分子と分母の因子数が等しいことから $z$ に依存する項と符号が相殺され、

$$
Q(z+\omega_k)=
e^{-\eta_k(\sum_j a_j-\sum_j b_j)}Q(z)
$$

となる。位置の総和の差は格子に属するため、$N>0$ なら一つの代表点を格子ベクトルだけ移動させて $\sum a_j=\sum b_j$ とできる。零点・極の配置は変化せず、$Q$ は二重周期的になる。$N=0$ の場合は空積で定数となる。

同じ配置を持つ楕円関数同士の商は特異点を除去すれば整関数かつ二重周期的であるから、定数である。よって任意の非零楕円関数について

$$
\boxed{f(z)=C\frac{\prod_j\sigma(z-a_j)}{\prod_j\sigma(z-b_j)}}
$$

が成立する（総和の等しい代表点を選ぶ）。

一般の整関数では零点を指定しても $e^{g(z)}$ の自由度が残るが、楕円関数では周期空間のコンパクト性によって定数倍にまで制限される。

### 応用：加法公式の一つ

$a\notin\Lambda$ とする。$\wp(z)-\wp(a)$ は偶性により $\pm a$ に零点を持ち、原点には二位の極を持つ。半周期で二点が一致する場合には偶性と周期性から零点は少なくとも二位となる。零点の総数は2なので他に零点はない。因数分解と $z\to0$ での主要部の比較により

$$
\boxed{\wp(z)-\wp(a)=
-\frac{\sigma(z-a)\sigma(z+a)}
{\sigma(z)^2\sigma(a)^2}}.
$$

これは三角関数の恒等式

$$
\frac1{\sin^2z}-\frac1{\sin^2a}
=-\frac{\sin(z-a)\sin(z+a)}{\sin^2z\sin^2a}
$$

の二重周期版である。

上の配置を用いると、因数分解定理は実際に

$$
f(z)=
\frac{\sigma(z-1/4)\sigma(z+1/4)}
{\sigma(z-i/4)\sigma(z+i/4)}
$$

という正方格子に関する楕円関数を与える。直前の加法公式を分子と分母に適用すると、

$$
f(z)=
\frac{\sigma(1/4)^2}{\sigma(i/4)^2}
\frac{\wp(z)-\wp(1/4)}{\wp(z)-\wp(i/4)}.
$$

零点・極から構成した関数が $\wp$ の有理式として書けた。次節ではこの性質を一般化する。

## 3. 楕円関数の関数体

シグマ関数の積・商による表現とは別に、少数の楕円関数の代数演算ですべての楕円関数を構成する方法がある。

まず偶楕円関数 $f(z)=f(-z)$ を考える。任意の有限な $x$ に対して $\wp(z)-x$ は基本領域に二位の極を一つ持つため、零点は重複度込みで二つである。偶性から解は $z,-z$ の組となる。従って $R(x)=f(z)$ ($x=\wp(z)$) は一価に定義できる。

分岐点では $z$ の局所座標 $t$ に対して反転が $t\mapsto-t$ となる。$\wp-x$ は二位の零点を持ち、偶な有理型関数 $f$ は $t$ の偶数冪だけを含むLaurent展開を持つため、$R$ はその点でも有理型である。無限遠点でも $\wp\sim z^{-2}$ と偶性によって同様に有理型となる。Riemann球面上の有理型関数は有理関数であるから

$$
f(z)=R(\wp(z))
$$

と表せる。

一般の楕円関数について偶部分 $f_{\rm e}=(f(z)+f(-z))/2$ と奇部分 $f_{\rm o}=(f(z)-f(-z))/2$ に分ける。$\wp'$ は奇関数なので $f_{\rm o}/\wp'$ は偶楕円関数であり、ある有理関数 $S$ によって $S(\wp)$ と書ける。従って

$$
\boxed{f(z)=R(\wp(z))+\wp'(z)S(\wp(z))}.
$$

この表現は一意である。偶部分と奇部分は一意に定まり、$\wp$ はRiemann球面へ全射だからである。

関数体を $\mathcal M(\mathbb C/\Lambda)$ と書けば

$$
\mathcal M(\mathbb C/\Lambda)=\mathbb C(\wp,\wp'),
\qquad (\wp')^2=4\wp^3-g_2\wp-g_3.
$$

$\wp'$ は $\mathbb C(\wp)$ に属さない（非零の奇関数である）が、その二乗は属する。従ってこれは二次代数拡大であり、非自明な自己同型は $z\mapsto-z$、すなわち $(x,y)\mapsto(x,-y)$ に対応する。

## 参考文献

- E. T. Whittaker and G. N. Watson, *A Course of Modern Analysis*, Cambridge University Press, 4th ed., 1927.
- NIST Digital Library of Mathematical Functions, [Chapter 23: Weierstrass Elliptic and Modular Functions](https://dlmf.nist.gov/23), [§4.22: Infinite Products and Partial Fractions](https://dlmf.nist.gov/4.22).
