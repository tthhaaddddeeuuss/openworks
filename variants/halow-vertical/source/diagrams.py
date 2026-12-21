"""Section and cable schematic in the OpenWorks LoRa variants' drawing style."""
from pathlib import Path
import json
from html import escape

root=Path(__file__).resolve().parents[1]
(root/'images').mkdir(exist_ok=True)
d=json.loads((root/'models/dims.json').read_text())
ink,sub,orange,slate='#1d1d1f','#55535a','#ff7a1a','#3a3a3e'
white,steel,gold='#fff','#d2d4d6','#d9b45a'
def text(x,y,s,size=15,bold=False,c=ink,align='start'):
    doc.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" font-weight="{600 if bold else 400}" text-anchor="{align}">{escape(s)}</text>')
def rect(x,y,w,h,fill,edge='none',r=0,sw=1):
    doc.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{edge}" stroke-width="{sw}"/>')
def path(t,c=ink,sw=1.2):
    doc.append(f'<path d="{t}" stroke="{c}" stroke-width="{sw}" stroke-linejoin="round" fill="none"/>')
def circle(x,y,r,fill,edge='none',sw=1):
    doc.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{edge}" stroke-width="{sw}"/>')
def start(title,subtitle):
    global doc
    doc=['<svg xmlns="http://www.w3.org/2000/svg" width="1400" height="860" viewBox="0 0 1400 860">',
         '<g font-family="Helvetica,Arial,sans-serif">']
    rect(0,0,1400,860,white)
    text(26,39,title,21,True)
    text(26,66,subtitle,14,c=sub)
def finish(name,ft):
    text(26,839,ft,12,c='#77757c')
    (root/'images'/name).write_text('\n'.join(doc+['</g></svg>'])+'\n')

start('Across the 1455N at the battery end',
      'The two cells sit between the board and the sled. The example uses a slot 7 mm from the inside rear wall. Check the actual slot with the gauge.')
k=8.2
s=7
x=lambda mm: 48+k*(mm+2.05)
y=lambda mm: 657-k*(mm+1.65)
def block(a,b,w,h,c,edge='none',r=0):
    rect(x(a),y(b+h),k*w,k*h,c,edge,r)
sheet=d['sheet']
top=s+sheet
pcb=top+d['upsPost']
mid=d['centre']
block(-2.05,-1.65,103,53,slate,r=29)
block(-.55,0,100,49.70,white,r=20)
for u in [-.55,96.95]:
    for i in range(11):
        block(u,s-1.7+3.5*i,2.50,1.5,slate)
for u in [1.95,96.95]:
    for z in [2.35,47.35]:
        circle(x(u),y(z),25,slate)
        circle(x(u),y(z),13,'#121215')
block(0,s,d['width'],sheet,'#95999d',ink)
for u in [mid-24.5,mid+24.5]:
    block(u-2.25,top,4.5,25,'#d7caa8','#8e805e')
    block(u-2.25,s-1.8,4.5,1.8,'#929597',ink,3)
    block(u-2.25,pcb+1.6,4.5,1.8,'#929597',ink,3)
    block(u-1.25,top-2,2.50,6,steel,'#696b6e')
block(mid-28,pcb,56,1.6,'#2b6497',ink)
block(mid-22,pcb-23.8,44,23.8,'#c6c8cb','#65686c',10)
for u in [mid-11,mid+11]:
    circle(x(u),y(pcb-12.5),k*10.5,'#63887b','#214f41',1.6)
    circle(x(u),y(pcb-12.5),k*9.25,steel,'#95969a',1)
    circle(x(u),y(pcb-12.5),k*6.4,'#b4b8bc','#94979a',1)
    text(x(u),y(pcb-12.5)+5,'21700',16,True,ink,'middle')
for u,h,w in [(28,4,10),(40,3,7),(49,5,8),(60,7.2,12)]:
    block(u,pcb+1.6,w,h,'#676b71',ink,2)
block(23,pcb+1.6,1.7,7.6,gold,ink)
block(23.4,pcb+9.2,.9,2.8,gold,ink)
def arrow(a,b,c,lab):
    path(f'M{a} {b}H{a+14}M{a+7} {b}V{c}M{a} {c}H{a+14}',orange,2.5)
    text(a+19,(b+c)/2+5,lab,15,True)
arrow(104,y(s),y(0),'7 mm')
arrow(135,y(pcb),y(top),'25 mm')
text(60,186,'UPS HAT (D) on four posts',17,True)
text(60,209,'The blue line is the board. The dark blocks represent its electronics.',15,c=sub)
text(64,710,'98.9 × 218 × 1.6 mm sled',17,True)
text(64,736,'Slide both edges into the same pair of grooves. Keep the rear screw heads under 2.5 mm.',15,c=sub)
text(64,761,'The populated Pi and radio sit farther along the sheet in the same orientation.',15,c=sub)
rect(x(20.5),y(49.7),75,61,'none',orange,2,2.4)
rect(x(68),y(27),57,90,'none',orange,2,2.4)
text(963,138,'Above the free pogo pins',18,True)
rect(963,159,397,190,'#fafafa',orange,0,2.5)
rect(964,160,395,19,slate)
rect(1056,280,29,68,gold,ink)
rect(1063,241,15,39,gold,ink)
rect(1058,233,25,11,'#48484c',ink,2)
arrow(1119,179,233,'4.1 mm nominal')
text(1138,281,'1.34 mm at the limits',15,True)
text(1138,305,'Include the insulating cover.',14,c=sub)
text(963,388,'Allow 12 mm from the back of the UPS PCB to the',15,c=sub)
text(963,409,'highest point, including plugs and insulation.',15,c=sub)
text(963,487,'Between the post and the holder',18,True)
rect(963,507,397,165,'#fafafa',orange,0,2.5)
rect(964,508,109,163,'#c6c8cb','#65686c')
rect(1087,508,90,163,'#d7caa8','#8e805e')
path('M1073 580H1087L1196 549H1212',orange,2.5)
text(1220,554,'0.25 mm',16,True)
text(1220,578,'per side',14,c=sub)
text(963,711,'49 mm pitch, Ø4.5 posts, 44 mm centred holder.',15,c=sub)
text(963,735,'Check the actual clips and cell wraps for rubbing.',15,c=sub)
text(963,759,'Do not clamp the cells to make the assembly fit.',15,c=sub)
finish('03-section.svg','Hammond 1455N2201BK. The section combines features at different heights. Rib count, screw channels, holder and tip covers are illustrative. Insets enlarged for clarity.')

