# Tracker · Hammond 1455J · revision C

[Build page](../../docs/builds/tracker.md) · [STLs and STEP](../../assets/files/tracker/) · [Interactive views](../../assets/mockups/tracker/)

This is the editable CAD behind the Tracker page. It revises the top plate from OpenWorks `17b0dbd`. The original LoRa models remain in place. The plate is a prototype. The TS.16.0111, SMA, RAK12501 and shield STLs represent purchased parts.

## Rebuild

Use Python 3.14 with build123d 0.13.0, trimesh 5.2.5, manifold3d 4.0.0, numpy and networkx. Run from this directory. The generator verifies the two RAK input hashes and the antenna export and writes the site assets into the checkout. Use a clean copy for a comparison.

```sh
mkdir -p inputs
curl -fL https://downloads.rakwireless.com/3D_File/WisBlock/3D_RAK12501.stp -o inputs/RAK12501.stp
curl -fL https://downloads.rakwireless.com/3D_File/WisBlock/3D_RAK4631.stp -o inputs/RAK4631.stp
# Place the supplier's TS.16.0111_Web.STEP (D06) in inputs first.
python build.py inputs/RAK12501.stp inputs/RAK4631.stp checks inputs/TS.16.0111_Web.STEP
python verify.py
```

The independent mesh checks use the repository's N jack, USB-C socket, cap, Hammond bezel and extrusion. The main plate contains one closed solid with seven through holes. STL and STEP volumes differ by 0.049%. The viewer reads the same STL facets and the generated colour ranges in `layout.json`. Keep them together.

For the clearance reports, point `PE_PLUGIN` and `PE_RUNTIME` at a prepared Physical Engineering installation. Use a fresh checks directory for each run.

```sh
(
  cd checks
  for pair in 'cap ts16 1' 'cap blade 1' 'cap_turn ts16 0.1' 'cap_turn blade 0.1' 'usb_nut ts16 0.5'
  do
    set -- $pair
    python3 "$PE_PLUGIN/scripts/engineering.py" assembly-fit "$1.step" "$2.step" "$1-$2" --min-mm "$3"
  done
)
python verify.py checks
```

## Interfaces in millimetres

The top face is Z = 0, with positive Z out of the box and X increasing to the right as seen from outside. All D-flats are on +Y. The plate STEP uses this orientation and the print STL turns 180° about X. The original 77.9 × 26.9 mm outline, R4 corners, four Ø3.7 holes at (±35.01, ±9.51) with Ø6 countersinks at 82°, N and USB print allowances come from LoRa. Tracker centres are X = −24, 0 and +26.5. The 3 mm panel allows 0.2 mm below the SMA drawing's maximum thickness.

