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

Build one body-worn radio on Meshtastic: a RAK4631 core on a RAK19007 base board inside a black Hammond aluminium box with some 3D-printed end plates, with quality LoRa and GPS antennas, paired to iPhone and iPad through the Meshtastic app. Expect roughly €215 in parts. I will ultimately present a 1W repeater as a separate build.

| Decision | Choice | Why |
| --- | --- | --- |
| Mesh firmware | Meshtastic 2.7.x stable, 2.8.x when it leaves alpha | Only open stack with a native TAK bridge on iOS; MeshCore has no TAK path |
| Radio | RAK4631 (nRF52840 + SX1262, 22 dBm) on RAK19007 | Low power, WisBlock slots for GNSS; already inside the EU power limit |
| Enclosure | Hammond 1455 series black aluminium box with 3D-printed end plates, sealed on/off switch, metal knob | Off-the-shelf metal body; only the two end plates are printed, and the top plate carries both antennas and the switch |
| Antennas | Taoglas TI.89.B 868 MHz dipole and Taoglas TS.15 passive GNSS antenna, both on SMA bulkheads | Ground-independent LoRa dipole that suits a small box; passive GNSS antenna that needs no bias; both IP67 |
| Power | Flat \~3,000 mAh LiPo under the board, CAZN IP67 USB-C socket on the bottom plate | About 6–10 days per charge |

Assumptions: you are in France, want text, position and markers (not voice), and your team uses Apple or Android devices.

## Design: Hammond 1455 with printed end plates

