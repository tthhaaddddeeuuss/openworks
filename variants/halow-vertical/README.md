# HaLow variant · One sled in a 220 mm Hammond box

A variant of the [HaLow build](../../docs/builds/halow.md). The Pi 4 and its radio sit at the antenna end. The Waveshare UPS HAT (D) and its two 21700 cells sit at the bottom. **All eight mounting screws go through the same flat sled.** Pull it out of the battery end to service the whole radio.

**Status — Rev B, prototype.** The cutting files and the fit calculations have been checked. The case, populated boards and leads still need a physical trial. The USB power arrangement needs a load test. This folder stays off the site.

![The Pi and the Waveshare on one sled with separate USB power and data cables](images/01-sled.png)

## Pictures

| | |
| --- | --- |
| [On the sled](images/01-sled.png) | Both boards installed, with power, radio data and antenna leads |
| [Inside the box](images/05-inside.png) | A cutaway showing how the sled runs in the side grooves |
| [Parts](images/02-parts.png) | The two sets of supports and what mounts on each |
| [Section](images/03-section.svg) | Across the battery holder, with close-ups of the two tight spots |
| [Wiring](images/04-wiring.svg) | Charging, Pi power, USB data, 40-pin header and antenna connection |

## Which 220 mm box?

Use the black [Hammond 1455N2201BK](https://www.hammfg.com/part/1455N2201BK) with metal end plates. The extrusion is **220 × 103 × 53 mm**. The bezels measure about 106 × 56 mm across. Hammond allows a 219 × 99 mm board. Our sled is 218 × 98.9 mm.

The [1455 series table](https://www.hammfg.com/electronics/small-case/extruded/1455) shows two 220 mm bodies at the narrowest stock width of 103 mm. The L is only 30.5 mm deep outside. The UPS alone needs up to 37 mm above the sled. The N gives 49.70 ± 0.56 mm **inside**. The Q is wider at 125 mm.

The [earlier K design](https://github.com/tthhaaddddeeuuss/openworks/tree/84514d6ffbd2e2575752d8a2af8d3c7ab39704e5/variants/halow-vertical) kept the width down to 78 mm. It needed a special length and a recessed floor to clear the cells. The N adds 25 mm in width and takes one plain sheet. No separate tray, drop spacers or countersinks are needed.

![Open Hammond extrusion with both boards on the same pair of rails](images/05-inside.png)

## Files to make

| Part | Qty | Material and size in mm | Cutting file | Fit print |
| --- | ---: | --- | --- | --- |
| Sled | 1 | Unclad FR-4 or G10, 98.9 × 218 × 1.6 | [DXF](files/sled.dxf) | [STL](files/sled.stl) |
| Trial piece | 1 | Same sheet, 98.9 × 20 × 1.6 | [DXF](files/gauge.dxf) | [STL](files/gauge.stl) |

Print the [A4 drilling template](files/template.svg) at actual size. Both scale lines must measure 50 mm. Lay the unpowered boards on the paper before machining. DXF units are mm. Cut the single closed profile, drill the circles and deburr both faces. Use the STLs rear face down for a fit test. The sheet stock is the intended structural part.

### Where to drill

Look at the component side with the antenna up. The origin is the lower left of the sled. X runs right and Y toward the antenna. All dimensions below are in mm.

| Holes | X | Y | Through |
| --- | --- | --- | --- |
| Pi 4 | 22.5 and 71.5 | 115.5 and 173.5 | Ø2.9 |
| UPS, normal | 22.5 and 71.5 | 17.5 and 75.5 | Ø2.9 |
| UPS, turned half a turn | 22.5 and 71.5 | 37.5 and 95.5 | Ø2.9 |
| Power and data ties | 80 and 89 | 105 and 169 | Ø3.2 |
| Coax ties | 7 and 14 | 136 and 190 | Ø3.2 |

Use **one set of four UPS holes**. The other four let you turn the board to suit the USB output and switch. Both orientations keep the cells against the sled. The UPS occupies Y 14–99 and the Pi Y 112–197, leaving 13 mm between boards. Both span X 19–75. This leaves more space for the USB plugs on the right.

## Parts for one radio

![Numbered exploded view of the HaLow sled](images/02-parts.png)

| # | Part | Qty | Note |
| --- | --- | ---: | --- |
| 1 | Flat sled | 1 | Replaces the UPS acrylic base |
| 2 | M2.5 × 25 mm female–female posts | 4 | Round, Ø4.5 mm maximum. Eight low pan-head M2.5 × 6 screws, four each side |
| 3 | Matched flat-top 21700 cells | 2 | Use the original clips on the UPS |
| 4 | Waveshare UPS HAT (D), 25567 | 1 | Cover all exposed pogo tips individually |
| 5 | 5 mm insulating through spacers | 4 | Four low pan-head M2.5 × 12 screws through the sled, spacers and Pi into the HAT posts |
| 6 | Raspberry Pi 4 Model B | 1 | USB and Ethernet face the top plate |
| 7 | Seeed WM1302 Pi HAT | 1 | Retain the four 11 mm female–female posts and upper screws |
| 8 | Gateworks GW16167 and Delock adapter | 1 set | Keep the main build's mounting hardware |

Also use the N enclosure, both USB leads and coax shown below, slim ties and insulating end stops. Check the screw lengths on your own posts. With 1.6 mm boards the ×12 screws engage about 3.8 mm into the 11 mm posts. Check both ends of each post for bottoming.

## Does it fit?

![Section through the holder, with clearances to the insulated tips and the mounting posts](images/03-section.svg)

Start with the trial piece. Slide it through both ends of the extrusion. Use the **lowest matching pair of slots** that leaves the back of the sheet **4.5 to 9 mm from the inside rear wall**, including play. Measure this distance on the actual extrusion. A 7 mm position is shown in the section. Fit two posts to the trial piece and check the holder between them before making the long part.

| Check | Conditions used for Rev B | Calculated gap |
| --- | --- | ---: |
| Slide | 100 ± 0.51 groove span, 2.5 lips, sled 98.9 ± 0.1 wide | 0.49 total width clearance, 0.79 minimum engagement on the far lip |
| Thickness and length | Slots at least 1.9 high, stock 1.6 ± 0.1, sled 218 ± 0.2, body 220 ± 0.5 | 0.20 in slot, 1.30 total end clearance |
| Rear screws and ties | At most 2.5 proud of the rear | 2.00 to wall |
| UPS | 25 ± 0.1 posts and at most 12 from the cell-side PCB face to the tallest insulated tip, plug or component | 1.34 to front wall |
| Pi and radio | 5 ± 0.1 spacers and at most 28.5 from the Pi underside through the fitted MMCX | 4.84 to front wall |
| Cells | Holder projects at most 23.8 below the UPS | 1.10 to sled |
| Posts | Centred 44 wide holder between Ø4.5 posts on 49 centres | **0.25 per side**, before positional error |
| Side plugs | Complete projection from PCB edge including bend up to 18 right and 13 left, with ±0.5 placement | 2.80 right, 3.00 left |
| End plugs | Up to 18 beyond Pi top and 11 below UPS, with ±0.5 placement | 2.30 top, 2.50 bottom |

All figures in mm. The [checks](checks.txt) use limits for purchased parts. Measure the actual holder, free pins, plugs and cable bends. Reject any rub on the cell wrappers or clips. The straight extrusion has the same section through insertion. Test the corner channels, end nuts, stops, bow and cable motion separately.

## Wiring

![Charging the UPS, powering the Pi, carrying data to the WM1302 HAT and connecting the antenna](images/04-wiring.svg)

- **Power** runs from the UPS USB-A 5 V output to the Pi USB-C input. The USB-C socket on the UPS takes the charger. Keep the pogo pins unloaded and insulated. There is no I²C monitoring through this lead.
- **Radio data** runs from a Pi USB-A port to the WM1302 USB-C socket. Keep the 40-pin header seated. Use a data cable here.
- **Antenna** runs from the GW16167 MMCX through the right-angle pigtail to the top SMA bulkhead. Allow slack for removing the top plate.

[Waveshare](https://www.waveshare.com/ups-hat-d.htm) lists a 5 V USB output and up to 2.5 A for the UPS HAT (D). Verify the available current through the actual socket and lead. [Raspberry Pi](https://pip-assets.raspberrypi.com/categories/545-raspberry-pi-4-model-b/documents/RP-008344-DS-7-raspberry-pi-4-product-brief.pdf#page=3) recommends 3 A and allows a good 2.5 A supply with less than 500 mA total downstream USB load. Test boot, radio traffic, low battery and charging transitions. Check voltage at the Pi and stop on undervoltage, overheating or resets. Never connect a second Pi supply.

## How it goes together

1. Switch the UPS off, disconnect charging and remove the cells. Fit the small gauge first. Confirm the USB exit side and fit the appropriate four posts to the full sled.
2. Fit the microSD and mount the Pi. Assemble the adapter, radio, 40-pin HAT and standoffs as in the [main build](../../docs/builds/halow.md). Fit both USB leads and the coax.
3. Dry-fit the UPS with inert cell gauges, holders down. Check the four upper screws, pogo covers and cable turns. Slide the whole assembly through with both end plates off. Tie the leads without pulling on the sockets.
4. Fit insulating stops to the end plates against the sled edges, nominally 1 mm each end. Trim to the measured gap. Transfer SMA, charge, switch and any Ethernet positions from the actual assembly. Remove all electronics before machining. No end-panel drilling pattern is supplied.
5. For cell service, disconnect power, free the antenna lead at the panel and withdraw the sled. Undo the four upper UPS screws and lift the board. Follow the [Waveshare instructions](https://www.waveshare.com/wiki/UPS_HAT_%28D%29) for polarity and startup. Fit the antenna before radio operation.
6. Bench-test first, with switch access. Before carrying the closed radio, check retention, temperature and Pi Wi-Fi reception through the aluminium case. A separate RF window or client connection may be needed.

## Sources and rebuild

The [Hammond drawing](https://www.hammfg.com/files/parts/pdf/1455N2201BK.pdf) controls the extrusion. The [Pi drawing](https://pip-assets.raspberrypi.com/categories/545-raspberry-pi-4-model-b/documents/RP-008341-DS-1-raspberry-pi-4-datasheet.pdf#page=8) and [UPS drawing](https://www.waveshare.com/img/devkit/accBoard/UPS-HAT-D/UPS-HAT-D-details-size.jpg) give 85 × 56 outlines with 58 × 49 mounting pitch. [Seeed](https://wiki.seeedstudio.com/WM1302_Pi_HAT/) specifies the HAT and 11 mm posts. The other heights and cable paths are design allowances or illustrations.

From this directory, Python 3.9+ rebuilds the parts and checks without third-party packages.

```sh
python3 source/build.py
python3 source/verify.py
python3 source/diagrams.py
```

[build.py](source/build.py) produces the sheet profiles, STL meshes, template and [scene dimensions](models/dims.json). [verify.py](source/verify.py) independently reads the DXFs and STLs and checks the bores, closed surfaces, volume and fit arithmetic. [assembly.scad](source/assembly.scad) is an optional OpenSCAD preview with an exploded view and a half-turn option.

The [3D views](source/scene.mjs) use the actual sled STL and the same Three.js library as the LoRa variants. The enclosure and purchased parts are simplified. In a full checkout, use Node 24 and Sharp 0.35 to rebuild the three annotated views and test the reference envelopes.

```sh
node source/check-scene.mjs
node source/render.mjs
```

Only the sled and gauge are parts to make. This is a fit study, with no physical or electrical sign-off.
