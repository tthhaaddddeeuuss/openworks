# Tracker variant with N and SMA flange jacks on the top plate

This [Tracker](../../docs/builds/tracker.md) top plate fits the [Hammond 1455J1201BK](https://www.hammfg.com/part/1455j1201bk). From outside, the **QAXIAL N-SMA46-01** N jack for LoRa is on the left and the **Telegärtner 100024791** SMA jack for GNSS is on the right. The Grayhill rotary sits **22.5 mm from each jack**. It replaces the top USB-C port on Tracker Rev C. For USB-C on the bottom, see the [CAZN](../lora-bottom-cazn-hex/) and [Amphenol](../lora-bottom-usbc/) plates.

**Status** · Fit study. The 3 mm plate clears the stock bezel, extrusion and controls in the nominal model. Check a trial print with the actual adapters before use.

![Tracker top plate with N jack, rotary and SMA jack, with a straight-on inset](images/01-outside.png)

## Pictures

| View | What it shows |
|---|---|
| [Outside](images/01-outside.png) | Both flanges, the knob and the original corner screws |
| [Inside](images/02-inside.png) | Rear shoulders, nut orientation and the switch with the box hidden |
| [Parts](images/03-parts.png) | The two jacks, N-side washers, screws and nuts in assembly order |

## How it fits

The **QAXIAL** has a 25 mm square flange with the O-ring on the SMA side. Mount it **from outside** so the O-ring bears on the flat plate. Only the rear shoulder passes through the Ø12.5 mm opening. The [datasheet](https://www.rf-microwave.com/resources/products_attachments/67587382cf496.pdf) gives no IP rating. Seal compression and water resistance are untested.

The [Telegärtner 100024200](https://www.telegaertner.com/fileadmin/pdms_files/J01027b0008kp.pdf) has the O-ring on the N side and needs a [rear mount](https://www.telegaertner.com/fileadmin/pdms_files/Z0053RP.pdf). Its 25.4 mm square flange exceeds the 24 mm clear height inside the box. The [Amphenol 242163](https://www.amphenolrf.com/assets/file/4065787427), [Centric RF C3643](https://www.centricrf.com/content/pdf/C3643.pdf), [Radiall R191381000](https://radiall-files.s3.amazonaws.com/tds/coaxialconnectors/R191381000_06-12-16D.pdf) and [HUBER+SUHNER 22543458](https://www.hubersuhner.com/en/shop/product/connectors-adapters/coaxial-adapters/22543458/coaxial-adapter-n-sma-50-ohm-panel-jack-jack-female-female-flange-mount) also have 25.4 mm flanges.

The rotary is 4.85 mm right of centre to clear the case screw channels and keep the jacks equally spaced. These gaps assume centred screws and the nut orientation below.

| Nominal gap | N side | SMA side |
|---|---:|---:|
| Closest nut to extrusion | 0.40 mm | 0.41 mm |
| Closest nut to bezel | 0.47 mm | 0.57 mm |
| Flange to corner screw head | 1.96 mm | 1.31 mm |
| Rotating knob to adapter | 0.57 mm | 6.79 mm |

The check covers the top plate and its hardware. It excludes antennas, cables and the sled. The N model uses the QAXIAL drawing. The rear taper and corner chamfers are approximate and the fit check omits the O-ring.

## Parts to buy

| Part | Qty | Note |
|---|---:|---|
| [Printed plate](files/hammond1455J_endplate_top_N-PWR-SMA.stl) | 1 | Black ASA or PETG |
| [QAXIAL N-SMA46-01](https://www.rf-microwave.com/en/qaxial/n-sma46-01/4-holes-flange-n-female-to-sma-female-coaxial-adapter/ada-50f/) | 1 | N female outside, SMA female inside |
| [Telegärtner 100024791](https://www.telegaertner.com/en/product/online-catalogue-coax/sma/sma-panel-adaptor/sma-panel-adaptor-f-f-100024791) | 1 | J01154A0011 · SMA female on both sides, short end out |
| M2.5 × 10 socket head screws | 4 | N flange · Ø4.5 × 2.5 mm heads |
| M2.5 × 8 socket head screws | 4 | SMA flange · Ø4.5 × 2.5 mm heads |
| M2.5 hex nuts | 8 | 5 mm across flats, 2 mm thick |
| Round washers | 4 | N flange · Ø6 mm, Ø2.7 mm bore, 0.5 mm thick |

Use the Grayhill 56SD36-01-2-AJN switch and Kilo DDS-50-4-6 knob from the [LoRa build](../../docs/builds/lora.md). Keep Tracker’s four #6 × 1/2″ countersunk case screws.

## The plate

Use **drawing 114, index 02**. The holes have moved since index 01. The outline stays **77.9 × 26.9 × 3 mm** with R4 corners. Coordinates are in mm from the plate centre, looking at the outside face. All three openings lie on Y = 0.

| Position | X | Centre hole | Other cuts |
|---|---:|---:|---|
| N | −17.65 | Ø12.50 | 4 × Ø3.60 on an 18.20 square |
| Rotary | +4.85 | Ø6.60 | Ø14.50 rear pocket, 1.00 deep |
| SMA | +27.35 | Ø6.50 | 4 × Ø2.70 on an 8.60 square |

Print the [STL](files/hammond1455J_endplate_top_N-PWR-SMA.stl) outside face down at 0.2 mm layers with five walls or solid infill. Keep the four countersinks clear.

## Assembly

1. **Try the empty plate** on the bezel and box. Check that the four corner screws start easily. Remove the plate to fit the hardware.
2. **Fit the N jack from outside.** Pass the SMA end through the plate and check that the O-ring sits evenly against it. Put a round washer under each 10 mm screw head. Centre the screws in the oversized holes. Hold a flat of each nut parallel to the long edge of the plate as you tighten.
3. **Fit the SMA jack from outside** with the longer threaded end through the plate. Use four 8 mm screws without washers. Turn one flat of each nut towards the barrel.
4. **Seat the rotary** from inside in the 1 mm recess. Secure the switch, align the knob with O and check that the skirt clears the N flange throughout its travel.
5. **Trial-fit the assembly** on the bezel and extrusion. Check the outer nuts on both sides. If the plate rocks or a nut touches, recentre the hardware before tightening the case screws.

## Files

| Part | Specs | Files |
|---|---|---|
| Top plate | [A3 drawing 114](../../assets/drawings/top-plates/OW-1455J-114.pdf) | [STL](files/hammond1455J_endplate_top_N-PWR-SMA.stl) · [STEP](files/hammond1455J_endplate_top_N-PWR-SMA.step) |
| N adapter | [QAXIAL drawing and cutout](https://www.rf-microwave.com/resources/products_attachments/67587382cf496.pdf) | [Approximate fit model](models/N.stl) |
| SMA adapter | [Telegärtner drawing](https://www.telegaertner.com/fileadmin/pdms_files/J01154A0011KP.pdf) · [Z029 cutout](https://www.telegaertner.com/fileadmin/pdms_files/Z0029RP.pdf) | [J01154A0011.STEP](https://www.telegaertner.com/fileadmin/pdms_files/J01154A0011.STEP) |

The [reference meshes](models/) are for the three views. Print only the plate in [files/](files/).

## Making the files again

Run from the repository root. Download J01154A0011.STEP above into a separate directory for the fit check. The plate generator runs independently.

```bash
python3 -m pip install cadquery==2.7.0 trimesh==5.2.6 manifold3d==4.0.0 numpy networkx rtree shapely
python3 variants/tracker-top-n-sma-flange/source/plate.py
python3 -B variants/tracker-top-n-sma-flange/source/check.py /path/to/adapter-files
```

For the pictures, serve the repository root with `python3 -m http.server 8771`. In another terminal run `node variants/tracker-top-n-sma-flange/source/render.cjs` with Playwright and Chromium installed. Set `CHROME` to the browser path if needed. The [scene](source/scene.html) uses the same three.js library, Hammond enclosure and control models as the other variants.
