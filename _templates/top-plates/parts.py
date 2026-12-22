"""Companion A3 sheets using the OpenWorks plate template and title block."""
from dataclasses import dataclass
from datetime import datetime, timezone
import os

import drawing as g
from plates import ROOT, PRINT
from drawing import seg, label, txt

OUT = ROOT / 'assets/drawings'
DATE, REV = '2026-12-22', 'e1881d6'
MAIN = 'assets/files/lora/hammond1455J_'
USB = 'variants/lora-bottom-usbc/'
HALOW = 'variants/halow-vertical/files/'
BOOKS = {'bottom-plates': 'OW-1455J-bottom-plates.pdf', 'sleds': 'OW-sleds.pdf'}


@dataclass(frozen=True)
class Part:
    code: str
    title: str
    issue: str
    detail: str
    model: str
    purpose: tuple
    mounting: tuple
    checks: tuple
    process: tuple = PRINT
    material: str = 'ASA   /   PETG'
    finish: str = 'BLACK'
    instruction: str = ''
    # USB aperture width, height, corner R, rear pocket width, screw pitch
    usb: tuple = ()
    cup: bool = False

    # Common plate base and title block
    size = (77.9, 26.9, 3)
    stations = ()
    marked = stock = tracker = cnc = full_size = False

    @property
    def group(self):
        return 'sleds' if self.code[-3] == '4' else 'bottom-plates'

    @property
    def path(self):
        return OUT / self.group / (self.code+'.pdf')


PARTS = [
    Part('OW-1455J-301', 'LoRa + Tracker   /   BLE', 'REV D   /   PRINT',
         'Blank bottom plate', MAIN+'endplate_D_blank.stl',
         ('Bottom closure for LoRa and Tracker. The solid',
          'plastic face lets the internal Bluetooth antenna',
          'communicate through the end of the metal case.'),
         ('Feed the BLE lead through the bezel. Stick the',
          'antenna to the inner face, clear of the four screws.',
          'Seat the bezel before tightening the screws.'),
         ('Leave the centre uncut. Check the antenna adhesive sits flat and the lead clears the bezel.',
          'Check all four #6 heads sit flush on the outside and the plate seats without bowing.',
          'Check Bluetooth pairing and range with both end plates fitted.')),
    Part('OW-1455J-311', 'LoRa   /   CAZN E10T', 'DRAFT   /   FIT TEST',
         'Hex well bottom plate',
         'variants/lora-bottom-cazn-hex/files/hammond1455J_endplate_bottom_CAZN-hex.stl',
         ('Recessed USB-C socket at the base of the radio.',
          'The hex well holds the nut while the round floor',
          'bore lets the socket turn during assembly.'),
         ('Drop the 20 AF nut into the well. Fit the panel',
          'gasket and thread the socket in from the rear.',
          'Fit the separate slotted cap and flat gasket.'),
         ('Check the bridged floor is flat. The Ø19 cap should turn freely and sit 0.50 below the outer face at first contact.',
          'Check the cup in the actual extrusion. A 24.00 clear width leaves just 0.15 each side across the flats.',
          'Allow about 29 from the outer face for the socket before the ribbon. Sled clearance and cable routing remain open.'),
         cup=True),
    Part('OW-1455J-312', 'LoRa   /   MUSBR-M5C1', 'DRAFT   /   FIT TEST',
         'Flush USB-C bottom plate', USB+'files/hammond1455J_endplate_bottom_MUSBR-M5C1.stl',
         ('Bottom entry for a standard USB-C cable. The',
          'non-locking Amphenol receptacle sits in a rear',
          'pocket with its nose level with the outside face.'),
         ('Seat the gasket and flange from inside. Fit two',
          'M2.5 × 6 flat heads from outside. Tighten evenly',
          'until both heads are flush. Check gasket contact.'),
         ('Check the nose slides through the opening and finishes flush. Trial the 0.80 pocket depth on a print.',
          'Use the metric MUSBRM5C1M0. Check the 1.38 nominal web between each countersink and the opening.',
          'The connector board, shorter sled and revised top plate are pending. Check BLE range beside the connector.'),
         usb=(10.55,5.55,1.25,23.90,18.50)),
    Part('OW-1455J-313', 'LoRa   /   MUSBR-M1CB', 'ARCHIVE   /   STUDY',
         'Locking USB-C study', USB+'explored/locking-MUSBR-M1CB/hammond1455J_endplate_bottom_MUSBR-M1CB_button-heads.stl',
         ('Archived screw-lock USB-C concept. The wider',
          'nose leaves too little room for flush fixings.',
          'Sheet 312 covers the current Amphenol variant.'),
         ('The flange sits inside. Use plain Ø2.80 holes at',
          'the port. Button heads project about 1.20 beyond',
          'the face. Only the four case screws are recessed.'),
         ('Dimensions describe the saved study mesh. Verify the nose and locking cable against the actual MUSBRM1CBQ0.',
          'The screw axis is 2.35 from the opening. A Ø5.20 countersink would intersect it by 0.25.',
          'The projecting heads prevent a flush base. Retain this drawing for comparison only.'),
         process=('Study STL in print orientation, outside face down.',
                  'Measure the 18.80 × 5.30 opening on the saved',
                  'part. No production process has been released.'),
         material='OPEN   /   STUDY', finish='UNSPECIFIED',
         instruction='ARCHIVED STUDY     /     DO NOT FABRICATE',
         usb=(18.80,5.30,1.15,28.90,23.50)),
    Part('OW-1455J-401', 'LoRa + Tracker   /   RAK19007', 'MAIN   /   PRINT',
         'Board and cell sled', MAIN+'carrier_sled_RAK19007.stl',
         ('Shared carrier for the RAK19007 and flat LiPo.',
          'The long tongues slide into the second pair of',
          'slots from the bottom. The cell faces down.'),
         ('Face USB-C towards the finger notch. Fit four',
          '3 mm spacers and M2.5 × 8 screws from the cell',
          'side. Seat the board on the spacers and fit nuts.'),
         ('Check the offset hole at X 6, Y -13 against the board. The four mounting holes form an asymmetric pattern.',
          'Check the 1.50 tongues slide freely. Tape the cell against the long wall and route the lead through the 8 × 9 slot.',
          'Test the cell and tape together without compressing the pouch. Check lead clearance as the sled slides in.'),
         process=('Print as supplied with the board face on the bed',
                  'and the cradle up. Keep the tongues flat and',
                  'clear all twelve tie slots before assembly.'),
         material='PRINT POLYMER   /   OPEN', finish='AS PRINTED'),
    Part('OW-1455N-411', 'HaLow   /   Pi 4 + UPS HAT (D)', 'REV B   /   PROTOTYPE',
         'Vertical radio sled', HALOW+'sled.stl',
         ('Single carrier for the 220 mm body. The Pi and',
          'radio sit at the antenna end. The Waveshare UPS',
          'sits at the base with the cells towards the sled.'),
         ('Fit 5 mm Pi spacers and four 25 mm UPS posts.',
          'Use pattern 2 or 3. Rotate the UPS 180° for',
          'the second pattern. Insulate exposed pogo tips.'),
         ('Trial the 98.90 × 20 gauge first. Check at least 1.90 slot height and 4.50 to 9.00 from sled back to the rear wall.',
          'Use posts up to Ø4.50. A centred 44.00 holder leaves 0.25 each side before positional error. Check for rubbing.',
          'Keep screw heads and ties within 2.50 of the rear face. Dry-fit with inert cells. Mechanical fit and USB power need tests.'),
         process=('Cut the closed DXF profile in unclad sheet. Drill',
                  'all 20 holes and deburr both faces. Use the STL',
                  'for fit trials only. Check both A4 scale bars.'),
         material='UNCLAD FR-4   /   G10', finish='DEBURRED',
         instruction='USE REV B DXF     /     DO NOT SCALE')
]