Each radio lives in a [Hammond 1455J1201BK](https://www.hammfg.com/part/1455j1201bk), a black anodised aluminium box, with Hammond's two aluminium end plates swapped for 3D-printed ones. The top plate carries the LoRa and GPS antennas, each on an SMA bulkhead, and the on/off switch with a metal knob; the bottom plate carries a rugged USB-C socket. The 3D mock-up below shows the box with the Taoglas TI.89.B LoRa antenna, the Taoglas TS.15 GPS antenna and the Kilo knob fitted. Drag to orbit, scroll or pinch to zoom. [Open it full screen]({{ '/assets/mockups/lora-endplate/' | relative_url }}).

<iframe id="lora-endplate-mockup" src="{{ '/assets/mockups/lora-endplate/' | relative_url }}" title="3D mock-up of the Hammond 1455J1201BK end plates" loading="lazy" style="width:100%;height:562px;border:1px solid #eeebee;border-radius:4px;"></iframe>
<div class="mockup-controls" data-mockup-frame="lora-endplate-mockup">
  <label><input type="checkbox" data-target="mated" checked> Mated parts (antennas, knob)</label>
  <label><input type="checkbox" data-target="xray" checked> See-through box</label>
  <span class="mockup-views">
    <button type="button" class="btn" data-target="vIso">3/4 view</button>
    <button type="button" class="btn" data-target="vTop">Plate face</button>
    <button type="button" class="btn" data-target="vSide">Side</button>
  </span>
</div>

### Open points

- The CAZN USB-C socket's nut is 25.4 mm across its flats, wider than the box's 24.1 mm inside height: file two opposite flats down to 23.5 mm, or ask CAZN for a slimmer nut. The socket is modelled from CAZN's drawing, so check the fit on the first unit.
- The Taoglas TI.89.B is new and not yet listed at the EU distributors checked; its price below is an estimate.
- The aluminium box shields the RAK's BLE PCB antenna: mount it directly behind a printed end plate and check pairing with the box closed.
- The box is IP54: splash and dust resistant, not submersible. Fit an O-ring under every bulkhead nut.

## Bill of materials

Each radio is built from RAK's EU868 Meshtastic Starter Kit with the RAK12501 GNSS bundle, in the Hammond box with the panel hardware below. Prices are approximate.

### Per node

| Part | Item | Qty | Price |
| --- | --- | --- | --- |
| Core + base + GNSS | [WisBlock Meshtastic Starter Kit](https://store.rakwireless.com/products/wisblock-meshtastic-starter-kit), EU868, with RAK12501 GNSS | 1 | $42.99 |
| Enclosure | [Hammond 1455J1201BK](https://www.hammfg.com/part/1455j1201bk), black aluminium | 1 | €18 |
| End plates | Printed top and bottom plates | 1 set | ≈ €1 of filament |
| Power switch | Grayhill 56SD36-01-2-AJN, sealed rotary | 1 | €30 |
| Knob | [Kilo DDS-50-4-6](https://www.digikey.com/en/products/detail/kilo-international/DDS-50-4-6/305314), black metal | 1 | €14 |
| USB-C | [CAZN EP-FT3.1-PWF/MT3.1-NWA-0.1FPC](https://www.caznelectrics.com/), IP67 panel socket with a 100 mm FPC to a USB-C plug | 1 | ≈ €15 |
| RF pigtails | I-PEX to SMA bulkhead, one for LoRa and one for GNSS | 2 | €6 each |
| Screws and seals | #6 × 1/2" countersunk self-tapping screws, O-rings | 8 + 2 | ≈ €3 |
| Carrier | Printed sled, 4 M2.5 × 3 mm spacers, 4 M2.5 × 8 mm countersunk screws and nuts | 1 set | ≈ €2 |
| Battery | 3.7 V flat LiPo, ≈ 3,000 mAh, JST PH 2.0 plug | 1 | ≈ €12 |
| Battery lead | JST PH 2.0 lead pair | 1 | ≈ €2 |
| LoRa antenna | [Taoglas TI.89.B.2111](https://www.taoglas.com/product/ti-89-b-ism-lora-860-930-mhz-terminal-mount-antenna-2dbi-smam-fixed-straight-waterproof-enclosure/), 860–930 MHz dipole, 2 dBi, SMA male | 1 | ≈ €15 |
| GPS antenna | [Taoglas TS.15.0111](https://www.digikey.at/en/products/detail/taoglas-limited/TS-15-0111/22470051), passive GNSS, SMA male | 1 | €51 |
| BLE antenna | PCB antenna from the kit | 1 | Included |

The RAK4631 3D models (STEP) for every board are linked from the starter-kit page; download them before starting CAD.

## Notes on antennas

The single biggest range upgrade is an antenna actually tuned to 868 MHz and worn high. Fro my own tests, gain matters less than tuning; a well-matched 3 dBi antenna beats a mistuned 6 dBi one. At 869.5 MHz the wavelength is about 34.5 cm, so a quarter-wave element is about 8.6 cm and a half-wave about 17 cm. That means you cannot expect a short stubby antenna to work reliably.

| Role | Antenna | Length / gain | Why | Approx. price |
| --- | --- | --- | --- | --- |
| Daily carry (default) | [Taoglas TI.89.B.2111](https://www.taoglas.com/product/ti-89-b-ism-lora-860-930-mhz-terminal-mount-antenna-2dbi-smam-fixed-straight-waterproof-enclosure/), 860–930 MHz dipole, SMA male | Ø13 × 180 mm, 2 dBi, IP67 | Ground-independent dipole, so it works on a small box; screws straight onto the SMA bulkhead | ≈ €15 (estimate) |
| Tactical alternate | [Taoglas FW.86.B.SMA.M Meteor](https://www.digikey.it/en/products/detail/taoglas-limited/FW-86-B-SMA-M/6362785), 850–890 MHz flexible whip, SMA male | 240 mm, 2.82 dBi, IP65 | Flexible whip shrugs off knocks and snags; same SMA mount | €14.10 |

The Meteor needs a metal ground plane to perform; the TI.89.B does not. Order the plain-SMA versions: the TI.89.B.2151 is RP-SMA and does not mate with the bulkhead.

The GPS antenna is the [Taoglas TS.15.0111](https://www.digikey.at/en/products/detail/taoglas-limited/TS-15-0111/22470051): passive, so the RAK12501 does not have to power it, and it covers GPS L1, Galileo E1, GLONASS G1 and BeiDou B1. It is Ø27.2 × 60.75 mm and IP67. A passive antenna wants a short cable, which the 100 mm pigtail is. More antenna options, and the connector rules for every radio, are on the [Antennas]({% link docs/hardware/antennas.md %}#connector-discipline-and-testing) page.

## Notes on power

A flat ~3,000 mAh LiPo under the board should last roughly 6–10 days with GPS on smart position. The RAK19007 charges it from USB-C at up to about 600 mA, so a full charge takes 5–6 hours. Its solar input takes 5 V panels only; a 12 V panel destroys the charger.

| Option | Size | Pros | Cons | Use for |
| --- | --- | --- | --- | --- |
| Flat LiPo \~3,000 mAh (e.g. 8–10 mm × 40 × 60 mm class) | Sits under the RAK19007 footprint | Best size-to-runtime | Not field-swappable | Under the board, if the stack fits the box's 24 mm height |
| External USB-C power bank via tether cable | Any | Long missions, no internal heat | Cable to manage | Extended ops |

Never charge a LiPo below 0 °C, and expect less capacity in the cold: keep the radio inside a jacket or pouch in winter.

## Enclosure: Hammond 1455J1201BK with printed end plates

Buy the box, print the two end plates and the sled, fit the connectors to the plates, then slide the carrier in and screw the plates on. The [3D mock-up](#design-hammond-1455-with-printed-end-plates) shows the finished top end.

### The box

The [Hammond 1455J1201BK](https://www.hammfg.com/part/1455j1201bk) is an extruded black anodised box with internal side walls that can hold a belly plate that secures the RAK boards. It comes with two 1.5 mm thick aluminium end plates that we replace with 3D-printed parts. I consider it dust and splash resistant, not waterproof. It costs about €18 ex VAT, a significantly cheaper option than fully 3D-printed enclosures (100 - 140 euros). The 3D view below, built from Hammond's own models, shows the box as it comes; tick "Exploded view" to pull it apart into body, bezels, end plates and screws. [Open it full screen]({{ '/assets/mockups/hammond-box/' | relative_url }}), or see [Hammond's photos and drawing](https://www.hammfg.com/part/1455j1201bk).

<iframe id="hammond-box-mockup" src="{{ '/assets/mockups/hammond-box/' | relative_url }}" class="box-mockup" title="3D mock-up of the Hammond 1455J1201BK box" loading="lazy"></iframe>
<div class="mockup-controls" data-mockup-frame="hammond-box-mockup">
  <label><input type="checkbox" data-target="explode"> Exploded view</label>
</div>

### Files to print

Hammond's end plates are blank aluminium. The printed plates carry the antenna connectors, the switch and the USB-C, and the sled holds the boards and battery in the box's slots.

| File | Plate | Holes | Engraving |
| --- | --- | --- | --- |
| [hammond1455J\_endplate\_C\_top\_LORA-GNSS-PWR.stl]({{ '/assets/files/lora/hammond1455J_endplate_C_top_LORA-GNSS-PWR.stl' | relative_url }}) | Top | 2 × SMA Ø6.6 D-flat in Ø12 pockets, switch Ø6.6 | LORA, GNSS, PWR |
| [hammond1455J\_endplate\_C\_bottom\_USB-C.stl]({{ '/assets/files/lora/hammond1455J_endplate_C_bottom_USB-C.stl' | relative_url }}) | Bottom | CAZN USB-C Ø20.7 D-flat, 19.4 across the flat | USB |
| [hammond1455J\_endplate\_D\_blank.stl]({{ '/assets/files/lora/hammond1455J_endplate_D_blank.stl' | relative_url }}) | Spare | Screw holes only | None |
| [hammond1455J\_carrier\_sled\_RAK19007.stl]({{ '/assets/files/lora/hammond1455J_carrier_sled_RAK19007.stl' | relative_url }}) | Carrier sled | 4 × M2.5, countersunk on the cell side; 12 cable-tie slots | None |

<div class="stl-grid">
  <figure>
    <iframe src="{{ '/assets/mockups/stl-viewer/' | relative_url }}?f=hammond1455J_endplate_C_top_LORA-GNSS-PWR.stl" title="3D view of the top end plate" loading="lazy"></iframe>
    <figcaption>Top plate: LoRa, GNSS and switch</figcaption>
  </figure>
  <figure>
    <iframe src="{{ '/assets/mockups/stl-viewer/' | relative_url }}?f=hammond1455J_endplate_C_bottom_USB-C.stl" title="3D view of the bottom end plate" loading="lazy"></iframe>
    <figcaption>Bottom plate: USB-C</figcaption>
  </figure>
  <figure>
    <iframe src="{{ '/assets/mockups/stl-viewer/' | relative_url }}?f=hammond1455J_endplate_D_blank.stl" title="3D view of the blank end plate" loading="lazy"></iframe>
    <figcaption>Spare blank plate</figcaption>
  </figure>
  <figure>
    <iframe src="{{ '/assets/mockups/stl-viewer/' | relative_url }}?f=hammond1455J_carrier_sled_RAK19007.stl&amp;up=z" title="3D view of the carrier sled" loading="lazy"></iframe>
    <figcaption>Carrier sled, as printed: board side down, LiPo cradle up</figcaption>
  </figure>
</div>

Drag a view to turn the plate. Click a file name in the table to download it: binary STL in millimetres, outside face down and ready to slice. The USB-C hole is CAZN's cutout (Ø20.6 with a 19.3 mm flat) plus 0.1 mm, 16 mm off centre so the socket's body clears the board's own USB-C plug. The blank plate has the same outline, screw holes and countersinks as the other two.

The carrier sled holds the boards and the battery. Print it board side down in PETG or ASA, without supports. The board stands on four 3 mm spacers, held by M2.5 × 8 mm countersunk screws from below and nuts on top, and the cell is foam-taped into the cradle, which takes cells up to about 50 mm wide. The sled is 70 mm long and stops short of both end plates, clear of the USB-C socket's body.

There are three ways to make the end plates:

- **3D print them**, yourself or through [JLCPCB's 3D printing service](https://jlc3dp.com/): upload the STL files as they are. Use black ASA (UV-stable outdoors) or PETG, 0.2 mm layers and 5 walls or 100 % infill; each plate takes about 30 minutes on a home printer.
- **CNC machine them** in aluminium through [JLCPCB's CNC service](https://jlccnc.com/) for a metal finish like Hammond's own plates. JLCPCB recommends STEP files for CNC work rather than STL ([JLCCNC file formats](https://jlccnc.com/help/article/introduction-of-stl-stp-file-formats)). The original design has a STEP file for each plate, and endplate.py, which regenerates them with new hole sizes or positions; these are not on this site yet.
- **Drill Hammond's own plates.** The box comes with two 1.5 mm aluminium end plates. Print the [1:1 drilling template]({{ '/assets/files/lora/hammond1455J_drilling_template_1to1.pdf' | relative_url }}) (PDF, A4) at 100 %, check its 100 mm scale bar with a ruler, tape each drawing to the outside of a plate over the screw holes, then centre-punch and drill. The template's "How to use" notes list each step.

Whichever way you choose, test-fit the SMA bulkheads, switch, USB-C socket and screws on a first plate before making the final set.

### Parts to buy (1 EUD + spares)

Quantities are for one radio plus spares. Every shop below lists France or the EU in its shipping options, but stock changes: check the cart before paying.

**Electronics**

- [ ] **WisBlock Meshtastic Starter Kit, EU868, with RAK12501 GNSS + RAK1904** × 1 — [RAK store](https://store.rakwireless.com/products/wisblock-meshtastic-starter-kit) ($42.99 bundle, ships worldwide). The RAK12500 is sold out, so buy the RAK12501. EU alternative for the kit without GNSS: [PileupDX](https://pileupdx.com/product/wisblock-meshtastic-starter-kit/) (€45.90, backorder)
- [ ] **RAK12501 GNSS**, only if the kit is bought without it × 1 — [OpenELAB](https://openelab.io/products/rakwireless-rak12501-quectel-l76k-gnss-gps-location-module) (€13.64 incl. VAT, duties paid, 5–10 working days) or [Hexaspot](https://hexaspot.com/products/gnss-gps-location-module-quectel-l76k) (€9.89, backorder 1–3 weeks)
- [ ] **Grayhill 56SD36-01-2-AJN** sealed rotary switch × 1 (+1 spare) — Mouser.fr, or Farnell France (order code 1190380)
- [ ] **3.7 V flat LiPo, about 3,000 mAh, with protection board and JST PH 2.0 plug** × 1 (+1) — 8–10 × 40 × 60 mm class, from any EU LiPo shop. It goes in the sled's cradle under the RAK19007; if it does not fit on a test fit, fall back to a 504050 cell. Check polarity against the RAK socket
- [ ] **2.0 mm JST PH male/female lead pair** × 1 (+1) — any EU electronics shop; spliced through the switch

**Antennas and RF**

- [ ] **Taoglas TI.89.B.2111, 860–930 MHz 2 dBi dipole, SMA male** × 1 — [Taoglas](https://www.taoglas.com/product/ti-89-b-ism-lora-860-930-mhz-terminal-mount-antenna-2dbi-smam-fixed-straight-waterproof-enclosure/); new, so check DigiKey and Mouser for EU stock. Ø13 × 180 mm, IP67, screws onto the top plate's LORA bulkhead. Not the TI.89.B.2151, which is RP-SMA
- [ ] **Taoglas TS.15.0111 passive GNSS antenna, SMA male** × 1 — [DigiKey AT](https://www.digikey.at/en/products/detail/taoglas-limited/TS-15-0111/22470051) (€50.63 ex VAT, out of stock at last check). Ø27.2 × 60.75 mm, IP67; GPS L1, Galileo E1, GLONASS G1 and BeiDou B1. Passive, so it needs no bias from the RAK12501
- [ ] **I-PEX to SMA bulkhead, 100 mm** × 2 (+1) — [DigiKey](https://www.digikey.com/en/products/detail/gct/cab412rf-0100-a-1-e/22251137). One for LoRa (from the RAK4631) and one for GNSS (from the RAK12501); confirm plain SMA female, not RP-SMA, and fit an O-ring under each nut

**Case hardware**

- [ ] **Hammond 1455J1201BK** × 1 — [RS](https://ie.rs-online.com/web/p/general-purpose-enclosures/7732953), stock no. 773-2953 (€17.80 ex VAT); black anodised aluminium, 120 × 78 × 27 mm, comes with two aluminium end plates, ABS bezels and screws
- [ ] **Kilo DDS-50-4-6 metal knob** × 1 — [DigiKey](https://www.digikey.com/en/products/detail/kilo-international/DDS-50-4-6/305314), part 226-4020-ND (€14.44 ex VAT at DigiKey FR); black matte, knurled, arrow on the skirt, 1/8" bore for the Grayhill shaft, two 6-32 set screws
- [ ] **CAZN EP-FT3.1-PWF/MT3.1-NWA-0.1FPC USB-C socket** × 1 (+1) — [CAZN](https://www.caznelectrics.com/). IP67 front-mount socket with a 13/16"-28 thread and a 100 mm FPC ending in a straight USB-C plug; the 0.2FPC version has a 200 mm FPC. Its nut is 25.4 mm across the flats, so file two opposite flats to 23.5 mm to fit the box
- [ ] **#6 × 1/2" countersunk self-tapping screws** (or ST3.5 × 13 countersunk, ISO 7050) × 8 (+4) — any fastener shop; the box's own 3/8" screws are 1.5 mm short with a 3 mm printed plate
- [ ] **4 M2.5 × 3 mm spacers, 4 M2.5 × 8 mm countersunk screws and 4 M2.5 nuts** × 1 set — any fastener shop. The RAK19007's mounting holes are 2.7 mm in RAK's 3D model, which suits M2.5
- [ ] **O-rings for the two SMA bulkheads** × 2 (+2) — sized to the 1/4-36 thread


### Assembly

The boards ride on the printed sled, which slides into the board slots along the box's side walls, with the flat LiPo in the cradle under it. Each 3D viewer below shows a group of steps. Click a step number to change step, drag to turn, scroll or pinch to zoom, and untick "Exploded view" to put the parts together; [open the viewer full screen]({{ '/assets/mockups/lora-assembly/' | relative_url }}). The pictures under each viewer show the same build with labels. The RAK boards, the Grayhill switch, the Taoglas antennas and the Hammond box are their makers' own 3D models; the Kilo knob and the CAZN socket are drawn from their drawings; the cell, leads, nuts and spacers are approximate.

#### Carrier sled

<iframe id="lora-asm-1" src="{{ '/assets/mockups/lora-assembly/' | relative_url }}?v=1&amp;embed" class="asm-mockup" title="3D assembly steps 1 to 3: the carrier sled" loading="lazy"></iframe>
<div class="mockup-controls" data-mockup-frame="lora-asm-1">
  <label><input type="checkbox" data-target="explode" checked> Exploded view</label>
</div>

1. Fit the RAK4631 in the core slot and the RAK12501 in slot A, where its 23 mm length also covers the next slot, and fix them with their five screws.
2. Put a 3 mm spacer on each of the sled's four holes and lay the RAK19007 on them, its USB-C at the end away from the finger notch. Push an M2.5 × 8 mm countersunk screw up through each hole from the cradle side and tighten a nut on top. The holes are not on a rectangle (one sits 2 mm further into its corner), so the board only fits one way round.
3. Turn the sled over and foam-tape the flat LiPo into the cradle, against its long wall, with its lead at the finger-notch end.

![3D view of the RAK stack: the RAK4631 core and the RAK12501 GNSS module fitted to the RAK19007 base board, with the two U.FL sockets, USB-C, battery JST and mounting holes labelled]({{ '/assets/images/lora/rak-stack.jpg' | relative_url }})
The RAK4631 core and RAK12501 GNSS module on the RAK19007 base board.

![Exploded 3D view of the RAK stack: the RAK4631 lifted above the core slot and the RAK12501 above slot A, with their fixing screws above the holes]({{ '/assets/images/lora/rak-stack-exploded.jpg' | relative_url }})
The same stack pulled apart: each module plugs onto its slot's connector and is held by its screws.

![3D view of the printed carrier sled: on the left, the RAK19007 on 3 mm spacers with nuts on top, the tongues, cable-tie slots and finger notch; on the right, the sled turned over, with the LiPo sliding into a cradle that has one long wall and countersunk holes]({{ '/assets/images/lora/carrier-sled.jpg' | relative_url }})
The printed carrier sled: board side on the left, turned over on the right with the cell going into the open cradle.

#### End plates

<iframe id="lora-asm-2" src="{{ '/assets/mockups/lora-assembly/' | relative_url }}?v=2&amp;embed" class="asm-mockup" title="3D assembly steps 4 and 5: the end plates" loading="lazy"></iframe>
<div class="mockup-controls" data-mockup-frame="lora-asm-2">
  <label><input type="checkbox" data-target="explode" checked> Exploded view</label>
</div>

{: start="4" style="counter-reset: step-counter 3"}
4. Top plate: fit the two SMA bulkheads and the Grayhill switch from the inside, the SMA bodies seated in their pockets, then the lock washers and nuts outside. Line the D-flats up with the printed flats. Splice the battery lead through the switch and set its end stops for a two-position throw.
5. Bottom plate: file two opposite flats on the CAZN nut down to 23.5 mm across so it fits the box's 24.1 mm inside height. Feed the FPC and its plug through the hole from the outside, seat the socket on its gasket, and tighten the nut from the inside with the filed flats top and bottom. The socket's Ø28.6 mm flange overhangs the 27 mm plate by 0.8 mm at the top and bottom; its Ø24.6 mm gasket still seats on the plate.

#### Closing the box

<iframe id="lora-asm-3" src="{{ '/assets/mockups/lora-assembly/' | relative_url }}?v=3&amp;embed" class="asm-mockup" title="3D assembly steps 6 to 8: closing the box" loading="lazy"></iframe>
<div class="mockup-controls" data-mockup-frame="lora-asm-3">
  <label><input type="checkbox" data-target="explode" checked> Exploded view</label>
</div>

{: start="6" style="counter-reset: step-counter 5"}
6. Plug the pigtail from the LORA bulkhead into the RAK4631's LoRa U.FL, the GNSS pigtail into the RAK12501, the battery lead into the RAK19007's JST socket and the BLE antenna into the RAK4631's BLE U.FL. Feed the BLE antenna through the box from the top end, then slide the carrier into the second board slot from the bottom, cell side down.
7. Fit Hammond's bezel over the top end, then the top plate with four #6 × 1/2" countersunk screws. Push the Kilo knob onto the switch shaft with its arrow at O and tighten one set screw on the shaft flat, then screw the TI.89.B onto LORA and the TS.15 onto GNSS by hand.
8. At the bottom end, push the CAZN FPC's plug into the RAK19007's USB-C through the open end and fold the ribbon behind the socket. Stick the BLE antenna inside the bottom plate beside the socket, then fit the bezel and the plate with its four screws.

![3D view of the layout inside the box with the top wall cut away: the printed sled in the board slots, pigtails from the two SMA bulkheads, the battery lead through the switch, the CAZN USB-C socket with its FPC folded into the board, and the BLE antenna on the bottom plate]({{ '/assets/images/lora/enclosure-layout.jpg' | relative_url }})
The layout with the top wall cut away. The top plate is on the right, the bottom plate on the left.

![3D view of closing the box: the carrier sliding into the board slots from the top end, the top plate pulled forward on its pigtails and battery lead, and the bottom plate pulled away with its FPC and plug]({{ '/assets/images/lora/final-assembly.jpg' | relative_url }})
Closing the box: the carrier in from the top end, the top plate, then the bottom plate last.

### Using it

- Turn the knob arrow to I for on and O for off; add an I/O mark beside the knob.
- USB-C charges and programs the radio; with USB connected it powers on even at O, but only charges the battery at I.
- LoRa antenna on the SMA marked LORA, GPS antenna on the one marked GNSS; both are plain SMA, so check the label before screwing one on.
- Put the ID label on the flat face of the box.
- The box is IP54: dust and splash resistant, not waterproof.

## System architecture

Each operator's iPhone pairs over Bluetooth with one EUD radio; the radios form a private LoRa mesh. A base radio on a Mac or Pi can later feed the same picture to TAK screens on a LAN.

![System architecture: one EUD and an optional base station]({{ '/assets/images/lora/architecture.svg' | relative_url }})

TAK traffic never leaves the phone except through its own radio, because the Meshtastic app's TAK server only accepts connections from the same device.

| Node | Hardware | Meshtastic role | Paired with |
| --- | --- | --- | --- |
| EUD × 1 | RAK19007 + RAK4631 + RAK12501 | TAK (TAK\_TRACKER when no phone) | One operator iPhone or iPad |
| Base radio (optional) | RAK19007 + RAK4631 on USB | TAK | Mac or Raspberry Pi |

Meshtastic is chosen over MeshCore because it is the only one with a native TAK bridge on iOS; MeshCore can still be flashed to the same RAK hardware later if you change your mind.

## Firmware and configuration

Run Meshtastic 2.7.x stable on all nodes for position and GeoChat over TAK; move to 2.8.1+ when it reaches stable to gain markers, shapes, routes and CASEVAC ([Chaos Koalas, verified Oct 2026](https://chaoskoalas.com/advanced-guides/meshtastic-atak-integration/)). Configure one node by hand, export its config, then clone it to the others.

| Firmware | TAK wire format | What crosses the mesh |
| --- | --- | --- |
| 2.7.x (stable/beta) | V1 | Position (PLI) and GeoChat |
| 2.8.1+ (alpha as of Oct 2026) | V2 | Adds shapes, markers, routes, aircraft, CASEVAC, emergency, tasks |

### Settings per role

| Setting | EUD (paired to phone) | EUD (no phone) |
| --- | --- | --- |
| Region | EU\_868 | EU\_868 |
| Preset | SHORT\_FAST (or MEDIUM\_FAST) | same as mesh |
| Role | TAK | TAK\_TRACKER |
| Rebroadcast mode | LOCAL\_ONLY | LOCAL\_ONLY |
| Hop limit | 3 | 3 |
| Smart position | On | On |
| LED heartbeat | Off | Off |
| Ignore MQTT / uplink | On / off | On / off |
| TX power | Default (22 dBm) | Default |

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

Go to **Settings**, select the connected radio, and open each page below. Tap **Save** on every page; the radio may reboot after some changes. The values are the "EUD (paired to phone)" column of the settings table above.

| Settings page | What to set |
| --- | --- |
| Device | Role **TAK**; Rebroadcast mode **LOCAL\_ONLY**; turn off the LED heartbeat |
| LoRa | Check region EU\_868 and preset SHORT\_FAST; Hop limit **3**; **Ignore MQTT** on; leave TX power at default |
| Position | GPS enabled; **Smart position** on |
| Bluetooth | Pairing mode **Fixed PIN**; choose a new 6-digit PIN and write it on the radio's label |

### Part 4: Create the team channel

1. Open **Settings → Channels** and tap the primary channel (number 0).
2. Rename it **TEAM1** and generate a **new random key**. This replaces the public default channel, so outsiders cannot read your traffic.
3. Make sure MQTT uplink and downlink are off for this channel, then save.
4. Tap **Share Channels**. The app shows a QR code and a link that carry the channel, its key and the LoRa settings. Take a screenshot and keep it as safely as a password, for example in your password manager.

### Part 5: Check that the radio talks

1. Put a second Meshtastic node (borrowed, or the base-station kit) on the same channel: while connected to it, open the shared TEAM1 link or scan its QR code, and choose to **replace** the channels, not add them. Keep it a few metres from your radio.
2. On your iPhone, send a message on TEAM1. It should reach the second node, and its node list should show your radio with a signal reading (SNR).
3. Take the radio outside for a few minutes and check its position appears on the app's map. The first GPS fix can take several minutes.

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

1. Flash and configure each bare board on the bench; confirm GPS fix and BLE pairing.
2. Build the case following the Assembly steps in the Enclosure section.
3. Mark the ID grid, sweep the antenna on the NanoVNA and run the QA checklist.

### QA checklist (per node)

- [ ] Region EU\_868, preset and channel match the team config
- [ ] GPS fix within 2 minutes outdoors with the box closed; BLE pairs from 5 m with the box closed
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
- Night test of light discipline and glove test of switch and SMA.

## Budget

One EUD comes to roughly €215 in parts, against $275 for an assembled 900 MHz Sunkworks unit, plus about €165 in tools and kit you keep; a Beartooth MKII Plus starts at $1,250 ([GoTAK](https://getgotak.com/)). RAK prices are the store's USD list prices; everything else is an approximate EU street price before shipping and VAT differences.

| Line | Qty | Unit (approx.) | Total (approx.) |
| --- | --- | --- | --- |
| Starter kit RAK19007 + RAK4631 + RAK12501 + RAK1904, EU868 | 1 | $42.99 | €40 |
| Hammond 1455J1201BK enclosure | 1 | €17.80 | €18 |
| Grayhill 56SD36-01-2-AJN sealed rotary switch | 1 | €30 (check DigiKey) | €30 |
| Kilo DDS-50-4-6 metal knob | 1 | €14.44 | €14 |
| Flat LiPo \~3,000 mAh with PCM and JST PH | 1 | €12 (estimate) | €12 |
| GCT CAB412RF-0100-A-1-E pigtail, I-PEX to SMA (LoRa and GNSS) | 2 | €6 | €12 |
| CAZN EP-FT3.1-PWF/MT3.1-NWA-0.1FPC USB-C socket | 1 | €15 (estimate) | €15 |
| Countersunk screws and O-rings | 1 set | €2.50 | €3 |
| Sled hardware (spacers, M2.5 screws and nuts) and JST PH lead pair | 1 set | €4 (estimate) | €4 |
| Taoglas TI.89.B.2111, SMA male | 1 | €15 (estimate) | €15 |
| Taoglas TS.15.0111 passive GNSS antenna, SMA male | 1 | €50.63 | €51 |
| **Parts subtotal** |  |  | **≈ €215** |
| NanoVNA-H4 | 1 | €60 | €60 |
| Hardened 0.4 mm nozzle, countersink bit | 1 | €35 | €35 |
| USB-C power meter, crimp tool for SMA | 1 | €40 | €40 |
| Padded pouch, USB-C charger | 1 | €30 | €30 |
| **Tools and kit subtotal** |  |  | **≈ €165** |
| Optional base station: Raspberry Pi 5 + spare starter kit | 1 | €110 | €110 |

If you already own a printer with an enclosure and a VNA, the cash outlay drops to the parts subtotal.

## Risks, open decisions and sources

### Risks

| Risk | Likelihood | Mitigation |
| --- | --- | --- |
| Printed end-plate joints leak | Medium | O-ring under every bulkhead, dried filament, bead of neutral silicone at each plate if needed; shower test every unit |
| Aluminium box blocks BLE | Medium | BLE antenna right behind a printed end plate; pairing-range check on the closed box |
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

Enclosure sources: [Hammond 1455J1201BK part page](https://www.hammfg.com/part/1455j1201bk) (end-plate and extrusion drawing, STEP models), [RS 773-2953](https://ie.rs-online.com/web/p/general-purpose-enclosures/7732953), [Kilo DDS-50-4-6 on DigiKey](https://www.digikey.com/en/products/detail/kilo-international/DDS-50-4-6/305314), [Grayhill series 56 datasheet](https://www.mouser.com/datasheet/2/626/grhls00363_1-2289344.pdf), [Grayhill 56SDP36 on DigiKey](https://www.digikey.com/en/products/detail/grayhill-inc/56SDP36-01-2-AJN/2678565), [GCT CAB412RF pigtail](https://www.digikey.com/en/products/detail/gct/cab412rf-0100-a-1-e/22251137), [Taoglas TI.89.B](https://www.taoglas.com/product/ti-89-b-ism-lora-860-930-mhz-terminal-mount-antenna-2dbi-smam-fixed-straight-waterproof-enclosure/), [Taoglas TS.15.0111 datasheet](https://www.taoglas.com/datasheets/TS.15.0111.pdf) and [DigiKey listing](https://www.digikey.at/en/products/detail/taoglas-limited/TS-15-0111/22470051), [CAZN Electrics](https://www.caznelectrics.com/), [end-plate 3D mock-up]({{ '/assets/mockups/lora-endplate/' | relative_url }}), [3D assembly viewer]({{ '/assets/mockups/lora-assembly/' | relative_url }}).
