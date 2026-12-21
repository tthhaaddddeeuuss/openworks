# HaLow vertical sled · Hammond 1455K

The [HaLow build](../../docs/builds/halow.md) keeps its Pi 4, Seeed WM1302 HAT, Delock adapter and Gateworks GW16167 together at the antenna end. The Waveshare UPS HAT (D) sits below them, with both 21700 cells low in the radio. Slide the whole assembly out through the bottom for service.

**Rev A is a mechanical prototype.** It uses a custom **230 mm** length of the 78 × 43 mm K profile. The two PCBs alone need 170 mm. The [stock 1455K1601BK](https://www.hammfg.com/part/1455K1601BK) is 160 mm long. Confirm the extrusion and try the gauge before ordering a production cut. Neither the hardware nor USB power has been bench-tested.

![Dimensioned arrangement of the frame, recessed battery tray, Pi and UPS, with a side view](images/layout.svg)

## Start with the gauge

1. Print the [A4 template](files/template.svg) at actual size. Both scale lines must measure 50 mm. Lay the unpowered boards over their patterns and confirm which end has the 23.5 mm hole setback. The top of the drawing faces the antenna.
2. Make the gauge and foot from the same material as the sled. Fasten the foot underneath with two 5 mm spacers and two of the bridge screws and nuts below. Its left edge sits 6 mm in from the left rail. The pair represents a cross-section at the tray supports.
3. Slide it through a sample K extrusion. Check both ends, screw bosses, burrs, side play, grounding hazards and the complete insertion path. Measure from the inner rear wall to the **back face of the frame**. Target 8.0 mm including play, within 7.8–8.2 mm. This is a design target. The Hammond drawing does not guarantee that datum for the slot you pick.
4. If the measured distance is `S`, choose a drop spacer of `S − 3.0 mm` to hold the tray front 3 mm from the rear wall. Recheck the Pi height separately. If no groove works, specify the guide position with the custom extrusion or revise the supports before cutting. Never force the sled past a rib.

## Files to make

Use bare, insulating G10 or unclad FR-4. The DXFs are 1 unit per mm with closed outlines and true arcs. The STLs include the countersinks and face rear-down for a fit print. A printed fit sample needs its own checks for stiffness, heat and creep before field use.

| Part | Quantity and stock | CNC profile | Fit print |
| --- | --- | --- | --- |
| Frame | 1 × 74 × 228 × 1.6 mm | [DXF](files/frame.dxf) | [STL](files/frame.stl) |
| Battery tray | 1 × 56 × 115 × 2 mm | [DXF](files/tray.dxf) | [STL](files/tray.stl) |
| Slot gauge | 1 × 74 × 20 × 1.6 mm | [DXF](files/gauge.dxf) | [STL](files/gauge.stl) |
| Gauge foot | 1 × 56 × 20 × 2 mm | [DXF](files/gauge-foot.dxf) | [STL](files/gauge-foot.stl) |

**Second operation for the tray and gauge foot only.** Countersink every Ø2.9 hole **from the back** to Ø5.2 × 90°. The DXFs show only the through cuts. The heads must sit flush or slightly below flush. Check the actual screw head before machining. Leave the frame and slot gauge flat. Deburr both faces and keep the guide edges straight.

Viewed from the component side, X increases right and Y toward the antenna. The frame origin is its lower left. Each DXF uses its own lower left.

| Feature | Frame coordinates in mm |
| --- | --- |
| Tray | Lower left (6, 1). The four supports sit at X 15 and 53, Y 7 and 110 |
| Through window | Lower left (5, 13), 58 × 91, R2.5. The holder passes through the frame |
| UPS | PCB lower left (6, 16). Holes at X 9.5 and 58.5, Y 19.5 and 77.5 on the **tray** |
| Pi | PCB lower left (6, 121). Holes at X 9.5 and 58.5, Y 124.5 and 182.5 on the **frame** |
| Tie pairs | Ø3.2 at X 60/67 on Y 112 and X 8/15 and 51/58 on Y 219. Keep ties clear of plugs |

## Hardware for one node

Keep the radio parts and matching cells from the main build. The tray replaces the UPS acrylic base. Remove the Pi-to-UPS mounting posts. All fasteners below are M2.5. Check thread lengths, hole clearance and the supplier's installed dimensions before tightening.

| Qty | Hardware | Where it goes |
| ---: | --- | --- |
| 4 each | 5 mm through spacers, 90° flat-head × 12 screws, nuts | Tray rear through spacers to frame front. Reuse two sets after the gauge test |
| 4 each | 24 mm female–female posts, 90° flat-head × 6 screws, low pan-head × 5 screws | Tray rear to post, then UPS to post. Use round posts no larger than Ø4.5 along the cell holder |
| 4 each | 4 mm insulating through spacers, low pan-head × 10 screws | Frame rear through spacer and Pi into the HAT posts |
| 4 each | Seeed 11 mm female–female posts and matching upper screws | Between Pi and WM1302. Check both screws engage without bottoming |
| 1 each | Short low-profile USB-A to USB-C power lead and separate USB data lead | Size using the plug limits below. Verify current rating with the selected cable |
| As fitted | Thin insulating covers, slim ties, end stops and shims | Cover unused pogo pins, restrain leads and limit sliding without loading the PCBs |

## Assembly and wiring

1. With the UPS switched **off** and cells removed, dry-fit the four battery posts to the tray. Check the holder and two inert cell gauges between posts. Join the empty tray to the frame with the four 5 mm spacers. The tray sits behind the opening. The long posts rise through it.
2. Install the microSD and mount the Pi on the 4 mm spacers, Ethernet and USB-A toward the top, power USB-C on the right. Fit the radio, adapter and WM1302 as in the main build. Keep the 40-pin header seated. Use the right-angle MMCX pigtail to the top SMA and give the coax enough slack for removal.
3. Fit the UPS cells-side down over the window, with the electronics facing you. Leave its pogo tips unloaded and individually insulated, including during insertion. If its output needs to face the other way, rotate **the tray and UPS together** 180° in plane about (34, 58.5). The bridge pattern is symmetric. Recheck the port side, lead length and switch access.
4. Run **UPS 5 V USB-A OUT → Pi USB-C power**. Keep **Pi USB-A → WM1302 USB-C data** connected separately. **UPS USB-C is the charging input**. The USB power lead provides no pogo I²C telemetry. Do not feed the Pi from a second supply.
5. Dry-slide the populated sled with dummy cells and both leads attached. Check for rub marks and pinched cables over the whole stroke. Fit insulating stops against the frame ends to take up the measured axial gap, nominally 1 mm each end. Secure them to the caps away from the leads. Remove the sled before any enclosure machining.
6. For cell service, switch off, disconnect charging and withdraw the sled. Remove the four upper UPS screws and lift the board to access its holders. Follow the [Waveshare instructions](https://www.waveshare.com/wiki/UPS_HAT_%28D%29) for matched cells, polarity and startup. Fit the antenna before radio operation.

This revision leaves the end plates to the builder. Transfer the actual SMA, charging, switch and any Ethernet positions after fitting the leads. Allow for the bezel, internal nuts and service loops. Until access is provided, operate the switch and charge on the bench with the sled withdrawn. Test the Pi access point with both caps fitted. The aluminium may require an RF window or a different client link.

## Fit limits and open tests

The [Hammond section](https://www.hammfg.com/files/parts/pdf/1455K1601.pdf) gives a 75 ± 0.51 mm span and 40.02 ± 0.38 mm internal depth. A flat installation would put the UPS front at 44.7 mm. Dropping its floor behind the window puts that front at 38.1 mm, with the Pi assembly at 38.3 mm. These are design envelopes, including hardware. Measure them with the actual plugs, insulators and coax installed.

| Measure before closing | Rev A acceptance assumptions | Calculated margin |
| --- | --- | ---: |
| Slide | Frame width 74 ± 0.1, length 228 ± 0.2, body length 230 ± 0.5. Guide lips 2.5 deep, slots at least 1.9 high | 0.39 total width clearance, 0.89 minimum lip engagement |
| Tray | All sheet and spacer thicknesses ±0.1. Rear heads flush. Check flatness under load | 0.60 rear clearance |
| Pi | At most 24.7 from PCB underside to highest point of fitted assembly | 0.94 front clearance |
| UPS | At most 11.1 from cell-side PCB face to highest point including free pins and covers | 1.14 front clearance |
| Cell holder | Centred width up to 44, projection up to 23.3 from PCB. Check posts and cell wrappers individually | 0.25 per side to posts, 0.60 to floor |
| Side plugs | Allow 0.3 lateral placement error. Complete projections from PCB edge ≤8 right and ≤2 left, including socket and bend | 1.10 to right rib, 1.20 to left |
| End plugs | ≤20 past Pi top edge, ≤14 past either UPS end. Budget 0.5 to each frame end and 0.6 relative placement | 1.50 to frame ends, 5.40 between boards |

All figures in mm. The plug limits are **space available**, not claims about a particular cable. Use a short right-angle lead and check its bend radius and strain relief. A larger plug may need a custom side opening or a different profile. Check screw channels separately, especially under the tray. The constant-section calculation excludes end fittings, manufacturing bow, shock, wire motion and local protrusions. Do not machine the case from the illustration.

**Power is conditional.** [Waveshare](https://www.waveshare.com/ups-hat-d.htm) lists a 5 V USB output and up to 2.5 A for the D board. That does not establish a continuous 2.5 A at this plug. The [Pi 4 brief](https://pip-assets.raspberrypi.com/categories/545-raspberry-pi-4-model-b/documents/RP-008344-DS-7-raspberry-pi-4-product-brief.pdf) specifies 3 A and allows a good 2.5 A supply with downstream USB loads below 500 mA total. Verify the USB load and available current. Check voltage at the Pi during boot, sustained radio traffic, charge transitions and low battery. Stop on undervoltage, resets, excessive heating or any contact with metal. Verify cell retention, cable pull, cooling and Wi-Fi with the enclosure closed before carrying it.

## Sources and rebuild

The [Pi drawing](https://pip-assets.raspberrypi.com/categories/545-raspberry-pi-4-model-b/documents/RP-008341-DS-1-raspberry-pi-4-datasheet.pdf#page=8) and [Waveshare drawing](https://www.waveshare.com/img/devkit/accBoard/UPS-HAT-D/UPS-HAT-D-details-size.jpg) give 85 × 56 outlines with 58 × 49 mounting pitch. [Seeed](https://www.seeedstudio.com/WM1302-Pi-Hat-p-4897.html) gives a 65 × 56 HAT and 11 mm posts. The custom body length, rail position, offsets, battery posts and populated envelopes are design choices for this variant.

Run from this directory with Python 3.9+ and the standard library.

```sh
python3 source/build.py
python3 source/overview.py
python3 source/verify.py
```

[build.py](source/build.py) and [mesh.py](source/mesh.py) generate the parts and paper template. [verify.py](source/verify.py) independently reads the DXFs and STLs and checks the Rev A dimensions, holes, closed mesh, orientation, volume and fit arithmetic. See the [saved results](checks.txt). [overview.py](source/overview.py) produces the drawing. Open [assembly.scad](source/assembly.scad) with the adjacent files folder intact for an optional OpenSCAD view. Adjust `exploded` or `case_walls` in preview. The plates use the actual meshes. The components and walls are illustrations. Revisit the fixed drawing, assembly and test dimensions if you change the design.

This folder stays outside the published site.