- [Amphenol 336313-12, rev B](https://4donline.ihs.com/images/VipMasterIC/IC/AMPH/AMPH-S-A0001368113/AMPH-S-A0001368113-1.pdf?hkey=52A5661711E402568146F3353EA87419#page=1) defines the Ø6.50 × 6.00 D opening. The reference jack uses a simplified straight barrel. Confirm the nut, thread reach and shoulder on the purchased part.
- [Taoglas TS.16.0111](https://www.taoglas.com/datasheets/TS.16.0111.pdf) has a nominal Ø27.25 × 60 mm body. The supplied SolidWorks STEP contains 205 faces across 11 shells and no closed solids. The converter reads the file units, rotates +90° about X and moves the seal bottom to Z=0. The mesh includes the seal, label and SMA detail. Its total height is 60.75 mm and the measured maximum radius is 13.63 mm. Treat it as a surface reference. The model puts the seal 4.10 mm above the panel, aligning the nominal 7.65 mm jack tip with the dielectric 3.55 mm inside the reference. Check engagement and sealing physically. The seal may stand clear of the panel.
- The [RAK19007 drawing](https://images.docs.rakwireless.com/wisblock/rak19007/datasheet/mholes-rak19007-top.png) and [RAK12501 drawing](https://images.docs.rakwireless.com/wisblock/rak12501/datasheet/rak12501-board-dimensions.png) give J4 and J7 centres. Rotate the sensor 180° about Z and translate by (44.25, 23, 2.57292). J7 then reaches (39.25, 1.80) in the base frame. The asymmetric notch falls at X = 37.5 over M6. J4 pins 1 and 24 carry the UART per the [slot schematic](https://images.docs.rakwireless.com/wisblock/rak19007/datasheet/slots-schematic.png).
- The [RAK19007 STEP](https://downloads.rakwireless.com/3D_File/WisBlock/3D_RAK19007.stp) gives standoff top Z = 1.82108. No optional tall headers are fitted. The 23 mm module spans A and B. B's empty socket is only about 0.03 mm below the module in CAD. Confirm seating with actual boards. The [RAK12501 download](https://docs.rakwireless.com/product-categories/wisblock/rak12501/overview/) contains 47 solids with legacy RAK1910/MAX-7Q labels and 0.752 mm PCB thickness versus 1 mm in the drawing. Treat its shape as a reference. Check the populated height and coax plug before enclosure sign-off.
- The original RAK4631 mesh has a distorted shield. Tracker substitutes the can solid from the original RAK4631 STEP locally in the viewer. The stack, connectors and soldered parts are simplified. RAK's meshes include mating contacts and are unsuitable for a global collision test.

## Nominal checks

The old +24 mm centre gives a 4.32 mm³ overlap between the cap envelope and the new antenna's conservative full-turn cylinder. Moving the SMA centre to +26.50 mm leaves the following nominal gaps. The TS.16 cylinder uses radius 13.64 and spans Z=4.10 to 64.85. The blade envelope uses radius 11.4. The cap body uses 10.6 and the rotating tab 11.85. The tab, cap and nut are checked separately.

| Pair | Screen minimum | Rev C gap |
| --- | ---: | ---: |
| Cap body to blade | 1 | 2.00 |
| Cap body to TS.16 | 1 | 2.26 |
| Turning tab to blade | 0.10 | 0.75 |
| Turning tab to TS.16 | 0.10 | 1.01 |
| USB nut to TS.16 | 0.50 | 1.61 |

These limits exclude tolerances, flex, finger space and tool access. The antenna overhangs the long and short edges of the printed plate. Install the four case screws before fitting the antennas. Test the actual cap and USB plug with both antennas fitted. Confirm cable retention, battery clearance, reception, isolation, antenna loading and enclosure sealing on a physical unit.

The [RAK circuit](https://images.docs.rakwireless.com/wisblock/rak12501/datasheet/rak12501-schematic.png) has 10 Ω between the antenna supply and L1. At the TS.16's stated 12 mA at 3 V, a 3.3 V rail gives about 3.18 V before other losses. This lies within 1.8–5.5 V. Use a DC-continuous lead and measure under load.

## Top plate drawing

The [Rev C spec](../../assets/drawings/top-plates/OW-1455J-201.pdf) includes a 1:1 outline. Use the [shared drawing template](../../_templates/top-plates/README.md#rebuild) to rebuild and check the plate sheets.

## Illustrated assembly and cable checks

[The viewer](../../assets/mockups/tracker/) shares geometry between the radio and eight assembly steps. The PCB mapping is (15 − y, 2.062 + z, −59.4 − x). The plate is at the positive end. In the seated view, the blue lead runs from N to the LoRa U.FL and the violet lead runs from SMA to J8. The 6 × 0.25 mm strip has two rounded returns, nominal radius 1.17 mm. The assumed free length follows the LoRa model. Check the actual CAZN bend specification. Keep the two-pin battery link disconnected until both antennas are on.

With Playwright, Chromium, SciPy, rtree and ReportLab installed, serve the repository root with `python3 -m http.server 8416 --bind 127.0.0.1`. From the root in another terminal run

```sh
node variants/tracker/render.cjs /tmp/tracker-routes.json
python variants/tracker/verify_routes.py /tmp/tracker-routes.json
python variants/tracker/guide.py
```

The browser samples the centreline of each tube and the ribbon edges. The test screens the seated layout against the sled, housing, boards and other leads. The smallest sampled gaps to the sled and shell are 0.48 and 0.61 mm. This is a sample-based check with assumed diameters. It excludes connector internals, fasteners, adhesive, strain relief, threading during insertion, cable stiffness and motion. The exploded views separate parts for illustration. Their cable lengths can vary.

| Modelled path | Seated length | Endpoints |
| --- | ---: | --- |
| LoRa coax | 98.80 | N crimp to core |
| GNSS coax | 147.16 | SMA crimp to J8 |
| CAZN free ribbon | 77.95 | Socket stiffener to plug stiffener |

Connector bodies, wire colours, cell, Bluetooth patch, fasteners and power plugs are illustrative. Verify the cable supplier's length datums, plug indexing, extension polarity and real bend limits before ordering. Nominal routes are not cut lengths.
