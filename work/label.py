from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from pathlib import Path
from functools import lru_cache
import math
@lru_cache(None)
def font(n):return TTFont('C:/Windows/Fonts/'+n+'.ttf')
def typeset(s,x,y,w,h,c='#f5f5ed',f='ariblk',space=40):
 F=font(f);g=F.getGlyphSet();cm=F.getBestCmap();out='';p=0
 for a in s:
  glyph=g[cm[ord(a)]]; pen=SVGPathPen(g);glyph.draw(pen)
  out+=f'<path transform="translate({p} 0)" d="{pen.getCommands()}"/>'
  p+=glyph.width+space
 return f'<g fill="{c}" transform="translate({x-w/2} {y+h}) scale({w/(p-space):.7f} {-h/F["OS/2"].sCapHeight:.7f})">{out}</g>'
logo='M17 0H89V23H28V37H72L88 52V84L72 100H0V77H60V61H16L0 46V17Z M96 0H125V37H155V0H184V100H155V62H125V100H96Z M192 0H221V100H192Z M229 0H312L308 24H258V41H302V65H258V100H229Z M318 0H410V24H377V100H347V24H314Z'
def mark(x,y,w,h,c):
 return f'<path transform="translate({x} {y}) scale({w/430} {h/100}) translate(20 0) skewX(-11.31)" fill="{c}" d="{logo}"/>'
def rect(x,y,w,h,c):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>'
def stripe(x,y,w,h,d,c):return f'<path d="M{x} {y}h{w}l{-d} {h}h{-w}Z" fill="{c}"/>'
def make(c,name,code):
 ink='#101116';white='#f5f6f0';sl='#999fa6'
 s='<svg xmlns="http://www.w3.org/2000/svg" width="3644" height="2480" viewBox="0 0 3644 2480">'+rect(0,0,3644,2480,ink)
 for i in range(65):
  x=800+17*i
  s+=stripe(x,0,6,2480,1230,'#22242a')
 for i in range(60):
  s+=stripe(2630+16*i,0,6,2480,1140,'#22242a')
 for x in [1060,2650]:
  for j,w in [(0,15),(32,43),(87,102),(201,7),(217,7)]:
   s+=stripe(x+j+380,0,w,2480,963,c if j in [0,87] else white)
 for i in range(22):
  for j in range(46):
   x=2630+i*17-7*j;y=570+j*34
   s+=f'<circle cx="{x}" cy="{y}" r="{(22-i)*.28}" fill="#7d8386"/>'
 s+=rect(1300,0,1044,2480,ink)
 for k in range(3):s+=stripe(1680+103*k,89,78,116,65,c)
 s+=typeset('ENERGY   DRINK',1822,249,651,50,white,'arialbd',240)
 s+=f'<g transform="translate(1822 1240) rotate(-90)">'+mark(-853,-449,1706,820,c)+typeset('E N E R G Y    I N    M O T I O N',0,411,1540,54,white,'arialbd',95)+'</g>'
 s+=stripe(1484,2163,716,95,45,c)+typeset(name,1820,2185,572,50,ink,'ariblk')
 s+=typeset('330 ML    /    SERIES '+code,1822,2322,556,38,white,'arialbd',130)
 for x in [1190,2454]:
  for i in range(100):
   s+=rect(x-(30 if i%10==0 else 0),51+i*24,58 if i%10==0 else 28,5,sl)
  for y in (826,1653):s+=rect(x-40,y-6,88,12,c)
 for x in [0,3644]:
  s+=rect(x-475,0,950,2480,ink)
  s+=mark(x-363,174,726,177,white)+typeset('MOTORSPORT SERIES',x,413,704,47,c,'consolab',170)
  s+=rect(x-350,566,700,5,sl)
  s+=typeset(code,x,668,752,520,c,'ariblk',-80)
  s+=typeset(name,x,1315,695,76,white)
  s+=typeset('ENERGY IN MOTION',x,1462,690,49,sl,'consolab',100)
  for i in range(3):
   for j in range(16):
    if (i+j)%2==0:s+=rect(x-352+j*44,1600+i*44,44,44,white)
  s+=typeset('DESIGN CONCEPT',x,1900,686,48,sl,'consolab',120)+typeset('AARON GANDI',x,2006,698,77,white)
  s+=rect(x-350,2182,700,5,sl)+typeset('SHIFT   /   330 ML',x,2272,688,46,c,'consolab',120)
 Path('work/SHIFT-'+code+'.svg').write_text(s+'</svg>')
make('#ccff00','ELECTRIC LIME','01')
Path('work/logo.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 430 100">'+mark(0,0,430,100,'#111217')+'</svg>')
