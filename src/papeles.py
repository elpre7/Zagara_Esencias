# Round papers, like the printed tissue that used to wrap Sicilian oranges: a scalloped edge, a band of motifs and a plain centre for the piece.
from math import sin,cos,pi,tau
# The inks are those of the brand: the green and gold of its logo, and the olive, chocolate, sand and cream of its catalogue.
forest,olive,cocoa,gold,sand,linen,cream='#0c2417','#3d4a1f','#4a3426','#ebe0a6','#e2d9bf','#efe8dc','#f7f2e8'
brass,moss='#e2b95a','#8c945c' # the gold of the labels and a lighter print of the olive
def n(v):return ('%.1f'%v).rstrip('0').rstrip('.') if abs(v)>.05 else '0'
def at(r,a):return n(r*sin(a))+' '+n(-r*cos(a))
def disc(r,c,x=0,y=0):return f'<circle{f" cx={chr(34)}{n(x)}{chr(34)}" if x else ""}{f" cy={chr(34)}{n(y)}{chr(34)}" if y else ""} r="{n(r)}" fill="{c}"/>'
def line(r,c,w,dash=''):return f'<circle r="{n(r)}" fill="none" stroke="{c}" stroke-width="{n(w)}"{f" stroke-dasharray={chr(34)}{dash}{chr(34)} stroke-linecap={chr(34)}round{chr(34)}" if dash else ""}/>'
def scallop(k,r,c):
 r/=1+sin(pi/k);h=n(r*sin(pi/k))
 return f'<path fill="{c}" d="M{at(r,0)}'+''.join(f'A{h} {h} 0 0 1 {at(r,tau*(j+1)/k)}' for j in range(k))+'Z"/>'
def ring(motif,k,r,scale=1,off=0,step=1):
 # The motif is drawn once and repeated around the circle.
 ring.count+=1;i=f'{ring.key}{ring.count}'
 return f'<g id="{i}" transform="rotate({n(360*off/k)})"><g transform="translate(0 {n(-r)}) scale({scale})">{motif}</g></g>'+''.join(f'<use href="#{i}" transform="rotate({n(360*j/k)})"/>' for j in range(step,k,step))
ring.count=0;ring.key='m'
def turn(k,s):return ''.join(f'<g transform="rotate({n(360*j/k)})">{s}</g>' for j in range(k))
def fill(c,d):return f'<path fill="{c}" d="{d}"/>'
def draw(c,w,d):return f'<path fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}"/>'
# Motifs, about 100 units high and centred on 0,0
def blossom(c,o):return turn(5,fill(c,'M0-6C25-14 25-38 0-46C-25-38-25-14 0-6Z')+draw(o,3,'M0-12V-27'))+disc(9.5,o)
def leaf_(c,v,l=74,w=20):
 h=l/2
 return fill(c,f'M0 {n(h)}C{w} {n(l*.22)} {w}-{n(l*.2)} 0-{n(h)}C-{w}-{n(l*.2)}-{w} {n(l*.22)} 0 {n(h)}Z')+draw(v,2.6,f'M0 {n(l*.6)}V-{n(l*.26)}M0 {n(l*.2)}l9-10M0 {n(l*.2)}l-9-10M0 2l9-10M0 2l-9-10')
