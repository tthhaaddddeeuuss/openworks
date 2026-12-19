# Tracker · Hammond 1455J · revision B

[Build page](../../docs/builds/tracker.md) · [STLs and STEP](../../assets/files/tracker/) · [Interactive views](../../assets/mockups/tracker/)

This is the editable CAD behind the Tracker page. It revises the top plate from OpenWorks `506756b`. The original LoRa models remain in place. The plate is a prototype. The Q23, SMA, RAK12501 and shield STLs represent purchased parts.

## Rebuild

Use Python 3.14 with build123d 0.13.0, trimesh 5.2.5, manifold3d 4.0.0, numpy and networkx. Run from this directory. The generator verifies the two RAK input hashes and writes the site assets into the checkout. Use a clean copy for a comparison.

```sh
mkdir -p inputs
curl -fL https://downloads.rakwireless.com/3D_File/WisBlock/3D_RAK12501.stp -o inputs/RAK12501.stp
curl -fL https://downloads.rakwireless.com/3D_File/WisBlock/3D_RAK4631.stp -o inputs/RAK4631.stp
python build.py inputs/RAK12501.stp inputs/RAK4631.stp checks
python verify.py
```

The independent mesh checks use the repository's N jack, USB-C socket, cap, Hammond bezel and extrusion. The main plate contains one closed solid with seven through holes. STL and STEP volumes differ by 0.049%. The viewer reads the same STL facets and the generated colour ranges in `layout.json`. Keep them together.

For the clearance reports, point `PE_PLUGIN` and `PE_RUNTIME` at a prepared Physical Engineering installation. Use a fresh checks directory for each run.

```sh
(
  cd checks
  for pair in 'cap q23 1' 'cap blade 1' 'cap_turn q23 0.1' 'cap_turn blade 0.1' 'usb_nut q23 0.5' 'sma q23 0.01'
  do
    set -- $pair
    python3 "$PE_PLUGIN/scripts/engineering.py" assembly-fit "$1.step" "$2.step" "$1-$2" --min-mm "$3"
  done
)
python verify.py checks
```

## Interfaces in millimetres

The top face is Z = 0, with positive Z out of the box and X increasing to the right as seen from outside. All D-flats are on +Y. The plate STEP uses this orientation and the print STL turns 180° about X. The original 77.9 × 26.9 mm outline, R4 corners, four Ø3.7 holes at (±35.01, ±9.51) with Ø6 countersinks at 82°, N and USB print allowances come from LoRa. Tracker centres are X = −24, 0 and +24. The 3 mm panel allows 0.2 mm below the SMA drawing's maximum thickness.

- [Amphenol 336313-12, rev B](https://4donline.ihs.com/images/VipMasterIC/IC/AMPH/AMPH-S-A0001368113/AMPH-S-A0001368113-1.pdf?hkey=52A5661711E402568146F3353EA87419#page=1) defines the Ø6.50 × 6.00 D opening. The reference jack uses a simplified straight barrel. Confirm the nut, thread reach and shoulder on the purchased part.
- [Waveshare Q23](https://www.waveshare.com/gnss-helical-antenna.htm?sku=35087) and its [outline](https://www.waveshare.com/img/devkit/accessories/Q25-GNSS-Helical-Antenna/Q25-GNSS-Helical-Antenna-details-size-3.jpg) define Ø23 × 56, Ø13 and Ø10. The seat height of 2.6, edge rounds, pin length and recess depths are estimates. The internal helix is omitted.
- The [RAK19007 drawing](https://images.docs.rakwireless.com/wisblock/rak19007/datasheet/mholes-rak19007-top.png) and [RAK12501 drawing](https://images.docs.rakwireless.com/wisblock/rak12501/datasheet/rak12501-board-dimensions.png) give J4 and J7 centres. Rotate the sensor 180° about Z and translate by (44.25, 23, 2.57292). J7 then reaches (39.25, 1.80) in the base frame. The asymmetric notch falls at X = 37.5 over M6. J4 pins 1 and 24 carry the UART per the [slot schematic](https://images.docs.rakwireless.com/wisblock/rak19007/datasheet/slots-schematic.png).
- The [RAK19007 STEP](https://downloads.rakwireless.com/3D_File/WisBlock/3D_RAK19007.stp) gives standoff top Z = 1.82108. No optional tall headers are fitted. The 23 mm module spans A and B. B's empty socket is only about 0.03 mm below the module in CAD. Confirm seating with actual boards. The [RAK12501 download](https://docs.rakwireless.com/product-categories/wisblock/rak12501/overview/) contains 47 solids with legacy RAK1910/MAX-7Q labels and 0.752 mm PCB thickness versus 1 mm in the drawing. Treat its shape as a reference. Check the populated height and coax plug before enclosure sign-off.
- The original RAK4631 mesh has a distorted shield. Tracker substitutes the can solid from the original RAK4631 STEP locally in the viewer. The stack, connectors and soldered parts are simplified. RAK's meshes include mating contacts and are unsuitable for a global collision test.

## Nominal checks

These are design screening limits for this model. They exclude tolerance stack, finger and tool access, flexible parts and RF performance. Revision A at 23.5 pitch left 0.15 mm to the rotating tab on the Q23 side. Its estimated SMA pin also overlapped the solid barrel by 1.24 mm³. Revision B uses 24 pitch and a recessed pin. The estimated connector internals cannot establish electrical contact or thread engagement.

| Pair | Minimum | Revision B gap |
| --- | ---: | ---: |
| Cap body to blade | 1 | 2.00 |
| Cap body to Q23 | 1 | 1.90 |
| Turning tab to blade | 0.10 | 0.75 |
| Turning tab to Q23 | 0.10 | 0.65 |
| USB nut to Q23 | 0.50 | 1.25 |
| Simplified SMA barrel to Q23 recess | 0.01 | 0.035 |

The swept tab uses radius 11.85 against the 11.4 blade envelope and the Q23 solid. The flexible tether points over the long edge. Test the actual cap, cable plug and both antennas together. Verify the cable bends, battery lead, BLE reception, antenna isolation and case sealing on a physical unit.

The [RAK circuit](https://images.docs.rakwireless.com/wisblock/rak12501/datasheet/rak12501-schematic.png) has 10 Ω between the antenna supply and L1. At 13 mA the nominal feed is 3.17 V before cable loss, below the Q23 minimum. The [proposed bias circuit](../../assets/images/tracker/gnss-feed.svg) still needs a regulated supply, DC isolation, board layout and bench validation. The mechanical model omits that board, leads, BLE patch and some fasteners.
