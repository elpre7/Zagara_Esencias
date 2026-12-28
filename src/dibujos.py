# Line drawings in the manner of the gold engraving on the label: the plants of each scent, that show behind the jar,
# and the branch of orange blossom of the emblem. Shapes are filled with the ground, so the ones in front hide the others.
from math import sin,cos,pi,tau,atan2,degrees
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
 # Rings of small round buds along a thin stem
 P=scaled(h/420);out=p(f'M0 0C{P(4,-120,-4,-200,0,-400)}')
 def bud(y,x,a,k):return g(p(f'M0 0C{P(9*k,-3*k,11*k,-15*k,7*k,-23*k)}C{P(4*k,-28*k,-4*k,-28*k,-7*k,-23*k)}C{P(-11*k,-15*k,-9*k,-3*k,0,0)}Z'),x*h/420,-y*h/420,1,a)
 for y,k in ((192,.92),(226,1.08),(261,1.12),(296,1.06),(329,.96),(360,.82)):out+=''.join(bud(y,q*4,q*a,k) for a in (64,30) for q in (1,-1))+bud(y,0,0,k*1.04)
 return out+bud(386,0,-24,.62)+bud(386,0,24,.62)+bud(386,0,0,.8)
def fan(h,s,k):
 # One stem, drawn once and opened like a fan
 order=sorted(range(-(k//2),k//2+1),key=lambda j:-abs(j))
 return f'<defs><g id="l">{lavender(h)}</g></defs>'+''.join(g('<use href="#l"/>',0,216,round(1-.09*abs(j),2),j*s) for j in order)
def orange(r):
 a=pi/10*.85;i,o,z=r*.76,r*.84,n(r*.09)
 seg=p(f'M0 {n(-r*.14)}L{at(i,-a)}A{z} {z} 0 0 1 {at(o,-a*.74)}A{n(o)} {n(o)} 0 0 1 {at(o,a*.74)}A{z} {z} 0 0 1 {at(i,a)}Z')
 return c(r)+c(r*.93)+turn(10,seg+''.join(p(f'M{at(r*x,t*a)}L{at(r*(x+.1),t*a)}') for x,t in ((.4,0),(.56,.42),(.6,-.4),(.68,.05))))
def cinnamon(h,w):
 r=f'{n(w/2)} {n(w*.3)}';h/=2
 return p(f'M-{w} -{n(h)}V{n(h)}A{r} 0 0 0 0 {n(h)}A{r} 0 0 0 {w} {n(h)}V-{n(h)}A{r} 0 0 0 0 -{n(h)}A{r} 0 0 0 -{w} -{n(h)}Z')+p(f'M-{w} -{n(h)}A{r} 0 0 0 0 -{n(h)}A{r} 0 0 0 {w} -{n(h)}M0 -{n(h)}V{n(h)}M-{n(w*.5)} -{n(h*.5)}V{n(h*.2)}M{n(w*.55)} -{n(h*.1)}V{n(h*.6)}')
def fir(h,w):
 # Tiers of drooping branches, drawn from the lowest to the highest
 out=p(f'M{n(-h*.022)} 0V{n(-h*.14)}H{n(h*.022)}V0Z')
 for j in range(6):
  y=-h*(.1+.15*j);x=w*(1-j/6)**.86;top=-h*(.1+.9*min(1,(j+1.55)/6));u=lambda s,f:f'{n(s*x)} {n(top+(y-top)*f)}';d=lambda s,f:f'{n(s*x)} {n(y+h*f)}'
  out+=p(f'M0 {n(top)}C{u(.2,.5)} {u(.6,.82)} {d(1,.012)}C{d(.72,.02)} {d(.56,.004)} {d(.5,-.012)}C{d(.4,.022)} {d(.15,.022)} 0 {n(y)}C{d(-.15,.022)} {d(-.4,.022)} {d(-.5,-.012)}C{d(-.56,.004)} {d(-.72,.02)} {d(-1,.012)}C{u(-.6,.82)} {u(-.2,.5)} 0 {n(top)}Z')
 return out
def blade(b,x,y,w):
 # From its foot at b to its tip, straight at first and then bending under its weight. Open at the foot, which the jar hides
 k=b+(x-b)*.12
 return p(f'M{n(b-w)} -30Q{n(k-w*.7)} {n(y*.72)} {x} {y}Q{n(k+w*.9)} {n(y*.66)} {n(b+w)} -30')
def flax(x,y,r):
 P=scaled(r)
 return f'<path fill="none" d="M{n(x*.12)} -30Q{n(x*.3)} {n(y*.7)} {x} {y}"/>'+g(turn(5,p(f'M0 0C{P(.8,-.35,.62,-1.05,0,-1)}C{P(-.62,-1.05,-.8,-.35,0,0)}Z')+p(f'M{P(0,-.3)}V{P(-.72)}'))+c(r*.16),x,y)
def drop(r):
 P=scaled(r)
 return p(f'M{P(0,-1.5)}C{P(.5,-.7,1,-.2,1,.4)}A{P(1,1)} 0 0 1 {P(-1,.4)}C{P(-1,-.2,-.5,-.7,0,-1.5)}Z')
def meadow():
 back=[(-72,-292,-196,9),(-56,-232,-346,10),(-38,-140,-470,10),(-6,20,-530,11),(30,142,-462,10),(52,236,-336,9),(72,296,-190,9)]
 front=[(-62,-266,-104,8),(-46,-196,-262,9),(-26,-78,-404,9),(18,78,-414,9),(42,200,-248,9),(62,272,-96,8)]
 return '<g stroke-linecap="butt">'+''.join(blade(*b) for b in back)+flax(-176,-436,36)+flax(214,-410,32)+''.join(blade(*b) for b in front)+'</g>'
def bloom(r):
 # Orange blossom: five long petals and a crown of stamens
 P=scaled(r/50)
 return turn(5,p(f'M0 0C{P(10,-9,18,-26,12,-42)}C{P(9,-50,3,-51,0,-50)}C{P(-3,-51,-9,-50,-12,-42)}C{P(-18,-26,-10,-9,0,0)}Z')+p(f'M{P(0,-22)}V{P(-41)}'))+turn(8,p(f'M{P(0,-4)}V{P(-13)}')+c(r*.03,0,-r*.29),22)+c(r*.09)
def leaf(h,w):
 return p(f'M0 0C{w} {n(-h*.22)} {w} {n(-h*.7)} 0 {-h}C{-w} {n(-h*.7)} {-w} {n(-h*.22)} 0 0Z')+p(f'M0 0V{n(-h*.86)}'+''.join(f'M0 {n(-h*y)}L{n(s*w*.5)} {n(-h*(y+.13))}' for y in (.22,.4,.58) for s in (1,-1)))
branch=p('M0 0C40-60 96-104 120-190C136-250 120-320 80-380')+g(leaf(120,30),44,-62,1,72)+g(leaf(128,31),112,-168,1,66)+g(leaf(104,26),70,-104,1,-34)+g(leaf(112,27),122,-262,1,-52)+g(leaf(100,24),104,-338,1,34)+g(bloom(64),170,-262)+g(bloom(74),78,-392)+g(bloom(46),30,-176)
def line(d):return f'<path fill="none" d="{d}"/>'
def mirror(s):return f'<g transform="scale(-1 1)">{s}</g>'
def both(s):return s+mirror(s)
def along(P,t):
 # Point of a curve and where it is heading there, in degrees from straight up
 u=1-t
 x,y=(sum(k*v for k,v in zip((u**3,3*u*u*t,3*u*t*t,t**3),V)) for V in zip(*P))
 dx,dy=(sum(k*v for k,v in zip((-u*u,u*u-2*u*t,2*u*t-t*t,t*t),V)) for V in zip(*P))
 return x,y,degrees(atan2(dx,-dy))
def stem(P):return line('M{} {}C{} {} {} {} {} {}'.format(*(n(v) for q in P for v in q)))
def smooth(pts,closed=False):
 # A curve that goes through all the points
 m=len(pts);at=lambda j:pts[j%m] if closed else pts[max(0,min(m-1,j))]
 d='M{} {}'.format(*map(n,pts[0]))
 for j in range(m if closed else m-1):
  (a,b),(e,f),(u,v),(x,y)=(at(j+k) for k in (-1,0,1,2))
  d+='C'+' '.join(map(n,(e+(u-a)/6,f+(v-b)/6,u-(x-e)/6,v-(y-f)/6,u,v)))
 return d
def eucalyptus(P,r,k):
 # Round leaves in pairs, smaller towards the tip
 def coin(r):
  P=scaled(r)
  return p(f'M0 0C{P(1.05,-.1,1.2,-1.35,0,-1.75)}C{P(-1.2,-1.35,-1.05,-.1,0,0)}Z')+p(f'M0 0V{P(-1.2)}')
 out=stem(P)
 for j in range(k):
  t=.2+.72*j/(k-1);x,y,a=along(P,t);out+=''.join(g(coin(r*(1-.62*t)),x,y,1,a+q*66) for q in (1,-1))
 x,y,a=along(P,1);return out+g(coin(r*.36),x,y,1,a)
def flake(r):
 P=scaled(r)
 return turn(6,p(f'M0 0V{P(-1)}'+''.join(f'M0 {P(-y)}L{P(q*w,-y-w*.95)}' for y,w in ((.42,.26),(.7,.17)) for q in (1,-1))))
def berry(r):
 # Blackberry: rows of round grains and its little crown
 P=scaled(r);sepal=p(f'M0 0C{P(.16,-.12,.16,-.36,0,-.56)}C{P(-.16,-.36,-.16,-.12,0,0)}Z')
 return ''.join(c(r*q,(j-(k-1)/2)*r*.45,r*y) for k,y,q in ((3,-.6,.27),(4,-.24,.28),(3,.12,.29),(3,.46,.27),(2,.76,.25),(1,.98,.2)) for j in range(k))+''.join(g(sepal,0,-r*.72,1,a) for a in (-104,104,-56,56,0))
def bramble(P,fruit,leaves,r):
 # Where each leaf and each berry comes out of the stem, and how far the berries hang
 out=stem(P)
 for t,q,h in leaves:x,y,a=along(P,t);out+=g(leaf(h,round(h*.27)),x,y,1,a+q*58)
 for t,dx,dy,k in fruit:x,y,_=along(P,t);out+=line(f'M{n(x)} {n(y)}q{n(dx*.2)} {n(dy*.5)} {n(dx)} {n(dy)}')+g(berry(r*k),x+dx,y+dy+r*k*.72)
 return out
def freesia(P,h,k):
 # Funnels of three petals that stand on one side of the stem and close towards the tip
 def cup(h):
  P=scaled(h)
  return p(f'M0 0C{P(-.1,-.34,-.46,-.42,-.46,-.94)}C{P(-.34,-1.02,-.24,-.96,-.19,-.82)}C{P(-.15,-1.02,-.07,-1.12,0,-1.14)}C{P(.07,-1.12,.15,-1.02,.19,-.82)}C{P(.24,-.96,.34,-1.02,.46,-.94)}C{P(.46,-.42,.1,-.34,0,0)}Z')+p(''.join(f'M{P(q*.19,-.82)}C{P(q*.2,-.6,q*.1,-.4,q*.04,-.24)}' for q in (1,-1)))
 def bud(h):
  P=scaled(h)
  return p(f'M0 0C{P(.3,-.3,.26,-.8,0,-1)}C{P(-.26,-.8,-.3,-.3,0,0)}Z')
 out=stem(P)
 for j in range(k):
  u=j/(k-1);x,y,a=along(P,.42+.58*u);z=h*(1-.62*u);out+=g(cup(z) if j<k-2 else bud(z*.8),x,y,1,a-58+22*u)
 return out
def jasmine(r):
 P=scaled(r)
 return turn(5,p(f'M0 0C{P(.2,-.2,.34,-.62,0,-1)}C{P(-.34,-.62,-.2,-.2,0,0)}Z')+p(f'M{P(0,-.3)}V{P(-.74)}'))+c(r*.12)
def quill(h,w):
 # A long roll of cinnamon: two tubes of bark, with the turns of the roll on top
 a,top=f'{n(w/2)} {n(w*.27)}',n(-h)
 def roll(x):return p(f'M{n(x-w/2)} {top}A{a} 0 0 1 {n(x+w/2)} {top}A{a} 0 0 1 {n(x-w/2)} {top}ZM{n(x+w*.26)} {top}A{n(w*.26)} {n(w*.13)} 0 1 1 {n(x)} {n(-h-w*.1)}')
 grain=''.join(f'M{n(x*w)} {n(-h*y)}V{n(-h*z)}' for x,y,z in ((-.72,.16,.4),(-.5,.5,.86),(-.24,.1,.32),(.3,.3,.7),(.55,.08,.44),(.74,.6,.9)))
 return p(f'M{n(-w)} {top}V0A{a} 0 0 0 0 0A{a} 0 0 0 {n(w)} 0V{top}Z')+p(f'M0 0V{top}{grain}')+roll(-w/2)+roll(w/2)
def trunk(r):
 # A slice of a trunk: its bark, its rings, none of them quite round, and the cracks of the dry wood
 def ring(q):
  m=26 if q>.5 else 18;wob=lambda t:q*r*(1+.036*(.5*sin(2*t+.7)+.32*sin(3*t+2.1)+.3*sin(5*t+q*r/31)))
  return p(smooth([(wob(t)*sin(t),-wob(t)*cos(t)) for t in (tau*j/m for j in range(m))],True)+'Z')
 return ''.join(map(ring,(1,.935,.85,.75,.67,.56,.47,.36,.24,.12)))+p(''.join(f'M{at(r*.93,t-.018)}L{at(r*b,t)}L{at(r*.93,t+.018)}' for b,t in ((.6,.72),(.68,5.5),(.62,4.4),(.7,1.62))))
def sea():
 # Rows of waves that curl over. The body of each one hides the row behind and only its crest is drawn
 def wave(L,H):
  P=lambda *v:' '.join(n(x*(H if j%2 else L)) for j,x in enumerate(v))
  crest=f'M{P(-.1,0)}C{P(.3,0,.36,-1,.74,-1)}C{P(1.02,-1,1.1,-.52,.9,-.44)}C{P(.74,-.4,.72,-.72,.86,-.7)}'
  return f'<path stroke="none" d="{crest}C{P(.74,-.72,.72,-.2,1.1,0)}V{n(H)}H{n(-.1*L)}Z"/>'+line(crest+f'M{P(.12,.12)}C{P(.42,-.02,.44,-.76,.72,-.78)}M{P(.3,.16)}C{P(.5,-.06,.5,-.46,.64,-.52)}M{P(.5,.18)}C{P(.58,.02,.58,-.12,.66,-.22)}')
 return ''.join(g(wave(L,H),x,y) for y,L,H,off in ((92,122,54,-360),(160,146,66,-432),(240,176,80,-374)) for x in range(off,340,L))
breeze=line('M-150 40C-90-10-30 60 40 10C84-22 70-72 34-66C8-60 12-28 36-32')
def sheet(w,h):
 # Hanging from two pegs, with its folds and its hem moved by the air
 q=lambda *v:' '.join(n(x*(h if j%2 else w)) for j,x in enumerate(v))
 peg=p('M-5-14H5L4 14H1V4H-1V14H-4ZM-5-4H5')
 return p(f'M0 0Q{n(w/2)} 14 {w} -2C{q(1.04,.4,.92,.7,1.03,1)}C{q(.82,1.05,.7,.96,.5,1.01)}C{q(.34,1.06,.2,.98,-.04,1.02)}C{q(.04,.66,-.06,.3,0,0)}Z')+p(''.join(f'M{q(a,.03)}C{q(b,.3,d,.6,e,.95)}' for a,b,d,e in ((.22,.3,.16,.24),(.5,.44,.58,.5),(.78,.84,.72,.8)))+f'M{q(-.02,.9)}C{q(.2,.84,.34,.98,.5,.89)}C{q(.7,.78,.82,.98,1.01,.88)}')+g(peg,12,3)+g(peg,w-12,2)
def sun(r):
 P=scaled(r)
 return turn(12,p(f'M{P(-.1,-1.2)}L{P(0,-1.86)}L{P(.1,-1.2)}Z'))+turn(12,p(f'M{P(0,-1.24)}V{P(-1.6)}'),15)+c(r)+c(r*.9)
# Threads of silk that open and close as they go
silk=line(''.join(smooth([(x,-10-92*sin(x/132+.35+q*.62)-q*74) for x in range(-320,321,40)]) for q in (j/7-.5 for j in range(8))))
def garland():
 # A crown of orange blossom and jasmine, with its leaves behind
 spot=lambda s,q,a,z:g(s,q*sin(a),2-q*cos(a),1,z)
 return ''.join(spot(leaf(96,25),200,q*a,degrees(q*a)+q*z) for a,z in ((.1,70),(.62,70),(1.2,66),(1.78,70),(2.35,62)) for q in (-1,1))+''.join(spot(bloom(r),q,a,z) for a,q,r,z in ((0,210,70,0),(1.02,206,62,20),(-1.02,206,62,-10),(2.02,206,68,8),(-2.02,206,68,-24)))+''.join(spot(jasmine(r),q,a,z) for a,q,r,z in ((.52,210,46,10),(-.52,210,46,-14),(1.54,210,46,0),(-1.54,210,46,22),(2.5,206,42,0),(-2.5,206,42,16)))
low=(26,214),(150,175),(210,78),(270,16)
# Around a jar that stands in the middle of a square of 600
scents={
 'bruma-de-vainilla':g(vanilla(252),0,-28),
 'rocio-silvestre':g(meadow(),0,236)+g(drop(13),-226,-80)+g(drop(11),240,-68),
 'lavanda-y-vainilla':fan(492,17,5)+g(vanilla(70),216,196),
 'canela-naranja-vainilla':g(orange(250),0,-28)+g(vanilla(76),-212,184)+g(cinnamon(230,14),196,150,1,28)+g(cinnamon(230,14),214,156,1,-16),
 'lavanda-especiada':fan(492,27,3)+g(orange(74),-206,180,1,8)+g(cinnamon(190,12),196,168,1,30)+g(cinnamon(190,12),214,172,1,-14),
 'cabana-en-el-bosque':''.join(g(fir(h,w),x,262) for x,h,w in ((0,520,150),(-150,400,122),(156,418,126),(-248,268,90),(252,286,92))),
 'naranja-y-canela':''.join(g(quill(h,19),0,214,1,a) for h,a in ((422,-37),(422,37),(468,-18.5),(468,18.5),(494,0)))+g(orange(92),-196,176,1,6)+g(orange(76),212,192,1,20),
 'bosque-nevado':g(fir(498,150),0,228)+both(eucalyptus(((26,214),(150,130),(196,-30),(214,-232)),46,6)+eucalyptus(((30,214),(184,170),(242,66),(266,-44)),40,5))+g(flake(30),-132,-238)+g(flake(22),126,-262,1,12)+g(flake(20),-264,-232,1,8)+g(flake(18),272,-180,1,20),
 'brisa-silvestre':g(flax(-104,-482,38)+flax(92,-452,34),0,236)+both(bramble(((20,214),(110,80),(150,-120),(236,-214)),((.66,32,25,1),(.98,18,17,.84)),((.31,1,104),(.48,-1,92),(.82,-1,82),(.88,1,68)),40)+bramble(low,((.94,-5,18,.92),),((.5,1,88),(.62,-1,84)),40)),
 'zagara':both(g(branch,10,214,1.05)),
 'giardino-bianco':garland(),
 'brezza-di-sicilia':g(breeze,-110,-150,1.1)+g(mirror(breeze),120,-190,1.1)+g(bloom(66),-150,-206,1,-12)+g(bloom(54),196,-120,1,14)+g(bloom(34),56,-256,1,30)+sea(),
 'bucato-al-sole':g(sun(112),0,-82)+line('M-306-164Q-150-140 0-134T306-128')+g(sheet(134,322),-284,-158)+g(sheet(134,322),150,-129)+g(bloom(46),-214,236,1,-10)+g(bloom(40),-128,256,1,24)+g(bloom(46),196,244,1,16),
 'frutti-di-seta':silk+both(freesia(((20,214),(90,60),(120,-140),(256,-196)),56,7)+bramble(low,((.6,-14,20,.86),(.98,2,14,.95)),((.42,1,84),(.8,-1,70)),40)),
 'legni-d-oro':g(trunk(252),0,-26)+g(jasmine(74),-206,184,1,8)+g(jasmine(52),-136,232,1,30)+g(jasmine(62),210,196,1,-14)+g(drop(20),256,92)+g(drop(14),-262,84)}
def svg(box,s,ground=tile,ink=gold):return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}" fill="{ground}" stroke="{ink}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{s}</svg>'
files={f'aromas/{k}':svg('-300 -300 600 600',v) for k,v in scents.items()}|{'rama':svg('-22 -472 262 476',branch,forest,'#e2b95a')}

# The same plants small, for the lists. They take the colour of the text.
def dots(q):return '<g fill="currentColor" stroke="none">'+''.join(c(r,x,y) for x,y,r in q)+'</g>'
ear=p('M0 23V-20')+dots(((-5,0,4),(5,0,4),(0,-4,3.6),(-4.6,-8.5,3.7),(4.6,-8.5,3.7),(0,-12.5,3.3),(-3.7,-16.5,3.1),(3.7,-16.5,3.1),(0,-21,3)))
sprout=p('M0 0C6-3 6-11 0-15C-6-11-6-3 0 0Z')
small={
 'bruma-de-vainilla':turn(5,p('M0-3C5-6 9-13 6-19C4-22 2-22 0-22C-2-22-4-22-6-19C-9-13-5-6 0-3Z'))+c(3),
 'rocio-silvestre':p('M-3 21C-4 6-8-8-17-14C-8-13 0-4 1 12M1 21C1 4 4-12 9-22C11-8 9 6 6 21M8 14C10 6 14 0 20-3C18 5 14 14 9 21M-4 21C-7 15-12 11-19 10C-15 15-12 19-9 21'),
 'lavanda-y-vainilla':ear+p('M0 20C-2 13-7 9-13 8C-12 15-7 19 0 20ZM0 20C2 13 7 9 13 8C12 15 7 19 0 20Z'),
 'canela-naranja-vainilla':c(21)+c(16)+p(''.join(f'M0 0L{at(16,tau*j/6)}' for j in range(6))),
 'lavanda-especiada':g(ear,-7,0,.94,-13)+g(p('M-3.4-15V15A3.4 1.9 0 0 0 3.4 15V-15A3.4 1.9 0 0 0-3.4-15A3.4 1.9 0 0 0 3.4-15'),12,5,1,20),
 'cabana-en-el-bosque':p('M0-22L9-9H5L13 2H8L17 14H-17L-8 2H-13L-5-9H-9ZM0 14V22'),
 'naranja-y-canela':c(16.5,0,5)+p('M0-11.5V-15M-9 6A9 9 0 0 1-1-4')+g(sprout,0,-15,1,58),
 'bosque-nevado':turn(6,p('M0 0V-22M0-13L5.5-18M0-13L-5.5-18')),
 'brisa-silvestre':dots((x,y,3.7) for y,xs in ((-4,(-8,0,8)),(2.9,(-12,-4,4,12)),(9.8,(-8,0,8)),(16.7,(-4,4))) for x in xs)+''.join(g(sprout,0,-7,.95,a) for a in (-62,62,0)),
 'zagara':g(turn(5,p('M0-2C3.6-4 4.6-8 3-11C2.2-13.2-2.2-13.2-3-11C-4.6-8-3.6-4 0-2Z')),0,-9.5)+p('M0-1V22')+''.join(g(sprout,0,21,1.18,a) for a in (-58,58)),
 'giardino-bianco':turn(5,p('M0-3C6-8 6-16 0-23C-6-16-6-8 0-3Z'))+c(3),
 'brezza-di-sicilia':p('M-23 7C-12 7-11-14 5-14C17-14 20-1 11 2C5 3 3-5 8-6.5M-23 15C-18 11-13 11-8 15S2 19 7 15S17 11 22 15'),
 'bucato-al-sole':c(9.5)+turn(8,p('M0-15V-22')),
 'frutti-di-seta':c(8.4,-10,13)+c(8.4,10,14)+p('M-10 4.6C-9-5-4-12 2-16C3-8 6-1 10 5.6')+g(sprout,2,-16,1.05,70),
 'legni-d-oro':p('M-12-11H15A5 11 0 0 1 15 11H-12')+'<ellipse cx="-12" rx="7" ry="11"/><ellipse cx="-12" rx="3.2" ry="5.4"/>'+p('M1-4H11M4 4H13'),
 'corazon':p('M0 18C-26 2-22-18-9-18C-3-18 0-13 0-10C0-13 3-18 9-18C22-18 26 2 0 18Z'),
 'gota':p('M0-21C5-12 14-3 14 6A14 14 0 0 1-14 6C-14-3-5-12 0-21Z'),
 'vela':p('M-18-2H18V15A6 6 0 0 1 12 21H-12A6 6 0 0 1-18 15ZM-18 5H18M0-2V-6M0-22C4-16 5-13 5-11A5 5 0 0 1-5-11C-5-13-4-16 0-22Z'),
 'caja':p('M-19-9L0-19L19-9V12L0 22L-19 12ZM-19-9L0 1L19-9M0 1V22M-10-14L9-4'),
 'mensaje':p('M-13 19L-20 21L-18 13A19 19 0 1 1-13 19ZM-7-1H-6M0-1H1M7-1H8')}
def icon(k):return f'<svg class="plant" viewBox="-25 -25 50 50" aria-hidden="true">{small[k]}</svg>'
# The candlestick of the emblem, for the tab of the browser: its candle and its two scrolls, on a grid of 16 points, which is
# the size it is seen at. The whole emblem is lost there.
tab=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16"><rect width="16" height="16" rx="3.7" fill="{forest}"/><path fill="#f1cd6b" d="M7 .8C8.1 2 8.3 2.6 8 3.2 7.7 3.8 6.3 3.8 6 3.2 5.7 2.6 6.2 2 7 .8Z"/><path fill="#f7f2e8" d="M6 4h2v4H6z"/><path fill="#e2b95a" d="M3.9 8H10.1C10.4 8 10.4 9 10.1 9H9.5C9.4 10.2 8.7 10.9 7.8 11.2L7.7 12.9C9.1 13.2 9.4 13.8 9.6 15H4.4C4.6 13.8 4.9 13.2 6.3 12.9L6.2 11.2C5.3 10.9 4.6 10.2 4.5 9H3.9C3.6 9 3.6 8 3.9 8Z"/><path fill="none" stroke="#e2b95a" stroke-width="1.05" stroke-linecap="round" d="M13.1 7.2C13 5.9 11.2 5.8 10.9 7.3 10.6 9.2 13.8 9.4 13.6 11.4 13.3 13.3 9.6 13 7 12M7 12.2C5.4 10.3 2.7 10.2 2.2 11.8 2 13 3.7 13.1 3.7 12.1"/></svg>'