def sprig(c,v):return ''.join(f'<g transform="rotate({s*62}) translate(0 -37)">{leaf_(c,v)}</g>' for s in (1,-1))
def fruit(c,l,p):return disc(31,c,0,6)+fill(l,'M0-24C6-44 24-50 40-46C36-30 20-20 0-24Z')+draw(l,5,'M0-22V-33')+''.join(disc(2,p,x,y) for x,y in ((-14,.1),(-5,14),(8,2),(15,14),(-16,16),(3,26)))
def slice_(c,p):return disc(42,c)+disc(36,p)+turn(8,f'<path fill="{c}" stroke="{c}" stroke-width="3" stroke-linejoin="round" d="M0-8L8.6-27Q0-33-8.6-27Z"/>')
def pearl(c,h):return disc(30,c)+draw(h,4,'M-19-3A19 19 0 0 1-3-19')
def flame(c,o):return fill(c,'M2-52C8-30 30-14 30 14A30 30 0 0 1-30 14C-30-4-18-12-12-26C-9-18-4-16-2-20C2-28 0-40 2-52Z')+fill(o,'M0-8C4 2 14 8 14 20A14 14 0 0 1-14 20C-14 8-4 4 0-8Z')
def rosette(c,v):return turn(5,disc(20,c,0,-20))+disc(26,c)+draw(v,4.4,'M2 1C-3-6-12 0-8 8C-3 17 13 13 15 1C17-14-2-22-14-14C-28-4-24 18-8 24C10 30 28 18 28 2M-30-8C-28-22-14-32 2-30C18-30 30-20 32-6')
def fir(c):return fill(c,'M0-52L17-22Q12-15 8.5-22T0-22T-8.5-22T-17-22ZM0-36L25 4Q19 11 12.5 4T0 4T-12.5 4T-25 4ZM0-16L34 34Q26 41 17 34T0 34T-17 34T-34 34ZM-4 36H4V50H-4Z')
def heart(c):return fill(c,'M0 34C-46 4-40-34-16-34C-6-34 0-26 0-20C0-26 6-34 16-34C40-34 46 4 0 34Z')
def hoop(c):return f'<circle r="25" fill="none" stroke="{c}" stroke-width="18"/>'
def cloud(c):return fill(c,'M-30 24C-48 24-48-4-28-4C-28-32 12-34 16-12C44-18 48 24 26 24Z')
def gem(c,o):return fill(c,'M0-46L22 0L0 46L-22 0Z')+fill(o,'M0-22L10 0L0 22L-10 0Z')
def drop(c):return fill(c,'M0-34C10-14 22-2 22 14A22 22 0 0 1-22 14C-22-2-10-14 0-34Z')
def star(c,k=4,r=26,q=.34):return fill(c,'M'+'L'.join(at(r if j%2==0 else r*q,pi*j/k) for j in range(2*k))+'Z')
def wave(c):return draw(c,13,'M-66 44C-30 46-14 24-12 2C-9-30 14-46 34-34C54-22 50 8 30 10C14 11 8-6 20-12')
def lavender(c,s):return draw(s,5,'M0 50V-20')+''.join(fill(c,f'M0 {y}C{x} {y-2} {x*1.25:.0f}-{abs(y-20)} {x*.75:.0f} {y-20}C{x*.3:.0f} {y-18} 0 {y-10} 0 {y}Z') for y in (12,-4,-20) for x in (17,-17))+fill(c,'M0-30C9-38 7-50 0-54C-7-50-9-38 0-30Z')+fill(s,'M0 40C4 24 14 20 22 20C20 32 12 40 0 44ZM0 40C-4 24-14 20-22 20C-20 32-12 40 0 44Z')
def vanilla(c,o):return turn(5,fill(c,'M0-4C14-14 13-38 0-50C-13-38-14-14 0-4Z'))+fill(o,'M-9-4C-12 10-8 16 0 18C8 16 12 10 9-4C4-9-4-9-9-4Z')
def pods(c):return draw(c,8,'M-14 44C-30 10-24-24-4-46M2 46C-8 12 0-22 20-42M18 40C14 12 22-10 34-26')
def tuft(c):return ''.join(fill(c,f'M-6 46C{a} 10 {b}-{t//2} {e}-{t}C{b+12}-{t//3} {a+16} 14 6 46Z') for a,b,e,t in ((-20,-34,-40,8),(-12,-18,-20,40),(-4,-4,4,52),(4,14,24,36),(10,24,42,4)))
def sticks(c,v):return ''.join(f'<g transform="rotate({a})"><rect x="-9" y="-44" width="18" height="88" rx="4" fill="{c}"/>'+draw(v,3,'M-2-34V34M4-34V34')+'</g>' for a in (24,-24))
def anise(c,o):return turn(8,fill(c,'M0-8C10-18 8-34 0-44C-8-34-10-18 0-8Z')+disc(4,o,0,-24))+disc(9,o)
def cabin(c,o):return fill(c,'M0-42L46-4H34V38H-34V-4H-46ZM16-40H28V-16L16-26Z')+fill(o,'M-9 38V12H9V38Z')+f'<rect x="14" y="4" width="13" height="13" fill="{o}"/>'
def braid(k,r,h,c,o,w):
 # Two ribbons that cross over and under around the ring
 def arc(phase):return 'M'+'L'.join(at(r+h*sin(q/12*pi-pi/2+phase),pi/k*(q/12-.5)) for q in range(13))
 both=lambda p,q:''.join(f'<path fill="none" stroke="{s}" stroke-width="{z}" stroke-linecap="{e}" d="{arc(f)}"/>' for f in (p,q) for s,z,e in ((o,w*1.8,'butt'),(c,w,'round')))
 ring.count+=1;i=f'{ring.key}{ring.count}'
 a=f'<g id="{i}">{both(0,pi)}<g transform="rotate({n(180/k)})">{both(0,pi)}</g></g>'
 return a+''.join(f'<use href="#{i}" transform="rotate({n(360*j/k)})"/>' for j in range(1,k))
