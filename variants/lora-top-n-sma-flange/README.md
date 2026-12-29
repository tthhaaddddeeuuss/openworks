# LoRa variant with N and SMA flange jacks on the top plate

A variant of the [LoRa build](../../docs/builds/lora.md) for a [Hammond 1455J1201BK](https://www.hammfg.com/part/1455j1201bk). Seen from outside, the **Telegärtner 100024200** N jack is on the left, the Grayhill rotary is in the middle and the **Telegärtner 100024791** SMA jack is on the right. The centres are **22 mm apart** from N to rotary and from rotary to SMA.

**Status** · Fit study. The 3 mm plate passes the nominal CAD checks against the box, bezel and controls. A trial print and physical fit check are still needed.

![N jack, rotary and SMA jack on the Hammond top plate, with a straight-on inset](images/01-outside.png)

## Pictures

| View | What it shows |
|---|---|
| [Outside](images/01-outside.png) | Both flanges on the face of the plate, the knob and the original corner screws |
| [Inside](images/02-inside.png) | Rear shoulders, nut orientation and the switch with the box hidden |
| [Parts](images/03-parts.png) | The two jacks, N-side washers, screws and nuts in assembly order |

## How it fits

The N flange is 25.4 mm square. The extrusion has 24 mm of clear height, so the flange sits **outside** the plate. Only the 12 mm rear shoulder passes through the plastic. The custom opening on [drawing 114](../../assets/drawings/top-plates/OW-1455J-114.pdf) follows that shoulder and the adapter’s own mounting holes. Telegärtner’s [Z053 cutout](https://www.telegaertner.com/fileadmin/pdms_files/Z0053RP.pdf) is for mounting the flange from behind.

**The N seal faces out.** It cannot seal the joint against the plate in this orientation. The four washers keep the screw heads clear of the raised seal. Treat this as an unsealed assembly.

The lower-left screw channel limits how far left the N jack can sit. At X −18.5 mm the outer nut hits it. At X −17.5 mm it clears. The rotary and its O and I marks move 4.5 mm right of the case centre to keep the knob halfway between the jacks. The SMA jack takes the top USB-C position. See the [CAZN](../lora-bottom-cazn-hex/) and [Amphenol](../lora-bottom-usbc/) bottom plates for USB-C options.

| Nominal gap in the CAD assembly | N side | SMA side |
|---|---:|---:|
| Closest nut to extrusion | 0.375 mm | 0.468 mm |
| Closest nut to bezel | 0.44 mm | 1.17 mm |
| Flange to corner screw head | 1.91 mm | 1.86 mm |
| Rotating knob envelope to adapter | 0.60 mm | 6.30 mm |

The figures assume the nut orientation below. The check covers the top plate and its mounting hardware. It excludes antennas, cables and the sled.

## Parts to buy

| Part | Qty | Note |
|---|---:|---|
| [Printed plate](files/hammond1455J_endplate_top_N-PWR-SMA.stl) | 1 | Black ASA or PETG |
| [Telegärtner 100024200](https://www.telegaertner.com/en/product/online-catalogue-coax/inter-series-adaptors/n-to-sma/n-to-sma-f-f-panel-100024200) | 1 | J01027B0008 · N female outside, SMA female inside |
| [Telegärtner 100024791](https://www.telegaertner.com/en/product/online-catalogue-coax/sma/sma-panel-adaptor/sma-panel-adaptor-f-f-100024791) | 1 | J01154A0011 · SMA female on both sides, short end out |
| M2.5 × 8 socket head screws | 8 | Ø4.5 × 2.5 mm heads, four per flange |
| M2.5 hex nuts | 8 | 5 mm across flats, 2 mm thick |
| Flat washers for the N jack | 4 | Ø6 mm, Ø2.7 mm bore, 0.8 mm thick. File one flat as described below. |

Reuse the Grayhill 56SD36-01-2-AJN switch, Kilo DDS-50-4-6 knob, bezel and four #6 × 1/2″ countersunk case screws from the main build.

## The plate

The main build’s outline, thickness and corner seats stay the same. The plate measures **77.9 × 26.9 × 3 mm** with R4 corners. Coordinates below are in mm from the plate centre, looking at the outside face. All three openings lie on Y = 0.

| Position | X | Centre hole | Other cuts |
|---|---:|---:|---|
| N | −17.50 | Ø12.50 | 4 × Ø2.90 on an 18.25 square |
| Rotary | +4.50 | Ø6.60 | Ø14.50 rear pocket, 1.00 deep |
| SMA | +26.50 | Ø6.50 | 4 × Ø2.70 on an 8.60 square |

Print the [STL](files/hammond1455J_endplate_top_N-PWR-SMA.stl) outside face down, at 0.2 mm layers with five walls or solid infill. Keep the four countersinks clear.

## Assembly

1. **Try the empty plate** on the bezel and box. Check that the four corner screws start easily. Remove the plate to fit the hardware.
2. **Prepare the N washers.** File a flat on each washer 1.70 mm from the hole centre. This leaves 0.35 mm of metal between the flat and the bore. Deburr the edge. The flat faces the jack and clears the Ø22 mm seal by about 0.20 mm.
3. **Fit the N jack from outside.** Put a washer under each screw head. Hold one flat of each nut parallel to the long edge of the plate as you tighten. Check that all four screws engage the full nut and that the washers clear the seal.
4. **Fit the SMA jack from outside** with the longer threaded end through the plate. Use four screws without washers. Turn one flat of each nut towards the barrel.
5. **Seat the rotary** from inside in the 1 mm recess. Secure the switch, align the knob with O and check its full travel. The model puts the skirt 2.6 mm above the plate, just 0.6 mm above the N flange.
6. **Trial-fit the assembly** on the bezel and extrusion. Check the lower-left N nut and both outer SMA nuts before tightening the case screws. If the plate rocks or a nut touches, correct the fit before tightening.

## Files

| Part | Specs | Files |
|---|---|---|
| Top plate | [A3 drawing 114](../../assets/drawings/top-plates/OW-1455J-114.pdf) | [STL](files/hammond1455J_endplate_top_N-PWR-SMA.stl) · [STEP](files/hammond1455J_endplate_top_N-PWR-SMA.step) |
| N adapter | [Telegärtner drawing](https://www.telegaertner.com/fileadmin/pdms_files/J01027b0008kp.pdf) | [J01027B0008.STEP](https://www.telegaertner.com/fileadmin/pdms_files/J01027B0008.STEP) |
| SMA adapter | [Telegärtner drawing](https://www.telegaertner.com/fileadmin/pdms_files/J01154A0011KP.pdf) · [Z029 cutout](https://www.telegaertner.com/fileadmin/pdms_files/Z0029RP.pdf) | [J01154A0011.STEP](https://www.telegaertner.com/fileadmin/pdms_files/J01154A0011.STEP) |

The [reference meshes](models/) are for the three views. Print only the plate in [files/](files/).

## Making the files again

Run from the repository root. Download the two original adapter STEP files above into a separate directory for the fit check. The plate generator runs independently.

```bash
python3 -m pip install cadquery==2.7.0 trimesh==5.2.6 manifold3d==4.0.0 numpy networkx rtree shapely
python3 variants/lora-top-n-sma-flange/source/plate.py
python3 -B variants/lora-top-n-sma-flange/source/check.py /path/to/adapter-files
```

For the pictures, serve the repository root with `python3 -m http.server 8771`. In another terminal run `node variants/lora-top-n-sma-flange/source/render.cjs` with Playwright and Chromium installed. Set `CHROME` to the browser path if needed. The [scene](source/scene.html) uses the same three.js library, Hammond enclosure and control models as the other variants.
