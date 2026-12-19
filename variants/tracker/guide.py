"""Lay out the A4 bench guide from the viewer's stills. Run after render.cjs."""
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import simpleSplit
from reportlab.lib.units import mm

root = Path(__file__).resolve().parents[2] / "assets"
guide = root / "files/tracker/tracker-assembly.pdf"
url = "https://tthhaaddddeeuuss.github.io/openworks/docs/builds/tracker.html"
c = Canvas(str(guide), pagesize=A4, invariant=True, pageCompression=1)
c.setTitle("Tracker | Assembly | Rev C")
c.setAuthor("OpenWorks")
ink, grey, violet, light, white = map(HexColor,
    ["#22222b", "#595969", "#5134ad", "#d9d9e3", "#ffffff"])


def text(x, y, string, size, bold=False, colour=ink, align="left"):
    c.setFont("Helvetica-Bold" if bold else "Helvetica", size)
    c.setFillColor(colour)
    action = {"left": c.drawString, "center": c.drawCentredString, "right": c.drawRightString}[align]
    action(x*mm, y*mm, string)


def rule(y):
    c.setStrokeColor(light)
    c.setLineWidth(.7)
    c.line(15*mm, y*mm, 195*mm, y*mm)


def page(number, name):
    text(15, 283, "OPENWORKS    /    TRACKER     +     " + name.upper(), 9, True, violet)
    text(195, 283, "REV C     /     PROTOTYPE     /     %s OF 5" % number, 8, True, grey, "right")
    rule(279)
    rule(16)
    text(15, 10, "Open the interactive 3D guide", 9, True, violet)
    c.linkURL(url+"#assembly", (15*mm, 8*mm, 80*mm, 14*mm), relative=0)
    text(195, 10, "TD.95.6H31     /     CAZN E10T     /     TS.16.0111", 8, True, grey, "right")


def part(top, number, title, copy, image=None, tag=""):
    c.setFillColor(ink)
    c.circle(20*mm, (top-5)*mm, 5*mm, stroke=0, fill=1)
    text(20, top-6.7, str(number), 11 if isinstance(number, str) else 14, True, white, "center")
    text(29, top-7, title, 17, True)
    text(195, top-6, tag, 9, True, grey, "right")
    image = image or "step-"+str(number)
    c.drawImage(str(root/"images/tracker"/(image+".jpg")), 15*mm, (top-98)*mm,
                width=180*mm, height=85*mm, preserveAspectRatio=True, anchor="c")
    lines = simpleSplit(copy, "Helvetica", 10.6, 179*mm)
    assert len(lines) <= 4, title
    for i, line in enumerate(lines):
        text(15, top-104-i*4.8, line, 10.6)
    if top > 150:
        rule(148)


page(1, "Board and sled")
part(272, 1, "Fit both modules",
     "Keep USB and the battery disconnected. Fit the RAK4631 in the core socket and secure its four screws. Align the RAK12501 with slot A (J4). Press straight down at the connector and fit the single screw in the edge notch. Leave slot B empty.", tag="4 + 1 module screws")
part(141, 2, "Mount the RAK19007",
     "Point the USB-C port towards the finger notch. The offset corner hole sets the orientation. Fit four 3 mm spacers under the board. Insert the countersunk screws from the cradle side and tighten the nuts above the PCB. Check all four heads sit flush before the cell goes in.", tag="4 × M2.5 × 8 mm")
c.showPage()
page(2, "Cell and plate")
part(272, 3, "Seat the cell",
     "Check the protected cell and tape fit without compressing the pouch. Tape the cell into the underside cradle, lead towards the notch. Pass its plug up through the slot. Leave it unplugged and route it back along the edge towards the blank end.", tag="1 × protected LiPo")
part(141, 4, "Fit the three sockets",
     "Use the Rev C plate with the flats up. From behind, fit the N jack with its O-ring, the CAZN on its gasket and the SMA jack. On the outside, fit a washer and nut on each RF jack. Trap the cap ring under the CAZN nut, tether over the long edge. Feed all three leads through the top bezel.", tag="N     /     USB-C     /     SMA")
c.showPage()
page(3, "Cable routing")
part(272, "5a", "Route the coax",
     "Take the blue lead from N to the RAK4631 LoRa socket. Run the violet SMA lead along the opposite edge and back to J8 on the RAK12501. Align each plug over its socket and press vertically. Plug the grey BLE lead into the core. Keep its patch free for the bottom plate.", image="step-5", tag="2 × RF leads + BLE")
part(141, "5b", "Fold the USB-C ribbon",
     "Form two smooth returns above the deck. Keep the wide faces parallel, then slide the plug straight into the RAK19007. Check bend limits on the actual ribbon. Plug the short battery extension into the base board. Leave the two battery halves apart at the blank end.", image="ribbon", tag="CAZN 0.1FPC")
c.showPage()
page(4, "Enclosure")
part(272, 6, "Slide in the sled",
     "Hold the top plate and carrier together. Feed the Bluetooth patch through the case. With the cell down, slide the board end of the sled into the second pair of slots from the bottom. Keep the leads on the deck, clear of the rails. Stop if anything catches.", tag="Cell down")
part(141, 7, "Close the top",
     "Check the bezel sits flat and the leads are free. Fit four countersunk screws before the antennas cover the screw heads. Fit the blade to N and the TS.16.0111 to SMA. Check the cap opens and a USB-C plug fits between the antennas. Keep power disconnected.", tag="4 × #6 × 1/2 in")
c.showPage()
page(5, "First power")
part(272, 8, "Close the base",
     "Pass the Bluetooth patch through the lower bezel and stick it to the inside of the blank plate. Check battery polarity through the extension. With both antennas fitted, join the battery plugs. The radio can start immediately. Stow the link clear of the screws and secure the plate.", tag="4 × #6 × 1/2 in")
text(15, 134, "Check the prototype", 17, True)
checks = [
    ("Mechanical fit", "Check SMA engagement, cap travel and all cable bends. Confirm the cell has room with the case closed. The models do not establish sealing or strain relief."),
    ("Antenna supply", "Measure the loaded GNSS feed with a suitable test adapter. The TS.16.0111 specifies 1.8-5.5 V. The nominal 3.18 V estimate excludes cable and other losses."),
    ("Outdoor fix", "Use the RAK4631 firmware, EU_868 region and Client role. Enable GPS and disable fixed position and phone location sharing. Verify fresh positions on another node."),
    ("Power and range", "Check USB-C data, charging and BLE range. Record battery use and GNSS fixes during LoRa transmissions. Disconnect the battery and USB before servicing.")
]
for i, (name, body) in enumerate(checks):
    y = 121-26*i
    c.setLineWidth(1)
    c.setStrokeColor(ink)
    c.rect(15*mm, (y-.4)*mm, 4*mm, 4*mm)
    text(23, y, name, 11, True)
    for j, line in enumerate(simpleSplit(body, "Helvetica", 10.6, 169*mm)):
        text(23, y-6-j*4.8, line, 10.6)
c.showPage()
c.save()
