"""Generate the Tracker A4 sheet with ReportLab 4.4.9. Dimensions in mm."""
import json
import math
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.units import mm
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor

folder = Path(__file__).resolve().parents[2] / "assets/files/tracker"
spec = json.loads((folder / "layout.json").read_text())
assert [spec[k] for k in ("pitch", "smaX", "screwX", "screwY", "thickness")] == [24, 26.5, 35.01, 9.51, 3]
c = Canvas(str(folder / "tracker-top-plate.pdf"), pagesize=A4, invariant=True)
c.setTitle("OpenWorks | Tracker top plate | Rev C")
c.setAuthor("OpenWorks")
c.scale(mm, mm)
ink, grey, violet, light = map(HexColor, ["#232231","#5c5b6e","#5c40b7","#e1dfec"])


def label(x, y, text, size=9, bold=False, colour=ink, align="left"):
    c.setFillColor(colour)
    c.setFont("Helvetica-Bold" if bold else "Helvetica", size/mm)
    {"left": c.drawString, "center": c.drawCentredString, "right": c.drawRightString}[align](x, y, text)


def line(x, y, X, Y, colour=grey, width=.18):
    c.setLineWidth(width)
    c.setStrokeColor(colour)
    c.line(x, y, X, Y)


def plate(x, y, scale):
    c.saveState()
    c.translate(x, y)
    c.scale(scale, scale)
    c.setStrokeColor(ink)
    c.setLineWidth(.25/scale)
    c.roundRect(-38.95,-13.45,77.9,26.9,4)
    for sx in [-35.01, 35.01]:
        for sy in [-9.51, 9.51]:
            c.circle(sx, sy, 1.85)
            c.setLineWidth(.13/scale)
            c.circle(sx, sy, 3)
            c.setLineWidth(.25/scale)
    for sx, r, h in [(-24,8.15,15.25),(0,8,15.15),(26.5,3.25,6)]:
        a = math.degrees(math.asin((h-r)/r))
        path = c.beginPath()
        path.arc(sx-r,-r,sx+r,r,180-a,180+2*a)
        path.close()
        c.drawPath(path)
    c.setDash([2.5/scale, .8/scale, .6/scale, .8/scale])
    line(-40,0,40,0,violet,.14/scale)
    for sx,r in [(-24,8.15),(0,8),(26.5,3.25)]:
        line(sx,-r-1,sx,r+1,violet,.14/scale)
    c.setDash([])
    for sx in (-35.01,35.01):
        for sy in (-9.51,9.51):
            line(sx-1,sy,sx+1,sy,ink,.12/scale)
            line(sx,sy-1,sx,sy+1,ink,.12/scale)
    c.restoreState()


def dim(x, X, y, text):
    line(x,y,X,y)
    for a,d in ((x,1),(X,-1)):
        line(a,y,a+2*d,y+.55)
        line(a,y,a+2*d,y-.55)
    label((x+X)/2,y+1.5,text,8.5,True,align="center")


label(17,281,"OPENWORKS     /     TRACKER",9,True,violet)
label(193,281,"REV C     /     PROTOTYPE     /     1 OF 1",8,True,grey,"right")
label(17,267,"Top plate",25,True)
label(193,268,"Hammond 1455J1201BK    /    3.00 mm thick",10,False,grey,"right")
line(17,261,193,261,ink,.35)
label(17,254,"OUTSIDE FACE     /     2:1",9,True,violet)
label(193,254,"Dimensions in mm",9,False,grey,"right")
plate(105,211,2)
for sx in (57,105,158):
    line(sx,230,sx,246,grey,.12)
dim(57,105,244,"24.00")
dim(105,158,244,"26.50")
for sx in (27.1,182.9):
    line(sx,188,sx,174,grey,.12)
dim(27.1,182.9,176,"77.90")
for y in (184.1,237.9):
    line(177,y,192,y,grey,.12)
c.saveState()
c.translate(190,211)
c.rotate(90)
dim(-26.9,26.9,0,"26.90")
c.restoreState()
for sx,name in [(57,"N   /   LoRa"),(105,"USB-C"),(158,"SMA   /   GNSS")]:
    label(sx,187.5,name,9,True,violet,"center")
for row, values in enumerate([
    ("Panel fitting","Centre X","Diameter","Height to flat","Flat above centre"),
    ("N female","-24.00","16.30","15.25","7.10"),
    ("CAZN E10T","0.00","16.00","15.15","7.15"),
    ("SMA female","+26.50","6.50","6.00","2.75")
]):
    y=164-9*row
    for i, (x, value) in enumerate(zip([17,77,112,151,192],values)):
        label(x,y,value,9,row == 0 or i == 0,ink if row else grey,"right" if i else "left")
    line(17,y-3,193,y-3,light)
label(17,126,"All centres lie on Y = 0. Measure height from the lower tangent to the flat. Outer corner radius 4.00.",9.5)
label(17,119,"Four Ø3.70 mounting holes at X = ±35.01 and Y = ±9.51. Countersink to Ø6.00 at 82° on the outside.",9.5)
line(17,111,193,111,ink,.35)
label(17,103,"ACTUAL SIZE     /     1:1",9,True,violet)
label(17,95,"Outside face",10,True)
plate(61,74,1)
label(113,95,"Fit checks",10,True)
for i,s in enumerate(["Print on A4 at 100% with scaling off.",
                      "Measure the 100 mm bar before use.",
                      "Check the three flats against the real",
                      "connectors and test cap rotation with",
                      "both antennas in place."]):
    label(113,87-6*i,s,9.5)
for i in range(10):
    c.setFillColor(ink if i%2==0 else light)
    c.rect(17+10*i,43,10,2.4,stroke=0,fill=1)
for i in (0,50,100):
    line(17+i,42.5,17+i,46.6,ink,.25)
    label(17+i,38,str(i),8.5,align="center")
label(193,43,"100 mm scale check",9,True,grey,"right")
line(17,30,193,30,light,.3)
label(17,23,"Tracker Rev C  /  hammond1455J_tracker_top.step",9,True)
label(17,17,"Interfaces from OpenWorks LoRa, CAZN E10T and Amphenol RF 336313-12, rev B.",8.5,False,grey)
label(193,17,"A4",9,True,violet,"right")
c.showPage()
c.save()