def arcs(top,bottom,c,size,key,spot):
 # Lettering that follows the ring, as on the wrappers: one line above and one below.
 out='';b=n(374+size*.56)
 for j,(text,d) in enumerate(((top,'M-374 0A374 374 0 0 1 374 0'),(bottom,f'M-{b} 0A{b} {b} 0 0 0 {b} 0'))):
  out+=f'<path id="{key}t{j}" fill="none" d="{d}"/><text font-size="{size}" fill="{c}" text-anchor="middle"><textPath href="#{key}t{j}" startOffset="50%">{text}</textPath></text>'
 return out+''.join(f'<g transform="rotate({a}) translate(0 -405) scale(.92)">{spot}</g>' for a in (90,-90))
def sign(key,top,bottom,edge,band,text,rim,centre,spot,size=92):
 # A paper with lettering, for the opening of the home page
 return paper(key,scallop(40,500,edge),disc(446,band),line(454,rim,4) if edge==band else '',disc(350,rim) if rim!=centre else '',scallop(30,338,centre),arcs(top,bottom,text,size,key,spot))
def paper(key,*layers):return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-500 -500 1000 1000">{"".join(layers)}</svg>'

# Ground colours: slug of the paper -> background of the page that shows it. Light text on the dark ones.
dark={forest,olive,cocoa}
def wedges(r,cs):return ''.join(f'<path fill="{c}" d="M0 0L{at(r,tau*(j-.5)/len(cs))}A{r} {r} 0 0 1 {at(r,tau*(j+.5)/len(cs))}Z"/>' for j,c in enumerate(cs))
def burner(a,b,c,d):return lambda:(scallop(40,500,a),wedges(456,(b,c)*4),*(ring(flame(*f),24,414,.66,j,6) for f,js in (((c,b),(-1,0,1)),((b,c),(2,3,4))) for j in js),disc(372,d))
def sixmotifs():return ''.join(f'<g transform="rotate({n(60*j+d*19)}) translate(0 -386) scale(.8)">{m[abs(d)]}</g>' for j,m in enumerate(((vanilla(cocoa,brass),blossom(cocoa,gold)),(drop(cream),tuft(gold)),(lavender(olive,moss),lavender(olive,moss)),(slice_(brass,cream),slice_(brass,cream)),(anise(cocoa,brass),lavender(cocoa,olive)),(cabin(brass,cocoa),fir(gold)))) for d in (-1,0,1))
def jar(a,c,l):return lambda:(scallop(40,500,a),wedges(440,(gold,olive,sand,cocoa,linen,forest)),sixmotifs(),disc(334,a),disc(320,c),line(302,l,6,'1 16'))
papers={
 'rosa':(sand,lambda:(scallop(40,500,forest),line(436,gold,5),ring(blossom(cream,brass),10,384,.98),ring(sprig(gold,forest),10,384,.92,.5),disc(330,gold),scallop(30,320,cocoa))),
 'remolino':(gold,lambda:(scallop(44,500,cocoa),line(432,gold,5),ring(wave(cream),18,390,.94),line(338,gold,5),line(302,gold,6,'1 16'))),
 'nudo':(linen,lambda:(scallop(40,500,olive),disc(440,gold),braid(16,386,30,olive,gold,15),disc(330,olive),line(310,gold,6,'1 16'))),
 'nudo-menta':(gold,lambda:(scallop(40,500,cocoa),disc(440,sand),braid(16,386,30,cocoa,sand,15),disc(330,cocoa),line(310,sand,6,'1 16'))),
 'esencia':(cocoa,jar(brass,olive,gold)),
 'joyero':(gold,jar(forest,forest,gold)),
 'ambar':(forest,jar(brass,gold,cocoa)),
 'perlas':(linen,lambda:(scallop(32,500,cocoa),ring(pearl(cream,sand),28,420,.78),ring(pearl(brass,gold),28,360,.64,.5),disc(322,forest),line(302,gold,6,'1 16'))),
 'jardin':(gold,lambda:(scallop(40,500,olive),disc(442,forest),ring(rosette(gold,forest),12,386,1),ring(leaf_(moss,forest,72,17),12,386,.86,.5),disc(324,olive),line(304,gold,6,'1 16'))),
 'abeto':(sand,lambda:(scallop(40,500,forest),line(438,cream,5),ring(fir(cream),14,384,.92),ring(star(brass),14,384,.84,.5),disc(326,olive),line(306,cream,6,'1 16'))),
 'caja':(linen,lambda:(scallop(40,500,cocoa),disc(442,sand),ring(heart(cocoa),12,386,.9),ring(hoop(cream),12,386,.8,.5,2),ring(cloud(olive),12,386,.9,1.5,2),disc(330,cocoa),line(310,sand,6,'1 16'))),
 'scopri':(gold,lambda:(scallop(40,500,olive),line(438,cream,5),ring(slice_(gold,olive),18,386,.98),disc(328,gold),disc(314,cocoa))),
 'tre-essenze':(sand,jar(cocoa,cream,cocoa)),
 # Papers of the six fragrances
 'bruma-de-vainilla':(gold,lambda:(scallop(40,500,cocoa),line(444,gold,4),ring(vanilla(cream,brass),9,386,1.06),ring(pods(gold),9,386,.76,.5),disc(326,gold),line(306,cocoa,6,'1 16'))),
 'rocio-silvestre':(olive,lambda:(scallop(40,500,gold),disc(444,forest),ring(tuft(moss),14,386,.86),ring(drop(cream),14,376,.62,.5),disc(326,gold),line(306,olive,6,'1 16'))),
 'lavanda-y-vainilla':(sand,lambda:(scallop(40,500,olive),line(444,sand,4),ring(lavender(cream,moss),14,386,.98),ring(vanilla(gold,brass),14,386,.56,.5),disc(326,sand),line(306,olive,6,'1 16'))),
 'canela-naranja-vainilla':(cocoa,lambda:(scallop(40,500,brass),disc(444,cream),ring(slice_(brass,cream),10,386,1.12),ring(sticks(cocoa,sand),10,386,.8,.5),disc(326,gold),line(306,cocoa,6,'1 16'))),
 'lavanda-especiada':(linen,lambda:(scallop(40,500,cocoa),line(444,brass,4),ring(lavender(sand,moss),12,386,1),ring(anise(brass,cocoa),12,386,.72,.5),disc(326,brass),line(306,cocoa,6,'1 16'))),
 'cabana-en-el-bosque':(forest,lambda:(scallop(40,500,gold),disc(444,olive),ring(cabin(brass,cocoa),14,386,.78,0,2),ring(fir(cream),14,384,.92,1,2),ring(star(gold),14,384,.5,.5),disc(326,gold),line(306,olive,6,'1 16'))),
 # Burners share the band of flames, in wedges so that they are seen to roll
 'santorini':(sand,burner(brass,cocoa,gold,forest)),'libros-pastel':(gold,burner(forest,olive,brass,cocoa)),'calabaza-floral':(sand,burner(brass,forest,gold,olive)),
 'buzon-cupido':(linen,burner(cocoa,forest,gold,olive)),'taza-cafe':(gold,burner(olive,cocoa,brass,forest)),'polo-norte':(sand,burner(brass,olive,gold,cocoa)),
 'mermelada-uva':(gold,burner(cocoa,forest,brass,sand)),'blanco':(linen,burner(olive,forest,gold,cocoa)),'abejas-flores':(sand,burner(brass,cocoa,gold,olive)),
 'gallinero':(gold,burner(forest,cocoa,brass,olive)),'pumpkin-spice':(sand,burner(brass,olive,gold,forest)),'corazon':(gold,burner(cocoa,olive,brass,forest))}
