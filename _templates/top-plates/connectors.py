"""One A3 outside-face index. Positions A, B and C match schedule rows 1, 2 and 3."""
from dataclasses import replace
from datetime import datetime, timezone
import os

import drawing as g
from drawing import circle, label, line, seg, txt
from plates import OUT, PLATES, Station

SITE = 'https://tthhaaddddeeuuss.github.io/openworks/'
REPO = 'https://github.com/tthhaaddddeeuuss/openworks/blob/'
ARCHIVE = 'c1be6a59aa96f6113f64fb9c5e5581c8378b6d16'
RF = SITE + 'docs/hardware/rf-connectors.html'
NAME = 'OW-1455J-connectors.pdf'
SCALE = .75
ROW = 27.5
TOP = 29.5
D = {p.number:p for p in PLATES}

# Two additional layouts have no individual drawing in the current nine-sheet set.
sv = D['114'].stations[2]
D['SV'] = replace(D['112'], stations=(replace(sv,x=-22.8), D['112'].stations[1],
                                       replace(sv,x=22.8)),
                  model=D['112'].model.replace('.stl','_Amphenol.stl'))
D['02'] = replace(D['114'], stations=(
    Station('N-SMA46-01',-17.65,12.5,square=18.2,bolt=3.6),
    replace(D['114'].stations[1],x=4.85),
    Station('100024791',27.35,6.5,square=8.6,bolt=2.7)))

SW = 'Grayhill 56SD36-01-2-AJN'
USB = 'CAZN E10T   /   USB-C'
HELTEC = 'HELTEC-IPEX-TYPEN-F-1M-3212'
N = 'N female to I-PEX   /   100 mm'
IMS = 'IMS 198.62.2218.095'
AM = 'Amphenol SV Microwave M55339/28-30002'
TG = 'TELEGÄRTNER 100024791'
SMA = 'IMS K-2145   /   3924.42.2418.01'
TNC = 'IMS K-2601   /   4636.02.2319.045'
MAIN = (HELTEC,SW,USB)

# Each row links to its exact drawing or alternate model. Ranges refer to
# drawing numbers, never to the identifier of an invented manufacturer part.
LORA = [
    ('101','101   /   REV D','N bulkhead   /   Print','C    Ø16.00   H 15.15',MAIN),
    ('102','102   /   REV D','N bulkhead   /   CNC','C    Ø15.85   H 15.05',MAIN),
    ('103','103   /   STOCK','N bulkhead   /   Drill','C    Ø15.80   H 15.00',MAIN),
    ('111','111   /   N','Front flange','A    Ø4.30   SQ 12.70',(IMS,SW,USB)),
    ('112','112   /   SMA','Twin front   /   IMS','A+C    Ø4.20   SQ 8.60',(SMA,SW,SMA)),
    ('SV','STL   /   SMA','Twin front   /   SV','A+C    Ø6.60   SQ 8.64',(AM,SW,AM)),
    ('113','113   /   TNC','Twin rear','A+C    Ø11.60   SQ 12.70',(TNC,SW,TNC))]
TRACKER = [
    ('201','201   /   REV C','Bulkheads','C    Ø6.50   H 6.00',(N,USB,'Amphenol RF 336313-12-0150')),
    ('211','211   /   SMA','Rear flange','C    Ø6.60   SQ 8.64',(N,USB,AM)),
    ('114','114   /   03','Front flanges','C    Ø6.60   SQ 8.64',(IMS,SW,AM)),
    ('02','114   /   02','Archive only','C    Ø6.50   SQ 8.60',('QAXIAL N-SMA46-01',SW,TG))]


def link(x,y,w,h,url):
    g.c.linkURL(url,(x,g.H-y-h,x+w,g.H-y),relative=1,thickness=0)


def target(key):
    if key=='SV':
        return REPO+'main/'+D[key].model
    path='assets/drawings/top-plates/'+D[key].path.name
    return (REPO+ARCHIVE+'/' if key=='02' else SITE)+path


def tick(x,y):
    line([(x-1.6,y),(x-.45,y+1.15),(x+1.7,y-1.55)],.55)


