# LoRa variant: rugged USB-C on the bottom plate

A variant of the [LoRa build](../../docs/builds/lora.md): the USB-C port moves from the top plate to the middle of the bottom plate, as an Amphenol MUSBR-M5C1. This is a rugged, IP67, zinc die-cast USB-C receptacle that takes any USB-C cable. The top plate keeps the N antenna and the on/off switch, and its USB-C hole becomes free, for example for an external GPS antenna.

**Status:** draft. The plate is ready to print. The carrier board, the shorter sled and the new top plate are not designed yet (see [Open points](#open-points)). This folder is not published on the site.

![The bottom plate from outside](images/01-outside.png)

## What changes from the main build

| | Main build (rev E) | This variant |
|---|---|---|
| Bottom plate | Blank | Amphenol MUSBR-M5C1 in the middle. Its nose and two countersunk screws are flush with the face |
| Top plate | N antenna, switch, CAZN USB-C | N antenna, switch, a free hole (USB-C plate to be redrawn) |
| RAK19007 | At the bottom end, USB-C toward the top plate | Turned back so its USB-C faces the bottom plate, and moved about 39 mm toward the top plate |
| USB link | RAK19007's own USB-C, behind the CAZN socket | A small carrier board on the connector, with a four-wire pigtail to a right-angle USB-C plug in the RAK19007 |
| Sled and cell | 96 mm sled | Sled cut shorter to suit (not drawn yet) |
| BLE antenna | As in the main build | Stands upright on the inside of the bottom plate, beside the connector |

## Pictures

| | |
|---|---|
| [Outside](images/01-outside.png) | The plate, with the connector face straight on |
| [Inside](images/02-inside.png) | Connector, carrier board, pigtail and the RAK19007 turned back |
| [Section](images/03-section.png) | Cut through the plug: nose, gasket and flange in the plate, and the board behind |
| [Parts](images/04-parts.png) | Exploded along the connector's axis |
| [Wiring](images/05-wiring.png) | Connector to carrier board to RAK19007, with the parts list |
| [Locking vs non-locking](images/06-locking-vs-non-locking.png) | Why the non-locking connector: the screws move clear of the nose |
| [Screw heads](images/07-screw-heads.png) | Why the locking part's screws could not be countersunk |
| [The connector](images/connector-MUSBR-M5C1.png) | Amphenol's model, from six sides |

## Parts to buy

| # | Part | Qty | Note |
|---|---|---|---|
| 1 | Printed bottom plate, [files/hammond1455J_endplate_bottom_MUSBR-M5C1.stl](files/hammond1455J_endplate_bottom_MUSBR-M5C1.stl) | 1 | Replaces the blank bottom plate |
| 2 | Countersunk screw, M2.5 × 6, 90° (ISO 7046 / DIN 965), stainless | 2 | Flush with the face. 8 mm also fits |
| 3 | Amphenol MUSBR-M5C1, order code MUSBRM5C1M0 | 1 | Vertical PCB mount, M2.5 threads, panel gasket fitted |
| 4 | Carrier PCB, 2 layers, 1.6 mm, 24 × 16 mm | 1 | To design, see [Carrier board](#carrier-board) |
| 5 | Resistor 5.1 kΩ 1 %, 0603 | 2 | CC1 and CC2 to GND |
| 6 | USBLC6-2SC6, SOT-23-6 | 1 | ESD protection on D+, D− and VBUS |
| 7 | Right-angle USB-C plug with a four-wire pigtail, about 4–5 cm | 1 | Into the RAK19007. The plug's moulding must be 10.5 mm long or less |
| 8 | Sled, cut shorter | 1 | Not drawn yet |

MUSBR-M5C1-30 is the same connector with #2-56 threads. It needs #2-56 × 1/4" 82° flat-head screws instead.

## The plate

The plate is 77.9 × 26.9 mm and 3 mm thick, the same outline as the other end plates. Like them, it drops into the Hammond bezel.

- **Cut-out:** 10.55 × 5.55 mm with R1.25 corners, as Amphenol recommends. The nose is 10 × 5 mm.
- **Pocket:** 23.9 × 9.2 mm and 0.8 mm deep, on the inside face. It takes the flange and its gasket. The nose sticks out 2.2 mm past the gasket, so with the gasket on the pocket floor the nose ends level with the outside face.
- **Screw holes:** two 2.8 mm holes, 18.5 mm apart, with 90° countersinks 5.2 mm across. Each countersink stops 1.38 mm short of the cut-out.

Print it like the other plates:
- black ASA (UV-stable outdoors) or PETG;
- 0.2 mm layers, 5 walls or 100 % infill;
- outside face down, no supports. The STL is already in that orientation.

Before anything else, check the connector in the printed plate: the nose should slide into the cut-out and end level with the face, and the screw holes should line up. If the cut-out comes out tight, open it with a needle file rather than scaling the part.

## Carrier board

The connector's 24 pins and two shell posts come straight out of its back. The board sits on the connector's two rear bosses, parallel to the plate, 12.25 mm behind the gasket. The pins stick about 1.2 mm through a 1.6 mm board. Everything else goes on the board's back, facing into the box:

| Net | Connector pins | On the board |
|---|---|---|
| VBUS | A4 B4 A9 B9 | Pad VBUS, USBLC6-2SC6 pin 5 |
| D− | A7 B7 (joined) | Pad D−, through the USBLC6-2SC6 |
| D+ | A6 B6 (joined) | Pad D+, through the USBLC6-2SC6 |
| CC1 | A5 | R1, 5.1 kΩ to GND |
| CC2 | B5 | R2, 5.1 kΩ to GND |
| GND | A1 B1 A12 B12, shell and both posts | Pad GND, USBLC6-2SC6 pin 2 |
| Not connected | SBU1/2 (A8 B8), the four SuperSpeed pairs | |

- **Pads:** four, 2 × 2.6 mm, along the lower edge, 3 mm apart: VBUS, D−, D+, GND from left to right, seen from the back.
- **R1 and R2 are not optional.** Without them a USB-C-to-C charger sees nothing plugged in and never turns its 5 V on.
- **Footprint:** take it from Amphenol's drawing P-MUSBR-M5C1-X0, not from the 3D model.

The renders show one suggested layout:
- R1 and R2 at x ±8, y −5;
- the ESD chip at x 6, y 4.5;
- the pads at y −5.8.

These are in mm from the connector's axis, seen from outside.

## Assembly

1. Print the plate and test the connector in it, as above.
2. Solder R1, R2 and the USBLC6-2SC6 to the carrier board.
3. Push the board onto the connector's back until it rests on the two bosses. Solder the 24 pins and the two shell posts.
4. Solder the pigtail to the pads: VBUS red, D− white, D+ green, GND black. Keep it short, 4–5 cm, with D+ and D− twisted together.
5. Check the gasket is on the connector. From inside, put the flange into the pocket with the nose through the cut-out.
6. From outside, drive the two M2.5 × 6 countersunk screws into the flange's threads. Tighten them in turn until the heads are flush and the gasket is squeezed evenly. The plate is plastic, so stop there.
7. Plug the right-angle plug into the RAK19007 and route its cable down to the board. Close the box as in the main build.

**Test:**
- **No short:** no continuity between VBUS and GND. The connector shell should read as GND.
- **Charging:** a USB-C-to-C charger charges the radio. This proves R1 and R2 work.
- **Data:** a computer sees the RAK4631 as a serial port, or as a UF2 drive after a double reset.

## Open points

- **Carrier board:** not designed yet (KiCad, then JLCPCB).
- **Sled:** not redrawn. The renders only block it in: the RAK19007 turned back and moved about 39 mm toward the top plate.
- **Top plate:** not redrawn for the freed USB-C hole.
- **Plug length:** there are 12 mm between the RAK19007's USB-C and the back of the carrier board. A plug moulding longer than about 10.5 mm, or a straight plug breakout, needs the sled a few mm further back.
- **BLE antenna:** it now stands near the zinc connector. Check its range.
- **Pocket depth:** not proven by a print yet. It sets the gasket squeeze and the nose's flushness; change `POCKET` in `source/plate.py` if needed.

## Options explored and set aside

- **[Bottom-plate options A, B and C](explored/bottom-plate-options):** a rugged USB-C, a flush push-button, and an iPhone-style port and side switch. The rugged Amphenol won, with the switch kept on top.
- **[Locking MUSBR-M1CB](explored/locking-MUSBR-M1CB)** (MUSBRM1CBQ0, for screw-lock cables): its nose is 18.5 mm wide, so its screws sit 23.5 mm apart, only 2.35 mm from the cut-out. Any countersink cuts into the opening, as [images/07-screw-heads.png](images/07-screw-heads.png) shows. The best fit was button heads standing 1.2 mm proud of the face. That folder keeps its plate (plain holes, for button heads), the renders and a view of the connector.

## Files

| Path | What |
|---|---|
| `files/` | The plate to print, STL in mm |
| `models/` | The plate and the connector in box coordinates, for the 3D views |
| `images/` | The pictures above, at 2× |
| `source/plate.py` | Makes the plate (and the connector meshes, given its STL) |
| `source/step_to_stl.py` | Converts Amphenol's STEP to STL |
| `source/scene.html` | The 3D views: `?view=out`, `inside`, `side` or `parts` |
| `source/wiring.html` | The wiring sheet |
| `source/compare_nonlocking.py`, `source/screw_heads.py` | Make the two comparison sheets (HTML) |
| `source/render.cjs` | Saves all the pictures into `images/` |
| `explored/` | The options set aside |

Amphenol's STEP files are not in the repository. Download them from the MUSBRM5C1M0 product page at DigiKey or Amphenol. `models/` holds meshes made from them.

## Making the files again

```bash
pip install numpy trimesh manifold3d build123d
cd variants/lora-bottom-usbc/source
python3 step_to_stl.py MUSBRM5C1M0.stp MUSBR-M5C1_raw.stl
python3 plate.py MUSBR-M5C1_raw.stl
python3 compare_nonlocking.py
python3 screw_heads.py
```

Without an argument, `plate.py` makes the plate only. For the pictures, serve the repository root and run the render script. It needs Playwright with Chromium.

```bash
python3 -m http.server 8771
node variants/lora-bottom-usbc/source/render.cjs
```

The 3D views use the site's three.js and box models in `assets/mockups/`.

## Sources

- Amphenol, MUSBR-M5C1 vertical PCB-mount drawing (P-MUSBR-M5C1-X0), with the recommended panel cut-out: <https://www.mouser.com/catalog/specsheets/Amphenol_06072016_P-MUSBR-M5C1-X0-REVD.pdf>
- Amphenol, MUSBR rugged USB Type-C series: <https://www.mouser.com/datasheet/2/18/2/io_harsh_musb_type_c-3369676.pdf>
- Amphenol, MUSBR-M5CB dual-screw locking drawing (the locking cut-out, 19.05 × 5.55 mm): <https://cdn.amphenol-cs.com/media/wysiwyg/files/drawing/p-musbr-m5cb-x0.pdf>
- DigiKey, MUSBRM1CBQ0 (the locking part explored): <https://www.digikey.co.uk/en/products/detail/amphenol-cs-commercial-products/MUSBRM1CBQ0/25817149>
- Pimoroni, USB Type-C plug breakout (USB 2.0), a pigtail alternative: <https://shop.pimoroni.com/en-us/products/usb-type-c-plug-breakout-usb-2-0>
- Button-head sizes for the screw study: [McMaster](https://www.mcmaster.com/product/91255A081/), [Westfield Fasteners, ISO 7380](https://westfieldfasteners.co.uk/Standards/ScrewBolt_SHBtn_M.html)