slides=[ # product, width of the piece, colour of the page, paper
 (0,58,forest,lambda:sign('s0','Velas artesanales','del Mediterráneo',gold,gold,forest,cream,cocoa,blossom(forest,brass))),
 (5,46,cocoa,lambda:sign('s1','Seis aromas','a elegir',sand,sand,cocoa,cream,gold,slice_(cocoa,sand),100)),
 (7,46,olive,lambda:sign('s2','Luz para','tu hogar',brass,cocoa,gold,brass,forest,rosette(gold,cocoa),104)),
 (1,43,forest,lambda:sign('s3','Pliegues','de seda',brass,olive,cream,brass,cocoa,blossom(cream,brass),104)),
 (2,44,cocoa,lambda:sign('s4','En crema','o verde agua',gold,olive,gold,gold,forest,leaf_(gold,olive,88,24),98))]
def azahar():
 # The flower that names the shop, in the place of a piece. Half of each petal and leaf is in shade, as in two-ink printing.
 petal=fill(cream,'M0 0C26-22 40-66 28-104C22-124 8-134-2-134C-14-134-28-122-32-102C-40-64-24-22 0 0Z')+fill(sand,'M0 0C26-22 40-66 28-104C22-124 8-134-2-134C14-108 12-50 0 0Z')
 green=fill(moss,'M0-40C-28-64-28-122 0-160C28-122 28-64 0-40Z')+fill('#79814b','M0-40C28-64 28-122 0-160Z')+draw(forest,2.4,'M0-48V-142')
 stamens=''.join(f'<g transform="rotate({n(22.5*j+6)})">{draw(cream,5,f"M0-14V-{y}")}{disc(6.4,c,0,-y-4)}</g>' for j in range(16) for y,c in (((46,cocoa),(54,brass))[j%2],))
 return f'<g transform="scale(2.12)"><g transform="rotate(36)">{turn(5,green)}</g>{turn(5,f"<g class={chr(34)}petal{chr(34)}>{petal}</g>")}{disc(38,sand)}{stamens}{disc(17,moss)}{disc(8,forest)}</g>'
frame=lambda:paper('f',scallop(40,500,brass),disc(446,gold),disc(338,forest),arcs('Zàgara','flor de azahar',forest,100,'f',blossom(forest,brass)),azahar())
icon=lambda:paper('i',scallop(14,500,forest),f'<g transform="translate(0 20) scale(7.4)">{blossom(gold,forest)}</g>')
def svg(k):
 ring.count=0;ring.key='m'
 return paper(k,*papers[k][1]())
def ground(k):return papers[k][0]
def on(c):return cream if c in dark else forest
