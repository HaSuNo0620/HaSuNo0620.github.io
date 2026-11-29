---
title: "因数分解から楕円関数へ — Euler・Weierstrassと周期格子"
summary: "多項式の一次因子を周期格子へ一般化する。正弦の無限積、Weierstrassの収束因子、シグマ関数と準周期性を経て、任意の楕円関数の因数分解と関数体を導く。"
publishedAt: 2026-11-28T15:30:00+09:00
updatedAt: 2026-11-30
area: "Mathematics"
field: mathematics
kind: theory
topics: ["elliptic functions", "complex analysis", "special functions"]
status: growing
---

多項式 $P(z)=C\prod_j(z-a_j)$ は、零点 $a_j$ とその重複度によって定数倍を除き決まる。この因数分解を二重周期関数に拡張するには、一次因子 $z-a_j$ を周期格子上に零点を持つ関数に置き換える必要がある。

[円から楕円関数へ](/notes/elliptic-functions-map/) では曲線の弧長と楕円積分の逆関数からJacobi・Gaussの関数を構成した。本稿では零点を出発点にして、Weierstrassのシグマ関数 $\sigma$、ゼータ関数 $\zeta$、楕円関数 $\wp$ を一つの構成の中で導く。

## 1. 一次因子を周期空間に移す

有理関数は有限個の一次因子の積と商

$$
R(z)=C\frac{\prod_j(z-a_j)}{\prod_j(z-b_j)}
$$

で表される。零点と極は重複度を含めて数える。ここでの一次因子は一つの零点を作る整関数（複素平面全体で正則な関数）である。

周期1の有理型関数では、零点 $a$ があれば $a+n$ ($n\in\mathbb Z$) も零点になる。そこで $z-a$ の代わりに $\sin\pi(z-a)$ を使う。この関数は目的の零点を作るが、周期1の移動で符号が変わる。それでも

$$
\frac{\sin\pi(z-a)}{\sin\pi(z-b)}
$$

は周期1を持つ。因子自体には完全な周期性を要求せず、商で変換因子を相殺するという考え方である。ただし一般の一重周期有理型関数は有限個の正弦の積・商で尽くされない。

二重周期の場合、実線形独立な複素数 $\omega_1,\omega_2$ を取り、向きを $\operatorname{Im}(\omega_2/\omega_1)>0$ と定める。周期格子を

$$
\Lambda=\mathbb Z\omega_1+\mathbb Z\omega_2
$$

と書く。楕円関数とは、この格子の移動で不変な有理型関数である。

![周期格子と基本平行四辺形](/figures/mathematics/period-lattice.svg)

格子上に単純零点を持つ整関数を作り、その平行移動で $a+\Lambda$ に零点を配置することが目標となる。

ただし非定数の整関数は二重周期的にはなれない。二重周期性があればコンパクトな基本領域上での上界が複素平面全体の上界となり、Liouvilleの定理によって定数になるからである。従って求める因子には、正弦の場合と同じように完全な周期性ではなく準周期性を許す必要がある。

## 2. Eulerの無限積：一次元格子

まず $n\pi$ ($n\in\mathbb Z$) を零点に持つ整関数を、多項式の因数分解に倣って構成する。正負の零点を組にして各因子を規格化すると

$$
S_N(z)=z\prod_{n=1}^N\left(1-\frac{z^2}{n^2\pi^2}\right)
$$

となる。各因子の定数倍は零点を変えない。また $S_N'(0)=1$ である。

一般に $\sum_n |u_n|<\infty$ なら、零因子を除いて $\prod_n(1+u_n)$ は非零値へ収束する。これは十分遠方の因子について $\log(1+u_n)=u_n+O(u_n^2)$ となることから分かる。今回、任意の $|z|\le R$ に対して

$$
\sum_{n=1}^{\infty}\left|\frac{z^2}{n^2\pi^2}\right|
\le \frac{R^2}{\pi^2}\sum_{n=1}^{\infty}\frac1{n^2}<\infty
$$

なので、積は局所一様に収束し整関数 $S$ を定める。余分な零点は生じない。

正負の因子を組にした理由は

$$
(1-w)(1+w)=1-w^2
$$

により一次の寄与を相殺できるためである。個々の因子のずれは $O(n^{-1})$ だが、組にすれば $O(n^{-2})$ に改善される。

