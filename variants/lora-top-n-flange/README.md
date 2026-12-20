# LoRa variant: a 4-hole flange N jack on the top plate

A variant of the [LoRa build](../../docs/builds/lora.md). The main build's single-hole N bulkhead is held by one nut against a printed plate. Over time the plastic creeps under the nut, the nut loosens, and the 228 mm blade turns and levers the jack loose. This variant swaps it for the IMS 198.62.2218.095, an N jack on a 17.5 mm square, 4-hole flange. Four M3 screws hold it, so it can't turn, and the blade's load is spread over four points.

**Status:** concept.
- **Plate:** drawn and ready to print. Not yet printed or fitted.
- **Jack:** not yet in hand. It is drawn from IMS's drawing and product picture, not from a 3D model; check it against the jack before printing (see [Open points](#open-points)).
- **Site:** this folder is not published on the site.

![The top plate from outside](images/01-outside.png)

## Pictures

The pictures leave the antenna out.

| | |
|---|---|
| [Outside](images/01-outside.png) | The plate with the flange jack, its screws and the main build's switch, knob and USB-C, and the face straight on |
| [Inside](images/02-inside.png) | The inserts, the nuts, the jack's dielectric and pin, and the cable soldered to the pin and the tag, with the box hidden |
| [Parts](images/03-parts.png) | Pulled apart along the jack's axis, in assembly order |

## How it works

- **The jack stays where the main build has it,** at x −22.8 seen from outside. The antenna and the knob keep the main build's spacing: 2.0 mm between the Kilo knob's skirt and the TD.95's body. The jack can't go further out: the flange's edge is already 0.5 mm from the countersinks of the box's left corner screws.
- **The jack is made for a metal panel.** It mounts from the front: the flange bears on the outside face, and a 4 mm dielectric with a 1.3 mm solder pin goes back through a small hole. Behind the flange, the drawing gives 7.3 mm of dielectric and pin (26 mm overall, 18.7 mm in front). Through the 1 mm gasket and the 3 mm plate, the dielectric ends 1 mm past the inside face, and the pin 2.3 mm beyond it.
- **Four M3 screws on a 12.7 mm square.**
  - **Outer pair:** M3 × 6 pan heads into M3 × 3 mm heat-set inserts. A nut on the lower one would touch the extrusion's inner ribs.
  - **Inner pair:** M3 × 10 pan heads through the plate, with nuts inside.
- **The braid needs its own path to ground.** On a metal panel, the flange grounds the cable's braid through the panel. On a printed plate nothing metal is behind the flange. So the braid is soldered to a tag under the lower inner screw's nut, and the screw ties it to the flange. The tag's tab is bent down, away from the plastic, and its solder hole is 4.6 mm from the pin.
- **The cable is a U.FL (MHF1) pigtail with a bare end,** 1.13 mm coax, 100–150 mm like the main build's. Its centre conductor is soldered along the pin and its braid to the tag.

`source/plate.py` checks the fits against Hammond's extrusion and bezel models and the main build's switch, knob and USB-C models. The jack, gasket, inserts, screws, nuts and tag don't touch any of them. The nuts are 6.9 mm from the switch body.

## Parts to buy

