# Line drawings in the manner of the gold engraving on the label: the plants of each scent, that show behind the jar,
# and the branch of orange blossom of the emblem. Shapes are filled with the ground, so the ones in front hide the others.
from math import sin,cos,pi,tau
gold,forest,tile='#c99a3c','#0c2417','#f6f4ef'
def n(v):return ('%.1f'%v).rstrip('0').rstrip('.') if abs(v)>.05 else '0'
def p(d):return f'<path d="{d}"/>'
def c(r,x=0,y=0):return f'<circle{f" cx={chr(34)}{n(x)}{chr(34)}" if x else ""}{f" cy={chr(34)}{n(y)}{chr(34)}" if y else ""} r="{n(r)}"/>'
def g(s,x=0,y=0,k=1,a=0):
 t=(f'translate({n(x)} {n(y)})' if x or y else '')+(f'rotate({n(a)})' if a else '')+(f'scale({k})' if k!=1 else '')
 return f'<g transform="{t}">{s}</g>' if t else s
def turn(k,s,off=0):return ''.join(g(s,a=off+360*j/k) for j in range(k))
def at(r,t):return f'{n(r*sin(t))} {n(-r*cos(t))}'
def scaled(q):return lambda *v:' '.join(n(x*q) for x in v)

def vanilla(r):
 # Six broad petals in two layers, with their veins, and the throat of the flower
 P=scaled(r/250)
 petal=p(f'M0 0C{P(24,-44,92,-104,92,-172)}C{P(92,-222,52,-250,16,-250)}Q{P(6,-250,0,-240)}Q{P(-6,-250,-16,-250)}C{P(-52,-250,-92,-222,-92,-172)}C{P(-92,-104,-24,-44,0,0)}Z')
 petal+=''.join(p(f'M{P(x*.16,-62)}C{P(x*.55,-110,x,-150,x*.92,-y)}') for x,y in ((0,214),(26,216),(-26,216),(54,196),(-54,196)))
 return turn(3,petal,60)+turn(3,petal)+c(r*.1)+turn(3,p(f'M{P(0,-8)}V{P(-46)}')+c(r*.02,0,-r*.2),30)
def lavender(h):
 # Rings of small round buds along a thin stem, with two narrow leaves at its foot
 P=scaled(h/420);out=p(f'M0 0C{P(4,-120,-4,-200,0,-400)}')
 for q in (1,-1):out+=p(f'M{P(0,-60)}C{P(q*16,-84,q*40,-118,q*46,-168)}C{P(q*24,-146,q*6,-108,0,-60)}Z')
 def bud(y,x,a,k):return g(p(f'M0 0C{P(9*k,-3*k,11*k,-15*k,7*k,-23*k)}C{P(4*k,-28*k,-4*k,-28*k,-7*k,-23*k)}C{P(-11*k,-15*k,-9*k,-3*k,0,0)}Z'),x*h/420,-y*h/420,1,a)
 for y,k in ((192,.92),(226,1.08),(261,1.12),(296,1.06),(329,.96),(360,.82)):out+=''.join(bud(y,q*4,q*a,k) for a in (64,30) for q in (1,-1))+bud(y,0,0,k*1.04)
 return out+bud(386,0,-24,.62)+bud(386,0,24,.62)+bud(386,0,0,.8)
