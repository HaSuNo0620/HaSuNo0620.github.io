---
title: "周期格子から楕円関数へ — シグマ・ゼータ・Weierstrass関数"
summary: "周期格子の零点からシグマ関数を作り、準周期性と対数微分を通じて楕円関数を構成する。"
publishedAt: 2026-11-30T00:40:00+09:00
updatedAt: 2026-11-30
area: "Mathematics"
field: mathematics
kind: theory
topics: ["elliptic functions","complex analysis","special functions"]
status: growing
---

[無限積と関数の因数分解](/notes/elliptic-factorization/) で導いた収束因子を用いて、二重周期関数を構成する。

## 1. 周期格子と整関数

二重周期の場合、実線形独立な複素数 $\omega_1,\omega_2$ を取り、向きを $\operatorname{Im}(\omega_2/\omega_1)>0$ と定める。周期格子を

$$
\Lambda=\mathbb Z\omega_1+\mathbb Z\omega_2
$$

と書く。楕円関数とは、この格子の移動で不変な有理型関数である。

![周期格子と基本平行四辺形](/figures/mathematics/period-lattice.svg)

格子上に単純零点を持つ整関数を作り、その平行移動で $a+\Lambda$ に零点を配置することが目標となる。

ただし非定数の整関数は二重周期的にはなれない。二重周期性があればコンパクトな基本領域上での上界が複素平面全体の上界となり、Liouvilleの定理によって定数になるからである。従って求める因子には、正弦の場合と同じように完全な周期性ではなく準周期性を許す必要がある。

## 2. シグマ関数：周期格子上の一次因子

各組 $\{\omega,-\omega\}$ の一方を選んだ集合を $\Lambda_+$ とする。二次元格子について標準的な積を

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

## 3. 対数微分とゼータ関数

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

## 4. Weierstrass楕円関数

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

### 微分方程式から逆に構成する

ここまでは無限積からシグマ関数を作り、微分によって楕円関数を得た。逆に、$\wp$ が既知であれば、微分方程式から同じ構造を理解できる。

まず $\zeta'=-\wp$ を考える。$\wp$ の各極の留数はゼロなので、格子点を避けた閉曲線に沿う積分もゼロになる。従って原始関数は一価であり、原点で $\zeta(z)=z^{-1}+O(z^3)$ となるよう積分定数を選べる。

次に $u'=\zeta$ とする。$\zeta$ の留数は1なので、積分経路を変えると $u$ は $2\pi i$ の整数倍だけ変わり得る。しかし $\sigma=e^u$ はその変化を受けない。格子点 $\omega$ の近傍では $u=\log(z-\omega)+h(z)$（$h$ は正則）となるため、$\sigma=(z-\omega)e^{h(z)}$ は単純零点を持つ。それ以外の点では指数関数は非零である。原点で $\sigma(z)/z\to1$ と規格化すれば、先に構成したシグマ関数に一致する。

この構成の中心は $u''=-\wp$ という二階の線形微分方程式である。実変数の例として $u''(x)=1+\cos(2\pi x)$ を考えると、一つの解は $u(x)=x^2/2-\cos(2\pi x)/(4\pi^2)$ であり、$u(x+1)-u(x)=x+1/2$ となる。右辺が周期的でも解は周期的とは限らないが、周期移動による差は一次式になる。

複素変数でも同様に、周期 $\omega_j$ だけ移動した解との差を $v_j(z)=u(z+\omega_j)-u(z)$ とすれば、対数の枝を局所的に選んだ領域で

$
v_j''(z)=-\wp(z+\omega_j)+\wp(z)=0.
$

従って $v_j(z)=A_jz+B_j$ である。指数関数に戻せば

$
\sigma(z+\omega_j)=C_je^{A_jz}\sigma(z).
$

この式は格子点以外で解析接続によって成立し、格子点でも正則性により成立する。定数は $A_j=\eta_j$、$C_j=-e^{\eta_j\omega_j/2}$ であり、先の準周期変換則に戻る。

周期移動によるずれが一次式に限られることが重要である。次の記事では、この性質が零点と極の配置に対する二つの条件へ直接つながる。

## 5. テータ関数への接続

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

構成した関数の代数関係と一般の楕円関数の表示は [楕円関数の代数的構造](/notes/elliptic-algebraic-structure/) で扱う。

## 参考文献

- E. T. Whittaker and G. N. Watson, *A Course of Modern Analysis*, Cambridge University Press, 4th ed., 1927.
- NIST Digital Library of Mathematical Functions, [Chapter 23: Weierstrass Elliptic and Modular Functions](https://dlmf.nist.gov/23), [§4.22: Infinite Products and Partial Fractions](https://dlmf.nist.gov/4.22).
