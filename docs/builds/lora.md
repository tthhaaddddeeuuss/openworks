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

This EUD (end-user device) build plan (October 2026) is written for builders in France: suppliers, prices and radio rules are French and EU (see [Regulations]({% link docs/guides/regulations.md %})).

---

## Summary

Build one body-worn radio on Meshtastic: a RAK4631 core on a RAK19007 base inside a black Hammond 1455J1201BK aluminium box with 3D-printed end plates, an N-type LoRa antenna and an SMA GPS antenna, paired to iPhone and iPad through the Meshtastic app's built-in TAK server and iTAK. Expect roughly €165 in parts, plus about €165 of tools and kit, and six weeks of evenings from first order to a field exercise. I will ultimately present a 1W repeater as a separate build.

The tactical look comes from the enclosure and accessories; the radio layer is open-source LoRa. That trade gives you iOS TAK integration and RAK parts, but not the frequency hopping, VHF/UHF power or low-detectability claims of commercial tactical mesh radios.

| Decision | Choice | Why |
| --- | --- | --- |
| Mesh firmware | Meshtastic 2.7.x stable, 2.8.x when it leaves alpha | Only open stack with a native TAK bridge on iOS; MeshCore has no TAK path |
| EUD radio | RAK4631 (nRF52840 + SX1262, 22 dBm) on RAK19007 | Low power, WisBlock slots for GNSS; already inside the EU power limit |
| Enclosure | Hammond 1455J1201BK black aluminium box (120 × 78 × 27 mm) with 3D-printed end plates, sealed Grayhill rotary switch, Kilo metal knob | Off-the-shelf metal body; only the two end plates are printed, and the top plate carries both antennas and the switch |
| Antenna | ALFA AOA-868-5ACM 5 dBi on the N bulkhead for daily carry, Taoglas Meteor FW.86.B.NTY.M flexible whip as the tactical alternate | Tuned whips show VSWR near 1.3 vs about 3.5 for stock stubs |
| Power | Flat \~3,000 mAh LiPo under the board, CAZN USB-C with cap on the bottom plate | About 6–10 days per charge (estimate) |

Assumptions: you are in France, want text, position and markers (not voice), and your team uses Apple devices; Android ATAK users can join the same mesh with the Meshtastic ATAK plugin.

## Design: Hammond 1455 with printed end plates

