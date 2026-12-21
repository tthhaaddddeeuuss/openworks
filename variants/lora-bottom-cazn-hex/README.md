# LoRa variant: the CAZN USB-C sunk in the bottom plate

A variant of the [LoRa build](../../docs/builds/lora.md). The main build's CAZN USB-C socket moves from the top plate to the middle of the bottom plate. It sits at the bottom of a hex well, under a slotted cap that ends 0.5 mm below the face. Nothing stands proud of that end, so the radio stands upright on a table. On the top plate, the USB-C hole is freed, for example for an external GPS antenna.

**Status:** concept.
- **Plate:** drawn and ready to print.
- **Cap:** [Threaded STL](files/CAZN_slotted_cap_5-8-27_UNS.stl) ready for a resin fit test. Physical fit and sealing are unverified.
- **Inside the box:** not worked out. That covers the CAZN ribbon's route to the board, the board's orientation and the top plate (see [Open points](#open-points)).
- **Site:** this folder is not published on the site.

![The bottom plate from outside](images/01-outside.png)

## Pictures

| | |
|---|---|
| [Outside](images/01-outside.png) | The plate with the cap fitted, and the face seen straight on |
| [Opening it](images/02-coin.png) | A coin standing in the cap's slot |
| [Cap off](images/03-cap-off.png) | The USB-C opening and the CAZN nut at the bottom of the well |
| [Parts](images/04-parts.png) | Pulled apart in assembly order |
| [Slotted cap](images/05-cap.png) | Both faces and a section through the print file |

## How it works

From the face inward:

| Above the floor | Part |
|---|---|
| 13.9 mm (0.5 mm under the face) | Top of the cap |
| 9.8 mm (4.6 mm under the face) | End of the socket's thread, with the cap's gasket on it |
| 4.9 to 13.9 mm | Cap, 4.9 mm overlap including thread reliefs |
| 0 to 3.5 mm | CAZN nut, on the floor |
| 0 to −3 mm | Floor, 3 mm: the thickness CAZN's socket is made for |
| below −3 mm | The socket's gasket and flange, then its housing and ribbon, inside the box |

- **The well** has the nut's own hex shape all the way down: 20.6 mm across the flats against the nut's 20 mm. The nut slides straight down to the floor. Once there, its corners can't pass the well's flats, so it can't turn.
- **The socket** goes in from inside and is turned into the held nut. A spanner could never reach a nut at the bottom of a well this narrow. The floor's hole is therefore round, not CAZN's D-shaped cut-out, so the socket can turn.
- **The cap** is 19 mm across, so it turns freely in the well with 0.8 mm to spare. It rises 0.94 mm per turn and stands about 4 mm proud of the face when it comes free, so the last turns can go by hand.
- **The cup** is the part of the plate behind the face that holds the well. It is hex-shaped, 23.7 mm across the flats, with 1.55 mm walls. The box is 24.0 mm inside, so the cup fits with 0.15 mm to spare on each side.

## Parts to buy

| # | Part | Qty | Note |
|---|---|---|---|
| 1 | Printed bottom plate, [files/hammond1455J_endplate_bottom_CAZN-hex.stl](files/hammond1455J_endplate_bottom_CAZN-hex.stl) | 1 | Replaces the blank bottom plate |
| 2 | CAZN E10T-FT3.1-PWF/MT3.1-NWA socket, with its nut and panel gasket | 1 | The main build's socket. Ribbon length to be decided: 0.1FPC (100 mm) or 0.2FPC (200 mm) |
| 3 | [Slotted cap, resin fit STL](files/CAZN_slotted_cap_5-8-27_UNS.stl) | 1 | See [The cap](#the-cap). It replaces CAZN's E10T-VP-ST dust cap, which this variant doesn't use |
| 4 | Flat gasket for the cap, 15.9 × 8.4 mm, 1 mm thick, silicone or EPDM | 1 | Cut from sheet, or a stock washer of that size |

## The plate

The plate has the same outline as the other end plates (77.9 × 26.9 mm, 3 mm thick, 4 mm corners), so it drops into the Hammond bezel the same way.
- **Well:** a hex 20.6 mm across the flats, with its corners pointing along the plate. It runs 14.4 mm deep, from the face to the floor, with a 0.6 mm chamfer at the face.
- **Floor:** 3 mm thick, with a round 16.1 mm hole for the socket's 5/8" thread.
- **Cup:** a hex 23.7 mm across the flats. It reaches 14.4 mm into the box from the plate's inside face.

Print it like the other plates:
- black ASA (UV-stable outdoors) or PETG;
- 0.2 mm layers, 5 walls or 100 % infill;
- outside face down, no supports. It is 17.4 mm tall.

The floor's inside face, where the socket's gasket seals, prints as a top surface. The floor's outer face, where the nut sits, prints as a short bridge round the hole. Check that the nut sits flat on it, and sand it if not.

## The cap

**[Download the threaded cap STL](files/CAZN_slotted_cap_5-8-27_UNS.stl)** · Print one in resin at 100% in mm. The [assembly model](models/cazn_cap.stl) uses rings for the 3D views. Only the file in `files/` has a continuous helix.

![Coin face, threaded opening and section through the cap with the washer shown in orange](images/05-cap.png)

The coin slot needs a thicker roof than the stock dust cap offers. This version is 19 mm across and 9 mm tall, with 0.4 mm chamfers. The 2.6 × 1.6 mm slot leaves 1.5 mm of solid material over the gasket seat. A 1 euro coin has 0.27 mm total clearance in the slot.

The [CAZN E10T cap](https://www.cazn.com/Dustcover/E10-Dust-Cover-Latch-Threaded.html) uses a 5/8″–27 UNS thread. This sample has a single right-hand start, 0.94074 mm pitch and a 60° internal profile. The 4.9 mm thread zone includes a 0.45 mm lead-in and 0.45 mm of relief at the seat. The first print allows an extra **0.0625 mm radially** over the basic profile to give the cured thread some clearance. That gives a 16.00 mm major diameter and about 14.98 mm minor diameter. Actual clearance depends on the printer, resin and socket.

### First fit

1. The STL opens upwards. Tilt it as needed to drain the cavity. Keep supports off the thread, seat and coin slot. Clean the bore and finish curing before testing.
2. With the socket loose and the washer out, start the cap by hand. Check that it runs freely through the expected travel. Stop at any binding. Check for cured residue and measure the print before adjusting the bore. Scaling the whole STL also changes the pitch.
3. Flex the 15.9 × 8.4 × 1 mm washer past the thread and check it lies flat in the Ø16 × 1 mm seat. The washer is a separate part. The drawing shows first contact with the socket end, before compression.
4. Check the cap in the plate. At first contact the top should sit 0.5 mm below the face with 0.8 mm per side at the flats and 1.4 mm above the nut. Check removal with a coin and make sure the socket stays put.

For a machined cap in POM or anodised 6061, confirm the 5/8″–27 UNS-2B fit with the shop first. The print allowance is specific to this trial. The STL does not certify a 2B thread or a seal.

## Assembly

1. Print the plate. Check that the CAZN nut slides down the well and sits flat on the floor, and that the cap turns freely in the well.
2. Drop the nut down the well onto the floor. Any of its six positions will do.
3. Fit the CAZN panel gasket on the socket. From inside, push the socket through the floor's hole and turn it into the nut by hand.
   - Do this before the ribbon is plugged into anything, so the ribbon can turn with it. That is about 10 turns.
   - Stop when the gasket is evenly squeezed. USB-C plugs go in either way up, so use the last half turn to leave the slot level.
4. Once you have tested it, run a bead of neutral-cure silicone round the flange's edge on the floor. That stops the socket working loose as the cap is screwed on and off.
5. Fit the flat gasket and start the cap by hand. Use the coin for the final turns and stop when the gasket seats.

**Tests:**
- **Cable:** a USB-C cable plugs fully home. Its overmould has to be under about 20 mm across to reach into the well.
- **Cap:** it comes off with a coin and the last turns by hand.
- **Standing:** the radio stands upright on this end.

## Open points

- **Cap:** test the resin sample on the actual socket and check washer compression. A production drawing or STEP is still needed for CNC.
- **Socket:** it isn't locked against turning by a flat, only by how tightly it is screwed into the held nut. If it works loose, add the silicone bead from step 4.
- **Inside the box:** not worked out.
  - The cup and socket reach about 29 mm into the box from the face, before the ribbon.
  - The main build has the RAK19007's USB-C facing the top plate. From here, either the board turns round, as in [lora-bottom-usbc](../lora-bottom-usbc/), or the socket needs the 200 mm ribbon.
  - The BLE antenna can still sit inside this plate, beside the cup: the cup only takes up the middle 27.4 mm.
- **Top plate:** not redrawn for the freed USB-C hole.
- **Water:** standing up, the well faces down and drains. Lying flat, water can sit round the cap. Check both gaskets for leaks before relying on them. This variant has no verified ingress rating.

## Options set aside

- **A round well with two finger lobes,** keeping CAZN's strapped dust cap. It was dropped because the nut, 22.5 mm across its corners, could never have got down the 20.7 mm round well to its pocket. The lobes cleared at most four of its six corners. The hex well fixes that and needs no lobes.
- **[lora-bottom-usbc](../lora-bottom-usbc/):** an Amphenol MUSBR-M5C1 USB-C, flush with the face, with no cap.

## Files

| Path | What |
|---|---|
| `files/` | Bottom plate and resin cap in mm, both with the outside face down |
| `models/` | The plate, CAZN socket, nut, cap, cap gasket and a 1 euro coin, in box coordinates, for the 3D views; `dims.json` holds the key sizes |
| `images/` | The pictures above, at 2× |
| `source/plate.py` | Makes the plate STL and assembly models and checks the nut's way down the well |
| `source/cap.py` | Builds the threaded fit STL from `models/dims.json` using Python 3.8+ |
| `source/check_cap.py` | Checks the exported solid, helix, slot, well, nut and coin with NumPy |
| `source/scene.html` | The 3D views: `?view=out`, `coin`, `open` or `parts` |
| `source/render.cjs` | Saves assembly pictures 01–04. Picture 05 is a separate section of the print STL. |

## Making the files again

```bash
pip install numpy trimesh manifold3d
cd variants/lora-bottom-cazn-hex/source
python3 plate.py
python3 cap.py
python3 check_cap.py
```

To rebuild just the cap, run `python3 cap.py` in `source/` with the checked-in `models/dims.json`. The checker reads the STL back and samples the bore in 96 radial sections. It checks the nominal geometry of this print against the plate and reference parts. Physical fit still needs the checks above.

For the four assembly pictures, serve the repository root and run the render script. It needs Playwright with Chromium.

```bash
python3 -m http.server 8771
node variants/lora-bottom-cazn-hex/source/render.cjs
```

The 3D views use the site's three.js and its Hammond box models in `assets/mockups/`.

## Sources

- [CAZN Electrics](https://www.caznelectrics.com/): the E10T-FT3.1 socket and E10T-VP-ST cap drawings. They give the 5/8"-27 UNS thread, the 20 mm nut and the 20.5 mm flange; the main build models its CAZN parts from them.
- [The LoRa build](../../docs/builds/lora.md), whose parts list and enclosure this varies.