def view(x,y,d):
    # Reuse the master face at 3:4. Keep text and leaders in paper coordinates.
    c=g.c
    c.saveState()
    c.translate(x,g.H-y)
    c.scale(SCALE/2,SCALE/2)
    c.translate(-g.X,g.Y-g.H)
    g.face(d,False)
    c.restoreState()
    for ch,f in zip('ABC',d.stations):
        u=x+SCALE*f.x
        seg(u,y+SCALE*d.size[1]/2,u,y+11.25,.16)
        txt(u,y+12.85,ch,3.55,'DIN','mid')


def column(x,title,subtitle,rows):
    txt(x+4,15.2,title,6.5,'DIN')
    label(x+197,15.6,subtitle,'right')
    seg(x,21,x+201,21,.32)
    for dx,s in [(4,'AUSSEN   /   OUTSIDE'),(72,'PLATE   /   FILE'),(113,'POS.'),(127,'PREFERRED RF   /   FIXED PART')]:
        label(x+dx,25.25,s,'left')
    seg(x,TOP,x+201,TOP,.27)
    for i,(key,code,build,detail,parts) in enumerate(rows):
        y=TOP+i*ROW
        view(x+34,y+11.8,D[key])
        txt(x+72,y+6.6,code,4.2,'DIN')
        txt(x+72,y+13.8,build,4.1,'Narrow')
        txt(x+72,y+21.1,detail,3.55,'Narrow',maxw=38)
        link(x+1,y+.5,109,ROW-1,target(key))
        for j,(ch,name) in enumerate(zip('ABC',parts)):
            v=y+6.55+j*7.2
            txt(x+116,v,ch,3.85,'DIN','mid')
            if name not in (SW,USB):
                tick(x+122.5,v)
                kind='tnc' if name==TNC else 'n' if not j and name not in (AM,SMA) else 'sma'
                link(x+120,v-3,79,6,RF+'#'+kind+'-female')
            txt(x+127,v,name,4.16,'Narrow',maxw=71)
        seg(x,y+ROW,x+201,y+ROW,.17 if i+1<len(rows) else .34)
    for dx in (68,110):
        seg(x+dx,21,x+dx,TOP+len(rows)*ROW,.19)


def options():
    x=210
    y=TOP+len(TRACKER)*ROW
    label(x+4,y+5.25,'RF ALTERNATIVES   /   EXISTING OPENINGS','left')
    txt(407,y+5.25,'NOMINAL FIT    /    TRIAL ASSEMBLY REQUIRED',3.1,'Narrow','right')
    seg(x,y+10.5,411,y+10.5,.23)
    rows=[
        ('101 / 102 / 103    A','Rear N bulkhead with a 100 to 150 mm I-PEX lead.',
         'Match the 5/8"-24 thread, Ø16.30 bore and H 15.25 flat.'),
        ('201 / 211    A','Same N cutout as LoRa. Check the HELTEC jack against the flat and the required lead length.',
         'Tracker specifies a 100 mm assembly without a manufacturer code.'),
        ('201    C','Rear SMA female bulkhead, Ø6.50 with H 6.00 flat. Use standard polarity.',
         'Match the 150 mm, 50 ohm DC-continuous lead for the active GNSS antenna.'),
        ('SV STL    A + C','TELEGÄRTNER 100024791 or IMS K-2145 with the IMS gasket. Fit from the front.',
         'On 112, use the IMS pair. The Ø4.20 openings are too small for either adapter.'),
        ('114 / 03    C','TELEGÄRTNER 100024791 or IMS K-2145 with the IMS gasket. Fit from the front.',
         'Check DC continuity to J8 for GNSS. Use an SMA male lead with the adapter.'),
        ('211    C','TELEGÄRTNER 100024791 from behind, long end out. Use low screw heads.',
         'Check antenna engagement and the 8.60 square against the 8.64 plate pattern.'),
        ('114 / 02    C','Amphenol SV Microwave M55339/28-30002 or IMS K-2145 with its gasket.',
         'Front mount only. Keep the archived QAXIAL plate and fasteners together.')]
    for i,(key,part,note) in enumerate(rows):
        v=y+10.5+i*10.25
        txt(214,v+5.1,key,3.65,'DIN',maxw=41)
        txt(261,v+3.16,part,3.72,'Narrow',maxw=146)
        txt(261,v+7.52,note,3.45,'Narrow',maxw=146)
        if i:
            seg(x,v,411,v)
    seg(257,y+10.5,257,222)


