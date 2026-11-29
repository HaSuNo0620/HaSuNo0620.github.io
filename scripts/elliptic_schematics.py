"""Regenerate elliptic-function diagrams using the shared site SVG helpers."""
from math import sin, cos, sqrt, pi
from concept_schematics import label, line, arrow, circle, curve, poly, save

def sample(f,a,b,n=180):
    return [f(a+(b-a)*i/n) for i in range(n+1)]

def ellipse():
    p=[]
    for cx,a,b,name in [(185,112,112,"円"),(565,145,82,"楕円")]:
        cy=170
        X=lambda t:cx+a*sin(t)
        Y=lambda t:cy-b*cos(t)
        p.extend([line(cx-a-17,cy,cx+a+17,cy,"muted",1.3,"4 5"),
                  line(cx,cy-b-17,cx,cy+b+17,"muted",1.3,"4 5"),
                  poly(sample(X,0,2*pi),sample(Y,0,2*pi),"ink",2.5),
                  label(cx,30,name,"middle",23)])
        for j in range(12):
            t=j*pi/6
            p.append(circle(X(t),Y(t),4,"ink","var(--paper)",1.5))
        for t in [0,pi/3]:
            p.append(poly(sample(X,t,t+pi/6),sample(Y,t,t+pi/6),"accent",5))
        p.append(label(cx,315,"等しい角度差 Δφ","middle",19))
        p.append(label(cx,345,"弧長は等しい" if a==b else "弧長は位置によって異なる","middle",18))
    save("mathematics/ellipse-arc.svg",p,370)

def lemniscate():
    p=[]
    cx,cy,scale=380,195,245
    p.extend([line(105,cy,655,cy,"muted",1.5,"4 5"),line(cx,55,cx,335,"muted",1.5,"4 5")])
    for shift in [0,pi]:
        X=lambda t:cx+scale*sqrt(max(0,cos(2*t)))*cos(t+shift)
        Y=lambda t:cy-scale*sqrt(max(0,cos(2*t)))*sin(t+shift)
        p.append(poly(sample(X,-pi/4,pi/4),sample(Y,-pi/4,pi/4),"ink",2.8))
    t=.42
    X=lambda q:cx+scale*sqrt(max(0,cos(2*q)))*cos(q)
    Y=lambda q:cy-scale*sqrt(max(0,cos(2*q)))*sin(q)
    p.append(poly(sample(X,t,pi/4),sample(Y,t,pi/4),"accent",5))
    x,y=X(t),Y(t)
    p.extend([line(cx,cy,x,y,"green",3,"7 5"),circle(x,y,5,"accent","var(--accent)",1),
              label((cx+x)/2+5,(cy+y)/2+24,"r","middle",22),
              label(450,62,"弧長 s","middle",21),line(450,72,437,139,"muted",1.5),
              label(cx-12,cy+28,"O","end",18),label(630,cy+28,"1","middle",18),
              label(380,360,"r² = cos 2θ","middle",23)])
    save("mathematics/lemniscate-arc.svg",p,390)

def lattice():
    p=[]
    x0,y0=115,293
    a,b=(105,0),(40,-75)
    P=lambda i,j:(x0+i*a[0]+j*b[0],y0+i*a[1]+j*b[1])
    for i in range(5):
        p.append(line(*P(i,0),*P(i,3),"line",1.6))
    for j in range(4):
        p.append(line(*P(0,j),*P(4,j),"line",1.6))
    pts=[P(1,1),P(2,1),P(2,2),P(1,2)]
    p.append(curve("M "+" L ".join(f"{x},{y}" for x,y in pts)+" Z","accent",3,"var(--accent)",'fill-opacity=".12"'))
    for i in range(5):
        for j in range(4):
            p.append(circle(*P(i,j),4,"ink","var(--ink)",0))
    ox,oy=P(1,1)
    p.extend([arrow(ox,oy,*P(2,1),"accent"),arrow(ox,oy,*P(1,2),"green"),
              label(ox+52,oy+25,"ω₁","middle",21),label(ox-8,oy-40,"ω₂","end",21),
              label(380,340,"対辺を同一視 → 複素トーラス","middle",20),
              label(380,373,"格子点は ℘ の二位の極","middle",19)])
    save("mathematics/period-lattice.svg",p,400)

def connections():
    p=[]
    # Three construction routes and their explicit common algebraic relation.
    for x,name,sub in [(130,"Jacobi","楕円・角度の再設定"),(380,"Gauss","レムニスケートの弧長"),(630,"Weierstrass","複素周期格子")]:
        p.extend([label(x,35,name,"middle",24),label(x,66,sub,"middle",18)])
    p.extend([label(130,112,"sn, cn, dn","middle",22),label(380,112,"sl","middle",22),label(630,112,"℘, ℘′","middle",22),
              arrow(245,105,290,105,"green"),arrow(515,105,470,105,"muted"),
              arrow(130,130,130,185,"accent"),arrow(380,130,380,185,"accent"),arrow(630,130,630,185,"accent"),
              label(130,210,"四次式","middle",21),label(380,210,"特殊な四次式","middle",21),label(630,210,"三次式","middle",21),
              label(130,243,"(1−s²)(1−k²s²)","middle",19),label(380,243,"1−r⁴","middle",21),label(630,243,"4x³−g₂x−g₃","middle",21),
              arrow(130,260,130,290,"muted"),arrow(380,260,380,290,"muted"),arrow(630,260,630,290,"muted"),
              line(130,290,630,290,"muted",2),arrow(380,290,380,325,"accent"),
              label(380,355,"楕円積分・複素トーラス・楕円曲線","middle",22)])
    save("mathematics/elliptic-unification.svg",p,390)


