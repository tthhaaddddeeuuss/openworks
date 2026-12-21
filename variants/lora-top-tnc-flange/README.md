# LoRa variant: two 4-hole flange TNC jacks on the top plate

A variant of the [LoRa build](../../docs/builds/lora.md) that answers one question: do two TNC flange jacks and the power knob fit side by side on the top plate? They do. This variant puts two IMS K-2601 TNC jacks on the top plate, one either side of the main build's Grayhill switch and Kilo knob, in place of the N bulkhead (left) and the CAZN USB-C (right).

The K-2601 is a ready-made cable assembly. Each one is:
- a TNC jack on a 17.5 mm square, 4-hole flange (IMS 4636.02.2319.045);
- its O-ring (AGK-2952);
- 150 mm of cable ending in a U.FL plug.

**Status:** fit study.
- **Plate:** drawn, and checks clean against the box, bezel, switch and knob. Not yet printed or fitted.
- **Jacks:** drawn from IMS's cable-assembly drawing, which dimensions only the cable (see [Open points](#open-points)).
- **Wire and pigtail:** left out; this study is about the plate.
- **Site:** this folder is not published on the site.

![The top plate from outside](images/01-outside.png)

## Pictures

| | |
|---|---|
| [Outside](images/01-outside.png) | The plate with both jacks, their screws, the main build's switch and knob, and the face straight on |
| [Inside](images/02-inside.png) | The box cut 6 mm from its end: both flanges and their nuts in the box's end, behind them the jacks' bodies and crimp ferrules |
| [Parts](images/03-parts.png) | The left jack pulled apart along its axis, in assembly order |
| [Section](images/04-section.png) | A section through the box's end with the flanges and nuts, and close-ups of the two nearest gaps |

## Does it fit?

Yes. Nothing touches the box, the bezel, the switch or the knob. `source/plate.py` checks every part against Hammond's extrusion and bezel models and the main build's switch and knob models. It measures these gaps:

| Where | Gap |
|---|---|
| Each flange to the lip of the box's corner-screw channel | 1.0 mm |
| Each flange to the bezel's frame | 2.2 mm |
| The M3 nuts behind each flange to the channel's lip, whichever way they end up turned | 0.47 mm at worst |
| The knob's skirt to each jack's thread | 6.5 mm |
| The knob's skirt to a TNC plug's coupling nut, 14.3–15.9 mm across | 4.1–4.9 mm |
| The jacks to the switch | 6.3 mm |
| The outer screw heads to the box's corner countersinks | 2.1 mm |

**The jacks sit 1.3 mm nearer the middle than the main build's holes,** at x −21.5 and +21.5 seen from outside.
- **What limits them:** the flanges are inside the box, in its last 1.3 mm, beside the corner-screw channels.
- **At the old ±22.8:** the flanges would touch those channels.
- **At ±22.0:** the flanges would clear them, but a nut turned the wrong way would all but touch.
- **At ±21.5:** the flanges stand 1.0 mm off and the nuts 0.47 mm (see the [section](images/04-section.png)). Every 0.1 mm further in takes 0.1 mm off the room round the knob.

**The knob is between two plugs.** Each plug's coupling nut is 4.1–4.9 mm from the knob's skirt. That is less than the 5.9 mm the N variant leaves between its antenna and the knob, or the main build's 6.5 mm. Whether it leaves enough room for fingers is worth trying on a printed plate before buying the jacks. The front of each jack stands 14 mm out of the face; the knob's top stands 18.5 mm out.

**The USB-C leaves the top plate,** since the second jack takes its place. Charging and data then need another way in. The two bottom-plate variants, [lora-bottom-usbc](../lora-bottom-usbc/) and [lora-bottom-cazn-hex](../lora-bottom-cazn-hex/), each put a USB-C in the bottom plate.

## How it mounts

- **From inside.** The O-ring sits on the front face of the flange, so the jack goes in from behind.
  - Its front passes through the plate.
  - The flange bears on the plate's inner face.
  - Four M3 × 10 pan heads on a 12.7 mm square go through from outside, with nuts on the flange's back face.
  - An antenna pulling on the jack pulls the flange against the plate.