def foot():
    seg(9,222,411,222,.43)
    tick(15,227.3)
    label(20,227.3,'PREFERRED RF PART FOR THE PLATE SHOWN','left')
    txt(220,227.3,'A  /  B  /  C   =   1  /  2  /  3 ON THE DRAWING',3.25,'Narrow','right')
    seg(9,232.5,224,232.5,.26)
    notes=[
        ('01','Read from outside, left to right. H runs from the lower tangent to the flat. SQ gives the four-hole pitch.'),
        ('02','Grayhill is the rotary switch. The USB-C socket is CAZN E10T-FT3.1-PWF/MT3.1-NWA-0.1FPC.'),
        ('03','On 113, verify the assumed 12.70 square and AGK-2952 seals. No other TNC assembly is specified.')]
    for i,(n,text) in enumerate(notes):
        txt(13,236.5+i*5.9,n,3.25,'DIN')
        txt(21.3,236.5+i*5.9,text,3.78,'Narrow',maxw=198)
    seg(9,252.5,224,252.5,.26)
    label(13,257.2,'N FLANGE STUDIES   /   DO NOT USE IN THE EXISTING CUTOUTS','left')
    for i,s in enumerate([
        '111 A and 114 / 03 A    Radiall R161410037 shares the IMS 12.70 square. Its Ø9.20 to 9.40 bore replaces Ø4.30.',
        'Revise the gasket and check screw holes. Larger N to SMA options require a separate plate and fit check.',
        '111 A    Amphenol RF 242163, TELEGÄRTNER 100024200 and Centric RF C3643, C3641 or C3659.',
        '114 / 02 A    HUBER+SUHNER 22543458, 22643564, 22645162 and Radiall R191381000, R191382000 or R191331016.']):
        txt(13,263.1+i*4.85,s,3.65,'Narrow',maxw=207)
    seg(9,281,224,281,.2)
    for x,w,text,url in [(13,51,'RF CONNECTORS',RF),(68,53,'INVENTORY',REPO+'main/assets/README.md#top-plate'),
                         (121,98,'DRAWINGS   /   SELECT A PLATE ABOVE',SITE+'assets/drawings/top-plates/OW-1455J-top-plates.pdf')]:
        label(x,284.5,text,'left')
        link(x,281.2,w,6.5,url)


def draw(d,canvas):
    g.c=canvas
    canvas.saveState()
    canvas.scale(g.mm,g.mm)
    canvas.setLineJoin(1)
    g.frame()
    column(9,'LoRa','A   /   LORA      B   /   POWER      C   /   USB-C OR RF',LORA)
    column(210,'Tracker','A   /   LORA N      B   /   USB-C OR POWER      C   /   GNSS SMA',TRACKER)
    seg(210,9,210,222,.47)
    options()
    foot()
    g.identity(d,scale='3:4',date=d.date,revision=d.revision,
               instruction='REFERENCE ONLY     /     DO NOT SCALE',
               fields=[('ANSICHT   /   VIEW','OUTSIDE FACE'),('RF   /   ANTENNA END','FEMALE'),
                       ('CURRENT','10'),('ARCHIVE','114   /   INDEX 02')])
    canvas.restoreState()
    canvas.showPage()


if __name__=='__main__':
    sheet=replace(D['101'],number='100',title='LoRa + Tracker  /  RF connectors',
                  detail='Top plate selection',issue='REFERENCE',date='2026-12-29',revision='027646b')
    os.environ['SOURCE_DATE_EPOCH']=str(int(datetime.fromisoformat(sheet.date).replace(tzinfo=timezone.utc).timestamp()))
    g.document(OUT/NAME,[sheet],render=draw,subject='Top plate openings A, B and C and compatible RF jacks')