### 正弦関数との一致

零点が一致するだけでは $S=\sin$ とは言えない。例えば $e^{z^2}\sin z$ も同じ零点と原点での微分係数を持つ。そこで対数微分を比較する。

$$
\frac{S'(z)}{S(z)}
=\frac1z+\sum_{n=1}^{\infty}\frac{2z}{z^2-n^2\pi^2}.
$$

右辺は $\cot z$ の部分分数展開である。これを導くには、$z\notin\pi\mathbb Z$ を固定し、$\cot w/(w^2-z^2)$ を半辺長 $(N+1/2)\pi$ の原点中心の正方形に沿って積分する。経路上で $\cot w$ は一様に有界で、分母は $O(N^2)$、経路長は $O(N)$ なので積分はゼロに近づく。$w=\pm z$ と $w=n\pi$ の留数を合わせると

$$
0=\frac{\cot z}{z}+\sum_{n\in\mathbb Z}\frac1{n^2\pi^2-z^2}.
$$

よって $S'/S=\cot z$ となり、商 $S/\sin z$ は定数である。原点での規格化から

$$
\boxed{\sin z=z\prod_{n=1}^{\infty}\left(1-\frac{z^2}{n^2\pi^2}\right)}.
$$

これがEulerの無限積である。Taylor展開の三次係数を比較すると $\sum_{n\ge1}n^{-2}=\pi^2/6$ も得られる。

## 3. 二次元格子とWeierstrassの収束因子

二次元格子でも正負の格子点を組にすれば、形式的には

$$
z\prod_{\omega\in\Lambda_+}(1-z^2/\omega^2)
$$

となる。$\Lambda_+$ は各組 $\{\omega,-\omega\}$ の一方を選んだ集合である。しかし半径 $r$ の円内にある格子点の数は $O(r^2)$ であり、一次元とは遠方の因子の数が異なる。

![一次元と二次元の格子点の増加](/figures/mathematics/lattice-growth.svg)

半径 $r$、幅一定の球殻に含まれる格子点の数は、平均的に $r^{d-1}$ に比例する。一般に $d$ 次元の格子では

$$
\sum_{\omega\ne0}|\omega|^{-s}
\quad\text{の絶対収束条件は}\quad s>d
$$

となる（$\int_1^\infty r^{d-1-s}dr$ と比較）。従って二次元では $O(|\omega|^{-2})$ の減衰だけでは絶対収束を保証できない。

零点を変えずにさらに低次項を相殺するには、零点のない指数関数を用いる。$|w|<1$ で

$$
\log(1-w)=-\sum_{k=1}^\infty\frac{w^k}{k}
$$

であるから、最初の $p$ 項を打ち消す基本因子を

$$
E_p(w)=(1-w)\exp\left(\sum_{k=1}^{p}\frac{w^k}{k}\right)
$$

と定める。$E_0(w)=1-w$ とする。原点付近では

$$
\log E_p(w)=-\sum_{k=p+1}^{\infty}\frac{w^k}{k},
\qquad E_p(w)=1+O(w^{p+1}).
$$

どの $p$ でも単純零点は $w=1$ だけである。二次元格子の各点を個別に扱う場合、$p=2$ が絶対収束を保証する最小の補正次数となる。

### 一般の整関数の因数分解

有限の集積点を持たない非零の零点列 $a_n$ に対して補正次数 $p_n$ を十分大きく選ぶと、$z^m\prod_n E_{p_n}(z/a_n)$ によって原点での位数 $m$ を含めた所望の零点を持つ整関数が得られる。例えば $p_n=n$ とすれば、任意のコンパクト集合上で十分大きな $n$ に対して $|z/a_n|\le1/2$ となり、対数の絶対値は幾何級数で抑えられる。

同じ零点と位数を持つ二つの非零整関数の商は零点のない整関数である。複素平面は単連結なのでその商は $e^{g(z)}$ と表せる。従って一般の整関数には

$$
f(z)=z^me^{g(z)}\prod_n E_{p_n}(z/a_n)
$$

という因数分解が成立する。これがWeierstrassの因数分解定理であり、多項式における定数倍の自由度が、整関数では指数因子の自由度に広がっている。

## 4. シグマ関数：周期格子上の一次因子

二次元格子について標準的な積を

$$
\boxed{\sigma(z)=z\prod_{\omega\in\Lambda\setminus\{0\}}
\left(1-\frac z\omega\right)
\exp\left(\frac z\omega+\frac{z^2}{2\omega^2}\right)}
$$

と定義する。これがWeierstrassのシグマ関数である。$|w|\le1/2$ では $|\log E_2(w)|\le 2|w|^3/3$ なので、$|z|\le R$ における積の遠方部分は $\sum_{\omega\ne0}2R^3/(3|\omega|^3)$ によって抑えられる。局所一様収束から整関数性が従い、格子点だけに単純零点を持つ。

格子には原点反転対称性がある。絶対収束を利用して正負の因子を組にすると

$$
\sigma(z)=z\prod_{\omega\in\Lambda_+}
(1-z^2/\omega^2)e^{z^2/\omega^2}.
$$

積の内部は偶関数なので $\sigma(-z)=-\sigma(z)$ である。

### 格子和とTaylor展開

最短の非零格子ベクトルの長さより $|z|$ が小さい領域では、

$$
\log\frac{\sigma(z)}z
=-\sum_{n=3}^\infty\frac{z^n}{n}
\sum_{\omega\ne0}\omega^{-n}.
$$

ここで絶対収束する格子和

$$
G_n(\Lambda)=\sum_{\omega\ne0}\omega^{-n},\qquad n\ge3
$$

を導入する。奇数次数の和は反転対称性によってゼロになるので、

$$
\log\frac{\sigma(z)}z=-\sum_{k=2}^{\infty}\frac{G_{2k}}{2k}z^{2k}.
$$

従って

$$
\sigma(z)=z-\frac{G_4}{4}z^5-\frac{G_6}{6}z^7
+\left(\frac{G_4^2}{32}-\frac{G_8}{8}\right)z^9+O(z^{11}).
$$

三次項がないのは標準的な収束補正の結果であって、零点だけから決まる性質ではない。偶数次数の格子和はEisenstein級数と呼ばれる。

格子を $\lambda\ne0$ 倍すれば $G_n(\lambda\Lambda)=\lambda^{-n}G_n(\Lambda)$、$\sigma(z;\lambda\Lambda)=\lambda\sigma(z/\lambda;\Lambda)$ となる。特に正方格子は $i$ 倍、三角格子は $e^{i\pi/3}$ 倍で不変であり、それぞれ $4$ の倍数、$6$ の倍数でない次数の格子和が消える。この対称性が後に三次代数曲線の係数へ反映される。

## 5. 対数微分とゼータ関数

多項式の対数微分

$$
\frac{P'}P=\sum_j\frac1{z-a_j}
$$

は積を和に変換するだけでなく、零点の位置と位数を単純極の位置と留数へ移す。実際 $f=(z-a)^m h$ ($h(a)\ne0$) なら

$$
\frac{f'}f=\frac m{z-a}+\frac{h'}h.
$$

負の $m$ は極に対応する。シグマ関数についてもこの操作を行い、

$$
\boxed{\zeta(z)=\frac{\sigma'(z)}{\sigma(z)}
=\frac1z+\sum_{\omega\ne0}
\left(\frac1{z-\omega}+\frac1\omega+\frac z{\omega^2}\right)}
$$

と定める。これはWeierstrassのゼータ関数であり、Riemannゼータ関数とは別物である。補正項は無限積の指数因子を微分したもので、遠方での $O(|\omega|^{-1})$ と $O(|\omega|^{-2})$ の項を相殺する。ゼータ関数は奇関数であり、各格子点に留数1の単純極を持つ。

原点近傍では

$$
\zeta(z)=z^{-1}-G_4z^3-G_6z^5-\cdots.
$$

![単一の零点、一重周期、二重周期における対数微分の対応](/figures/mathematics/elliptic-factorization.svg)

*正弦と余接の関係を二次元周期格子に拡張すると、シグマ・ゼータ・Weierstrass楕円関数の関係が得られる。*

### なぜ準周期性が必要か

楕円関数を基本平行四辺形の境界に沿って積分すると、向かい合う辺の積分が相殺される。従って基本領域内の留数の総和はゼロである。しかし $\zeta$ はそこに留数1の単純極をただ一つ持つ。従って完全な二重周期性を持つことはできない。

どのような変換則を持つかを調べる。$H_j(z)=\zeta(z+\omega_j)-\zeta(z)$ は極が相殺されるため整関数である。さらに

$$
\zeta''(z)=2\sum_{\omega\in\Lambda}(z-\omega)^{-3}
$$

は格子点以外で絶対収束し、添字を移動すれば二重周期的であることが分かる。よって $H_j''=0$、すなわち $H_j=A_jz+B_j$ となる。$\zeta$ の奇性から $H_j(-z-\omega_j)=H_j(z)$ なので $A_j=0$ である。従って

$$
\boxed{\zeta(z+\omega_j)=\zeta(z)+\eta_j},
\qquad \eta_j=2\zeta(\omega_j/2).
$$

### Legendre関係式と指数因子の自由度

![基本平行四辺形に沿ったゼータ関数の積分](/figures/mathematics/elliptic-boundary-integral.svg)

基本領域の境界を正の向きに一周すると、留数定理より $\oint\zeta(z)dz=2\pi i$ である。図の向きで対辺を比較すると、積分の差は上下で $-\eta_2\omega_1$、左右で $\eta_1\omega_2$ となるため

$$
\boxed{\eta_1\omega_2-\eta_2\omega_1=2\pi i}.
$$

二つの準周期定数は同時にゼロにはならない。

指数因子を変更し $\widetilde\sigma=e^{az^2}\sigma$ とすれば、$\widetilde\zeta=\zeta+2az$、$\widetilde\eta_j=\eta_j+2a\omega_j$ となる。一方のずれを消すことはできてもLegendre関係式は不変であり、もう一方のずれは残る。準周期性は収束補正が生んだ人工的な副作用ではない。基本領域に留数1の極があることに由来する制約である。

また $\sigma(z+\omega_j)/\sigma(z)$ の対数微分は $\eta_j$ に等しい。積分し、$z=-\omega_j/2$ で奇性を用いて積分定数を決めると

$$
\boxed{\sigma(z+\omega_j)=-e^{\eta_j(z+\omega_j/2)}\sigma(z)}
$$

となる。これがシグマ関数の準周期変換則である。

## 6. Weierstrass楕円関数と三次曲線

ゼータ関数の定数ずれを消すには、もう一度微分すればよい。符号を反転して

$$
\boxed{\wp(z)=-\zeta'(z)=-\frac{d^2}{dz^2}\log\sigma(z)}
$$

とすると、完全な二重周期性が回復する。格子和は

$$
\wp(z)=\frac1{z^2}+
\sum_{\omega\ne0}
\left(\frac1{(z-\omega)^2}-\frac1{\omega^2}\right)
$$

となる。偶関数であり、各格子点に二位の極を持つが留数はゼロである。基本領域に一つの単純極を持つ楕円関数は存在しないので、これは単一の極を持つ最も低い位数の楕円関数である。

この関数は原点における主要部 $z^{-2}$ と定数項ゼロによって一意に定まる。同じ条件を満たす、他に極を持たない楕円関数との差は整関数かつ二重周期的で、原点でゼロになるからである。

### 極の位数から代数関係を探す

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

## 7. 楕円関数の因数分解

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

## 8. もう一つの記述：楕円関数の関数体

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

## 9. テータ関数への接続

シグマ関数の準周期性は指数因子を選び直すことで簡潔にできる。$\tau=\omega_2/\omega_1$ とし、

$$
T(z)=e^{-\eta_1z^2/(2\omega_1)}\sigma(z)
$$

と置く。Legendre関係式を使えば

$$
T(z+\omega_1)=-T(z),\qquad
T(z+\omega_2)=-e^{-2\pi iz/\omega_1-\pi i\tau}T(z)
$$

となる。この変換則は、引数を $z/\omega_1$ に規格化したJacobiの奇テータ関数の変換則である。

次の問題は、この準周期性からFourier級数による表現を導くことである。零点の配置から得た無限積と、周期性から得るFourier級数はどのように一致するのか。ここからテータ関数とモジュラー形式の理論へつながる。

## 参考文献

- E. T. Whittaker and G. N. Watson, *A Course of Modern Analysis*, Cambridge University Press, 4th ed., 1927.
- NIST Digital Library of Mathematical Functions, [Chapter 23: Weierstrass Elliptic and Modular Functions](https://dlmf.nist.gov/23), [§4.22: Infinite Products and Partial Fractions](https://dlmf.nist.gov/4.22).
