"""Draw the exact section orbits used in the example. Requires reportlab."""
from pathlib import Path
from math import hypot
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor

c=Canvas(str(Path(__file__).with_name('orbits.pdf')),pagesize=(490,176),invariant=True)
c.setTitle("Two return orbits in the section")
ink='#112d41'
muted='#4a626c'
accent='#963415'
blue='#15657a'
pale='#d4e4e6'
def color(s):return HexColor(s)
def line(a,b,h=ink,width=1):
    c.setLineWidth(width)
    c.setStrokeColor(color(h))
    c.line(*a,*b)
def head(a,b,h,L=4.8):
    dx,dy=b[0]-a[0],b[1]-a[1]
    d=hypot(dx,dy)
    X,Y=L*dx/d,L*dy/d
    p=c.beginPath()
    p.moveTo(*b)
    p.lineTo(b[0]-X+.43*Y,b[1]-Y-.43*X)
    p.lineTo(b[0]-X-.43*Y,b[1]-Y+.43*X)
    p.close()
    c.setFillColor(color(h))
    c.drawPath(p,stroke=0,fill=1)
def dot(a,h,r=2.3):
    c.setFillColor(color(h))
    c.circle(*a,r,stroke=0,fill=1)
def label(x,y,t,col=muted,size=9,font="Helvetica",center=False):
    c.setFillColor(color(col))
    c.setFont(font,size)
    if center:c.drawCentredString(x,y,t)
    else:c.drawString(x,y,t)
def segment(a,b):
    line(a,b,blue,1.05)
    if hypot(a[0]-b[0],a[1]-b[1])>22:
        mid=(a[0]*.39+b[0]*.61,a[1]*.39+b[1]*.61)
        head(a,mid,blue,4.6)
line((245,9),(245,171),pale,.8)
for j in range(2):
    cx=122+245*j
    label(cx,162,["Zero shift","Shift  1/16"][j],ink,11,"Helvetica-Bold",True)
    label(cx,148,["One homoclinic orbit","A periodic orbit of six steps"][j],muted,9,"Helvetica",True)
    x0=cx-63
    y0=18
    w=123
    h=105
    def pos(x,y):return (x0+w*x,y0+h*y)
    line(pos(-.07,0),pos(1.11,0),pale,.8)
    line(pos(0,-.08),pos(0,1.10),pale,.8)
    label(*pos(-.145,.98),'1',size=8.5)
    label(*pos(.986,-.118),'1',size=8.5)
    label(*pos(-.11,-.108),'0',size=8.5)
    label(*pos(1.14,-.024),'x',ink,10,'Times-Italic')
    label(*pos(-.035,1.127),'y',ink,10,'Times-Italic')
    if not j:
        pts=[pos(0,2**(-i)) for i in range(6)]+[pos(0,0)]+[pos(2**(-i),0) for i in reversed(range(6))]
    else:pts=[pos(2**(i-5),2**(-i)) for i in range(6)]
    for a,b in zip(pts,pts[1:]):segment(a,b)
    for a in pts:dot(a,blue,2.1 if j or hypot(a[0]-x0,a[1]-y0)>10 else 1.2)
    a,b=pts[-1],pts[0]
    ctrl=pos(.85,1.05)
    ctrl2=pos(.98,.66)
    c.setLineWidth(1)
    c.setStrokeColor(color(accent))
    c.setDash(3,2)
    c.bezier(*a,*ctrl2,*ctrl,*b)
    c.setDash()
    head(ctrl,(b[0]+4,b[1]),accent,6)
    dot(a,accent,2.7)
    dot(b,accent,2.7)
    label(*pos(.69,.94),'return',accent,9,'Helvetica')
    label(*pos(.29,.23),['saddle','5 linear steps'][j],blue,9,'Helvetica')
    if not j:line(pos(.27,.21),pos(.039,.032),blue,.5)
    else:line(pos(.25,.23),pos(.16,.233),blue,.5)
c.showPage()
c.save()
