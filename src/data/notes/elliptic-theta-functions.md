---
title: "テータ関数 — Fourier級数・無限積・熱方程式"
summary: "準周期境界条件からテータ関数を導き、零点の積表示と周期的な拡散方程式を結び付ける。"
publishedAt: 2026-11-30T01:51:00+09:00
updatedAt: 2026-11-30
area: "Mathematics"
field: mathematics
kind: theory
topics: ["elliptic functions","theta functions","Fourier analysis"]
status: growing
---

[周期格子から楕円関数へ](/notes/elliptic-period-lattice/) では、シグマ関数の指数因子を調整することで準周期変換則を得た。今回はその変換則を境界条件として与え、関数をFourier級数から求める。

## 1. 二つの境界条件

格子の基底を $1,\tau$（$\operatorname{Im}\tau>0$）に規格化し、整関数 $T$ に

$$
T(z+1)=-T(z),\qquad
T(z+\tau)=-e^{-\pi i\tau-2\pi iz}T(z)
$$

を課す。第一の条件から $e^{-\pi iz}T(z)$ は周期1の整関数である。従って

$$
T(z)=\sum_{n\in\mathbb Z}c_ne^{2\pi i(n+1/2)z}.
$$

この展開は周期関数を $w=e^{2\pi iz}$ の関数と見て、$0<|w|<\infty$ でLaurent展開することでも得られる。半整数の波数は符号反転という境界条件に由来する。

第二の条件に代入すると、左辺は各モードに $e^{2\pi i(n+1/2)\tau}$ を掛ける。一方、右辺の $e^{-2\pi iz}$ は波数を一つ下げる。係数を比較すれば

$$
c_ne^{2\pi i(n+1/2)\tau}
=-e^{-\pi i\tau}c_{n+1},
\qquad
c_{n+1}=-e^{2\pi i(n+1)\tau}c_n.
$$

従って $c_n=(-1)^ne^{\pi i n(n+1)\tau}c_0$ である。第一の境界条件が波数を選び、第二の境界条件が係数を結び付ける。規格化以外の自由度は残らない。

標準的な規格化を選ぶと、奇テータ関数は

$$
\vartheta_1(z|\tau)=-i\sum_{n\in\mathbb Z}
(-1)^ne^{\pi i\tau(n+1/2)^2+2\pi i(n+1/2)z}
$$

となる。$\operatorname{Im}\tau>0$ ならGaussian型の減衰により級数は局所一様に収束する。$q=e^{\pi i\tau}$ と置いて正負のモードを組にすれば

$$
\vartheta_1(z|\tau)=2\sum_{n=0}^{\infty}
(-1)^n q^{(n+1/2)^2}\sin[(2n+1)\pi z].
$$

例えば $\tau=i$ では第三高調波と基本波の振幅比は $|q|^2=e^{-2\pi}\simeq0.00187$ である。正方格子でも実軸上の関数は規格化すると正弦に近い。ただし複素平面全体の零点構造は正弦とは異なる。

## 2. 格子点を一列ずつ作る

Jacobiの三重積公式は、同じ関数を

$$
\vartheta_1(z|\tau)=2q^{1/4}\sin\pi z
\prod_{n=1}^{\infty}(1-q^{2n})
(1-q^{2n}e^{2\pi iz})(1-q^{2n}e^{-2\pi iz})
$$

と表す。ここで $q^\alpha=e^{\pi i\tau\alpha}$ とする。最後の二因子はそれぞれ $z=m-n\tau$ と $z=m+n\tau$（$m\in\mathbb Z$）に零点を作る。正弦は $n=0$ の列を担う。

![テータ関数の無限積が格子点の列を作る仕組み](/figures/mathematics/theta-zero-rows.svg)

Weierstrassの積が個々の格子点を扱うのに対し、Jacobiの積は一重周期の零点列を単位としている。

この積が級数と一致する理由を境界条件から確かめる。$r=q^2,\ w=e^{2\pi iz}$ と置き、$z$ に依存する積を

$$
P(z)=\sin\pi z\prod_{n\ge1}(1-r^nw)(1-r^n/w)
$$

とする。$|r|<1$ なので積は局所一様に収束し、格子点にのみ単純零点を持つ。$z\mapsto z+1$ では正弦だけが符号を変える。$z\mapsto z+\tau$ では $w\mapsto rw$ となり、積の添字が移動する。残る因子を整理すれば

