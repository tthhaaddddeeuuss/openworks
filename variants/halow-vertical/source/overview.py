"""Generate the README orthographic views. Positive Y goes up the radio."""
from build import (ROOT, frame, tray, REAR, DROP, TRAY_T, BATT_POST, PI_POST, HAT_POST,
                   CX, UPS_Y, PI_Y, TX, TY, pi, ups, bridges)

navy='#142d3e'
slate='#486474'
grey='#aabec3'
line='#b9ccce'
paper='#f7f9f7'
frame_c='#335366'
brass='#edb24d'
silver='#cfdbde'
green='#197764'
blue='#2661a0'
orange='#cb532b'
ink='#0d2636'
zpi=REAR+frame.t+PI_POST
zhat=zpi+1.6+HAT_POST
zu=REAR-DROP+BATT_POST
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="1100" viewBox="0 0 1200 1100">',
     '<style>text{font-family:Helvetica,Arial,sans-serif}</style>']
def rect(x,y,w,h,c,r=0,style=''):
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" {style}/>')
def circle(x,y,r,c):
    svg.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def path(d,c=navy,w=1,extra=''):
    svg.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" {extra}/>')
def text(x,y,s,size=18,c=navy,weight=400,anchor="start"):
    svg.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" font-weight="{weight}" text-anchor="{anchor}">{s}</text>')
def local(x,y,s,size=4,c='white'):
    svg.append(f'<g transform="translate({x} {y}) scale(1 -1)">')
    text(0,0,s,size,c,700,'middle')
    svg.append('</g>')
def view(x):
    svg.append(f'<g transform="translate({x} 965) scale(3.35 -3.35)">')
def end():
    svg.append('</g>')
def screw(x,y):
    circle(x,y,2.55,brass)
    circle(x,y,1.9,silver)
    path(f'M{x-1} {y}h2 M{x} {y-1}v2',slate,.5)
def base():
    rect(TX,TY,56,115,'#91bac0',1.5)
    rect(0,0,74,228,frame_c,1.5)
    rect(*frame.window[:4],paper,2.5)
    rect(TX,13,56,91,'#91bac0')
    for x,y,d in frame.cuts():
        circle(x,y,d/2,paper)
    for x,y in ups:
        circle(x,y,2.6,'#67969d')
        circle(x,y,1.45,paper)
    for x in [.65,71.5]:
        rect(x,2,1.85,224,'#61818c')
    for x,y in bridges:
        screw(x,y)
def cells():
    rect(12,19,44,79,ink,2)
    for x in (12.5,34.5):
        rect(x,22,21,73,grey,1.75)
        rect(x,23.5,21,70,'#ce582d',1.4)
        rect(x+1.1,24.3,17.4,68.4,'#f48548',1)
        rect(x+3.1,24.3,4,68.4,'#ffa675',1)
        rect(x,29,21,4,navy)
        rect(x,86,21,1.5,navy)
        svg.append(f'<g transform="translate({x+13.5} 59) rotate(90)">')
        local(0,0,'21700',6,ink)
        end()
def ports():
    for x,w in [(8,16),(26.5,14.5),(44.5,14.5)]:
        rect(x,188,w,20,silver,.6)
        rect(x+.7,189,1,18,'white')
        rect(x+w-1.6,189,1.4,19,grey)
        rect(x,206,w,2,'#90a6af')
        rect(x+2,197,w-4,2,slate,.3)
        for k in (3,w-4):
            rect(x+k,190,1.3,4,slate)
    for y in (130,144,157,170):
        rect(56,y-3.8,7.5,7.6,silver,.7)
        rect(62,y-3.8,1.5,7.6,grey)
def boards():
    rect(CX-28,PI_Y,56,85,'#114c43',3)
    ports()
    rect(CX-28,PI_Y,56,65,green,3)
    rect(7,128,5,51,ink,.5)
    for n in range(20):
        for x in [8.25,10.75]:
            circle(x,129.4+2.54*n,.65,brass)
    rect(17,128,32,51,navy,1.25)
    rect(18,128,30,4,ink)
    for n in range(24):
        rect(19+n*1.17,129,.5,2,brass)
    rect(22,144,22,30,'#103b32',.8)
    rect(23,146,20,23,silver,1.1)
    rect(24,147,18,21,'#e7eeec',1)
    local(33,160,'GW16167',3.3,ink)
    local(33,154,'HaLow',3.2,slate)
    for y in (138,140):
        for x in range(21,46,3):
            rect(x,y,1.5,1,silver)
    circle(39,172,2,brass)
    path('M39 172 C46 172 49 178 59 178 Q66 178 66 185 V210 Q66 216 60 216 H34 Q30 216 30 220 V227',brass,1.3)
    rect(27,224,6,5,brass,.6)
    for x,y in pi:
        screw(x,y)
    cells()
    rect(6,UPS_Y,56,85,blue,3,'fill-opacity=".13" stroke="#276699" stroke-width=".6" stroke-dasharray="2 1"')
    rect(8,47,52,22,blue,1.7)
    local(34,60,'UPS HAT (D)',5.7)
    local(34,52,'CELLS BELOW',3.45,'#d7e9f9')
    for x,y in ups:
        screw(x,y)
    rect(62,126,8,12,orange,1.8)
    path('M66 127 V116 Q66 112 64 109 V99',orange,2.4)
    path('M61 112h6',ink,1)
    path('M63 120 66 124l3 -4',orange,1.2)