def jacobi_period():
    # Numerical quadrature of du/dphi for k=0.8.
    k=.8
    ts=sample(lambda t:t,0,2*pi,720)
    us=[0.]
    for a,b in zip(ts,ts[1:]):
        us.append(us[-1]+(b-a)/sqrt(1-k*k*sin((a+b)/2)**2))
    K=us[-1]/4
    X=lambda u:72+640*u/(4*K)
    Y=lambda v:175-105*v
    p=[line(72,175,712,175,"muted",1.2),line(72,55,72,292,"muted",1.2)]
    for j in range(5):
        x=X(j*K)
        p.extend([line(x,55,x,292,"line",1.2),label(x,321,["0","K","2K","3K","4K"][j],"middle",19)])
    for vals,role,dash in [([sin(t) for t in ts],"accent",""),([cos(t) for t in ts],"green",""),([sqrt(1-k*k*sin(t)**2) for t in ts],"ink","7 5")]:
        p.append(poly([X(u) for u in us],[Y(v) for v in vals],role,2.8,dash))
    for v in [-1,0,1]:
        p.append(label(59,Y(v)+6,str(v),"end",17))
    for x,s,role in [(130,"sn","accent"),(300,"cn","green"),(470,"dn","ink")]:
        p.extend([line(x,26,x+40,26,role,3,"7 5" if s=="dn" else ""),label(x+48,32,s,size=19,role=role)])
    p.append(label(710,345,"u","end",19))
    save("mathematics/jacobi-period.svg",p,365)

def lattice_growth():
    p=[]
    for cx,d in [(190,1),(570,2)]:
        cy=150
        p.append(label(cx,28,"一次元格子" if d==1 else "二次元格子","middle",23))
        p.append(circle(cx,cy,100,"muted","none",1.3))
        p.append(circle(cx,cy,68,"line","none",1.3))
        for i in range(-4,5):
            for j in (range(-4,5) if d==2 else [0]):
                if i*i+j*j<=16:
                    role="accent" if i*i+j*j>7.4 else "muted"
                    p.append(circle(cx+25*i,cy-25*j,3.7,role,"var(--"+role+")",0))
        p.append(label(cx,280,"球殻の点数：O(1)" if d==1 else "球殻の点数：平均 O(r)","middle",19))
        p.append(label(cx,310,"Σ n⁻² は収束" if d==1 else "Σ |ω|⁻² は発散","middle",20))
    save("mathematics/lattice-growth.svg",p,330)

def boundary_integral():
    p=[]
    A,B,C,D=(150,245),(525,245),(605,65),(230,65)
    p.append(curve("M150,245 L525,245 L605,65 L230,65 Z","line",1.5,"var(--accent)",'fill-opacity=".04"'))
    for start,end,role in [(A,B,"accent"),(B,C,"green"),(C,D,"accent"),(D,A,"green")]:
        p.append(arrow(*start,*end,role,2.5))
    p.extend([label(135,272,"c","end"),label(530,273,"c+ω₁"),label(610,52,"c+ω₁+ω₂","end"),label(218,52,"c+ω₂","end"),
              circle(376,155,6,"ink","var(--ink)",0),label(390,151,"留数 1",size=19),
              label(378,31,"ζ(z+ω₂) = ζ(z)+η₂","middle",20,"accent"),
              label(380,305,"上下の積分差：−η₂ω₁","middle",20,"accent"),
              label(380,337,"左右の積分差：＋η₁ω₂","middle",20,"green")])
    save("mathematics/elliptic-boundary-integral.svg",p,360)

def divisor():
    p=[]
    # Centered representative cell, sums of both pairs equal its center twice.
    x,y=380,160
    p.extend([curve("M210,280 L490,280 L550,40 L270,40 Z","line",1.5),
              line(295,210,465,110,"accent",2),line(320,95,440,225,"green",2)])
    for X,Y,name in [(295,210,"a₁"),(465,110,"a₂")]:
        p.extend([circle(X,Y,6,"accent","var(--accent)",0),label(X+13,Y-9,name,size=21,role="accent")])
    for X,Y,name in [(320,95,"b₁"),(440,225,"b₂")]:
        p.extend([line(X-6,Y-6,X+6,Y+6,"green",3),line(X-6,Y+6,X+6,Y-6,"green",3),label(X+13,Y-9,name,size=21,role="green")])
    p.extend([circle(x,y,4,"ink","var(--ink)",0),label(x+14,y-9,"共通の中点",size=18),
              label(380,318,"a₁+a₂ = b₁+b₂","middle",23),
              label(380,348,"● 零点　　× 極","middle",18)])
    save("mathematics/elliptic-divisor.svg",p,370)

def period_cells():
    p=[]
    for cx,name,w,h in [(125,"k → 0",80,210),(380,"0 < k < 1",135,135),(635,"k → 1",210,80)]:
        cy=155
        p.append(label(cx,27,name,"middle",22))
        p.append(curve(f"M{cx-w/2},{cy-h/2} h{w} v{h} h{-w} Z","accent",2,"var(--accent)",'fill-opacity=".07"'))
        for dx in [-w/2,w/2]:
            for dy in [-h/2,h/2]:
                p.append(circle(cx+dx,cy+dy,4,"ink","var(--ink)",0))
        p.append(label(cx,cy+h/2+23,"2K","middle",18))
        p.append(label(cx+w/2+8,cy,"2K′",size=17))
    p.extend([label(125,299,"虚周期が発散","middle",18),label(635,299,"実周期が発散","middle",18)])
    save("mathematics/elliptic-period-degeneration.svg",p,320)

if __name__=="__main__":
    ellipse()
    lemniscate()
    lattice()
    connections()
    jacobi_period()
    lattice_growth()
    boundary_integral()
    divisor()
    period_cells()
