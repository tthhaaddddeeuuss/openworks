# LoRa variant: a 4-hole flange N jack on the top plate

A variant of the [LoRa build](../../docs/builds/lora.md). The main build's single-hole N bulkhead is held by one nut against a printed plate. Over time the plastic creeps under the nut, the nut loosens, and the 228 mm blade levers the jack loose. This variant swaps it for an N jack on a 1" square, 4-hole flange. The two outer flange holes sit over the box's own corner screws, so the antenna's leverage goes into the aluminium extrusion rather than into the plastic.

**Status:** concept.
- **Plate:** drawn and ready to print. Not yet printed or fitted.
- **Jack:** not yet in hand. RAK publishes no drawing for its pigtail, so the flange is assumed to be the common 1" square with 0.718" (18.24 mm) hole spacing. Measure it before printing (see [Open points](#open-points)).
- **Site:** this folder is not published on the site.

![The top plate from outside](images/01-outside.png)

## Pictures

| | |
|---|---|
| [Outside](images/01-outside.png) | The plate with the flange jack, screws and the main build's switch, knob, USB-C and antenna, and the face straight on |
| [Inside](images/02-inside.png) | The inserts, the 13 mm hole and the pigtail cable, with the box hidden |
| [Parts](images/03-parts.png) | Pulled apart in assembly order |

## How it works

- **The jack moves 3.1 mm outward,** from x −22.8 to x −25.89 seen from outside. In the main build's place, the flange's two outer holes would land 3.1 mm from the box's corner screws, too close to share the plate with them.
- **At −25.89, the flange's two outer holes sit over the box's two left corner screws** (x −35.01, y ±9.51). Those two screws become #6 × 5/8" pan heads that go through the flange, the gasket and the plate into the extrusion's corner channels. The flange's holes sit 0.39 mm off the screws in y, so they are drilled out to 4.5 mm (a #6 screw needs at least 4.28 mm).
- **The two inner flange holes** take M3 × 6 pan-head screws into M3 × 3 mm heat-set inserts. The inserts are the plate's full thickness and go in from the outside face, so the flange clamps straight onto their ends.
- **The knob gets more room.** The gap between the Kilo knob's skirt (r 9.42) and the TD.95's body (r 11.4) grows from 2.0 mm to 5.1 mm.
- **The flange's corners** stand 0.88 mm past the plate's 4 mm corner radius. They sit above the bezel rim, so this is only a looks matter.

`source/plate.py` checks the fits against Hammond's extrusion and bezel models: the jack, its rear, the gasket, the inserts and the M3 screws don't touch either. The #6 screws overlap the extrusion only in its corner channels, where their thread bites.

## Parts to buy

| # | Part | Qty | Note |
|---|---|---|---|
| 1 | Printed top plate, [files/hammond1455J_endplate_top_LORA-PWR-USB_N-flange.stl](files/hammond1455J_endplate_top_LORA-PWR-USB_N-flange.stl) | 1 | Replaces the main build's top plate |
| 2 | N jack on a 4-hole flange, wired to a U.FL/MHF-1 plug. Either: | 1 | |
| 2a | [RAK 910169](https://store.rakwireless.com/products/ipex-to-n-type-antenna-connector) "MHF to N-Type", 15 cm | | Ready-made pigtail, about $5. Flange size not published |
| 2b | Amphenol RF 901-9720 (stainless, N jack to SMA jack, 1.00" square flange, 2.0 mm thick) + Amphenol RF 095-902-544-100 (AMC plug to SMA plug, 100 mm, 1.13 mm cable) | | All-Amphenol, no soldering, adds one SMA joint |
| 3 | Flange gasket, [files/N-flange_gasket_TPU_1mm.stl](files/N-flange_gasket_TPU_1mm.stl), printed in TPU | 1 | Optional, or cut from 1 mm rubber sheet |
| 4 | #6 × 5/8" pan-head thread-forming screws, stainless | 2 | Through the flange into the box's two left corner channels |
| 5 | M3 × 6 pan-head screws, stainless | 2 | Into the inserts |
| 6 | M3 × 3 mm heat-set inserts, for a 4.0 mm hole | 2 | The short kind, e.g. CNC Kitchen M3 short; check the maker's hole size against the plate's 4.0 mm |

The main build's N bulkhead and its I-PEX pigtail are not needed. Its two right-hand #6 countersunk screws stay as they are.

## The plate

It is the main build's printed top plate with only the antenna end changed. It keeps the same outline (77.9 × 26.9 mm, 3 mm thick, 4 mm corners) and the same switch, USB-C, labels and right-hand countersinks.
- **Old N D-hole:** filled.
- **Jack hole:** round, 13 mm, at x −25.89, for the jack's rear body and the cable.
- **Left corner holes:** 3.68 mm through as before, but the countersinks are filled: pan heads now bear on the flange.
- **Insert holes:** 4.0 mm through, at x −16.77, y ±9.12. They leave 2.33 mm of plastic to the plate's edge and 4.4 mm to the jack hole.

Print it like the other plates:
- black ASA (UV-stable outdoors) or PETG;
- 0.2 mm layers, 5 walls or 100 % infill;
- outside face down, no supports.

## Assembly

1. **Measure the flange** when it arrives: its size, its hole spacing and the diameter of its rear body. If the spacing isn't 18.24 mm, or the rear body is over 12.5 mm across, change `SPACING` or `HOLE_R` in `source/plate.py` and run it again before printing.
2. **Drill the flange's two outer holes to 4.5 mm.** Pick one side; the flange is symmetric.
3. **Print the plate.** Press the two inserts in from the outside face with a soldering iron, flush with the face.
4. **Fit the plate** to the box as in the main build, with its two right-hand countersunk screws only.
5. **Feed the pigtail's U.FL end in** through the 13 mm hole from outside. Lay the gasket and the flange on the face, with the drilled holes over the box's corner holes.
6. **Fit the screws:** the two #6 × 5/8" through the drilled holes into the box, then the two M3 × 6 into the inserts. Snug, evenly; don't crush the gasket.
7. **Plug the U.FL end** straight down onto the RAK4631's LoRa socket, as in the main build. Tape or clip the cable to the sled about 2 cm from the plug.
8. **Screw the TD.95 blade** onto the jack by hand. Don't power up without the antenna.

**Tests:**
- **Wiggle:** the jack doesn't move when the blade is pushed sideways.
- **Knob:** turns fully with the antenna fitted.
- **Signal:** Meshtastic shows the same RSSI to a known node as with the main build's bulkhead.

## Open points

- **The RAK flange's size and hole spacing** are unknown until one is in hand. The plate assumes a 1" flange with 0.718" spacing.
- **The #6 screw's grip:** with the flange and gasket under the head, a 5/8" screw has about the same length in the extrusion as the main build's 1/2" countersunk one. Check it pulls up tight.
- **Water:** the gasket seals the flange to the plate. The jack itself is not sealed between its body and flange on every model; a bead of neutral-cure silicone round the flange's edge is the fallback.
- **The Amphenol pair (2b)** adds an SMA joint inside the box. At 868 MHz its loss is small, but it is one more connector to keep tight.

## Files

| Path | What |
|---|---|
| `files/` | The plate and the gasket to print, STL in mm, outside face down |
| `models/` | The plate, flange jack, gasket, inserts and screws in box coordinates, for the 3D views; `dims.json` holds the key sizes |
| `images/` | The pictures above, at 2× |
| `source/plate.py` | Makes everything in `files/` and `models/` from the main build's top plate, and checks the fits against the Hammond box |
| `source/scene.html` | The 3D views: `?view=out`, `in` or `parts` |
| `source/render.cjs` | Saves the pictures into `images/` |

## Making the files again

```bash
pip install numpy trimesh rtree manifold3d
cd variants/lora-top-n-flange/source
python3 plate.py
```

For the pictures, serve the repository root and run the render script. It needs Playwright with Chromium (or `CHROME=/path/to/chrome`).

```bash
python3 -m http.server 8771
node variants/lora-top-n-flange/source/render.cjs
```

The 3D views use the site's three.js, its Hammond box models and the main build's switch, knob, USB-C and antenna models in `assets/mockups/`.

## Sources

- [RAK 910169, MHF to N-Type LoRa/LTE Antenna Connector](https://store.rakwireless.com/products/ipex-to-n-type-antenna-connector): MHF plug, 15 cm cable, N jack on a square 4-hole plate.
- [RAK MHF to SMA connector](https://store.rakwireless.com/products/mhf-to-sma-connector): lists the RAK4631 among the MHF-1 modules.
- [Amphenol RF 901-9720](https://www.amphenolrf.com/901-9720.html): SMA jack to N jack, 4-hole flange; 1.00" square, 0.080" thick flange in Amphenol's adapter catalogue.
- [Amphenol RF 095-902-544-100](https://www.testequity.com/product/55650-1-095-902-544-100): AMC right-angle plug to SMA straight plug, 100 mm.
- [The LoRa build](../../docs/builds/lora.md), whose top plate, parts and enclosure this varies.