| # | Part | Qty | Note |
|---|---|---|---|
| 1 | Printed top plate, [files/hammond1455J_endplate_top_LORA-PWR-USB_N-flange.stl](files/hammond1455J_endplate_top_LORA-PWR-USB_N-flange.stl) | 1 | Replaces the main build's top plate |
| 2 | [IMS 198.62.2218.095](https://www.imscs.com/en/eCatalog/product/198-62-2218-095), N jack, 4-hole flange 17.5 mm, solder pin | 1 | IMS lists it as a 50 Ω straight panel jack with an extended dielectric |
| 3 | U.FL (MHF1) plug to bare end pigtail, 1.13 mm coax, 100–150 mm | 1 | Replaces the main build's I-PEX to N bulkhead pigtail |
| 4 | Flange gasket, [files/N-flange_gasket_TPU_1mm.stl](files/N-flange_gasket_TPU_1mm.stl), printed in TPU | 1 | Optional, or cut from 1 mm rubber sheet. Without it, the dielectric ends 2 mm past the inside face |
| 5 | M3 × 6 pan-head screws, stainless | 2 | Into the inserts |
| 6 | M3 × 10 pan-head screws, stainless | 2 | Through the plate |
| 7 | M3 nuts, stainless | 2 | Inside, on the M3 × 10 screws |
| 8 | M3 solder tag (ring tag), tinned | 1 | Under the lower nut |
| 9 | M3 × 3 mm heat-set inserts, for a 4.0 mm hole | 2 | The short kind, e.g. CNC Kitchen M3 short; check the maker's hole size against the plate's 4.0 mm |

The main build's N bulkhead and its pigtail are not needed. The box's four #6 countersunk corner screws stay as they are.

## The plate

It is the main build's printed top plate with only the antenna end changed. It keeps the same outline (77.9 × 26.9 mm, 3 mm thick, 4 mm corners), the same switch and USB-C holes, labels and corner countersinks.
- **Old N D-hole:** filled.
- **Dielectric hole:** 4.3 mm, at x −22.8. IMS gives 4.1 mm for a metal panel; printed holes come out small.
- **Insert holes:** 4.0 mm through, at x −29.15, y ±6.35. They leave 1.7 mm of plastic to the corner countersinks at the face and 5.1 mm to the plate's edge.
- **Through-holes:** 3.4 mm, at x −16.45, y ±6.35.

Print it like the other plates:
- black ASA (UV-stable outdoors) or PETG;
- 0.2 mm layers, 5 walls or 100 % infill;
- outside face down, no supports.

## Assembly

1. **Check the jack** when it arrives: the flange's size and hole spacing, the dielectric's diameter, and how far the pin reaches behind the flange (7.3 mm by the drawing). If the flange or its holes differ, change `FLANGE` or `SPACING` in `source/plate.py` and run it again before printing.
2. **Print the plate.** Press the two inserts in from the outside face with a soldering iron, flush with the face.
3. **Fit the jack:**
   1. Lay the gasket and the jack on the face, the dielectric through the centre hole.
   2. Fit the two M3 × 6 screws into the inserts.
   3. Push the two M3 × 10 screws through the inner holes.
   4. Inside, put the solder tag on the lower screw, its tab toward the pin, then a nut on each screw.
   5. Tighten evenly, snug; don't crush the gasket.
   6. Bend the tag's tab down, away from the plate.
4. **Solder the cable,** with the plate on the bench:
   1. Strip about 3 mm of the bare end.
   2. Solder the centre conductor along the pin and the braid to the tag. Keep the unshielded length as short as you can.
   3. Work quickly with a hot iron: the plastic is close.
5. **Plug the U.FL end** into the RAK4631's LoRa socket and close the top end, as in the main build's steps 5 and 7. Tape or clip the cable to the sled about 2 cm from the plug.
6. **Screw the TD.95 blade** onto the jack by hand. Don't power up without the antenna.

**Tests:**
- **Continuity, before closing:** the pin to the U.FL plug's centre, the flange to the plug's shell, and no short between pin and flange.
- **Wiggle:** the jack doesn't move or turn when the blade is pushed sideways.
- **Knob:** turns fully with the antenna fitted.
- **Signal:** Meshtastic shows the same RSSI to a known node as with the main build's bulkhead.

## Open points

- **The jack's model is drawn from a small drawing.**
  - **Dimensioned on the drawing:** the flange (17.5 mm, 2 mm thick), its holes (3.1 mm on 12.7 mm), the 4.1 mm panel hole, the thread and the lengths (26 mm overall, 18.7 mm in front). The plate depends only on these.
  - **Assumed:** the dielectric's 5 mm length, which is the drawing's unlabelled "5", the split of the front between neck and thread, and the N interface inside.
- **Grounding through a tag** adds a few millimetres of ground path. At 868 MHz this should matter little. A NanoVNA sweep against the main build's bulkhead would confirm it.
- **The 3.1 mm flange holes** take M3 screws with little play. If they are tight, open them to 3.2 mm.
- **Water:**
  - The gasket seals the flange to the plate and covers the four screw holes.
  - Whether the jack seals between its dielectric and body isn't stated. A bead of neutral-cure silicone round the flange's edge is the fallback.
- **Strength:** the screws stop the jack turning. The blade's leverage still goes into the printed plate, through the inserts and the nuts, so print it solid.

## Files

| Path | What |
|---|---|
| `files/` | The plate and the gasket to print, STL in mm, outside face down |
| `models/` | The plate, the jack (body, insulators, contacts), gasket, inserts, screws, nuts, solder tag and the box's corner screws in box coordinates, for the 3D views; `dims.json` holds the key sizes |
| `models/IMS_198.62.2218.095_N_jack.stl` | The jack on its own, as drawn: axis on z, the flange's back face (the panel face) at z 0, the front at +z |
| `images/` | The pictures above, at 2× |
| `source/plate.py` | Makes everything in `files/` and `models/` from the main build's top plate, and checks the fits |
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

The 3D views use the site's three.js, its Hammond box models and the main build's switch, knob and USB-C models in `assets/mockups/`.

## Sources

- [IMS 198.62.2218.095](https://www.imscs.com/en/eCatalog/product/198-62-2218-095), IMS Connector Systems' product page: the drawing (mounting detail, side and front views) and the product picture the jack is drawn from; [product data sheet](https://www.imscs.com/en/eCatalog/files/productdatasheet/pds_198.62.2218.095.pdf).
- [The LoRa build](../../docs/builds/lora.md), whose top plate, parts and enclosure this varies.