$$
\begin{aligned}
\frac{P(z+\tau)}{P(z)}
&=\frac{q e^{\pi iz}-q^{-1}e^{-\pi iz}}
{e^{\pi iz}-e^{-\pi iz}}
\frac{1-1/w}{1-rw}\\
&=-q^{-1}w^{-1}.
\end{aligned}
$$

従って $P$ と $\vartheta_1$ は同じ二条件を満たし、第1節の一意性により定数倍を除いて一致する。三重積公式の定数 $2q^{1/4}\prod_{n\ge1}(1-q^{2n})$ の決定には別の議論が必要であり、ここでは省略する。

## 3. 楕円関数に戻る

テータ関数の対数を二階微分すると準周期変換の一次式が消える。$W=-\partial_z^2\log\vartheta_1$ は二重周期的で、格子点に主要部 $1/(z-\omega)^2$ の極を持つ。既出の $\wp$ の一意性を使えば、違いは定数だけである。原点近傍の奇関数の展開から

$$
\wp(z;1,\tau)=
-\partial_z^2\log\vartheta_1(z|\tau)
+\frac{\vartheta_1'''(0|\tau)}{3\vartheta_1'(0|\tau)}
$$

を得る。これでFourier級数からもWeierstrass関数が求められる。

格子の虚軸方向を伸ばして $\tau=it,\ t\to\infty$ とすると $q\to0$ であり、$\vartheta_1/(2q^{1/4})\to\sin\pi z$ となる。従って格子点を避けたコンパクト集合上で

$$
\wp(z;1,it)\longrightarrow
\frac{\pi^2}{\sin^2\pi z}-\frac{\pi^2}{3}.
$$

[楕円関数の統一](/notes/elliptic-unification/) で見た一重周期への退化を、ここでは高次Fourierモードの消失として捉えられる。

## 4. 格子の変形と熱方程式

次は座標 $z$ だけでなく、格子の形状 $\tau$ を変数とする。符号反転のないテータ関数

$$
\vartheta_3(z|\tau)=\sum_{n\in\mathbb Z}
e^{\pi in^2\tau+2\pi inz}
$$

を考える。各項の $\tau$ 微分と $z$ 二階微分にはそれぞれ $\pi in^2$ と $-4\pi^2n^2$ が掛かる。級数は微分後も局所一様に収束するので

$$
4\pi i\,\partial_\tau\vartheta_3=\partial_z^2\vartheta_3.
$$

同じ計算は $\vartheta_1$ にも適用できる。特に長方形格子 $\tau=it$ と実座標 $z=x$ に制限すると

$$
\partial_t\vartheta_3(x|it)=\frac1{4\pi}\partial_x^2\vartheta_3(x|it).
$$

縦横比 $t$ は周期1の熱方程式における拡散時間として働く。$\vartheta_3$ は単位質量の点源を初期条件とする周期的熱核である。実際、Fourier係数は $t\downarrow0$ ですべて1に近づき、周期的デルタ関数を分布の意味で再現する。

一方、無限直線上の同じ熱方程式の基本解は $t^{-1/2}e^{-\pi x^2/t}$ である。周期像を足し合わせれば

$$
\boxed{
\frac1{\sqrt t}\sum_{m\in\mathbb Z}e^{-\pi(x-m)^2/t}
=\sum_{n\in\mathbb Z}e^{-\pi n^2t+2\pi inx}.
}
$$

左辺の周期関数のFourier係数は、積分区間を各周期像について移動して直線全体に広げると、GaussianのFourier変換 $e^{-\pi n^2t}$ に一致する。これはPoissonの和公式のGaussianの場合である。

![実空間の周期像とFourierモードによる周期的熱核](/figures/mathematics/theta-heat-kernel.svg)

例えば $x=0,\ t=0.1$ では実空間表示の最初の非中心像の相対寄与は $e^{-10\pi}$ だが、逆空間の第一高調波には $e^{-\pi/10}$ が残る。$t=10$ では両者の減衰率が逆転する。周期像と逆空間を使い分ける考え方はEwald法にも現れる。

## 5. 格子そのものの対称性へ

熱核の等式で $x=0$ とすると

$$
\vartheta_3(0|it)=t^{-1/2}\vartheta_3(0|i/t)
$$

となる。これは $\tau\mapsto-1/\tau$ という格子基底の交換に伴う変換の、虚軸上での形である。固定した格子上での関数の周期性から、格子の表現を変えた際の関数の変換則へと問題が移る。

## 参考文献

- NIST DLMF, [Chapter 20: Theta Functions](https://dlmf.nist.gov/20).
- NIST DLMF, [Chapter 23: Weierstrass Elliptic and Modular Functions](https://dlmf.nist.gov/23).
