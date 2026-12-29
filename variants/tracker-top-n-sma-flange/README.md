# Tracker variant with N and SMA flange jacks on the top plate

Both jacks mount **from the front** of the [Tracker](../../docs/builds/tracker.md) plate. The **IMS 198.62.2218.095** N jack on the left serves LoRa. The **Amphenol SV Microwave M55339/28-30002** SMA adapter on the right serves GNSS. The Grayhill rotary sits midway between them, **23.75 mm from each jack**.

The rotary replaces the top USB-C socket. For bottom USB-C, see the [CAZN](../lora-bottom-cazn-hex/) and [Amphenol](../lora-bottom-usbc/) plates. To keep the top USB-C socket and N bulkhead, use the [rear SMA variant](../tracker-top-sma-flange/).

**Status** · Fit study for the [Hammond 1455J1201BK](https://www.hammfg.com/part/1455j1201bk). Check a trial print with the actual parts.

![Two front-mounted jacks with the rotary between them and a straight-on inset](images/01-outside.png)

## Pictures

| View | What it shows |
|---|---|
| [Outside](images/01-outside.png) | Both flanges, the knob and the original corner screws |
| [Inside](images/02-inside.png) | The N solder pin and tag, switch, SMA socket and nuts |
| [Parts](images/03-parts.png) | The jacks, N gasket, solder tag and fasteners in assembly order |

## How it fits

The rotary sits 2.75 mm right of centre. This keeps both antenna centres equally spaced around the knob and leaves room for the nuts inside the stock bezel.

| Nominal clearance | LoRa N | GNSS SMA |
|---|---:|---:|
| Closest nut to extrusion | 1.11 mm | 0.45 mm |
| Closest nut to bezel | 2.16 mm | 1.15 mm |
| Antenna to rotating knob | 2.91 mm | 0.68 mm |

The nut gaps assume the orientations shown. The antenna check uses the swept radii of the Tracker blade and TS.16.0111. The check covers the plate, bezel, extrusion and controls. Cable routing, the sled and sealing are outside its scope. The N jack uses the [LoRa N flange model](../lora-top-n-flange/) drawn from IMS dimensions. The SMA model uses the manufacturer's STEP.

## Parts to buy

| Part | Qty | Note |
|---|---:|---|
| [Printed plate](files/hammond1455J_endplate_top_N-PWR-SMA.stl) | 1 | Black ASA or PETG |
| [IMS 198.62.2218.095](https://www.imscs.com/en/eCatalog/product/198-62-2218-095) | 1 | N female with solder pin, 17.5 mm square flange |
| [N gasket](../lora-top-n-flange/files/N-flange_gasket_TPU_1mm.stl) | 1 | 1 mm TPU |
| M3 × 10 pan heads and M3 nuts | 4 sets | Ø5.5 mm heads, 5.5 mm across nut flats |
| M3 solder tag and bare-ended U.FL coax | 1 each | Braid to tag, centre conductor to pin |
| [Amphenol SV Microwave M55339/28-30002](https://www.svmicrowave.com/sma-female-flange-mount-adapter-4-hole) | 1 | SMA female on both sides, short end out |
| M2.5 × 8 socket heads and M2.5 nuts | 4 sets | Ø4.5 × 2.5 mm heads, nuts 5 mm across flats and 2 mm thick |
| SMA male to U.FL lead | 1 | DC continuity for the active GNSS antenna |

Use the Grayhill 56SD36-01-2-AJN switch and Kilo DDS-50-4-6 knob from the [LoRa build](../../docs/builds/lora.md). Keep Tracker’s four #6 × 1/2″ countersunk case screws.

## The plate

Use **drawing 114, index 03**. The [previous plate](https://github.com/tthhaaddddeeuuss/openworks/blob/c1be6a59aa96f6113f64fb9c5e5581c8378b6d16/variants/tracker-top-n-sma-flange/README.md) has different holes. The outline stays **77.9 × 26.9 × 3 mm** with R4 corners. Coordinates are in mm from the plate centre, looking at the outside face. All three openings lie on Y = 0.

| Position | X | Centre hole | Other cuts |
|---|---:|---:|---|
| N | −21.00 | Ø4.30 | 4 × Ø3.40 on a 12.70 square |
| Rotary | +2.75 | Ø6.60 | Ø14.50 rear pocket, 1.00 deep |
| SMA | +26.50 | Ø6.60 | 4 × Ø2.70 on an 8.64 square |

Print the [STL](files/hammond1455J_endplate_top_N-PWR-SMA.stl) outside face down at 0.2 mm layers with five walls or solid infill. Keep the four countersinks clear.

## Assembly

1. Try the empty plate on the bezel and box. Check that the four corner screws start easily. Remove the plate to fit the hardware.
2. **Fit the IMS N jack from outside** on the 1 mm gasket. Pass the dielectric and pin through the small opening. Fit four M3 × 10 screws. Place the solder tag under the lower inner nut with the tab towards the pin. Tighten evenly.
3. Solder the LoRa coax centre conductor to the pin and braid to the tag. The screw connects the braid to the flange across the insulating plate. Check continuity to the flange and isolation from the pin before connecting the lead to the RAK4631 LoRa socket.
4. **Fit the Amphenol SMA adapter from outside** with the longer threaded end through the plate. Seat the flange directly on the plate and fit four M2.5 × 8 screws. Turn one flat of each nut towards the barrel. Connect the SMA lead to J8 on the RAK12501.
5. Seat the rotary from inside in the 1 mm recess. Secure the switch and align the knob with O. Check the outer nuts against the bezel and extrusion before tightening the case screws. Fit both antennas and check full knob travel.

## Files

| Part | Specs | Files |
|---|---|---|
| Top plate | [A3 drawing 114](../../assets/drawings/top-plates/OW-1455J-114.pdf) | [STL](files/hammond1455J_endplate_top_N-PWR-SMA.stl) · [STEP](files/hammond1455J_endplate_top_N-PWR-SMA.step) |
| N jack | [IMS dimensions](https://www.imscs.com/en/eCatalog/product/198-62-2218-095) | [Reference STL](../lora-top-n-flange/models/IMS_198.62.2218.095_N_jack.stl) · [Gasket STL](../lora-top-n-flange/files/N-flange_gasket_TPU_1mm.stl) |
| SMA adapter | [SV Microwave drawing](https://www.svmicrowave.com/Attachment/DownloadFile?downloadId=8038&productId=2899) | [M55339_28-30002.STEP](https://www.svmicrowave.com/Attachment/DownloadFile?downloadId=8039&productId=2899) |

## Making the files again

Run from the repository root. Download M55339_28-30002.STEP above into a separate directory for the fit check. The plate generator runs independently.

```bash
python3 -m pip install cadquery==2.7.0 trimesh==5.2.6 manifold3d==4.0.0 numpy networkx rtree shapely
python3 variants/tracker-top-n-sma-flange/source/plate.py
python3 -B variants/tracker-top-n-sma-flange/source/check.py /path/to/adapter-files
```

For the pictures, serve the repository root with `python3 -m http.server 8771`. In another terminal run `node variants/tracker-top-n-sma-flange/source/render.cjs` with Playwright and Chromium installed. Set `CHROME` to the browser path if needed. The [scene](source/scene.html) uses the same three.js library, Hammond enclosure and control models as the other variants.
