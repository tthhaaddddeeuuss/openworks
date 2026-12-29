# Tracker variant with a rear-mounted SMA flange

This [Tracker Rev C](../../docs/builds/tracker.md) top plate replaces the GNSS bulkhead with an **Amphenol SV Microwave M55339/28-30002**. Its four-hole flange sits inside the [Hammond 1455J1201BK](https://www.hammfg.com/part/1455j1201bk). The LoRa N bulkhead, capped CAZN USB-C socket and all three centre positions stay the same.

**Status** · Fit study. The rear mount clears the stock bezel and extrusion in CAD. Test the screw heads and antenna engagement on a trial print.

![Tracker top plate with the N bulkhead, capped USB-C and rear-mounted GNSS SMA jack](images/01-outside.png)

## Pictures

| View | What it shows |
|---|---|
| [Outside](images/01-outside.png) | The three sockets and four low screw heads beneath the GNSS antenna |
| [Inside](images/02-inside.png) | The flange against the plate, nut orientation and the SMA female jack for the lead |
| [Parts](images/03-parts.png) | The order of the adapter, plate, screws and nuts |

## The plate

The [Rev C STEP](../../assets/files/tracker/hammond1455J_tracker_top.step) gives the **77.9 × 26.9 × 3 mm** plate, R4 corners and four original countersinks. Only the right-hand opening changes. Coordinates are in mm from the centre of the outside face, with both flats up and all three centres on Y = 0.

| Fitting | X | Plate opening | Other cuts |
|---|---:|---|---|
| LoRa N bulkhead | −24.00 | Ø16.30 | 15.25 to the flat |
| CAZN E10T USB-C | 0.00 | Ø16.00 | 15.15 to the flat |
| GNSS SMA flange | +26.50 | Ø6.60 round | 4 × Ø2.70 through on an 8.64 square |

The [Amphenol drawing](https://www.svmicrowave.com/Attachment/DownloadFile?downloadId=8038&productId=2899) dimensions the 12.70 mm square flange and its Ø2.62 mm holes. The Ø6.60 and Ø2.70 bores are the clearances chosen for this plate. Print the [STL](files/hammond1455J_tracker_top_SMA-flange.stl) outside face down. Check the 100 mm bar before using the 1:1 outline on [drawing 211](../../assets/drawings/top-plates/OW-1455J-211.pdf).

## Parts to change

Keep the [Tracker parts](../../docs/builds/tracker.md#bill-of-materials) except for the printed top and GNSS bulkhead lead. Use these parts in their place.

| Part | Qty | Note |
|---|---:|---|
| [Printed top plate](files/hammond1455J_tracker_top_SMA-flange.stl) | 1 | 3 mm thick |
| [Amphenol SV Microwave M55339/28-30002](https://www.svmicrowave.com/sma-female-flange-mount-adapter-4-hole) | 1 | 50 Ω SMA female on both sides |
| M2.5 × 8 low button head screws | 4 | Head Ø4.7 mm maximum, **1.3 mm high maximum** |
| M2.5 hex nuts | 4 | 5 mm across flats, 2 mm thick |
| SMA male to U.FL lead | 1 | Standard polarity, 50 Ω, DC-continuous for the active GNSS antenna on J8 |

## Assembly

1. Check the empty plate against the bezel. Fit the N bulkhead and USB-C socket as on [Tracker Rev C](../../docs/builds/tracker.md#top-plate-and-leads).
2. Insert the SMA adapter **from inside**. Put the slightly longer barrel through the round hole. It measures 8.00 mm from flange face to tip in the STEP model. The inside barrel measures 7.87 mm. Seat the flange directly against the plate.
3. Insert the four low screws from outside without washers. Start the nuts by hand and tighten diagonally. Turn one flat of each nut towards the SMA barrel.
4. Check the lower outer nut against the screw channel. Fit the bezel and case screws before installing either antenna. The GNSS antenna overhangs the corner screws.
5. Check that the [Taoglas TS.16.0111](https://www.taoglas.com/datasheets/TS.16.0111.pdf) threads on fully without bearing on the screw heads. Turn the USB-C cap through its full travel.

## How it fits

| Nominal clearance | Gap |
|---|---:|
| SMA flange to extrusion | 1.22 mm |
| SMA flange to bezel | 1.85 mm |
| Closest nut to extrusion | 0.45 mm |
| Closest nut to bezel | 1.17 mm |
| Turning cap tab to GNSS antenna | 1.01 mm |
| Screw heads to the conservative GNSS antenna envelope | 0.15 mm |

The SMA tip projects 5.00 mm past the outside face. Using the [Tracker antenna model](../tracker/README.md) with its 3.55 mm mating depth puts the bottom of the antenna 1.45 mm above the plate. The small gap above the heads is sensitive to print and hardware tolerances. Check the actual parts before use. The model assumes no flange gasket and makes no sealing claim. The check covers the top plate, fittings and enclosure only.

## Files

| Part | Specs | Files |
|---|---|---|
| Tracker SMA flange plate | [A3 drawing 211](../../assets/drawings/top-plates/OW-1455J-211.pdf) | [STL](files/hammond1455J_tracker_top_SMA-flange.stl) · [STEP](files/hammond1455J_tracker_top_SMA-flange.step) |
| GNSS adapter | [Amphenol drawing](https://www.svmicrowave.com/Attachment/DownloadFile?downloadId=8038&productId=2899) | [Manufacturer STEP](https://www.svmicrowave.com/Attachment/DownloadFile?downloadId=8039&productId=2899) · [Fit model](models/SMA.stl) |

## Making the files again

From the repository root, save the manufacturer STEP above as `M55339_28-30002.STEP` in a separate directory. Only the plate in [files/](files/) is printable. The [models/](models/) meshes are for the three views.

```bash
python3 -m pip install cadquery==2.7.0 trimesh==5.2.6 manifold3d==4.0.0 numpy networkx rtree shapely
python3 variants/tracker-top-sma-flange/source/plate.py
python3 -B variants/tracker-top-sma-flange/source/check.py /path/to/M55339_28-30002.STEP
```

For the pictures, serve the repository root with `python3 -m http.server 8771`. Run `node variants/tracker-top-sma-flange/source/render.cjs` in a second terminal with Playwright and Chromium installed. Set `CHROME` to the browser path if needed.