def fan(h,s,k):
 # One stem, drawn once and opened like a fan
 order=sorted(range(-(k//2),k//2+1),key=lambda j:-abs(j))
 return f'<defs><g id="l">{lavender(h)}</g></defs>'+''.join(g('<use href="#l"/>',0,238,round(1-.09*abs(j),2),j*s) for j in order)
def orange(r):
 a=pi/10*.85;i,o,z=r*.76,r*.84,n(r*.09)
 seg=p(f'M0 {n(-r*.14)}L{at(i,-a)}A{z} {z} 0 0 1 {at(o,-a*.74)}A{n(o)} {n(o)} 0 0 1 {at(o,a*.74)}A{z} {z} 0 0 1 {at(i,a)}Z')
 return c(r)+c(r*.93)+turn(10,seg+''.join(p(f'M{at(r*x,t*a)}L{at(r*(x+.1),t*a)}') for x,t in ((.4,0),(.56,.42),(.6,-.4),(.68,.05))))
def cinnamon(h,w):
 r=f'{n(w/2)} {n(w*.3)}';h/=2
 return p(f'M-{w} -{n(h)}V{n(h)}A{r} 0 0 0 0 {n(h)}A{r} 0 0 0 {w} {n(h)}V-{n(h)}A{r} 0 0 0 0 -{n(h)}A{r} 0 0 0 -{w} -{n(h)}Z')+p(f'M-{w} -{n(h)}A{r} 0 0 0 0 -{n(h)}A{r} 0 0 0 {w} -{n(h)}M0 -{n(h)}V{n(h)}M-{n(w*.5)} -{n(h*.5)}V{n(h*.2)}M{n(w*.55)} -{n(h*.1)}V{n(h*.6)}')
def anise(r):
 P=scaled(r/50)
 return turn(8,p(f'M0 0C{P(9,-12,11,-34,0,-50)}C{P(-11,-34,-9,-12,0,0)}Z')+p(f'M{P(0,-14)}C{P(4,-22,4,-34,0,-42)}C{P(-4,-34,-4,-22,0,-14)}Z')+f'<ellipse cy="{P(-26)}" rx="{P(2.8)}" ry="{P(4.8)}"/>')+c(r*.1)
def fir(h,w):
 # Tiers of drooping branches, drawn from the lowest to the highest
 out=p(f'M{n(-h*.022)} 0V{n(-h*.14)}H{n(h*.022)}V0Z')
 for j in range(6):
  y=-h*(.1+.15*j);x=w*(1-j/6)**.86;top=-h*(.1+.9*min(1,(j+1.55)/6));u=lambda s,f:f'{n(s*x)} {n(top+(y-top)*f)}';d=lambda s,f:f'{n(s*x)} {n(y+h*f)}'
  out+=p(f'M0 {n(top)}C{u(.2,.5)} {u(.6,.82)} {d(1,.012)}C{d(.72,.02)} {d(.56,.004)} {d(.5,-.012)}C{d(.4,.022)} {d(.15,.022)} 0 {n(y)}C{d(-.15,.022)} {d(-.4,.022)} {d(-.5,-.012)}C{d(-.56,.004)} {d(-.72,.02)} {d(-1,.012)}C{u(-.6,.82)} {u(-.2,.5)} 0 {n(top)}Z')
 return out
def blade(b,x,y,w):
 # From its foot at b to its tip, straight at first and then bending under its weight. Open at the foot
 k=b+(x-b)*.12
 return p(f'M{n(b-w)} 0Q{n(k-w*.7)} {n(y*.72)} {x} {y}Q{n(k+w*.9)} {n(y*.66)} {n(b+w)} 0')
def flax(x,y,r):
 P=scaled(r)
 return p(f'M{n(x*.12)} 0Q{n(x*.3)} {n(y*.7)} {x} {y}')+g(turn(5,p(f'M0 0C{P(.8,-.35,.62,-1.05,0,-1)}C{P(-.62,-1.05,-.8,-.35,0,0)}Z')+p(f'M{P(0,-.3)}V{P(-.72)}'))+c(r*.16),x,y)
def drop(r):
 P=scaled(r)
 return p(f'M{P(0,-1.5)}C{P(.5,-.7,1,-.2,1,.4)}A{P(1,1)} 0 0 1 {P(-1,.4)}C{P(-1,-.2,-.5,-.7,0,-1.5)}Z')
def meadow():
 back=[(-72,-292,-196,9),(-56,-232,-346,10),(-38,-140,-470,10),(-6,20,-530,11),(30,142,-462,10),(52,236,-336,9),(72,296,-190,9)]
 front=[(-62,-266,-104,8),(-46,-196,-262,9),(-26,-78,-404,9),(18,78,-414,9),(42,200,-248,9),(62,272,-96,8)]
 return ''.join(blade(*b) for b in back)+flax(-176,-436,36)+flax(214,-410,32)+''.join(blade(*b) for b in front)
# Around a jar that stands in the middle of a square of 600
scents={
 'bruma-de-vainilla':g(vanilla(252),0,-28),
 'rocio-silvestre':g(meadow(),0,236)+g(drop(13),-226,-80)+g(drop(11),240,-68),
 'lavanda-y-vainilla':fan(492,17,5)+g(vanilla(70),216,196),
 'canela-naranja-vainilla':g(orange(250),0,-28)+g(cinnamon(230,14),196,150,1,28)+g(cinnamon(230,14),214,156,1,-16),
 'lavanda-especiada':fan(492,27,3)+g(anise(72),-212,176,1,10)+g(anise(86),206,190,1,30),
 'cabana-en-el-bosque':''.join(g(fir(h,w),x,262) for x,h,w in ((0,520,150),(-150,400,122),(156,418,126),(-248,268,90),(252,286,92)))}
def bloom(r):
 # Orange blossom: five long petals and a crown of stamens
 P=scaled(r/50)
 return turn(5,p(f'M0 0C{P(10,-9,18,-26,12,-42)}C{P(9,-50,3,-51,0,-50)}C{P(-3,-51,-9,-50,-12,-42)}C{P(-18,-26,-10,-9,0,0)}Z')+p(f'M{P(0,-22)}V{P(-41)}'))+turn(8,p(f'M{P(0,-4)}V{P(-13)}')+c(r*.03,0,-r*.29),22)+c(r*.09)
def leaf(h,w):
 return p(f'M0 0C{w} {n(-h*.22)} {w} {n(-h*.7)} 0 {-h}C{-w} {n(-h*.7)} {-w} {n(-h*.22)} 0 0Z')+p(f'M0 0V{n(-h*.86)}'+''.join(f'M0 {n(-h*y)}L{n(s*w*.5)} {n(-h*(y+.13))}' for y in (.22,.4,.58) for s in (1,-1)))
branch=p('M0 0C40-60 96-104 120-190C136-250 120-320 80-380')+g(leaf(120,30),44,-62,1,72)+g(leaf(128,31),112,-168,1,66)+g(leaf(104,26),70,-104,1,-34)+g(leaf(112,27),122,-262,1,-52)+g(leaf(100,24),104,-338,1,34)+g(bloom(64),170,-262)+g(bloom(74),78,-392)+g(bloom(46),30,-176)
def svg(box,s,ground=tile,ink=gold):return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}" fill="{ground}" stroke="{ink}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{s}</svg>'
files={f'aromas/{k}':svg('-300 -300 600 600',v) for k,v in scents.items()}|{'rama':svg('-22 -472 262 476',branch,forest,'#e2b95a')}

# The same plants small, for the lists. They take the colour of the text.
small={
 'bruma-de-vainilla':turn(5,p('M0-3C5-6 9-13 6-19C4-22 2-22 0-22C-2-22-4-22-6-19C-9-13-5-6 0-3Z'))+c(3),
 'rocio-silvestre':p('M-3 21C-4 6-8-8-17-14C-8-13 0-4 1 12M1 21C1 4 4-12 9-22C11-8 9 6 6 21M8 14C10 6 14 0 20-3C18 5 14 14 9 21M-4 21C-7 15-12 11-19 10C-15 15-12 19-9 21'),
 'lavanda-y-vainilla':p('M0 23V-20M0 20C-2 13-7 9-13 8C-12 15-7 19 0 20ZM0 20C2 13 7 9 13 8C12 15 7 19 0 20Z')+'<g fill="currentColor" stroke="none">'+''.join(c(r,x,y) for x,y,r in ((-5,0,4),(5,0,4),(0,-4,3.6),(-4.6,-8.5,3.7),(4.6,-8.5,3.7),(0,-12.5,3.3),(-3.7,-16.5,3.1),(3.7,-16.5,3.1),(0,-21,3)))+'</g>',
 'canela-naranja-vainilla':c(21)+c(16)+p(''.join(f'M0 0L{at(16,tau*j/6)}' for j in range(6))),
 'lavanda-especiada':turn(8,p('M0-4C4-9 4-16 0-22C-4-16-4-9 0-4Z'))+c(3),
 'cabana-en-el-bosque':p('M0-22L9-9H5L13 2H8L17 14H-17L-8 2H-13L-5-9H-9ZM0 14V22'),
 'corazon':p('M0 18C-26 2-22-18-9-18C-3-18 0-13 0-10C0-13 3-18 9-18C22-18 26 2 0 18Z'),
 'gota':p('M0-21C5-12 14-3 14 6A14 14 0 0 1-14 6C-14-3-5-12 0-21Z'),
 'vela':p('M-18-2H18V15A6 6 0 0 1 12 21H-12A6 6 0 0 1-18 15ZM-18 5H18M0-2V-6M0-22C4-16 5-13 5-11A5 5 0 0 1-5-11C-5-13-4-16 0-22Z'),
 'caja':p('M-19-9L0-19L19-9V12L0 22L-19 12ZM-19-9L0 1L19-9M0 1V22M-10-14L9-4'),
 'mensaje':p('M-13 19L-20 21L-18 13A19 19 0 1 1-13 19ZM-7-1H-6M0-1H1M7-1H8')}
def icon(k):return f'<svg class="plant" viewBox="-25 -25 50 50" aria-hidden="true">{small[k]}</svg>'
# A blossom of the emblem on the green of the label, for the tab of the browser
tab=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-50 -50 100 100"><rect x="-50" y="-50" width="100" height="100" rx="23" fill="{forest}"/><g fill="none" stroke="#e2b95a" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" transform="translate(0 2)">{turn(5,p("M0-6C10-12 17-24 11-34C8-38 3-38 0-38C-3-38-8-38-11-34C-17-24-10-12 0-6Z"))}{c(5)}</g></svg>'
