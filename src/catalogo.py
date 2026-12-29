# The catalogue Meta reads every day, for WhatsApp, Instagram and Facebook. Its data are those of the shop, but a tap on a
# product opens the chat and never the web: whoever is there is already where the orders are placed.
from sections import *
import csv,io
chat='https://wa.me/message/LGC57TFN4HZMI1'
# The end of the id of each piece in Meta, one for every option it has there. Do not change them: with another id, Meta takes
# it for another product. A new piece needs nothing here, its slug is enough.
ids={0:['ROSA'],1:['REM'],2:['NUDO-CR','NUDO-VA'],3:['ESE-70'],4:['JOY-90'],5:['AMB-100'],6:['PER'],7:['JAR'],8:['ARB-P','ARB-G'],9:['PET-100']}
more={3:'70 ml',4:'90 ml',5:'100 ml',9:'100 g'} # What its name says there besides
choice=f'{len(scents)} fragancias a elegir: '+', '.join(s[1] for s in scents)+'.'
def about(i,j): # The text of its page, with what the customer needs to know to ask for it
 name,slug,title,files,p,spec,d,*_=items[i]
 if i in jars:return f'{d} {spec}. {choice}'
 if i==8:return f'{d} Tamaño {variants[i][j].lower()}. El precio es por unidad.'
 if i==2:return f'{d} Color {variants[i][j].lower()}. {spec}.'
 return f'{d} {spec}.' if i in [0,1,7,9] else d
def catalogue(jpg):
 rows=[]
 def add(id,title,text,price,photos,kind,sold=False):
  rows.append(dict(id='ZG-'+id,title=title,description=text,availability='out of stock' if sold else 'in stock',condition='new',price=f'{price/100:.2f} EUR',link=chat,image_link=photos[0],additional_image_link=','.join(photos[1:]),brand='Zagara',product_type=kind))
 for i,(name,slug,title,files,p,*_) in enumerate(items):
  if not p:continue # Not on sale yet
  burner=i in cats[7][3]
  keys=[k for k in files.split() if k!='quemador-'+slug] # The last photo of a burner is under the 500 pixels Meta asks for
  for j,id in enumerate(ids.get(i,['QUE-'*burner+slug.upper()])):
   options=len(ids.get(i,[]))>1
   end=variants[i][j] if options else more.get(i)
   shots=[keys[j]]+[k for k in keys if k!=keys[j]] if i==2 else keys # The knot, first in its colour
   add(id,'Quemador – '*burner+name+(f' – {end}' if end else ''),about(i,j),option_prices[i][j] if i in option_prices else p,[jpg(k) for k in shots],next(cats[g][1] for g in [0,1,2,7] if i in cats[g][3]),left(i)==0)
 pack=1760 # As the basket charges it
 assert euro(pack) in trio
 add('TRE-ESSENZE','Tre Essenze – Pack de 3 velas ámbar',f'Combina tres velas ámbar de 100 ml. Puedes repetir tu favorita. {choice}',pack,[jpg('trio')],cats[1][1])
 out=io.StringIO();w=csv.DictWriter(out,rows[0],lineterminator='\n');w.writeheader();w.writerows(rows)
 return out.getvalue()
