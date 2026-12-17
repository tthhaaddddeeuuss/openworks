---
title: LoRa
parent: Builds
nav_order: 1
---

# LoRa
{: .no_toc }

Draft
{: .label .label-yellow }

One body-worn 868 MHz Meshtastic radio in a rugged aluminium box, paired to an iPhone or iPad through iTAK.
{: .fs-6 .fw-300 }

This radio build is written for builders in France: suppliers, prices and radio rules are French and EU (see [Regulations]({% link docs/guides/regulations.md %})).

---

## Summary

Build one body-worn radio on Meshtastic: a RAK4631 core on a RAK19007 base board inside a black Hammond aluminium box with 3D-printed end plates and a quality LoRa blade antenna, paired to iPhone and iPad through the Meshtastic app. The radio has no GPS of its own: it takes its position from the paired phone. Expect roughly €140 in parts. I will ultimately present a 1W repeater as a separate build.

| Decision | Choice | Why |
| --- | --- | --- |
| Mesh firmware | Meshtastic 2.7.x stable, 2.8.x when it leaves alpha | Only open stack with a native TAK bridge on iOS; MeshCore has no TAK path |
| Radio | RAK4631 (nRF52840 + SX1262, 22 dBm) on RAK19007 | Low power, Bluetooth to the phone, which supplies the position; already inside the EU power limit |
| Enclosure | Hammond 1455 series black aluminium box with 3D-printed end plates, sealed on/off switch, metal knob | Off-the-shelf metal body; only the two end plates are printed: the top one carries the antenna, the switch and the USB-C, the bottom one is blank |
| Antenna | Taoglas TD.95.6H31 868 MHz blade on an N bulkhead | Ground-independent dipole that suits a small metal box; IP67; no GPS antenna, since the phone gives the position |
| Power | Flat \~3,000 mAh LiPo under the board, CAZN IP67 threaded USB-C socket with a dust cap on the top plate | A week or more per charge, to be measured |

Assumptions: you are in France, want text, position and markers (not voice), and your team uses Apple or Android devices.

## Design: Hammond 1455 with printed end plates

