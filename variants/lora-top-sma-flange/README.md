# LoRa variant: two 4-hole flange SMA jacks on the top plate

A variant of the [LoRa build](../../docs/builds/lora.md). It puts two IMS K-2145 SMA jacks on the top plate, one either side of the main build's Grayhill switch and Kilo knob, in place of the N bulkhead (left) and the CAZN USB-C (right).

The K-2145 is a ready-made cable assembly. Each one is:
- a gold-plated SMA jack on a 12.7 mm square, 4-hole flange (IMS 3924.42.2418.01);
- about 126 mm of 1.32 mm cable ending in a U.FL plug.

**Status:** concept.
- **Plate and gasket:** drawn, and checked clean against the box, bezel, switch and knob. Not yet printed or fitted.
- **Jacks:** drawn from IMS's drawing, which dimensions the jack. The mating interface inside the front is approximate.
- **Wire and pigtail:** left out of the pictures.
- **Site:** this folder is not published on the site.

![The top plate from outside](images/01-outside.png)

## Pictures

| | |
|---|---|
| [Outside](images/01-outside.png) | The plate with both jacks, their gaskets and screws, the main build's switch and knob, and the face straight on |
| [Inside](images/02-inside.png) | The box cut 6 mm from its end: the nuts and the jacks' rear barrels |
| [Parts](images/03-parts.png) | The left jack pulled apart along its axis, in assembly order |

## Twin Amphenol option

