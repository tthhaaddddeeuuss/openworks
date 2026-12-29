"""OpenWorks 1455J plate specifications, in millimetres, seen from outside.
The profiles are analytic. All stations lie on Y=0, ordered from left to right.
Use a positive height for a D cut, measured from the lower tangent to the flat.
The optional recess is (diameter, depth) on the inside face.
"""
from dataclasses import dataclass
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'assets/drawings/top-plates'
DATE = '2026-12-21'
MODEL_REV = '85992f7'
LORA = 'assets/files/lora/hammond1455J_endplate_D_top_LORA-PWR-USB'
TRACKER = 'assets/files/tracker/hammond1455J_tracker_top'
VARIANT = 'variants/lora-top-{}-flange/files/hammond1455J_endplate_top_{}.stl'


@dataclass(frozen=True)
class Station:
    name: str
    x: float
    bore: float
    height: float = 0
    recess: tuple = ()
    square: float = 0
    bolt: float = 0
    note: str = ''

    @property
    def flat(self):
        return self.height - self.bore/2 if self.height else self.bore/2


@dataclass(frozen=True)
class Plate:
    number: str
    title: str
    issue: str
    model: str
    stations: tuple
    purpose: tuple
    mounting: tuple
    checks: tuple
    detail: str
    date: str = DATE
    revision: str = MODEL_REV

    @property
    def code(self):
        return 'OW-1455J-' + self.number

    @property
    def cnc(self):
        return self.number == '102'

    @property
    def tracker(self):
        return self.number in ('201', '211')

    @property
    def stock(self):
        return self.number == '103'

    @property
    def full_size(self):
        return self.stock or self.tracker

    @property
    def marked(self):
        return not (self.tracker or self.stock)

    @property
    def size(self):
        return (78, 27, 1.5) if self.stock else (77.9, 26.9, 3)

    @property
    def path(self):
        return OUT / (self.code + '.pdf')


SW = Station('Grayhill 56SD', 0, 6.6, recess=(14.5, 1), note='Power switch')
N = Station('N bulkhead', -22.8, 16.3, 15.25, note='LoRa antenna')
USB = Station('CAZN E10T', 22.8, 16, 15.15, note='USB-C')
MAINS = ('Top closure for the LoRa radio. The N jack carries the',
         'antenna. The centre switch controls power. USB-C',
         'provides charging and a data connection.')
MOUNT = ('Fit the N and USB-C flats towards the marked edge.',
         'Seat the switch in the rear pocket. Check that the',
         'knob clears the antenna and the USB-C cap.')
PRINT = ('Black ASA or PETG. Print the outer face down.',
         'Use 0.20 mm layers and either five walls or solid infill.',
         'Keep the countersinks free of support material.')
MARKS = 'O / I marks on R11.30 at ±18° from +Y, 0.60 deep. O is Ø2.40 / Ø1.20. I is 2.40 × 0.70.'
GASKET = 'Fit a separate 1.00 mm TPU gasket under each flange. Check screw reach with the gasket fitted.'
TWIN = [tuple(Station('IMS K-2145', s*22.8, 4.2, square=8.6, bolt=2.9, note='SMA flange') for s in (-1, 1)),
        tuple(Station('IMS K-2601', s*21.5, 11.6, recess=(12.4, 2), square=12.7, bolt=3.4, note='TNC flange') for s in (-1, 1))]