Each EUD lives in a [Hammond 1455J1201BK](https://www.hammfg.com/part/1455j1201bk), a black anodised extruded aluminium box of 120 × 78 × 27 mm, with Hammond's two aluminium end plates swapped for 3D-printed ones. The top plate carries the LoRa N-type bulkhead, the GNSS SMA bulkhead and the Grayhill switch with a Kilo metal knob; the bottom plate carries the rugged USB-C.

The 3D mock-up below shows the box with the ALFA 868 antenna, the Waveshare Q23 GPS antenna and the rotary knob fitted. Drag to orbit, scroll or pinch to zoom. [Open it full screen]({{ '/assets/mockups/lora-endplate/' | relative_url }}).

<iframe id="lora-endplate-mockup" src="{{ '/assets/mockups/lora-endplate/' | relative_url }}" title="3D mock-up of the Hammond 1455J1201BK end plates" loading="lazy" style="width:100%;height:562px;border:1px solid #eeebee;border-radius:4px;"></iframe>
<div class="mockup-controls" data-mockup-frame="lora-endplate-mockup">
  <label><input type="checkbox" data-target="mated" checked> Mated parts (antennas, cap, knob)</label>
  <label><input type="checkbox" data-target="xray" checked> See-through box</label>
  <span class="mockup-views">
    <button type="button" class="btn" data-target="vIso">3/4 view</button>
    <button type="button" class="btn" data-target="vTop">Plate face</button>
    <button type="button" class="btn" data-target="vSide">Side</button>
  </span>
</div>

### Holes, seen from outside

| Plate | Pos. | Part | X from centre | Hole |
| --- | --- | --- | --- | --- |
| Top | 1 | LoRa N female bulkhead, 5/8-24, single D-flat | −22.8 mm | Ø16.3, flat 15.25 mm from far edge |
| Top | 2 | GNSS SMA female bulkhead, 1/4-36 | +1.6 mm | Ø6.6, flat 6.1 mm from far edge |
| Top | 3 | Grayhill 56 switch, 1/4-28 bushing | +28.2 mm | Ø6.6 round |
| Bottom | — | CAZN rugged USB-C | 0 | Ø16.2 round, placeholder until the CAZN part is confirmed |

All holes sit on the plate's centre line. With the ALFA (Ø21.8 mm base), the Q23 (Ø23 mm) and the Kilo knob (17.4 mm skirt) fitted, neighbours on the top plate have 2.0 mm and 6.1 mm of air. All four parts on one plate would need about 69 mm of row; the plate gives about 51 mm, which is why the USB-C sits at the bottom.

### Open points

- CAZN USB-C model and panel cutout not confirmed yet; the Ø16.2 hole suits the common 5/8-27 UNS and M16 rear-mount bodies.
- The aluminium box shields the RAK's BLE PCB antenna: mount it directly behind a printed end plate and check pairing with the box closed.
- The box is IP54: splash and dust resistant, not submersible. Fit an O-ring under every bulkhead nut.

## System architecture

Each operator's iPhone pairs over Bluetooth with one EUD radio; the radios form a private LoRa mesh. A base radio on a Mac or Pi can later feed the same picture to TAK screens on a LAN.

![System architecture: one EUD and an optional base station]({{ '/assets/images/lora/architecture.svg' | relative_url }})

TAK traffic never leaves the phone except through its own radio, because the Meshtastic app's TAK server only accepts connections from the same device.

| Node | Hardware | Meshtastic role | Paired with |
| --- | --- | --- | --- |
| EUD × 1 | RAK19007 + RAK4631 + RAK12501 | TAK (TAK\_TRACKER when no phone) | One operator iPhone or iPad |
| Base radio (optional) | RAK19007 + RAK4631 on USB | TAK | Mac or Raspberry Pi |

Meshtastic is chosen over MeshCore because it is the only one with a native TAK bridge on iOS; MeshCore can still be flashed to the same RAK hardware later if you change your mind.

## Bill of materials

Each EUD is built for EU868 from RAK's EU868 Meshtastic Starter Kit with the RAK12501 GNSS bundle, in the Hammond box with the panel hardware below.

### EUD (per node)

| Part | Item | Qty | Notes |
| --- | --- | --- | --- |
| Core + base + GNSS | [WisBlock Meshtastic Starter Kit](https://store.rakwireless.com/products/wisblock-meshtastic-starter-kit), RAK19007 + RAK4631, 800 MHz variant, with RAK12501 + RAK1904 | 1 | RAK12501 replaces the sold-out RAK12500 |
| Enclosure | [Hammond 1455J1201BK](https://www.hammfg.com/part/1455j1201bk), black anodised aluminium, 120 × 78 × 27 mm | 1 | Keep Hammond's aluminium plates as spares or drilling blanks |
| End plates | Printed top plate (N, SMA, switch) and bottom plate (USB-C), black ASA or PETG, 3 mm | 1 set | Files listed under Enclosure |
| Power switch | Grayhill 56SD36-01-2-AJN (sealed) or [56SDP36-01-2-AJN](https://www.digikey.com/en/products/detail/grayhill-inc/56SDP36-01-2-AJN/2678565) | 1 | Not the unsealed 56D36; set the end-stop pins for a two-position throw |
| Knob | [Kilo DDS-50-4-6](https://www.digikey.com/en/products/detail/kilo-international/DDS-50-4-6/305314), black matte metal, knurled, arrow on skirt, 1/8" bore | 1 | Two 6-32 set screws; tighten one on the shaft flat |
| USB-C | CAZN rugged USB-C rear-mount panel connector with cap | 1 | Model to confirm; buy 1–2 spares per batch |
| RF pigtails | N female D-flat bulkhead to I-PEX (LoRa) + GCT CAB412RF-0100-A-1-E, I-PEX to SMA bulkhead (GNSS) | 1 + 1 | O-ring under each nut |
| Fasteners | #6 × 1/2" countersunk self-tapping screws, or ST3.5 × 13 countersunk (ISO 7050) | 8 | Hammond's own 3/8" screws are 1.5 mm short with a 3 mm plate |
| Carrier plate | Single-sided perfboard, 1.6 mm, cut to about 73 × 74 mm, or the printed carrier sled, and 4 M2.5 × 3 mm nylon standoffs with screws | 1 | Slides into the box's board slots; the LiPo is foam-taped under it |
| Battery | 3.7 V flat LiPo, about 3,000 mAh (8–10 × 40 × 60 mm class), with protection board; a 504050 cell if the stack does not fit | 1 | JST PH 2.0; check polarity |
| Battery lead | 2.0 mm JST male/female pair | 1 | Spliced through the switch |
| LoRa antenna | [ALFA AOA-868-5ACM](https://www.galaxus.at/en/s1/product/alfa-network-aoa-868-5acm-868-mhz-5-dbi-omnidirectional-outdoor-antenna-lora-network-antenna-21598769), 5 dBi, N-male, Ø21.8 × 177 mm | 1 | Screws straight onto the N bulkhead |
| GPS antenna | Waveshare Q23 GNSS helix antenna, SMA male (back-ups listed under Parts to buy) | 1 | Or internal patch and a sealed SMA cap |
| BLE antenna | Kit PCB antenna | 1 | Stick it to the inside of a printed end plate: the aluminium body blocks BLE |

The RAK4631 3D models (STEP) for every board are linked from the starter-kit page; download them before starting CAD.

## Antennas and RF

The single biggest range upgrade is an antenna actually tuned to 868 MHz and worn high. Gain matters less than tuning; a well-matched 3 dBi antenna beats a mistuned 6 dBi one.

At 869.5 MHz the wavelength is about 34.5 cm, so a quarter-wave element is about 8.6 cm and a half-wave about 17 cm.

| Role | Antenna | Length / gain | Why | Approx. price |
| --- | --- | --- | --- | --- |
| Daily carry (default) | [ALFA AOA-868-5ACM](https://www.galaxus.at/en/s1/product/alfa-network-aoa-868-5acm-868-mhz-5-dbi-omnidirectional-outdoor-antenna-lora-network-antenna-21598769), 863–870 MHz omni, N-male | Ø21.8 × 177 mm, 5 dBi | Compact, screws straight onto the N bulkhead, no cable, very cheap | \~€9 |
| Tactical alternate | [Taoglas FW.86.B.NTY.M Meteor](https://www.digikey.gr/en/products/detail/taoglas-limited/FW-86-B-NTY-M/7035227), 868 MHz flexible whip, N-male | 243 mm, 3.5 dBi, IP67 | Flexible steel-core whip shrugs off knocks and snags; same N mount as the ALFA, fully weatherproof | \~€18 |

The Meteor needs a metal ground plane to perform; the ALFA does not.

More options: see the [Antennas]({% link docs/hardware/antennas.md %}) page.

Connector discipline and testing:

- Standardise on N female for LoRa and SMA female for GNSS on every radio; label anything RP-SMA and keep it out of the kit.
- Fit each bulkhead from the inside with an O-ring under the nut; the printed plate is 3 mm thick, thinned to 2 mm around the SMA so its short thread reaches the nut.
- Wear the antenna vertical and above shoulder height; the body absorbs strongly at 868 MHz.
- Keep the GPS patch facing the sky under 2 mm or less of plastic, at least 20 mm from the LoRa feed.

## Power

A 504050 cell, typically 1,000–1,200 mAh, would give roughly 2–4 days per EUD with GPS on smart-position, based on screenless RAK builds reporting about a week on 1,800–2,000 mAh without GPS. The flat \~3,000 mAh cell this build uses sits under the RAK19007 and has about 2.5–3× that capacity, so expect roughly 6–10 days.

How the RAK19007 handles power:

- Battery: 3.7 V Li-ion/LiPo on a JST PHR-2 connector; solar: 5 V panel on a JST ZHR-2 connector, 4.4–5.5 V only ([Meshtastic base-board notes](https://meshtastic.org/docs/hardware/devices/rak/base-board)). A 12 V panel destroys the charger ([RAK19007 overview](https://docs.rakwireless.com/product-categories/wisblock/rak19007/overview/)).
- Charging is a TP4054 linear charger, shared by USB-C and the solar input, with no MPPT ([RAK store Q&A](https://store.rakwireless.com/products/wisblock-meshtastic-starter-kit)); RAK staff cite about 600 mA maximum ([RAK forum](https://forum.rakwireless.com/t/rak10700-solar-panel-specs/10302)). A 3,000 mAh cell takes about 5–6 hours from empty.
- Sleep current is under 10 µA with core and sensor fitted, and transmit peaks reach about 130 mA ([RAK forum](https://forum.rakwireless.com/t/rak19007-not-charging-issue/11593)).

| Option | Size | Pros | Cons | Use for |
| --- | --- | --- | --- | --- |
| Flat LiPo \~3,000 mAh (e.g. 8–10 mm × 40 × 60 mm class) | Sits under the RAK19007 footprint | Best size-to-runtime | Not field-swappable | Under the board, if the stack fits the box's 24 mm height |
| External USB-C power bank via tether cable | Any | Long missions, no internal heat | Cable to manage | Extended ops |

Rules:

- Never charge LiPo below 0 °C; expect noticeably less capacity in winter. Keep EUDs inside a jacket or pouch in the cold.
- You can fit the cell with foam tape and a printed retaining rib so a drop cannot pull the JST plug; add a strain loop on the leads.

## Enclosure: Hammond 1455J1201BK with printed end plates

Buy the box, print the two end plates, fit the connectors to the plates, then slide the board in and screw the plates on. The [3D mock-up](#design-hammond-1455-with-printed-end-plates) shows the finished top end.

### The box

The [Hammond 1455J1201BK](https://www.hammfg.com/part/1455j1201bk) is an extruded aluminium box, black anodised, 120 × 78 × 27 mm outside. Slots along the inside of both side walls hold the board, and the end-plate screws bite into the four inside corners. It comes with two 1.5 mm aluminium end plates, two ABS bezels and eight screws, and it is IP54 as sold: dust and splash resistant, not waterproof. We keep the body and replace the two end plates with printed ones; the bezels are optional. It costs about €18 ex VAT at RS.

The 3D view below shows the box as it comes, pulled apart into body, ABS bezels, end plates and screws; untick "Exploded view" to close it. The model is simplified. [Open it full screen]({{ '/assets/mockups/hammond-box/' | relative_url }}), or see [Hammond's photos and drawing](https://www.hammfg.com/part/1455j1201bk).

<iframe id="hammond-box-mockup" src="{{ '/assets/mockups/hammond-box/' | relative_url }}" class="box-mockup" title="3D mock-up of the Hammond 1455J1201BK box" loading="lazy"></iframe>
<div class="mockup-controls" data-mockup-frame="hammond-box-mockup">
  <label><input type="checkbox" data-target="explode" checked> Exploded view</label>
</div>

### Files to print

| File | Plate | Holes | Engraving |
| --- | --- | --- | --- |
| [hammond1455J\_endplate\_B\_top\_N-GNSS-PWR.stl]({{ '/assets/files/lora/hammond1455J_endplate_B_top_N-GNSS-PWR.stl' | relative_url }}) | Top | N Ø16.3 D-flat, SMA Ø6.6 D-flat, switch Ø6.6 | LORA, GNSS, PWR |
| [hammond1455J\_endplate\_B\_bottom\_USB.stl]({{ '/assets/files/lora/hammond1455J_endplate_B_bottom_USB.stl' | relative_url }}) | Bottom | USB-C Ø16.2 (placeholder) | USB |
| [hammond1455J\_endplate\_D\_blank.stl]({{ '/assets/files/lora/hammond1455J_endplate_D_blank.stl' | relative_url }}) | Spare | Screw holes only | None |
| [hammond1455J\_carrier\_sled\_RAK19007.stl]({{ '/assets/files/lora/hammond1455J_carrier_sled_RAK19007.stl' | relative_url }}) | Carrier sled | 4 × M2.5, countersunk on the cell side; 12 cable-tie slots | None |

<div class="stl-grid">
  <figure>
    <iframe src="{{ '/assets/mockups/stl-viewer/' | relative_url }}?f=hammond1455J_endplate_B_top_N-GNSS-PWR.stl" title="3D view of the top end plate" loading="lazy"></iframe>
    <figcaption>Top plate: N, GNSS and switch</figcaption>
  </figure>
  <figure>
    <iframe src="{{ '/assets/mockups/stl-viewer/' | relative_url }}?f=hammond1455J_endplate_B_bottom_USB.stl" title="3D view of the bottom end plate" loading="lazy"></iframe>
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

Drag a view to turn the plate. Click a file name in the table to download it: binary STL in millimetres, outside face down and ready to slice. The USB-C hole is still a placeholder, so check it against the CAZN connector before making the bottom plate. The blank plate has the same outline, screw holes and countersinks as the other two.

The carrier sled is a printed alternative to the perfboard carrier plate. It prints board side down with no supports, in PETG or ASA (PLA softens in a hot car), in roughly an hour. The RAK19007 stands on the same four M2.5 × 3 mm standoffs: use female-female ones, with M2.5 × 4 mm countersunk screws up through the sled, so their heads sit flush under the cell. The cradle has an end wall at the USB-C end and one long wall on the switch side, and is open on the N side, so cells up to about 50 mm wide fit. Push the cell into the corner of the two walls and foam-tape it in; once the sled is in the box, the floor stops it dropping. Its leads leave through the open end at the top plate. The tongues are 74 mm across: if they bind in the slots, file their edges. The notch at the top end clears the back of the N bulkhead.

There are three ways to make the end plates:

- **3D print them**, yourself or through [JLCPCB's 3D printing service](https://jlc3dp.com/): upload the STL files as they are. Use black ASA (UV-stable outdoors) or PETG, 0.2 mm layers and 5 walls or 100 % infill; each plate takes about 30 minutes on a home printer.
- **CNC machine them** in aluminium through [JLCPCB's CNC service](https://jlccnc.com/) for a metal finish like Hammond's own plates. JLCPCB recommends STEP files for CNC work rather than STL ([JLCCNC file formats](https://jlccnc.com/help/article/introduction-of-stl-stp-file-formats)). The original design has a STEP file for each plate, and endplate.py, which regenerates them with new hole sizes or positions; these are not on this site yet.
- **Drill Hammond's own plates.** The box comes with two 1.5 mm aluminium end plates. Print the [1:1 drilling template]({{ '/assets/files/lora/hammond1455J_drilling_template_1to1.pdf' | relative_url }}) (PDF, A4) at 100 %, check its 100 mm scale bar with a ruler, tape each drawing to the outside of a plate over the screw holes, then centre-punch and drill. The template's "How to use" notes list each step.

Whichever way you choose, test-fit the N bulkhead, SMA bulkhead, switch and screws on a first plate before making the final set.

### Parts to buy (1 EUD + spares)

Quantities are for one radio plus spares. Every shop below lists France or the EU in its shipping options, but stock changes: check the cart before paying.

**Electronics**

- [ ] **WisBlock Meshtastic Starter Kit, EU868, with RAK12501 GNSS + RAK1904** × 1 — [RAK store](https://store.rakwireless.com/products/wisblock-meshtastic-starter-kit) ($42.99 bundle, ships worldwide). The RAK12500 is sold out, so buy the RAK12501. EU alternative for the kit without GNSS: [PileupDX](https://pileupdx.com/product/wisblock-meshtastic-starter-kit/) (€45.90, backorder)
- [ ] **RAK12501 GNSS**, only if the kit is bought without it × 1 — [OpenELAB](https://openelab.io/products/rakwireless-rak12501-quectel-l76k-gnss-gps-location-module) (€13.64 incl. VAT, duties paid, 5–10 working days) or [Hexaspot](https://hexaspot.com/products/gnss-gps-location-module-quectel-l76k) (€9.89, backorder 1–3 weeks)
- [ ] **Grayhill 56SD36-01-2-AJN** sealed rotary switch × 1 (+1 spare) — Mouser.fr, or Farnell France (order code 1190380)
- [ ] **3.7 V flat LiPo, about 3,000 mAh, with protection board and JST PH 2.0 plug** × 1 (+1) — 8–10 × 40 × 60 mm class, from any EU LiPo shop. It sits under the RAK19007 if the stack clears the box's 24 mm height on a test fit; otherwise fall back to a 504050 cell. Check polarity against the RAK socket
- [ ] **2.0 mm JST PH male/female lead pair** × 1 (+1) — any EU electronics shop; spliced through the switch

**Antennas and RF**

- [ ] **ALFA AOA-868-5ACM, 868 MHz 5 dBi, N-male** × 1 — [Galaxus](https://www.galaxus.at/en/s1/product/alfa-network-aoa-868-5acm-868-mhz-5-dbi-omnidirectional-outdoor-antenna-lora-network-antenna-21598769) or Getic (about €8.58 ex VAT); Ø21.8 × 177 mm, screws onto the top plate's N bulkhead
- [ ] - [ ] **GPS antenna (go-to): Waveshare Q23 GNSS helix antenna, SMA male** × 1 — [Waveshare](https://www.waveshare.com/gnss-helical-antenna.htm?sku=35087) ($15.99) or [OpenELAB](https://openelab.io/products/waveshare-gnss-multi-band-quadrifilar-helix-antenna) (€17.80 incl. VAT, sold out at last check). 56 × 23 mm, IP67, active: 28 dB amplifier, 3.3–16 V, 13 mA. Before mounting it, check it gets a fix through the G port (RAK does not document whether the RAK12501 powers active antennas, and 3.3 V is the bottom of the Q23's range) and that its 23 mm body clears the knob
- [ ] **I-PEX to SMA bulkhead, 100 mm** × 1 (+1) — [DigiKey](https://www.digikey.com/en/products/detail/gct/cab412rf-0100-a-1-e/22251137). One per radio for the GNSS SMA; confirm plain SMA female and fit an O-ring under each nut
- [ ] **I-PEX to N female, 100–150 mm** × 1 (+1) — any EU RF shop; 5/8-24 thread with one flat, to match the top plate's D-hole

**Case hardware**

- [ ] **Hammond 1455J1201BK** × 1 — [RS](https://ie.rs-online.com/web/p/general-purpose-enclosures/7732953), stock no. 773-2953 (€17.80 ex VAT); black anodised aluminium, 120 × 78 × 27 mm, comes with two aluminium end plates, ABS bezels and screws
- [ ] **Kilo DDS-50-4-6 metal knob** × 1 — [DigiKey](https://www.digikey.com/en/products/detail/kilo-international/DDS-50-4-6/305314), part 226-4020-ND (€14.44 ex VAT at DigiKey FR); black matte, knurled, arrow on the skirt, 1/8" bore for the Grayhill shaft, two 6-32 set screws
- [ ] **CAZN rugged USB-C rear-mount panel connector with cap** × 1 (+1) — [CAZN](https://www.caznelectrics.com/); confirm the model and its panel cutout before printing the bottom plate
- [ ] **#6 × 1/2" countersunk self-tapping screws** (or ST3.5 × 13 countersunk, ISO 7050) × 8 (+4) — any fastener shop; the box's own 3/8" screws are 1.5 mm short with a 3 mm printed plate
- [ ] **Perfboard, single-sided, 1.6 mm, at least 74 × 73 mm, and 4 M2.5 × 3 mm nylon standoffs with screws** × 1 set — any electronics shop. The RAK19007's mounting holes are 2.7 mm in RAK's 3D model, which suits M2.5. If you print the carrier sled instead, skip the perfboard and buy female-female standoffs and 4 M2.5 × 4 mm countersunk screws
- [ ] **O-rings for the N and SMA bulkheads** × 2 (+2) — sized to the 5/8-24 and 1/4-36 threads


### Assembly

The boards ride on a perfboard carrier plate that slides into the board slots along the box's side walls, with the flat LiPo foam-taped under it. The renders show the planned layout. The RAK19007, RAK4631 and RAK12501 are RAKwireless' own 3D models; the box, cell, leads and panel parts are approximate.

#### Carrier plate

![3D view of the carrier plate: RAK19007 with the RAK4631 core and RAK12501 GNSS on nylon standoffs, flat LiPo lowered below the plate]({{ '/assets/images/lora/carrier-plate.jpg' | relative_url }})
The carrier plate before it goes in, with the LiPo lowered to show it.

1. Measure the slot-to-slot width inside the box and cut the perfboard to that width minus 0.5 mm (about 74 mm), and 73 mm long, so it stops about 25 mm short of the top plate, where the connector bodies sit. Sand the edges until it slides freely.
2. Fit the RAK4631 in the core slot and the RAK12501 in slot A, where its 23 mm length also covers the next slot, and fix each with its screw. Mount the base board on four M2.5 × 3 mm nylon standoffs with its USB-C facing the bottom-plate end. Its four holes are not on a rectangle (one sits 2 mm further into its corner), so drill the perfboard using the board as a template.
3. Foam-tape the flat LiPo under the carrier with its leads at the top-plate end, and leave a strain loop so a drop cannot pull the JST plug.

If you print the [carrier sled](#files-to-print) instead of using perfboard, skip step 1, screw the board to the sled in step 2, and tape the cell into the sled's cradle in step 3.

![3D view of the printed carrier sled: on the left, the RAK19007 on M2.5 standoffs, with the tongues, cable-tie slots and finger notch; on the right, the sled turned over, with the LiPo sliding into a cradle that has an end wall and one long wall]({{ '/assets/images/lora/carrier-sled.jpg' | relative_url }})
The printed carrier sled: board side on the left, turned over on the right with the cell going into the open cradle.

#### End plates and wiring

![3D view of the layout inside the box with the top wall cut away: carrier plate in the board slots, pigtails from the N and SMA bulkheads, battery lead through the switch, USB-C lead and BLE antenna at the bottom plate]({{ '/assets/images/lora/enclosure-layout.jpg' | relative_url }})
The layout with the top wall cut away. The top plate is on the right, the bottom plate on the left.

{: start="4" style="counter-reset: step-counter 3"}
4. Print one top and one bottom plate and test-fit every connector, the switch and the screws before printing the other sets.
5. Top plate: fit the N bulkhead (pigtail to the RAK4631 LoRa U.FL), the SMA bulkhead (GCT pigtail to the RAK12501 U.FL) and the Grayhill switch from the inside, each with its O-ring or seal and the nut outside. Line the D-flats up with the printed flats.
6. Splice the battery lead through the switch and set its end stops for a two-position throw. The RAK19007's battery socket is at the USB-C end and takes its plug from above, so run the lead from the switch along the switch-side edge of the carrier. On the test fit, check that the plug and the bend in its lead clear the lid.
7. Bottom plate: fit the CAZN USB-C and give it a short lead to the RAK19007 USB-C socket. Stick the BLE PCB antenna to the inside of the plate, beside the USB-C body.

#### Closing the box

![3D view of closing the box: bottom plate fitted, carrier plate sliding into the board slots from the top end, top plate pulled forward on its pigtails]({{ '/assets/images/lora/final-assembly.jpg' | relative_url }})
Closing the box: bottom plate first, then the carrier, then the top plate.

{: start="8" style="counter-reset: step-counter 7"}
8. Screw the bottom plate on with #6 × 1/2" countersunk screws, with its USB-C lead and the BLE antenna lead hanging out of the open top end. Hammond's ABS bezels are optional; they add 1.5 mm under each plate.
9. Plug the USB-C lead, the BLE antenna, both pigtails and the battery lead into the boards, then slide the carrier into the board slots from the top end.
10. Screw the top plate on. Push the Kilo knob onto the switch shaft with its arrow at O, tighten one set screw on the shaft flat, then screw the ALFA and the Q23 on by hand.

### Using it

- Turn the knob arrow to I for on and O for off; add an I/O mark beside the knob.
- USB-C charges and programs the radio; with USB connected it powers on even at O, but only charges the battery at I.
- LoRa antenna on the N connector marked LORA, GPS antenna on the SMA marked GNSS.
- Put the ID label on the flat face of the box.
- The box is IP54: dust and splash resistant, not waterproof.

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

One EUD comes to roughly €165 in parts, against $275 for an assembled 900 MHz Sunkworks unit, plus about €165 in tools and kit you keep; a Beartooth MKII Plus starts at $1,250 ([GoTAK](https://getgotak.com/)). RAK prices are the store's USD list prices; everything else is an approximate EU street price before shipping and VAT differences.

| Line | Qty | Unit (approx.) | Total (approx.) |
| --- | --- | --- | --- |
| Starter kit RAK19007 + RAK4631 + RAK12501 + RAK1904, EU868 | 1 | $42.99 | €40 |
| Hammond 1455J1201BK enclosure | 1 | €17.80 | €18 |
| Grayhill 56SD36-01-2-AJN sealed rotary switch | 1 | €30 (check DigiKey) | €30 |
| Kilo DDS-50-4-6 metal knob | 1 | €14.44 | €14 |
| Flat LiPo \~3,000 mAh with PCM and JST PH | 1 | €12 (estimate) | €12 |
| N bulkhead to I-PEX pigtail (LoRa) | 1 | €6 | €6 |
| GCT CAB412RF-0100-A-1-E pigtail, I-PEX to SMA (GNSS) | 1 | €6 | €6 |
| CAZN rugged USB-C panel connector with cap | 1 | €10 (estimate) | €10 |
| Countersunk screws and O-rings | 1 set | €2.50 | €3 |
| ALFA AOA-868-5ACM, N-male | 1 | €8.58 | €9 |
| Waveshare Q23 GNSS helix antenna, SMA male | 1 | €17.80 | €18 |
| **Parts subtotal** |  |  | **≈ €165** |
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

Enclosure sources: [Hammond 1455J1201BK part page](https://www.hammfg.com/part/1455j1201bk) (end-plate and extrusion drawing), [RS 773-2953](https://ie.rs-online.com/web/p/general-purpose-enclosures/7732953), [Kilo DDS-50-4-6 on DigiKey](https://www.digikey.com/en/products/detail/kilo-international/DDS-50-4-6/305314), [Grayhill series 56 datasheet](https://www.mouser.com/datasheet/2/626/grhls00363_1-2289344.pdf), [Grayhill 56SDP36 on DigiKey](https://www.digikey.com/en/products/detail/grayhill-inc/56SDP36-01-2-AJN/2678565), [GCT CAB412RF pigtail](https://www.digikey.com/en/products/detail/gct/cab412rf-0100-a-1-e/22251137), [ALFA AOA-868-5ACM listing](https://www.galaxus.at/en/s1/product/alfa-network-aoa-868-5acm-868-mhz-5-dbi-omnidirectional-outdoor-antenna-lora-network-antenna-21598769), [CAZN Electrics](https://www.caznelectrics.com/), [end-plate 3D mock-up]({{ '/assets/mockups/lora-endplate/' | relative_url }}).