Each radio lives in a [Hammond 1455J1201BK](https://www.hammfg.com/part/1455j1201bk), a black anodised aluminium box, with Hammond's two aluminium end plates swapped for 3D-printed ones. The top plate carries, from left to right seen from outside, the Taoglas TD.95 LoRa blade on an N bulkhead, the on/off switch with a metal knob, and a threaded CAZN USB-C socket with its dust cap. The bottom plate is printed blank: the BLE antenna is stuck inside it, where the plastic lets Bluetooth out of the aluminium box. The 3D mock-up below shows the box with the antenna, the Kilo knob and the dust cap fitted. Drag to orbit, scroll or pinch to zoom. [Open it full screen]({{ '/assets/mockups/lora-endplate/' | relative_url }}).

<iframe id="lora-endplate-mockup" src="{{ '/assets/mockups/lora-endplate/' | relative_url }}" title="3D mock-up of the Hammond 1455J1201BK end plates" loading="lazy" style="width:100%;height:562px;border:1px solid #eeebee;border-radius:4px;"></iframe>
<div class="mockup-controls" data-mockup-frame="lora-endplate-mockup">
  <label><input type="checkbox" data-target="mated" checked> Mated parts (antenna, knob, cap)</label>
  <label><input type="checkbox" data-target="xray" checked> See-through box</label>
  <span class="mockup-views">
    <button type="button" class="btn" data-target="vIso">3/4 view</button>
    <button type="button" class="btn" data-target="vTop">Plate face</button>
    <button type="button" class="btn" data-target="vSide">Side</button>
  </span>
</div>

### Open points

- The CAZN USB-C socket and its dust cap are modelled from CAZN's drawings. The drawings give no cap height, so the model's is an estimate, and CAZN lists no prices: check the fit and the cost on the first unit.
- The RAK19007 is turned so its own USB-C faces the top plate, and sits at the bottom end of the box to leave the socket's ribbon room to fold. Order the 100 mm FPC version (0.1FPC); check the fold on the first unit.
- The aluminium box shields the RAK's BLE PCB antenna, so it is stuck inside the printed bottom plate: check pairing with the box closed.
- The box is IP54: splash and dust resistant, not submersible. Fit the N bulkhead's O-ring and the socket's gasket, and keep the dust cap on.

## Bill of materials

Each radio is built from RAK's EU868 Meshtastic Starter Kit (the RAK19007 base board and RAK4631 core, no GNSS module), in the Hammond box with the panel hardware below. Prices are approximate.

### Per node

| Part | Item | Qty | Price |
| --- | --- | --- | --- |
| Core + base | [WisBlock Meshtastic Starter Kit](https://store.rakwireless.com/products/wisblock-meshtastic-starter-kit), EU868 | 1 | $24.99 |
| Enclosure | [Hammond 1455J1201BK](https://www.hammfg.com/part/1455j1201bk), black aluminium | 1 | €18 |
| End plates | Printed top plate and blank bottom plate | 1 set | ≈ €1 of filament |
| Power switch | Grayhill 56SD36-01-2-AJN, sealed rotary | 1 | €30 |
| Knob | [Kilo DDS-50-4-6](https://www.digikey.com/en/products/detail/kilo-international/DDS-50-4-6/305314), black metal | 1 | €14 |
| USB-C | [CAZN E10T-FT3.1-PWF/MT3.1-NWA-0.1FPC](https://www.caznelectrics.com/), IP67 threaded panel socket with a 100 mm FPC to a USB-C plug | 1 | ≈ €15 |
| Dust cap | [CAZN E10T-VP-ST](https://www.caznelectrics.com/), threaded, on a strap with a ring | 1 | ≈ €2 |
| RF pigtail | I-PEX to N female bulkhead, 100–150 mm | 1 | ≈ €6 |
| Screws and seals | #6 × 1/2" countersunk self-tapping screws, O-ring for the N bulkhead | 8 + 1 | ≈ €3 |
| Carrier | Printed sled, 4 M2.5 × 3 mm spacers, 4 M2.5 × 8 mm countersunk screws and nuts | 1 set | ≈ €2 |
| Battery | 3.7 V flat LiPo, ≈ 3,000 mAh, JST PH 2.0 plug | 1 | ≈ €12 |
| Battery lead | JST PH 2.0 lead pair | 1 | ≈ €2 |
| LoRa antenna | [Taoglas TD.95.6H31](https://www.digikey.ie/en/products/detail/taoglas-limited/TD-95-6H31/13534304) blade, 868/915 MHz dipole, 1.33 dBi, N male | 1 | €14.21 |
| BLE antenna | PCB antenna from the kit | 1 | Included |

The RAK4631 3D models (STEP) for every board are linked from the starter-kit page; download them before starting CAD.

## Notes on antennas

The single biggest range upgrade is an antenna actually tuned to 868 MHz and worn high. Fro my own tests, gain matters less than tuning; a well-matched 3 dBi antenna beats a mistuned 6 dBi one. At 869.5 MHz the wavelength is about 34.5 cm, so a quarter-wave element is about 8.6 cm and a half-wave about 17 cm. That means you cannot expect a short stubby antenna to work reliably.

| Role | Antenna | Length / gain | Why | Approx. price |
| --- | --- | --- | --- | --- |
| Daily carry (default) | [Taoglas TD.95.6H31](https://www.digikey.ie/en/products/detail/taoglas-limited/TD-95-6H31/13534304) blade, 868/915 MHz dipole, N male | 228 mm, 1.33 dBi, 57% efficiency, IP67 | Ground-independent dipole, so it works on a small metal box; screws straight onto the N bulkhead | €14.21 |
| Tactical alternate | [Taoglas FW.86.B.NTY.M Meteor](https://www.digikey.gr/en/products/detail/taoglas-limited/FW-86-B-NTY-M/7035227), 868 MHz flexible whip, N male | 243 mm, 3.5 dBi listed, IP67 | Flexible whip shrugs off knocks and snags; same N mount | €18.11 |

The Meteor needs a metal ground plane to perform; the TD.95 blade does not, which is why it is the default on this small box.

There is no GNSS module and no GPS antenna. The Meshtastic app sends the phone's position to the radio, which shares it with the mesh. With the phone switched off or out of Bluetooth range, the radio still passes messages but sends no position of its own. More antenna options, and the connector rules for every radio, are on the [Antennas]({% link docs/hardware/antennas.md %}#connector-discipline-and-testing) page.

## Notes on power

A flat ~3,000 mAh LiPo under the board should last a week or more, since no GNSS module draws current; log the real figure in the 24 h idle test. The RAK19007 charges it from USB-C at up to about 600 mA, so a full charge takes 5–6 hours. Its solar input takes 5 V panels only; a 12 V panel destroys the charger.

| Option | Size | Pros | Cons | Use for |
| --- | --- | --- | --- | --- |
| Flat LiPo \~3,000 mAh (e.g. 8–10 mm × 40 × 60 mm class) | Sits under the RAK19007 footprint | Best size-to-runtime | Not field-swappable | Under the board, if the stack fits the box's 24 mm height |
| External USB-C power bank via tether cable | Any | Long missions, no internal heat | Cable to manage | Extended ops |

Never charge a LiPo below 0 °C, and expect less capacity in the cold: keep the radio inside a jacket or pouch in winter.

## Enclosure: Hammond 1455J1201BK with printed end plates

Buy the box, print the two end plates and the sled, fit the connectors to the top plate, then slide the carrier in and screw the plates on. The [3D mock-up](#design-hammond-1455-with-printed-end-plates) shows the finished top end.

### The box

The [Hammond 1455J1201BK](https://www.hammfg.com/part/1455j1201bk) is an extruded black anodised box with internal side walls that can hold a belly plate that secures the RAK boards. It comes with two 1.5 mm thick aluminium end plates that we replace with 3D-printed parts. I consider it dust and splash resistant, not waterproof. It costs about €18 ex VAT, a significantly cheaper option than fully 3D-printed enclosures (100 - 140 euros). The 3D view below, built from Hammond's own models, shows the box as it comes; tick "Exploded view" to pull it apart into body, bezels, end plates and screws. [Open it full screen]({{ '/assets/mockups/hammond-box/' | relative_url }}), or see [Hammond's photos and drawing](https://www.hammfg.com/part/1455j1201bk).

<iframe id="hammond-box-mockup" src="{{ '/assets/mockups/hammond-box/' | relative_url }}" class="box-mockup" title="3D mock-up of the Hammond 1455J1201BK box" loading="lazy"></iframe>
<div class="mockup-controls" data-mockup-frame="hammond-box-mockup">
  <label><input type="checkbox" data-target="explode"> Exploded view</label>
</div>

### Files to print

Hammond's end plates are blank aluminium. The printed top plate carries the antenna connector, the switch and the USB-C; the printed bottom plate is blank, so the BLE antenna stuck inside it can reach the phone; the sled holds the boards and battery in the box's slots.

| File | Plate | Holes | Engraving |
| --- | --- | --- | --- |
| [hammond1455J\_endplate\_D\_top\_LORA-PWR-USB.stl]({{ '/assets/files/lora/hammond1455J_endplate_D_top_LORA-PWR-USB.stl' | relative_url }}) | Top | N Ø16.3 D-flat, switch Ø6.6 in a Ø14.5 pocket, USB-C Ø16.0 D-flat | O and I beside the knob |
| [hammond1455J\_endplate\_D\_blank.stl]({{ '/assets/files/lora/hammond1455J_endplate_D_blank.stl' | relative_url }}) | Bottom | Screw holes only; the BLE antenna is stuck inside | None |
| [hammond1455J\_carrier\_sled\_RAK19007.stl]({{ '/assets/files/lora/hammond1455J_carrier_sled_RAK19007.stl' | relative_url }}) | Carrier sled | 4 × M2.5, countersunk on the cell side; 12 cable-tie slots; a slot for the cell's lead | None |

<div class="stl-grid">
  <figure>
    <iframe src="{{ '/assets/mockups/stl-viewer/' | relative_url }}?f=hammond1455J_endplate_D_top_LORA-PWR-USB.stl" title="3D view of the top end plate" loading="lazy"></iframe>
    <figcaption>Top plate: LoRa N, switch and USB-C</figcaption>
  </figure>
  <figure>
    <iframe src="{{ '/assets/mockups/stl-viewer/' | relative_url }}?f=hammond1455J_endplate_D_blank.stl" title="3D view of the blank bottom end plate" loading="lazy"></iframe>
    <figcaption>Bottom plate: blank</figcaption>
  </figure>
  <figure>
    <iframe src="{{ '/assets/mockups/stl-viewer/' | relative_url }}?f=hammond1455J_carrier_sled_RAK19007.stl&amp;up=z" title="3D view of the carrier sled" loading="lazy"></iframe>
    <figcaption>Carrier sled, as printed: board side down, LiPo cradle up</figcaption>
  </figure>
</div>

Drag a view to turn the plate. Click a file name in the table to download it: binary STL in millimetres, outside face down and ready to slice. On the top plate the N hole is 22.8 mm left of centre and the USB-C hole 22.8 mm right, seen from outside, with both flats on the same edge; the N hole is 16.3 mm with a 15.25 mm flat, and the USB-C hole is CAZN's cutout (Ø15.8 with a 15.0 mm flat) opened to 16.0 and 15.15 mm for printing. Both plates are 77.9 × 26.9 mm with 4 mm corners, so they drop into the pocket of Hammond's bezel (78.13 × 27.13 mm, 4 mm corners) with 0.1 mm to spare all round.

The carrier sled holds the boards and the battery. Print it board side down in PETG or ASA, without supports. The board stands on four 3 mm spacers, held by M2.5 × 8 mm countersunk screws from below and nuts on top, and the cell is foam-taped into the cradle, which takes cells up to about 50 mm wide. The sled is 96 mm long: it reaches to about 2 mm from the bottom plate and stops short of the connectors on the top plate. The board sits at the bottom end with its USB-C facing the top plate, and the cell's lead comes up through the slot just past it. The sled's four holes match the RAK19007's mounting holes in RAK's 3D model, as the drawing below shows; they look mirrored in the viewer above because the sled is shown as printed, board side down.

![Drawing of the RAK19007 outline from RAK's 3D model laid over the sled's deck: on the left as fitted, board side up with the top plate on the right, all four board holes on the sled's holes and the USB-C facing the top plate; on the right as printed, cradle side up, the same pattern mirrored]({{ '/assets/images/lora/sled-holes.png' | relative_url }})
The RAK19007's holes on the sled. Hole labels are board coordinates in millimetres, as in RAK's model.

There are three ways to make the end plates:

- **3D print them**, yourself or through [JLCPCB's 3D printing service](https://jlc3dp.com/): upload the STL files as they are. Use black ASA (UV-stable outdoors) or PETG, 0.2 mm layers and 5 walls or 100 % infill; each plate takes about 30 minutes on a home printer.
- **CNC machine the top plate** in aluminium through [JLCPCB's CNC service](https://jlccnc.com/) for a metal finish like Hammond's own plates. JLCPCB recommends STEP files for CNC work rather than STL ([JLCCNC file formats](https://jlccnc.com/help/article/introduction-of-stl-stp-file-formats)). Upload [hammond1455J\_endplate\_D\_top\_LORA-PWR-USB\_CNC.step]({{ '/assets/files/lora/hammond1455J_endplate_D_top_LORA-PWR-USB_CNC.step' | relative_url }}) with its [drawing (PDF)]({{ '/assets/files/lora/hammond1455J_endplate_D_top_LORA-PWR-USB_CNC.pdf' | relative_url }}), and order 6061 aluminium with a black anodised finish. The STEP matches the printed top plate except for the USB-C hole: it is Ø15.85 with a 15.05 mm flat, the middle of CAZN's cut-out (Ø15.8 +0.1/0, flat 15.0 +0.1/0), so it is never under size after anodising. The drawing asks for +0.05/0 on that hole, tighter than a general tolerance, so upload it too. Keep the bottom plate printed: the BLE antenna inside it needs the plastic to reach the phone.
- **Drill Hammond's own top plate.** The box comes with two 1.5 mm aluminium end plates. Print the [1:1 drilling template]({{ '/assets/files/lora/hammond1455J_drilling_template_1to1.pdf' | relative_url }}) (PDF, A4) at 100 %, check its 100 mm scale bar with a ruler, tape the drawing to the outside of the plate over the screw holes, then centre-punch and drill. The template's "How to use" notes list each step. Print the blank bottom plate all the same: an aluminium one would shield the BLE antenna.

Whichever way you choose, test-fit the N bulkhead, switch, USB-C socket, dust cap and screws on a first plate before making the final set.

### Parts to buy (1 EUD + spares)

Quantities are for one radio plus spares. Every shop below lists France or the EU in its shipping options, but stock changes: check the cart before paying.

**Electronics**

- [ ] **WisBlock Meshtastic Starter Kit, EU868** × 1 — [RAK store](https://store.rakwireless.com/products/wisblock-meshtastic-starter-kit) ($24.99 at last check, ships worldwide); the RAK19007 and RAK4631 only, so skip the GNSS add-ons. EU alternative: [PileupDX](https://pileupdx.com/product/wisblock-meshtastic-starter-kit/) (€45.90, backorder)
- [ ] **Grayhill 56SD36-01-2-AJN** sealed rotary switch × 1 (+1 spare) — Mouser.fr, or Farnell France (order code 1190380)
- [ ] **3.7 V flat LiPo, about 3,000 mAh, with protection board and JST PH 2.0 plug** × 1 (+1) — 8–10 × 40 × 60 mm class, from any EU LiPo shop. It goes in the sled's cradle under the RAK19007; if it does not fit on a test fit, fall back to a 504050 cell. Check polarity against the RAK socket
- [ ] **2.0 mm JST PH male/female lead pair** × 1 (+1) — any EU electronics shop; spliced through the switch

**Antennas and RF**

- [ ] **Taoglas TD.95.6H31 blade, 868/915 MHz dipole, N male** × 1 — [DigiKey IE](https://www.digikey.ie/en/products/detail/taoglas-limited/TD-95-6H31/13534304) (€14.21 ex VAT). 228 mm, 1.33 dBi, IP67; screws onto the top plate's N bulkhead and needs no ground plane
- [ ] **I-PEX (U.FL) to N female bulkhead pigtail, 100–150 mm** × 1 (+1) — any RF cable shop. Rear-mount bulkhead with a D-flat on its 5/8"-24 thread, an O-ring, a washer and a nut; the plate's hole is Ø16.3 mm with a 15.25 mm flat, so check the bulkhead's own cutout before printing. It plugs into the RAK4631's LoRa U.FL

**Case hardware**

- [ ] **Hammond 1455J1201BK** × 1 — [RS](https://ie.rs-online.com/web/p/general-purpose-enclosures/7732953), stock no. 773-2953 (€17.80 ex VAT); black anodised aluminium, 120 × 78 × 27 mm, comes with two aluminium end plates, ABS bezels and screws
- [ ] **Kilo DDS-50-4-6 metal knob** × 1 — [DigiKey](https://www.digikey.com/en/products/detail/kilo-international/DDS-50-4-6/305314), part 226-4020-ND (€14.44 ex VAT at DigiKey FR); black matte, knurled, arrow on the skirt, 1/8" bore for the Grayhill shaft, two 6-32 set screws
- [ ] **CAZN E10T-FT3.1-PWF/MT3.1-NWA-0.1FPC USB-C socket** × 1 (+1) — [CAZN](https://www.caznelectrics.com/). IP67 rear-mount socket with a 5/8"-27 thread, a gasket and a nut, and a 100 mm FPC ending in a straight USB-C plug. Take the 0.1FPC: the board's USB-C faces the top plate, so the 100 mm ribbon reaches it with its spare length folded flat on the deck; the 200 mm 0.2FPC would leave too much to stow
- [ ] **CAZN E10T-VP-ST dust cap** × 1 (+1) — [CAZN](https://www.caznelectrics.com/). Screws onto the socket's thread; its strap ring goes under the socket's nut
- [ ] **#6 × 1/2" countersunk self-tapping screws** (or ST3.5 × 13 countersunk, ISO 7050) × 8 (+4) — any fastener shop; the box's own 3/8" screws are 1.5 mm short with a 3 mm printed plate
- [ ] **4 M2.5 × 3 mm spacers, 4 M2.5 × 8 mm countersunk screws and 4 M2.5 nuts** × 1 set — any fastener shop. The RAK19007's mounting holes are 2.7 mm in RAK's 3D model, which suits M2.5
- [ ] **Spare O-ring for the N bulkhead** × 1 (+2) — sized to its 5/8"-24 thread, if the pigtail's own is missing or flattened


### Assembly

The boards ride on the printed sled, which slides into the board slots along the box's side walls, with the flat LiPo in the cradle under it. Each 3D viewer below shows a group of steps. Click a step number to change step, drag to turn, scroll or pinch to zoom, and untick "Exploded view" to put the parts together; [open the viewer full screen]({{ '/assets/mockups/lora-assembly/' | relative_url }}). The pictures under each viewer show the same build with labels. The RAK boards, the Grayhill switch, the Taoglas antenna and the Hammond box are their makers' own 3D models; the Kilo knob, the CAZN socket and its dust cap are drawn from their drawings; the N bulkhead, the cell, the leads, nuts and spacers are approximate.

#### Carrier sled

<iframe id="lora-asm-1" src="{{ '/assets/mockups/lora-assembly/' | relative_url }}?v=1&amp;embed" class="asm-mockup" title="3D assembly steps 1 to 3: the carrier sled" loading="lazy"></iframe>
<div class="mockup-controls" data-mockup-frame="lora-asm-1">
  <label><input type="checkbox" data-target="explode" checked> Exploded view</label>
</div>

1. Fit the RAK4631 in the core slot and fix it with its four screws. The other WisBlock slots stay empty.
2. Put a 3 mm spacer on each of the sled's four holes and lay the RAK19007 on them at the end away from the finger notch, its USB-C facing the notch. Push an M2.5 × 8 mm countersunk screw up through each hole from the cradle side and tighten a nut on top. The holes are not on a rectangle (one sits 2 mm further into its corner), so the board only fits one way round.
3. Turn the sled over and foam-tape the flat LiPo into the cradle, against its long wall, with its lead at the finger-notch end. Push the lead up through the slot just past the board's USB-C.

![3D view of the RAK stack: the RAK4631 core fitted to the RAK19007 base board, with the two U.FL sockets, the USB-C that faces the top plate, battery JST and mounting holes labelled]({{ '/assets/images/lora/rak-stack.jpg' | relative_url }})
The RAK4631 core on the RAK19007 base board.

![Exploded 3D view of the RAK stack: the RAK4631 lifted above the core slot, with its four fixing screws above the holes]({{ '/assets/images/lora/rak-stack-exploded.jpg' | relative_url }})
The same stack pulled apart: the core plugs onto its slot's connector and is held by four screws.

![3D view of the printed carrier sled: on the left, the RAK19007 on 3 mm spacers with nuts on top, the tongues, cable-tie slots, lead slot and finger notch; on the right, the sled turned over, with the LiPo sliding into a cradle that has one long wall and countersunk holes]({{ '/assets/images/lora/carrier-sled.jpg' | relative_url }})
The printed carrier sled: board side on the left, turned over on the right with the cell going into the open cradle.

#### Top plate and leads

<iframe id="lora-asm-2" src="{{ '/assets/mockups/lora-assembly/' | relative_url }}?v=2&amp;embed" class="asm-mockup" title="3D assembly steps 4 and 5: the top plate and its leads" loading="lazy"></iframe>
<div class="mockup-controls" data-mockup-frame="lora-asm-2">
  <label><input type="checkbox" data-target="explode" checked> Exploded view</label>
</div>

{: start="4" style="counter-reset: step-counter 3"}
4. Top plate, seen from outside, left to right: push the N bulkhead through its hole from the inside with its O-ring against the plate, then fit the washer and nut outside. Fit the Grayhill switch from the inside, seated in its pocket, then its nut outside. Push the CAZN USB-C socket through from the inside on its gasket, slip the dust cap's ring over the thread outside, tighten the nut over it and screw the cap on. Line all three D-flats up with the printed flats, on the plate's edge nearest the O and I marks. Splice the battery lead through the switch and set its end stops for a two-position throw.
5. Hold the top plate a few centimetres from the carrier's top end. Plug the N pigtail into the RAK4631's LoRa U.FL, the battery lead into the RAK19007's JST socket and the BLE antenna into the RAK4631's BLE U.FL. Fold the CAZN ribbon's spare length flat on the deck between the board and the top plate, give it a half twist across the deck and push its plug into the RAK19007's USB-C, which faces the top plate.

#### Closing the box

<iframe id="lora-asm-3" src="{{ '/assets/mockups/lora-assembly/' | relative_url }}?v=3&amp;embed" class="asm-mockup" title="3D assembly steps 6 to 8: closing the box" loading="lazy"></iframe>
<div class="mockup-controls" data-mockup-frame="lora-asm-3">
  <label><input type="checkbox" data-target="explode" checked> Exploded view</label>
</div>

{: start="6" style="counter-reset: step-counter 5"}
6. Feed the BLE antenna through the box from the top end, then slide the carrier into the second board slot from the bottom, cell side down, the ribbon riding on the deck.
7. Fit Hammond's bezel over the top end, then the top plate with four #6 × 1/2" countersunk screws. Push the Kilo knob onto the switch shaft with its arrow at O and tighten one set screw on the shaft flat, then screw the TD.95 blade onto the N bulkhead by hand.
8. At the bottom end, peel the BLE antenna's backing and stick it inside the blank bottom plate, then fit the bezel and the plate with its four screws.

![3D view of the layout inside the box with the top wall cut away: the printed sled in the board slots, the pigtail from the N bulkhead, the battery lead through the switch, the CAZN USB-C socket on the top plate with its ribbon folded flat on the deck and twisted into the board's USB-C, the board at the bottom end, and the BLE antenna stuck inside the blank bottom plate]({{ '/assets/images/lora/enclosure-layout.jpg' | relative_url }})
The layout with the top wall cut away. The top plate is on the right, the bottom plate on the left.

![3D view of closing the box: the carrier sliding into the board slots from the top end, the top plate pulled forward on its pigtail, battery lead and USB-C ribbon, and the blank bottom plate pulled away with the BLE antenna inside it]({{ '/assets/images/lora/final-assembly.jpg' | relative_url }})
Closing the box: the carrier in from the top end, the top plate, then the bottom plate last.

### Using it

- Turn the knob arrow to I for on and O for off; both marks are engraved in the plate beside the knob.
- USB-C charges and programs the radio; with USB connected it powers on even at O, but only charges the battery at I. Screw the dust cap back on afterwards.
- Keep the blade on the N socket whenever the radio is on: a LoRa radio that transmits without an antenna can damage itself.
- Position comes from the paired iPhone, so keep the Meshtastic app sharing its location.
- Put the ID label on the flat face of the box.
- The box is IP54: dust and splash resistant, not waterproof.

## System architecture

Each operator's iPhone pairs over Bluetooth with one EUD radio; the radios form a private LoRa mesh. A base radio on a Mac or Pi can later feed the same picture to TAK screens on a LAN.

![System architecture: one EUD and an optional base station]({{ '/assets/images/lora/architecture.svg' | relative_url }})

TAK traffic never leaves the phone except through its own radio, because the Meshtastic app's TAK server only accepts connections from the same device.

| Node | Hardware | Meshtastic role | Paired with |
| --- | --- | --- | --- |
| EUD × 1 | RAK19007 + RAK4631 | TAK | One operator iPhone or iPad, which also gives it its position |
| Base radio (optional) | RAK19007 + RAK4631 on USB | TAK | Mac or Raspberry Pi |

Meshtastic is chosen over MeshCore because it is the only one with a native TAK bridge on iOS; MeshCore can still be flashed to the same RAK hardware later if you change your mind.

## Firmware and configuration

Run Meshtastic 2.7.x stable on all nodes for position and GeoChat over TAK; move to 2.8.1+ when it reaches stable to gain markers, shapes, routes and CASEVAC ([Chaos Koalas, verified Oct 2026](https://chaoskoalas.com/advanced-guides/meshtastic-atak-integration/)). Configure one node by hand, export its config, then clone it to the others.

| Firmware | TAK wire format | What crosses the mesh |
| --- | --- | --- |
| 2.7.x (stable/beta) | V1 | Position (PLI) and GeoChat |
| 2.8.1+ (alpha as of Oct 2026) | V2 | Adds shapes, markers, routes, aircraft, CASEVAC, emergency, tasks |

### Settings per role

| Setting | EUD |
| --- | --- |
| Region | EU\_868 |
| Preset | SHORT\_FAST (or MEDIUM\_FAST) |
| Role | TAK |
| Rebroadcast mode | LOCAL\_ONLY |
| Hop limit | 3 |
| GPS mode | Not present: the phone gives the position |
| Smart position | On |
| LED heartbeat | Off |
| Ignore MQTT / uplink | On / off |
| TX power | Default (22 dBm) |

The radio has no GPS, so TAK\_TRACKER, the role for a radio carried without a phone, does not suit it. Without its phone it stays on the mesh but sends no position.

### Step-by-step: flash and set up the radio

Allow about 30 minutes. Do this on the bare board, before you close the case, so the reset button is easy to reach. No command line is needed except for the optional backup in Part 6.

You need:

- The Mac with **Chrome or Edge** (the web flasher does not work in Safari)
- The USB-C cable from the RAK kit (some USB-C cables carry power only and will not work)
- Your iPhone with the [Meshtastic app](https://apps.apple.com/app/meshtastic/id1586432531) installed
- An antenna on the LoRa connector before the board is powered: a LoRa radio that transmits without an antenna can damage itself

### Part 1: Install the firmware (on the Mac)

1. Plug the board into the Mac with the USB-C cable.
2. Double-press the reset button on the RAK19007 base board: two presses within about half a second. A drive called **RAK4631** appears in Finder. This is the board's bootloader mode; one single press leaves it again.
3. In Chrome, open [flasher.meshtastic.org](https://flasher.meshtastic.org). Pick the device **RAK WisBlock 4631** and the latest **stable** firmware (2.7.26 when this was written; skip anything marked Alpha). For this board the flasher gives you a file ending in **.uf2**.
4. Drag the .uf2 file onto the RAK4631 drive. The board copies it, reboots and the drive disappears. If macOS says the disk was not ejected properly, ignore it: that is normal here.
5. Unplug the board if you like; it runs from the battery or from any USB power.

If it goes wrong:

- **No RAK4631 drive appears:** double-press faster, try another cable, and check the chip label. A board labelled **RAK4631-R** needs a one-time [bootloader conversion](https://meshtastic.org/docs/getting-started/flashing-firmware/nrf52/convert-rak4631r/) first.
- **The radio crashes or keeps rebooting after flashing:** do a [factory erase](https://meshtastic.org/docs/getting-started/flashing-firmware/nrf52/nrf52-erase/) (copy the erase .uf2 onto the same drive), then repeat steps 2–4.

### Part 2: Pair the radio with the iPhone

1. Open the Meshtastic app. The first launch walks you through permissions; allow Bluetooth, Local Network, Location and Notifications (iTAK needs Local Network later).
2. On the **Connect** screen, tap the radio. It is named Meshtastic plus four characters.
3. Enter the pairing PIN. Radios without a screen use **123456** until you change it in Part 3.
4. A new radio has no region yet, so the app opens a short setup for region, preset and name. Choose:
   - Region: **EU\_868**
   - Preset: **SHORT\_FAST** (all radios must use the same one)
   - Long name **ALPHA-1** and short name **A1**
5. The radio reboots. Wait for the app to reconnect.

### Part 3: Apply the team settings

Go to **Settings**, select the connected radio, and open each page below. Tap **Save** on every page; the radio may reboot after some changes. The values are those of the settings table above.

| Settings page | What to set |
| --- | --- |
| Device | Role **TAK**; Rebroadcast mode **LOCAL\_ONLY**; turn off the LED heartbeat |
| LoRa | Check region EU\_868 and preset SHORT\_FAST; Hop limit **3**; **Ignore MQTT** on; leave TX power at default |
| Position | GPS mode **Not present**; **Smart position** on. Then, in the app's own settings, turn on **Provide location to mesh** so the iPhone gives the radio its position |
| Bluetooth | Pairing mode **Fixed PIN**; choose a new 6-digit PIN and write it on the radio's label |

### Part 4: Create the team channel

1. Open **Settings → Channels** and tap the primary channel (number 0).
2. Rename it **TEAM1** and generate a **new random key**. This replaces the public default channel, so outsiders cannot read your traffic.
3. Make sure MQTT uplink and downlink are off for this channel, then save.
4. Tap **Share Channels**. The app shows a QR code and a link that carry the channel, its key and the LoRa settings. Take a screenshot and keep it as safely as a password, for example in your password manager.

### Part 5: Check that the radio talks

1. Put a second Meshtastic node (borrowed, or the base-station kit) on the same channel: while connected to it, open the shared TEAM1 link or scan its QR code, and choose to **replace** the channels, not add them. Keep it a few metres from your radio.
2. On your iPhone, send a message on TEAM1. It should reach the second node, and its node list should show your radio with a signal reading (SNR).
3. Check that your radio appears on the second node's map at the iPhone's position. If it does not, check that the app has Location permission and is providing its location to the mesh.

### Part 6: Back up the radio's settings (optional, Mac Terminal)

A backup lets you restore a radio after a factory erase in seconds. Install the [Meshtastic command-line tool](https://meshtastic.org/docs/software/python/cli/installation) once, using Homebrew:

```bash
brew install pipx
pipx ensurepath
pipx install "meshtastic[cli]"
```

Close and reopen Terminal, plug the radio in by USB, and save its settings:

```bash
meshtastic --export-config > alpha1.yaml
```

The file contains the channel key: store it with the QR screenshot, not in a shared folder. To restore later, run `meshtastic --configure alpha1.yaml`.

Later firmware updates do not need the cases opened: the iOS app can update nRF52 radios such as the RAK4631 over Bluetooth, and restarts an update that stalls ([what's new in the Apple app](https://meshtastic.org/docs/software/apple/user/whats-new/)).

OPSEC basics: delete the default LongFast channel, never enable MQTT uplink on team channels, and remember LoRa is easy to detect even when the content is encrypted.

## Apple integration step by step

On iPhone and iPad, the Meshtastic app runs a local TAK server and iTAK or TAK Aware connects to it like any TAK server; no plugin is involved ([Meshtastic blog, Feb 2026](https://meshtastic.org/blog/tak-server-integration-ios/)). The server listens only on the same device, so each iPhone or iPad runs both apps and pairs with its own radio ([Chaos Koalas](https://chaoskoalas.com/advanced-guides/meshtastic-atak-integration/)).

| Device | Apps | Requirement | Role in the system |
| --- | --- | --- | --- |
| iPhone (each operator) | [Meshtastic](https://apps.apple.com/app/meshtastic/id1586432531) + iTAK or [TAK Aware](https://apps.apple.com/us/app/-/id6738631659) | iOS 17.5+ for Meshtastic | Primary EUD screen, paired to one radio |
| iPad | Same | iPadOS 17.5+ | Team-lead map, larger screen |
| Mac (Apple Silicon) | Meshtastic for macOS (also USB serial) + TAK Aware | macOS 14.5+ for Meshtastic; TAK Aware needs an M1 or later | Planning and base station; verify the local TAK server on macOS |
| Base server (optional) | OpenTAKServer or TAK Meshtastic Gateway on a Pi or the Mac | Python | Bridges the mesh to a LAN TAK server for several screens |

### iPhone and iPad

1. Install Meshtastic and iTAK (or TAK Aware) from the App Store.
2. In Meshtastic, pair the radio over Bluetooth with its PIN and confirm region, preset and the private channel.
3. Open Settings, scroll to TAK Server and start it. If the app offers "Fix Channel", your primary channel still has a default name or key.
4. Export the TAK data package from that screen.
5. In iTAK, add a server by importing the data package. It carries the host, port and client certificate for mutual TLS.
6. Within seconds your radio's position appears on the iTAK map; send a GeoChat to a second phone to confirm.
7. Keep Meshtastic running in the background, and test how long iOS keeps the Bluetooth link alive with the screen locked.

### Mac

1. Install Meshtastic for macOS and connect a radio over USB or Bluetooth; it is the same Swift app built for Mac.
2. Install TAK Aware and try the same data-package import. The iOS app's TAK feature is documented for iPhone and iPad only, so treat Mac support as a test item.
3. Fallback: run [TAK Meshtastic Gateway](https://pypi.org/project/TAK-Meshtastic-Gateway) (`pip install tak-meshtastic-gateway`) on the Mac with a TAK-role radio on USB; it relays multicast CoT between the mesh and TAK clients on the same LAN.

### Base station (optional, phase 6)

- [OpenTAKServer](https://deepwiki.com/brian7704/OpenTAKServer/7.1-meshtastic-mesh-network-integration) converts Meshtastic packets into CoT, so iPads, Macs and Android ATAK users at base see the mesh on one map.
- MESH-API can add Signal, Telegram or ntfy bridging and emergency alerts, but only once it is patched for dashboard authentication, CSRF protection and secret redaction. Until then keep it bound to 127.0.0.1.
- Android ATAK users join with the official Meshtastic ATAK plugin or the Android app's own local TAK server ([Meshtastic ATAK plugin](https://meshtastic.org/docs/software/integrations/integrations-atak-plugin/)).

Load offline map tiles into iTAK before going out; the phones will have no data link in the field.

## Build, test and action plan

Prove the iPhone-to-iTAK chain on the bare board before printing anything; then print and seal-test the case, and only then do the final build. Five core phases take about six weeks, each closed by a pass/fail gate, with the base station as an optional sixth.

![Action plan: six phases and five gates]({{ '/assets/images/lora/action-plan.svg' | relative_url }})

Order only the starter kit and a whip for phase 1; place the rest of the order after gate G1, and the panel hardware after G2 fixes the exact sizes.

### Assembly order (per EUD)

1. Flash and configure each bare board on the bench; confirm BLE pairing and that the phone's position reaches the mesh.
2. Build the case following the Assembly steps in the Enclosure section.
3. Mark the ID grid, sweep the antenna on the NanoVNA and run the QA checklist.

### QA checklist (per node)

- [ ] Region EU\_868, preset and channel match the team config
- [ ] BLE pairs from 5 m with the box closed, and the phone's position reaches a second node
- [ ] Antenna VSWR below 2.0 at 869.5 MHz, in hand
- [ ] Position and GeoChat appear in iTAK on a second phone
- [ ] Shower test (no dunk, the box is IP54): tissue dry
- [ ] 1.2 m drop on six faces: no cracks, still transmitting
- [ ] 24 h idle: battery drop logged
- [ ] Label, BLE PIN and config YAML filed

### Field exercise (phase 5)

- Range walk against a second Meshtastic node (borrowed, or the base-station kit) on SHORT\_FAST and then MEDIUM\_FAST, logging SNR and distance at each hop.
- 72-hour soak with the radio active, logging battery voltage from telemetry.
- Check channel utilisation and airtime in the app; stay well below the 10% duty cycle with the team's update rate.
- Night test of light discipline and glove test of the switch, the antenna and the dust cap.

## Budget

One EUD comes to roughly €140 in parts, against $275 for an assembled 900 MHz Sunkworks unit, plus about €165 in tools and kit you keep; a Beartooth MKII Plus starts at $1,250 ([GoTAK](https://getgotak.com/)). RAK prices are the store's USD list prices; everything else is an approximate EU street price before shipping and VAT differences.

| Line | Qty | Unit (approx.) | Total (approx.) |
| --- | --- | --- | --- |
| Starter kit RAK19007 + RAK4631, EU868 | 1 | $24.99 | €23 |
| Hammond 1455J1201BK enclosure | 1 | €17.80 | €18 |
| Grayhill 56SD36-01-2-AJN sealed rotary switch | 1 | €30 (check DigiKey) | €30 |
| Kilo DDS-50-4-6 metal knob | 1 | €14.44 | €14 |
| Flat LiPo \~3,000 mAh with PCM and JST PH | 1 | €12 (estimate) | €12 |
| Pigtail, I-PEX to N female bulkhead | 1 | €6 (estimate) | €6 |
| CAZN E10T-FT3.1-PWF/MT3.1-NWA-0.1FPC USB-C socket | 1 | €15 (estimate) | €15 |
| CAZN E10T-VP-ST dust cap | 1 | €2 (estimate) | €2 |
| Countersunk screws and O-rings | 1 set | €2.50 | €3 |
| Sled hardware (spacers, M2.5 screws and nuts) and JST PH lead pair | 1 set | €4 (estimate) | €4 |
| Taoglas TD.95.6H31 blade, N male | 1 | €14.21 | €14 |
| **Parts subtotal** |  |  | **≈ €140** |
| NanoVNA-H4 | 1 | €60 | €60 |
| Hardened 0.4 mm nozzle, countersink bit | 1 | €35 | €35 |
| USB-C power meter, crimp tool for JST PH | 1 | €40 | €40 |
| Padded pouch, USB-C charger | 1 | €30 | €30 |
| **Tools and kit subtotal** |  |  | **≈ €165** |
| Optional base station: Raspberry Pi 5 + spare starter kit | 1 | €110 | €110 |

If you already own a printer with an enclosure and a VNA, the cash outlay drops to the parts subtotal.

## Risks, open decisions and sources

### Risks

| Risk | Likelihood | Mitigation |
| --- | --- | --- |
| Printed end-plate joints leak | Medium | O-ring on the N bulkhead, gasket on the USB-C socket, dust cap on; dried filament, bead of neutral silicone at each plate if needed; shower test every unit |
| Aluminium box blocks BLE | Medium | BLE antenna stuck inside the printed bottom plate; pairing-range check on the closed box |
| No position when the phone is off or out of range | Certain | The radio has no GPS: keep the phone paired and in Bluetooth range |
| iOS suspends the Meshtastic app and drops the TAK bridge | Medium | Test locked-screen behaviour in phase 2; keep the app foregrounded on the team-lead iPad |
| Duty cycle exhausted by frequent TAK position updates | Medium | SHORT\_FAST, smart position, longer report interval; watch airtime in the app |
| Markers and shapes not crossing the mesh | Certain on 2.7.x | Plan for PLI + chat only until 2.8.1 reaches stable |
| Mac TAK path not supported | Medium | TAK Meshtastic Gateway or OpenTAKServer fallback |
| LiPo damage from heat, cold or crushing | Low | Protected cells, foam cradle, no dashboards, no charging below 0 °C |

### Open decisions

- [ ] Sealed Grayhill 56SD switch at about €30 each, or the cheaper unsealed 56D?
- [ ] Does the \~3,000 mAh flat cell fit under the board on the dummy-block test fit, or fall back to a 504050 cell?
- [ ] Does the battery plug, which goes into the RAK19007 from above, clear the lid with its lead bent over?
- [ ] Base station with OpenTAKServer and MESH-API now, or after the field exercise?
- [ ] Team colour scheme and callsign format for the ID plates

### Sources

- [Meshtastic LoRa configuration (EU\_868 limits)](https://meshtastic.org/docs/configuration/radio/lora/)
- [Meshtastic radio settings (868 MHz band)](https://meshtastic.org/docs/overview/radio-settings/)
- [TTN EU868 sub-bands](https://www.thethingsnetwork.org/docs/lorawan/regional-parameters/eu868/)
- [Meshtastic modem preset table](https://d-central.tech/fr/meshtastic-modem-presets/)
- [Meshtastic iOS TAK server announcement](https://meshtastic.org/blog/tak-server-integration-ios/)
- [Chaos Koalas: ATAK over Meshtastic, verified Oct 2026](https://chaoskoalas.com/advanced-guides/meshtastic-atak-integration/)
- [Meshtastic ATAK plugin docs](https://meshtastic.org/docs/software/integrations/integrations-atak-plugin/)
- [Meshtastic app on the App Store](https://apps.apple.com/app/meshtastic/id1586432531)
- [TAK Aware on the App Store](https://apps.apple.com/us/app/-/id6738631659)
- [TAK Meshtastic Gateway](https://pypi.org/project/TAK-Meshtastic-Gateway)
- [OpenTAKServer Meshtastic integration](https://deepwiki.com/brian7704/OpenTAKServer/7.1-meshtastic-mesh-network-integration)
- [RAK WisBlock Meshtastic Starter Kit](https://store.rakwireless.com/products/wisblock-meshtastic-starter-kit)
- [RAK WisMesh High Power Booster Starter Kit](https://store.rakwireless.com/products/meshtastic-1w-lora-booster-kit-rak3401)
- [RAK19007 overview](https://docs.rakwireless.com/product-categories/wisblock/rak19007/overview/)
- [Meshtastic RAK base-board notes](https://meshtastic.org/docs/hardware/devices/rak/base-board)
- [RAK printable portable enclosures](https://docs.rakwireless.com/product-categories/accessories/3d-printable-enclosures/portable/)
- [Atlavox M1](https://atlavox.com/products/atlavox-m1) and [Atlavox Beacon](https://atlavox.com/products/atlavox-beacon-solar-meshtastic-node)
- [Sunkworks Rugged Mesh EUD](https://sunkworkstec.com/products/rugged-mesh-e-u-d-base-no-antennas)
- [Muzi Works R1](https://muzi.works/products/r1-with-external-antenna)
- [GoTAK](https://getgotak.com/)
- [Hexaspot EU868 antenna guide](https://hexaspot.com/blogs/news/maximise-your-meshtastic-range-the-complete-eu868-antenna-guide) and [GT-800 whip](https://hexaspot.com/products/flexible-lora-antenna-868mhz)
- [NomadShell](https://www.printables.com/model/1255554-nomadshell), [MESH.ops](https://makerworld.com/models/2227901), [Rugged RAK 1W case](https://makerworld.com/models/2911641)

Enclosure sources: [Hammond 1455J1201BK part page](https://www.hammfg.com/part/1455j1201bk) (end-plate and extrusion drawing, STEP models), [RS 773-2953](https://ie.rs-online.com/web/p/general-purpose-enclosures/7732953), [Kilo DDS-50-4-6 on DigiKey](https://www.digikey.com/en/products/detail/kilo-international/DDS-50-4-6/305314), [Grayhill series 56 datasheet](https://www.mouser.com/datasheet/2/626/grhls00363_1-2289344.pdf), [Grayhill 56SDP36 on DigiKey](https://www.digikey.com/en/products/detail/grayhill-inc/56SDP36-01-2-AJN/2678565), [Taoglas TD.95.6H31 on DigiKey](https://www.digikey.ie/en/products/detail/taoglas-limited/TD-95-6H31/13534304), [CAZN Electrics](https://www.caznelectrics.com/), [end-plate 3D mock-up]({{ '/assets/mockups/lora-endplate/' | relative_url }}), [3D assembly viewer]({{ '/assets/mockups/lora-assembly/' | relative_url }}).