def side():
    rect(-1.5,-1,43.02,230,'#edf1ee',.6)
    for x in (-1.5,40.02):
        rect(x,-1,1.5,230,grey)
    for y in (-1,229):
        rect(-1.5,y,43.02,.5,slate)
    rect(REAR,0,1.6,228,frame_c)
    rect(REAR-DROP-TRAY_T,1,TRAY_T,115,'#659ea8')
    for y in [7,110]:
        rect(REAR-DROP,y-2.25,DROP,4.5,brass)
        rect(REAR+1.6,y-2.25,2.5,4.5,grey)
    rect(zu-23,19,23,79,ink,1.5)
    rect(zu-22,23.5,21,70,'#e8723a',1)
    rect(zu-19,25,4,67,'#ffa877',1)
    rect(zu,UPS_Y,1.6,85,blue)
    for y in [19.5,77.5]:
        rect(REAR-DROP,y-1.6,BATT_POST,3.2,brass,0,'fill-opacity=".72"')
    for y,w,h in [(25,6,13),(43,3.5,11),(59,5,8),(74,4,8),(88,7,10)]:
        rect(zu+1.6,y,w,h,slate,.6)
    rect(zu+1.6,19,9.5,1,brass)
    for y in [124.5,182.5]:
        rect(REAR+1.6,y-2,PI_POST,4,brass)
        rect(zpi+1.6,y-2,HAT_POST,4,brass)
    rect(zpi,PI_Y,1.6,85,green)
    rect(zpi+1.6,188,16,20,silver,.6)
    rect(zpi+1.6,135,4,20,slate)
    rect(zhat,PI_Y,1.6,65,green)
    rect(zhat+1.6,128,5,51,navy,.6)
    rect(zhat+6.6,144,3.5,30,silver,.5)
    path('M38.3 120v89 M38.1 16v85',orange,.45,'stroke-dasharray="2 1"')
def call(y,x,label,rows):
    path(f'M{x} {y} H951',slate,1.4)
    circle(x,y,3.5,orange)
    text(966,y+5,label,19,navy,700)
    for i,s in enumerate(rows):
        text(966,y+32+i*21,s,16,slate)
rect(0,0,1200,1100,paper)
rect(0,0,1200,8,'#107a70')
text(60,55,'OPENWORKS    /    HALOW    /    MECHANICAL STUDY    •    A',17,green,700)
text(60,111,'Vertical HaLow sled',47,navy,700)
text(1140,75,'HAMMOND  1455K',20,navy,700,'end')
text(1140,105,'78 × 43 mm profile   /   230 mm custom length',18,slate,400,'end')
path('M60 138H1140',line)
for x,name in [(85,'01    Frame + tray'),(425,'02    Component side'),(770,'03    Depth')]:
    text(x,176,name,21,navy,700)
view(85)
base()
for x,y in pi:
    circle(x,y,2.6,brass)
    circle(x,y,1.45,paper)
path('M9.5 124.5H58.5V182.5H9.5Z',grey,.35,'stroke-dasharray="1 1"')
local(34,158,'49 × 58',6)
local(34,150,'Pi 4',4.6)
local(34,53,'56 × 115',5.5,navy)
local(34,45,'Lower tray',4.5,navy)
local(34,200,'74 × 228',5.5)
end()
view(425)
base()
boards()
end()
view(770)
side()
end()
call(283,839,'USB / Ethernet',['Leave room for the','radio data lead.'])
call(411,881,'WM1302 + radio',['11 mm posts on Pi','Keep the MMCX low.'])
call(548,816,'Pi 4 Model B',['4 mm above frame'])
call(641,867,'UPS HAT (D)',['Pogos face the front.','Insulate exposed tips.'])
call(763,824,'Two 21700 cells',['24 mm posts span','the battery holder.'])
call(913,776,'Recessed tray',['5 mm below frame'])
path('M60 995H1140',line)
text(60,1031,'The dashed blue outline shows the UPS board over its cells. Orange marks the Pi power lead clearance.',19,navy,600)
text(60,1063,'Port positions, radio components and coax are illustrative. Depth view combines features at different widths. All sizes in mm.',17,slate)
end_path=ROOT/'images'/'layout.svg'
end_path.parent.mkdir(exist_ok=True)
end_path.write_text('\n'.join(svg+['</svg>'])+'\n')