start('Wiring the Waveshare UPS to the Pi and the Pi to the radio',
      'Use complete USB cables. The UPS supplies the Pi through one lead. The other carries the radio data. Leave the UPS pogo pins disconnected.')
def card(x,w,title,note,fill,edge):
    rect(x,105,w,394,fill,edge,10)
    text(x+15,135,title,17,True)
    text(x+15,158,note,14,c=sub)
card(26,266,'Waveshare UPS HAT (D)','Two 21700 cells','#f3f3f5','#b9bcc1')
card(517,303,'Raspberry Pi 4 Model B','Upper board position','#e9f2eb','#48865b')
card(1078,296,'WM1302 HAT + GW16167','HAT on the Pi header','#f0eff7','#796ca7')
def cable(a,b,y,c,lab1,lab2):
    path(f'M{a} {y}H{b}',c,4)
    for u in [a,b]:
        circle(u,y,4.5,ink)
    text(a-12,y+5,lab1,14,True,ink,'end')
    text(b+12,y+5,lab2,14,True)
text(404,180,'USB-A to USB-C',15,True,ink,'middle')
text(404,201,'Pi power',14,c=sub,align='middle')
text(40,225,'USB-A 5 V OUT',15,True)
text(531,225,'USB-C power',15,True)
cable(292,517,255,'#ef3025','VBUS','5 V')
cable(292,517,297,'#303034','GND','GND')
text(951,180,'USB-A to USB-C',15,True,ink,'middle')
text(951,201,'USB 2.0 data cable',14,c=sub,align='middle')
text(806,225,'USB-A',15,True,ink,'end')
text(1092,225,'USB-C on the HAT',15,True)
for y0,col,name in [(255,'#ef3025','VBUS'),(297,'#cec9bd','D−'),(339,'#139d45','D+'),(381,'#303034','GND')]:
    cable(820,1078,y0,col,name,name)
text(40,352,'USB-C charging input',15,True)
text(40,375,'Connect the 5 V charger here.',14)
text(40,422,'Pogo pins',15,True)
text(40,445,'Insulate each free tip. No I²C',14)
text(40,466,'telemetry over the power lead.',14)
path('M820 446H1078','#414345',14)
for u in range(828,1074,12):
    path(f'M{u} 442v8',gold,4)
path('M1141 242V410','#c4bed4',1)
text(806,451,'40-pin header',14,True,ink,'end')
text(1092,451,'40-pin socket',14,True)
text(949,477,'Directly mated',13,c=sub,align='middle')
text(1156,316,'MMCX on the radio',15,True)
text(1156,340,'Coax to the top SMA bulkhead',14)
text(1156,361,'and the 868 MHz antenna.',14)
text(26,548,'Notes',17,True)
for i,(head,body) in enumerate([
    ('Test under load.','The UPS is rated up to 2.5 A. Check the Pi during boot, radio traffic and charging.'),
    ('Keep the data cable.','The 40-pin header alone does not carry the GW16167 USB link.'),
    ('Use one power source for the Pi.','The USB-C socket on the UPS is for charging. Leave the pogo tips clear.'),
    ('Measure plugs while seated.','Check both cable turns with the sled inside the case before cutting the end plates.')]):
    text(32,581+59*i,'•  '+head,14,True)
    text(44,602+59*i,body,14)
text(721,548,'Parts for the three connections',17,True)
for i,(a,b,c) in enumerate([('Part','Qty','Note'),('USB-A to USB-C power lead','1','Check the current rating and voltage drop'),('USB-A to USB-C data lead','1','Use a full USB 2.0 cable'),('Right-angle MMCX to SMA','1','150 mm nominal, standard SMA female'),('868 MHz antenna','1','Fit before powering the radio'),('Slim cable ties','4','Use only where clear of the board edges'),('Insulating covers','1 set','Check the free tip height after fitting')]):
    y0=581+i*32
    if i: text(722,y0,str(i),14,True,'#c05400')
    for xx,lab in [(746,a),(980,b),(1030,c)]: text(xx,y0,lab,14 if i==0 else 13,i==0,sub if i==0 else ink)
    path(f'M721 {y0+10}H1374','#e3e2e6',1)
finish('04-wiring.svg','Functional connections only. Wire colours show USB functions. The connector internals, USB-C configuration contacts and cable shields are omitted.')