For two removable leads, use two **[Amphenol SV Microwave M55339/28-30002](https://www.svmicrowave.com/sma-female-flange-mount-adapter-4-hole)** adapters in place of the IMS assemblies. Both mount from the front. The pictures, drawing 112 and IMS assembly instructions below show the original cable jacks.

1. Print the [twin Amphenol plate](files/hammond1455J_endplate_top_SMA-PWR-SMA_Amphenol.stl). The centres stay at X ±22.8 mm. Each adapter needs a Ø6.60 mm opening and four Ø2.70 mm holes on an 8.64 mm square. The IMS plate and gaskets have Ø4.20 mm openings.
2. Pass the longer barrel of each adapter through from outside. Seat both flanges directly on the 3 mm plate. Use four M2.5 × 8 socket heads per flange. Turn a flat of each 5 mm hex nut towards the barrel inside.
3. Connect a separate SMA male to U.FL lead to each inner socket. See [wiring](#assembly) for the two board connections.

The model leaves at least 2.78 mm between the nuts and the extrusion and 3.76 mm to the bezel. Check a trial print before assembly. See the [adapter drawing](https://www.svmicrowave.com/Attachment/DownloadFile?downloadId=8038&productId=2899) and [STEP](https://www.svmicrowave.com/Attachment/DownloadFile?downloadId=8039&productId=2899).

## Can it use the TNC plate?

No. The two flanges differ, and so do the plates:

| | SMA (K-2145) | TNC ([lora-top-tnc-flange](../lora-top-tnc-flange/)) |
|---|---|---|
| Flange | 12.7 mm square, 1.6 mm thick | 17.5 mm square, 2.7 mm thick |
| Holes | 2.6 mm on an 8.6 mm square, for M2.5 | 3.1 mm on a 12.7 mm square (assumed), for M3 |
| Mounts | From outside, on a gasket | From inside, with an O-ring |
| Hole in the plate | 4.2 mm, for the rear barrel and the cable | 11.6 mm, with a 12.4 mm counterbore inside |
| Centres | x ±22.8 | x ±21.5 |

On the TNC plate, the SMA's screw holes would land half inside the 11.6 mm hole.

## Does it fit?

Yes, with room to spare. Nothing touches the box, the bezel, the switch, the knob or the corner screws. `source/plate.py` checks every part against Hammond's extrusion and bezel models and the main build's switch and knob models. It measures these gaps:

| Where | Gap |
|---|---|
| The knob's skirt to each jack's thread | 10.2 mm |
| The knob's skirt to an SMA plug's 8 mm hex coupling nut | 8.8 mm |
| The knob to each flange, gasket and screw heads | 7.0 mm or more |
| The nuts inside to the box, whichever way they end up turned | 2.5 mm at worst |
| The nuts to the bezel's frame | 3.6 mm |
| The gaskets to the box's corner countersinks, on the face | 4.5 mm |

**The jacks sit on the main build's centres,** x −22.8 and +22.8 seen from outside. The flange is small and on the outside, so nothing pushes them in. The front of each jack stands 10.4 mm out of the face; the knob's top stands 18.5 mm out.

**The USB-C leaves the top plate,** since the second jack takes its place. Charging and data then need another way in. The two bottom-plate variants, [lora-bottom-usbc](../lora-bottom-usbc/) and [lora-bottom-cazn-hex](../lora-bottom-cazn-hex/), each put a USB-C in the bottom plate.

## How it mounts

- **From outside, like the N variant.**
  - The cable and the jack's 3.1 mm rear barrel go through a 4.2 mm hole; the U.FL plug goes through first.
  - The flange sits on a 1 mm TPU gasket on the face.
  - Four M2.5 × 8 pan heads go through the flange, gasket and plate, with nuts on the inside face.
- **Inside the box,** only the nuts and the barrels' last 3 mm show. The cable leaves each barrel there.
- **Nothing to solder.** The cable comes crimped to the jack (centre conductor soldered, braid crimped). Its U.FL end plugs into the board.

## Parts to buy

| # | Part | Qty | Note |
|---|---|---|---|
| 1 | Printed top plate, [files/hammond1455J_endplate_top_SMA-PWR-SMA.stl](files/hammond1455J_endplate_top_SMA-PWR-SMA.stl) | 1 | Replaces the main build's top plate |
| 2 | Flange gasket, [files/SMA-flange_gasket_TPU_1mm.stl](files/SMA-flange_gasket_TPU_1mm.stl), printed in TPU | 2 | Or cut from 1 mm rubber sheet |
| 3 | [IMS K-2145](https://www.imscs.com/en/eCatalog/product/K-2145), SMA flange cable jack, cable to a U.FL plug | 2 | The jack is IMS 3924.42.2418.01 |
| 4 | M2.5 × 8 pan-head screws, stainless | 8 | Flange 1.6 + gasket 1 + plate 3, then a 2 mm nut |
| 5 | M2.5 nuts, stainless | 8 | On the plate's inside face |

These main-build parts are not needed:
- the N bulkhead and its pigtail;
- the CAZN USB-C socket and cap.

The switch, knob and the box's four #6 countersunk corner screws stay as they are. The antennas need SMA plugs.

## The plate

It is the main build's printed top plate with both ends changed. Unchanged:
- the outline: 77.9 × 26.9 mm, 3 mm thick, 4 mm corners;
- the switch's hole and its pocket on the inside face;
- the 0 and 1 marks;
- the corner countersinks.

Changed:
- **Old N and USB-C D-holes:** filled.
- **Barrel holes:** a 4.2 mm hole at x −22.8 and at x +22.8.
- **Screw holes:** four 2.9 mm holes per jack, at x ±18.5 and ±27.1, y ±4.3. Each leaves 2.5 mm of plastic to its barrel hole.

Print it like the other plates:
- black ASA (UV-stable outdoors) or PETG;
- 0.2 mm layers, 5 walls or 100 % infill;
- outside face down, no supports.

## Assembly

1. **Check a jack** when it arrives: the flange (12.7 mm square, 2.6 mm holes on 8.6 mm). If anything differs, change `source/plate.py` and run it again before printing.
2. **Print the plate and two gaskets.**
3. **Fit each jack:**
   1. From outside, feed the U.FL end through the gasket and the 4.2 mm hole.
   2. Seat the gasket and the flange on the face, the rear barrel in the hole.
   3. Push four screws through.
   4. Run a nut onto each screw inside.
   5. Tighten evenly, snug; don't crush the gasket.
4. **Plug the U.FL ends** into the board, then close the top end as in the main build.
   - The left jack goes to the RAK4631's LoRa socket.
   - The right jack's use is open: the RAK4631's BLE socket, or a GNSS module with its own U.FL socket.
   - Tape or clip each cable to the sled about 2 cm from its plug.
5. **Screw the antennas on** by hand. Don't power up without the LoRa antenna.

**Tests:**
- **Wiggle:** neither jack moves or turns when its antenna is pushed sideways.
- **Knob:** turns fully with both antennas fitted.
- **Signal:** Meshtastic shows the same RSSI to a known node as with the main build's N.

## Open points

- **The jack is drawn from IMS's drawing.**
  - **Dimensioned on the drawing:**
    - the flange, 12.7 mm square, 1.6 mm thick;
    - its 2.6 mm holes on 8.6 mm;
    - the 1/4″-36 UNS-2A thread;
    - 7.75 mm from the flange's front face to the front, 16.35 mm overall.
  - **Measured from its views:** the steps along the front, the rear barrel's 3.1 mm and the 1.4 mm corner chamfers.
  - **Approximate:** the mating interface.
- **The U.FL plug must pass the 4.2 mm hole.** It should. If it doesn't, open the hole and the gasket's: up to about 6 mm, the flange still covers it and 1.6 mm is left to the screw holes. `HOLE_R` in `source/plate.py` sets both.
- **The second jack's use** is not decided.
- **Water:** the gasket seals the flange to the plate and covers the screw holes. Whether the jack seals between its insulator and body isn't stated. A bead of neutral-cure silicone round the flange's edge is the fallback.
- **SMA connectors are small.** An antenna's leverage goes into a 1/4″ thread and a 12.7 mm flange, so a heavy antenna is better on a short cable than straight on the jack.

## Files

| Path | What |
|---|---|
| `files/` | The IMS plate and gasket or the twin Amphenol plate, STL in mm, outside face down |
| `models/` | The plate, the box's corner screws and a capped 6 mm slice of the box's end, in box coordinates; the jack's parts (body, insulator, contact, gasket, screws, nuts) in the jack's own x and y, placed at x ±22.8 by the 3D views; `dims.json` holds the key sizes |
| `models/IMS_3924.42.2418.01_SMA_jack.stl` | The jack on its own, as drawn: axis on z, the flange's back face (the panel face) at z 0, the front at +9.35 mm |
| `images/` | The pictures above, at 2× |
| `source/plate.py` | Makes everything in `files/` and `models/` from the main build's top plate, and checks the fits |
| `source/scene.html` | The 3D views: `?view=out`, `in` or `parts` |
| `source/render.cjs` | Saves the pictures into `images/` |

## Making the files again

```bash
pip install numpy scipy trimesh rtree manifold3d shapely
cd variants/lora-top-sma-flange/source
python3 plate.py
```

For the pictures, serve the repository root and run the render script. It needs Playwright with Chromium (or `CHROME=/path/to/chrome`).

```bash
python3 -m http.server 8771
node variants/lora-top-sma-flange/source/render.cjs
```

The 3D views use the site's three.js, its Hammond box models and the main build's switch and knob models in `assets/mockups/`.

## Sources

- [IMS K-2145](https://www.imscs.com/en/eCatalog/product/K-2145), IMS Connector Systems' product page. Its outline drawing, od_K-2145, has two pages:
  - the assembly: jack 3924.42.2418.01, cable U.FL-2LP-066-A300, heat-shrink sleeve, 126.35 mm long;
  - the jack: its dimensions, mating area to IEC 169-15 Grade 1, brass housing, beryllium-copper contact, PTFE insulator, all gold-plated.
  The product picture shows the flange's chamfered corners.
- [The LoRa build](../../docs/builds/lora.md), whose top plate, parts and enclosure this varies, and the [TNC flange variant](../lora-top-tnc-flange/), whose plate script this one follows.