def schedule(d, title, datum, columns, rows, key):
    """Fixed schedule height, with three to five rows depending on the part."""
    xs=[9]
    for name,width in columns:
        xs.append(xs[-1]+width)
    assert xs[-1]==224
    seg(9,222,411,222,.43)
    label(13,226.25,title,'left')
    txt(220,226.25,datum,2.94,'Narrow','right')
    for y in (230,237,261):
        seg(9,y,224,y,.26)
    for x in xs[1:-1]:
        seg(x,230,x,261)

    def row(y,values,head=False):
        assert len(values)==len(columns)
        for a,b,s in zip(xs,xs[1:],values):
            txt((a+b)/2,y,s,2.95 if head else 3.42,'DIN' if head else 'Narrow','mid',maxw=b-a-2)
    row(233.5,[col[0] for col in columns],True)
    h=24/len(rows)
    for k,values in enumerate(rows):
        if k:
            seg(9,237+k*h,224,237+k*h)
        row(237+(k+.5)*h,values)
    label(13,265.4,'PRÜFHINWEISE   /   INSPECTION','left')
    txt(220,265.4,key,2.85,'Narrow','right')
    for i,s in enumerate(d.checks):
        txt(13,271.3+i*5.65,f'0{i+1}',3.16,'DIN')
        txt(21.3,271.3+i*5.65,s,3.54,'Narrow',maxw=199)


def render(d,pdf):
    from bottom import plate
    from sleds import sled
    g.c=pdf
    pdf.saveState()
    pdf.scale(g.mm,g.mm)
    pdf.setLineCap(0)
    pdf.setLineJoin(1)
    g.frame()
    g.notes([(16,74),(96,74),(176,77)],d.purpose,d.process,d.mounting)
    carrier=d.group=='sleds'
    (sled if carrier else plate)(d,schedule)
    g.identity(d,enclosure='HAMMOND  '+('1455N2201BK' if d.code.startswith('OW-1455N') else '1455J1201BK'),
               material=d.material,finish=d.finish,kind='SCHLITTEN' if carrier else 'BODENPLATTE',
               scale='1:1' if carrier else '2:1',date=DATE,revision=REV,instruction=d.instruction)
    pdf.restoreState()
    pdf.showPage()


if __name__=='__main__':
    os.environ['SOURCE_DATE_EPOCH']=str(int(datetime.fromisoformat(DATE).replace(tzinfo=timezone.utc).timestamp()))
    for group,book in BOOKS.items():
        dest=OUT/group
        dest.mkdir(exist_ok=True,parents=True)
        parts=[p for p in PARTS if p.group==group]
        title='1455J bottom plates' if group=='bottom-plates' else '1455J and 1455N sleds'
        for target,items in [(p.path,[p]) for p in parts]+[(dest/book,parts)]:
            g.document(target,items,render=render,group=title,subject=title+'  /  Interfaces and sections')
