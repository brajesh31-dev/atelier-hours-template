#!/usr/bin/env python3
"""Six original deterministic illustrative paper-study artworks."""
from pathlib import Path
from xml.sax.saxutils import escape
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'src/assets'
INK='#242f46';CREAM='#f9e8b6';RED='#c84d37';BLUE='#5274a2';WHITE='#fff8e3';OLIVE='#78815c'
def rect(x,y,w,h,fill,extra=''):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" {extra}/>'
def line(x,y,xx,yy,c=INK,width=1):return f'<path d="M{x} {y}L{xx} {yy}" stroke="{c}" stroke-width="{width}" fill="none"/>'
def circle(x,y,r,fill,extra=''):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" {extra}/>'
def text(x,y,s,size,fill=INK,extra=''):return f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" font-family="Arial, Helvetica, sans-serif" {extra}>{escape(s)}</text>'
def group(c,t='',f=''):return f'<g transform="{t}" {f}>{c}</g>'
def paper(x,y,w,h,fill,c,t=''):return group(rect(x,y,w,h,fill,'filter="url(#shadow)"')+c,t)
def stamp(n,label):
 return text(47,63,'ATELIER HOURS / STUDY '+n,18,INK,extra='letter-spacing="4" font-weight="bold"')+line(47,84,1153,84,INK)+text(47,851,label.upper(),18,INK,extra='letter-spacing="3"')+line(47,820,1153,820,INK)
def frame(bg,title,n,content):return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 900" role="img" aria-labelledby="t d">
<title id="t">{escape(title)} — original fictional visual study</title><desc id="d">Original geometric editorial artwork illustrating a paper-based design exercise.</desc>
<defs><filter id="shadow" x="-35%" y="-35%" width="170%" height="170%"><feDropShadow dx="11" dy="18" stdDeviation="14" flood-color="#24262e" flood-opacity=".24"/></filter><filter id="papergrain"><feTurbulence type="fractalNoise" baseFrequency=".67" numOctaves="3" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/></filter></defs>
{rect(0,0,1200,900,bg)}{content}{stamp(n,title)}<rect width="1200" height="900" filter="url(#papergrain)" opacity=".035" style="mix-blend-mode:multiply"/>
</svg>'''
def rhythm():
 c=paper(170,160,410,560,WHITE,text(208,222,'RHYTHM / A',22,INK,extra='letter-spacing="3"')+rect(225,279,142,142,RED)+circle(432,397,75,INK)+rect(256,490,270,36,BLUE)+text(208,673,'BALANCE STUDY',17,INK),'rotate(-8 375 440)')
 c+=paper(625,175,420,540,CREAM,text(663,238,'RHYTHM / B',22,INK,extra='letter-spacing="3"')+circle(741,327,51,BLUE)+circle(868,331,62,RED)+circle(955,460,42,INK)+rect(670,466,174,174,INK)+text(663,673,'SPACE / SCALE',17,INK),'rotate(7 835 445)')
 return frame('#d8d0a8','Paper Rhythm','01',c)
def colour():
 c=''
 for i,(x,y,col,name,ang) in enumerate([(135,225,INK,'INK',-9),(448,154,RED,'VERMILION',1),(745,232,BLUE,'SLATE',8)]):
  body=rect(x+26,y+37,247,330,col)+text(x+26,y+419,name,23,INK,extra='font-weight="bold"')+text(x+26,y+455,'INDEX / 0'+str(i+1),15,INK,extra='letter-spacing="2"')
  c+=paper(x,y,300,490,WHITE,body,f'rotate({ang} {x+150} {y+245})')
 return frame('#edc76e','Colour Index','02',c)
def fold():
 c=paper(138,175,924,540,WHITE,text(177,239,'FOUR PANELS / ONE SHEET',27,INK,extra='font-weight="bold" letter-spacing="2"'))
 for i,(x,y,col) in enumerate([(193,294,CREAM),(398,294,BLUE),(603,294,RED),(808,294,INK)]):
  c+=rect(x,y,185,300,col)+text(x+24,y+56,str(i+1).zfill(2),34,INK if i==0 else WHITE,extra='font-weight="bold"')
  if i<3:c+=line(x+195,y,x+195,y+300,INK,1)
 c+=text(191,650,'READING ORDER / →',19,INK,extra='letter-spacing="3"')
 return frame('#b0bda8','Fold Study','03',c)
def letters():
 c=paper(190,140,820,600,WHITE,text(235,220,'LETTER ATLAS',37,INK,extra='font-weight="bold" letter-spacing="4"')+line(235,244,965,244,INK)+text(235,448,'Aa',230,RED,extra='font-weight="900"')+text(705,398,'01',95,BLUE,extra='font-weight="700"')+text(240,555,'A field for words.',50,INK,extra='font-weight="700"')+line(240,585,965,585,INK)+text(240,637,'LARGE / SMALL / CLEAR',18,INK,extra='letter-spacing="4"'),'rotate(-3 600 440)')
 return frame('#c1c9d5','Letter Atlas','04',c)
def repeat():
 c=paper(145,145,910,600,WHITE,text(187,205,'REPEAT ROOM / TILE STUDY',24,INK,extra='font-weight="bold" letter-spacing="2"'))
 for j in range(3):
  for i in range(7):
   x=190+i*113;y=252+j*140
   c+=rect(x,y,98,98,CREAM if (i+j)%2 else '#e1dfcf')
   c+=group(f'<path d="M{x+13} {y+13}h72v72H{x+13}z" fill="{RED if (i+j)%3==0 else BLUE}"/>',f'rotate({(i+j)%4*90} {x+49} {y+49})') if (i+j)%3==0 else circle(x+49,y+49,32,INK if j==1 else OLIVE)
 c+=text(190,707,'REPEAT / GAP / INTERRUPTION',17,INK,extra='letter-spacing="2"')
 return frame('#dfad97','Repeat Room','05',c)
def surface():
 c=''
 for i,(x,col) in enumerate([(118,BLUE),(455,RED),(792,INK)]):
  a=rect(x+25,220,235,360,WHITE)
  for j in range(11):
   if i==0:a+=line(x+40,240+j*31,x+247,240+j*31,col,4)
   elif i==1:
    for k in range(7):a+=circle(x+42+k*30,242+j*30,5,col)
   else:
    for k in range(6):a+=line(x+40+k*36,240+j*28,x+58+k*36,252+j*28,col,3)
  a+=text(x+25,632,['LINE','DOT','HATCH'][i],31,INK,extra='font-weight="bold"')+text(x+25,663,'SAMPLE / 0'+str(i+1),14,INK,extra='letter-spacing="2"')
  c+=paper(x,170,285,545,CREAM,a,f'rotate({(i-1)*5} {x+142} 445)')
 return frame('#bcc1a1','Surface Notes','06',c)
def main():
 OUT.mkdir(exist_ok=True,parents=True)
 for slug,fn in [('paper-rhythm',rhythm),('colour-index',colour),('fold-study',fold),('letter-atlas',letters),('repeat-room',repeat),('surface-notes',surface)]:
  (OUT/(slug+'.svg')).write_text(fn()+'\n')
 (OUT/'favicon.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="10" fill="#242f46"/><path d="M13 49 28 15h8l15 34h-9l-3-8H25l-3 8zM28 34h8l-4-10z" fill="#f9e8b6"/><circle cx="52" cy="53" r="4" fill="#c84d37"/></svg>')
if __name__=='__main__':main()