PLATES = [
    Plate('101', 'LoRa  /  N bulkhead', 'REV D   /   PRINT', LORA+'.stl', (N, SW, USB), MAINS, MOUNT,
          ('Check the N and USB-C flats with the actual fittings. Use drawing 102 for the aluminium version.',
           MARKS, 'The outside face carries all four countersinks. Check the screw heads sit flush in the bezel.'),
          'Printed top plate'),
    Plate('102', 'LoRa  /  N bulkhead', 'REV D   /   CNC', LORA+'_CNC.step',
          (N, SW, Station('CAZN E10T', 22.8, 15.85, 15.05, note='USB-C')), MAINS, MOUNT,
          ('Apply +0.05 / 0 to both USB-C sizes after anodising. Other dimensions follow ISO 2768-m.',
           MARKS, 'Supply this sheet with the Rev D CNC STEP. Laser marking after anodising is acceptable.'),
          'Machined top plate'),
    Plate('103', 'LoRa  /  Stock panel', 'STOCK   /   DRILL',
          'assets/mockups/models/hammond1455J_end_panel.stl',
          (N, Station('Grayhill 56SD', 0, 6.6, note='Power switch'),
           Station('CAZN E10T', 22.8, 15.8, 15, note='USB-C')), MAINS,
          ('Orient the two flats towards the same long edge.', 'Retain the four existing screw seats. Fit the switch',
           'through the centre bore without a rear recess.'),
          ('Print at 100%. Check the 100 mm bar. Align the four screw holes using only the 1:1 outside outline.',
           'The stock panel is nominally 1.50 thick. The enclosure model shows 1.524. Check the supplied part.',
           'Only openings 1, 2 and 3 are new. Keep the original outline and countersinks. Test the D flats by hand.'),
          'Stock plate modification'),
    Plate('201', 'Tracker  /  LoRa + GNSS', 'REV C   /   PROTOTYPE', TRACKER+'.step',
          (Station('N bulkhead', -24, 16.3, 15.25, note='LoRa antenna'),
           Station('CAZN E10T', 0, 16, 15.15, note='USB-C'),
           Station('SMA bulkhead', 26.5, 6.5, 6, note='GNSS antenna')),
          ('Tracker carries a LoRa blade on the left and a', 'Taoglas TS.16.0111 GNSS antenna on the right.',
           'USB-C takes the centre position in place of a switch.'),
          ('Set all three flats towards the same long edge.', 'Install both antennas and check USB-C cap travel.',
           'Route the cap strap over the long edge.'),
          ('Rev C moves the SMA centre 2.50 to the right of Rev B. Antenna centres are 50.50 apart.',
           'Check the SMA flat against the Amphenol RF 336313-12-0150 jack before assembly.',
           'Test all three keyed openings on the prototype. Material and finish remain open for machining.'),
          'Tracker top plate'),
    Plate('111', 'LoRa  /  N flange', 'CONCEPT   /   PRINT', VARIANT.format('n','LORA-PWR-USB_N-flange'),
          (Station('IMS N jack', -21.8, 4.3, square=12.7, bolt=3.4, note='N flange'), SW, USB),
          ('Four screws spread the antenna load and prevent', 'the N jack from turning in a polymer plate.',
           'The power switch and USB-C socket stay in place.'),
          ('Fit IMS 198.62.2218.095 from outside on four M3 × 10', 'screws. The 1.00 mm TPU gasket is optional.',
           'Ground the braid at the lower inboard screw.'),
          ('Check the flange pitch and dielectric against the jack. Verify nut clearance in the lower left channel.',
           MARKS, 'The N centre moves 1.00 inboard from the main build. Confirm knob travel with the antenna fitted.'),
          'Printed top plate'),
    Plate('112', 'LoRa  /  Twin SMA', 'CONCEPT   /   PRINT', VARIANT.format('sma','SMA-PWR-SMA'),
          (TWIN[0][0], SW, TWIN[0][1]),
          ('Two SMA cable assemblies flank the power switch.', 'They replace the N bulkhead and USB-C socket.',
           'Provide USB-C access elsewhere if required.'),
          ('Mount both IMS K-2145 jacks from outside using', 'four M2.5 × 8 screws each. Pass the U.FL plugs',
           'through the centre bores before fitting the nuts.'),
          (GASKET, MARKS, 'Check plug passage, cable bends and clearance to the knob with both antenna leads installed.'),
          'Printed top plate'),
    Plate('113', 'LoRa  /  Twin TNC', 'FIT STUDY   /   PRINT', VARIANT.format('tnc','TNC-PWR-TNC'),
          (TWIN[1][0], SW, TWIN[1][1]),
          ('Checks clearance for two TNC jacks either side of', 'the power switch. The two flanges sit inside the',
           'enclosure. This layout omits the top USB-C socket.'),
          ('Fit the IMS K-2601 jacks from inside. Seat the', 'AGK-2952 rings in the rear counterbores. Fit four',
           'M3 × 10 screws per jack from outside.'),
          ('Verify the assumed 12.70 square pitch and ring compression on real jacks before making the plate.',
           MARKS, 'Check all eight nuts against the screw channels. The model leaves only 0.47 at the closest point.'),
          'Clearance study'),
    Plate('114', 'Tracker  /  N + SMA flanges', 'FIT STUDY   /   PRINT',
          'variants/tracker-top-n-sma-flange/files/hammond1455J_endplate_top_N-PWR-SMA.stl',
          (Station('198.62.2218.095', -21, 4.3, square=12.7, bolt=3.4, note='LoRa N flange'),
           Station('Grayhill 56SD', 2.75, 6.6, recess=(14.5,1), note='Power switch'),
           Station('M55339/28-30002', 26.5, 6.6, square=8.64, bolt=2.7, note='GNSS SMA flange')),
          ('Tracker with N for LoRa and SMA for GNSS.', 'The rotary sits midway between the jacks,',
           '2.75 right of the enclosure centre.'),
          ('Fit both flanges from outside. Seat the IMS', 'N jack on a 1 mm TPU gasket. Fit the Amphenol',
           'SMA directly on the plate, short end out.'),
          ('Use four M3 × 10 at N with a solder tag under the lower inner nut. Solder the coax braid to the tag.',
           MARKS.replace('on R11.30','about switch on R11.30'),
           'Use four M2.5 × 8 at SMA. Face nut flats towards the barrel. Check the 0.45 wall gap and knob travel.'),
          'Printed top plate', date='2026-12-29', revision='3ca8a9c'),
    Plate('211', 'Tracker  /  SMA flange', 'FIT STUDY   /   PRINT',
          'variants/tracker-top-sma-flange/files/hammond1455J_tracker_top_SMA-flange.step',
          (Station('N bulkhead', -24, 16.3, 15.25, note='LoRa antenna'),
           Station('CAZN E10T', 0, 16, 15.15, note='USB-C'),
           Station('M55339/28-30002', 26.5, 6.6, square=8.64, bolt=2.7, note='GNSS antenna')),
          ('Tracker Rev C with an Amphenol SMA flange', 'for GNSS. The N bulkhead, USB-C socket and',
           'all three centres stay in their Rev C positions.'),
          ('Fit the SMA flange from behind with the', 'longer end out. Insert four M2.5 × 8 screws',
           'from outside. Face the nut flats inwards.'),
          ('Use low button heads, Ø4.70 maximum and 1.30 high maximum. Fit the nuts against the flange.',
           'Check the lower outer nut against the screw channel. Nominal gap 0.45 with the flat towards the jack.',
           'Fit the case screws first. Check GNSS thread engagement, head clearance and USB-C cap travel.'),
          'Tracker top plate', date='2026-12-29', revision='5876b59')
]