- **The O-ring seals in a counterbore.** The jack's 11.0 mm shoulder and its 7/16″-28 thread (11.1 mm) pass through an 11.6 mm hole. On the inside face, a 12.4 mm counterbore, 2 mm deep, takes the 9 × 2 mm O-ring, squeezing it 0.3 mm. IMS's drawing gives no panel cut-out, so this is an assumption (see [Open points](#open-points)).
- **Inside the box,** each jack's 10 mm body and its cable's crimp ferrule reach 16 mm in from the plate's inner face. The sled's end is 24 mm in, which leaves 8 mm for the cables to bend.
- **Nothing to solder.** The cable comes crimped to the jack. Its U.FL end plugs into the board.

## Parts to buy

| # | Part | Qty | Note |
|---|---|---|---|
| 1 | Printed top plate, [files/hammond1455J_endplate_top_TNC-PWR-TNC.stl](files/hammond1455J_endplate_top_TNC-PWR-TNC.stl) | 1 | Replaces the main build's top plate |
| 2 | [IMS K-2601](https://www.imscs.com/en/eCatalog/product/K-2601), TNC flange cable jack with O-ring, 150 mm cable to a U.FL plug | 2 | The jack is IMS 4636.02.2319.045, the O-ring AGK-2952 |
| 3 | M3 × 10 pan-head screws, stainless | 8 | Through the plate and the flange (3 + 2.7 mm, then a 2.4 mm nut) |
| 4 | M3 nuts, stainless | 8 | On the flanges' back faces |

These main-build parts are not needed:
- the N bulkhead and its pigtail;
- the CAZN USB-C socket and cap.

The switch, knob and the box's four #6 countersunk corner screws stay as they are. The antennas need TNC plugs.

## The plate

It is the main build's printed top plate with both ends changed. Unchanged:
- the outline: 77.9 × 26.9 mm, 3 mm thick, 4 mm corners;
- the switch's hole and its pocket on the inside face;
- the 0 and 1 marks;
- the corner countersinks.

Changed:
- **Old N and USB-C D-holes:** filled.
- **Jack holes:** an 11.6 mm hole at x −21.5 and at x +21.5, each with a 12.4 mm counterbore, 2 mm deep, on the inside face.
- **Screw holes:** four 3.4 mm through-holes per jack, at x ±15.15 and ±27.85, y ±6.35.
  - 1.1 mm of plastic is left between each counterbore and its screw holes.
  - 7.5 mm is left between the inner screw holes and the switch's pocket.

Print it like the other plates:
- black ASA (UV-stable outdoors) or PETG;
- 0.2 mm layers, 5 walls or 100 % infill;
- outside face down, no supports. The counterbores face up.

## Assembly

1. **Check a jack** when it arrives, then change `source/plate.py` and run it again before printing if anything differs:
   - the flange's size and thickness (17.5 mm, 2.7 mm by the drawing);
   - the hole spacing and diameter (12.7 mm and 3.1 mm assumed);
   - the shoulder in front of the O-ring (11.0 mm);
   - the O-ring (9 × 2 mm).
2. **Print the plate.**
3. **Fit each jack:**
   1. Grease the O-ring lightly (IMS dips it in oil) and seat it on its groove, against the flange.
   2. From inside, push the jack's front through the plate until the flange sits on the inner face.
   3. Push four screws through from outside.
   4. Run a nut onto each screw inside.
   5. Tighten evenly, until the flange is down on the plate.
4. **Plug the U.FL ends** into the board, then close the top end as in the main build.
   - The left jack goes to the RAK4631's LoRa socket.
   - The right jack's use is open: the RAK4631's BLE socket, or a GNSS module with its own U.FL socket.
   - Tape or clip each cable to the sled about 2 cm from its plug.
5. **Screw the antennas on** by hand. Don't power up without the LoRa antenna.

**Tests:**
- **Wiggle:** neither jack moves or turns when its antenna is pushed sideways.
- **Knob:** turns fully with both antennas fitted.
- **Signal:** Meshtastic shows the same RSSI to a known node as with the main build's N.

## Open points

- **The jack is drawn from a cable-assembly drawing.** IMS's od_K-2601 dimensions only the cable. The jack is measured from its side view, which is at 2:1; its thread measures 11.13 mm against 7/16″-28's 11.11.
  - **Measured:**
    - the flange, 17.5 mm square, 2.7 mm thick, its corners chamfered about 1.3 mm;
    - the 9 × 2 mm O-ring on a 2 mm groove;
    - the 11.0 mm shoulder, 2 mm long;
    - the 9.65 mm body;
    - the thread, 10.1 to 15.0 mm from the flange;
    - the 9.65 mm nose, to 17.0 mm;
    - behind the flange, a 10.0 mm body 3.3 mm long and the crimp ferrule.
  - **Not given:**
    - the flange's holes (3.1 mm on a 12.7 mm square assumed, as on IMS's other 17.5 mm flanges);
    - the mating interface inside the front (drawn approximately);
    - the panel cut-out.
  - Ask IMS for the 4636.02.2319.045 drawing before printing: it should give the holes and the cut-out.
- **The O-ring's seal is assumed.** The counterbore squeezes it 0.3 mm (15 %). If IMS gives a different cut-out, change `HOLE_R`, `CB_R` and `CB_D` in `source/plate.py`.
- **0.47 mm for the nuts** is enough with steel nuts in an aluminium box. A plate printed oversize, or holes that come out off position, eat into it. Holding each nut with a flat toward the box's corner while tightening gives a little more.
- **The second jack's use** is not decided (see [Assembly](#assembly)).
- **Water:** the O-rings seal the jacks, but the screw holes are outside them, with no gasket. M3 bonded sealing washers under the screw heads, or a dab of neutral-cure silicone, close them.

## Files

| Path | What |
|---|---|
| `files/` | The plate to print, STL in mm, outside face down |
| `models/` | The plate, the box's corner screws and a capped 6 mm slice of the box's end, in box coordinates; the jack's parts (body, insulator, contact, O-ring as squeezed, screws, nuts) in the jack's own x and y, placed at x ±21.5 by the 3D views; `dims.json` holds the key sizes |
| `models/IMS_4636.02.2319.045_TNC_jack.stl` | The jack on its own, as drawn: axis on z, the flange's front face (the panel face) at z 0, the front at +17 mm, the O-ring free |
| `images/` | The pictures above, at 2× |
| `source/plate.py` | Makes everything in `files/` and `models/` from the main build's top plate, and checks the fits |
| `source/section.py` | Draws `images/04-section.png` |
| `source/scene.html` | The 3D views: `?view=out`, `in` or `parts` |
| `source/render.cjs` | Saves the 3D views into `images/` |

## Making the files again

```bash
pip install numpy scipy trimesh rtree manifold3d shapely matplotlib
cd variants/lora-top-tnc-flange/source
python3 plate.py
python3 section.py
```

For the 3D pictures, serve the repository root and run the render script. It needs Playwright with Chromium (or `CHROME=/path/to/chrome`).

```bash
python3 -m http.server 8771
node variants/lora-top-tnc-flange/source/render.cjs
```

The 3D views use the site's three.js, its Hammond box models and the main build's switch and knob models in `assets/mockups/`.

## Sources

- [IMS K-2601](https://www.imscs.com/en/eCatalog/product/K-2601), IMS Connector Systems' product page. Its outline drawing, od_K-2601, gives the parts list (jack 4636.02.2319.045, O-ring AGK-2952 "dip into oil before assembly", cable K-2601-01, U.FL-2LP-066-A) and the 150 mm length. Its side view is the one the jack is measured from. The product picture shows the flange's chamfered corners and the O-ring.
- [IMS od_4659.02.2118.766](https://www.imscs.com/en/eCatalog/files/outlinedrawing/od_4659.02.2118.766.pdf), IMS's drawing of another TNC flange cable jack: its mating face follows IEC 169-17, with the 7/16″-28 UNEF thread.
- [The LoRa build](../../docs/builds/lora.md), whose top plate, parts and enclosure this varies, and the [N flange variant](../lora-top-n-flange/), whose plate script this one follows.
