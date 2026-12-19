---
title: Tracker
parent: Builds
nav_order: 1.5
description: "An EU868 Meshtastic tracker with a RAK12501 GNSS receiver, a Taoglas blade and a Taoglas TS.16.0111 on the Hammond 1455J."
---

# Tracker
{: .no_toc }

Draft
{: .label .label-yellow }

A body-worn 868 MHz Meshtastic radio designed to report its own position when the phone is out of range.
{: .fs-6 .fw-300 }

Tracker keeps the [LoRa build]({% link docs/builds/lora.md %})’s Hammond case, sled and radio. A RAK12501 on the RAK19007 adds satellite positioning. Looking at the top plate from outside, the **Taoglas blade** sits on the left, **CAZN USB-C** in the middle and the **Taoglas TS.16.0111** on the right.

<iframe src="{{ '/assets/mockups/tracker/' | relative_url }}" title="Tracker with the LoRa blade, capped USB-C and TS.16.0111 antenna" style="display:block;width:100%;height:clamp(410px,63vw,540px);border:1px solid #eeebee;border-radius:4px;"></iframe>

Drag to turn the radio. Choose **Top end** for a close-up or **Sockets** to take both antennas and the cap off. [Open the 3D view full screen]({{ '/assets/mockups/tracker/' | relative_url }}) or [view a still of the top plate]({{ '/assets/images/tracker/top.jpg' | relative_url }}).

[Jump to assembly](#assembly){: .btn .btn-primary .mr-2 .mb-2 }
[Parts list](#bill-of-materials){: .btn .mb-2 }

{: .note }
**Use the Rev C top plate for the TS.16.0111.** If you printed Rev B, reprint just the top plate. The SMA hole has moved 2.5 mm to the right to clear the larger antenna. The sled and blank bottom plate still fit the same case.

## Top plate

The antenna centres are 50.5 mm apart. The cap strap loops over the long edge. The USB-C socket occupies the old switch position.

[Download the top plate STL]({{ '/assets/files/tracker/hammond1455J_tracker_top.stl' | relative_url }}){: .btn .btn-primary .mr-2 .mb-2 }
[Download STEP]({{ '/assets/files/tracker/hammond1455J_tracker_top.step' | relative_url }}){: .btn .mr-2 .mb-2 }
[A4 drawing and 1:1 template]({{ '/assets/files/tracker/tracker-top-plate.pdf' | relative_url }}){: .btn .mb-2 }

<div class="stl-grid">
  <figure>
    <iframe src="{{ '/assets/mockups/tracker/' | relative_url }}?model=plate" title="Tracker top plate, outside, face and inside views" loading="lazy"></iframe>
    <figcaption>Outside face. The three flats point towards the same long edge.</figcaption>
  </figure>
</div>

The plate measures **77.9 × 26.9 × 3 mm** with 4 mm corner radii. All three openings lie on the centreline. The last column gives the distance from the flat to the opposite side of the hole.

| Fitting | Centre from USB-C | Bore | Height to flat |
| --- | --- | --- | --- |
| N female · LoRa | 24 mm left | Ø16.3 mm | 15.25 mm |
| CAZN E10T · USB-C | Centre | Ø16.0 mm | 15.15 mm |
| SMA female · GNSS | 26.5 mm right | Ø6.5 mm | 6.0 mm |

Print the A4 drawing at 100% and check the 100 mm scale bar before using the lower outline. The STL is in millimetres, outside face down. The four countersinks match the LoRa plate. The SMA cutout follows drawing 336313-12, rev B, for the [Amphenol rear-mount jack](https://www.amphenolrf.com/part/336313-12-0150). The maximum panel thickness is 3.2 mm. Check how far the actual jack projects past the nut and whether the antenna engages fully.

In the clearance model the cap body clears the blade by **2.00 mm** and the TS.16 by **2.26 mm**. The turning tab comes within **0.75 mm** of the blade and **1.01 mm** of the TS.16. Those gaps exclude print variation, the flexible tether and your fingers. Test the cap, actual plug and both antennas together before printing a batch.

## Receiver and radio

The RAK4631 handles LoRa and Bluetooth. The green board beside it is the **RAK12501** with a Quectel L76K receiver. Its 24-pin connector uses **slot A (J4)** on the top of the RAK19007. The long board extends over slot B, which stays empty. The small gold socket at the far end of the green board is the GNSS antenna input.

<iframe src="{{ '/assets/mockups/tracker/' | relative_url }}?model=boards" title="RAK19007 with the RAK4631 core and RAK12501 in slot A" class="box-mockup" loading="lazy"></iframe>

[Inspect the board stack full screen]({{ '/assets/mockups/tracker/' | relative_url }}?model=boards). The receiver talks to the core over UART. The TS.16.0111 is an active antenna covering GPS L1, Galileo E1, BeiDou B1 and GLONASS G1.

### Power for the TS.16.0111

[Taoglas specifies 1.8–5.5 V and 12 mA at 3 V](https://www.taoglas.com/datasheets/TS.16.0111.pdf#page=5). The [L76K antenna output](https://files.waveshare.com/upload/d/db/Quectel_L76K_Hardware_Design_V1.0.pdf#page=19) follows its supply. On [RAK’s schematic](https://images.docs.rakwireless.com/wisblock/rak12501/datasheet/rak12501-schematic.png), pin 14 feeds J8 through R24 (10 Ω) and L1. At that load, **3.30 V − 0.012 A × 10 Ω = 3.18 V** before other losses.

![RAK12501 passing DC to the TS.16.0111 and receiving GNSS signals over the same coax and SMA jack]({{ '/assets/images/tracker/gnss-feed.svg' | relative_url }})

The estimate falls within the antenna’s input range. This build uses the receiver’s own supply over a DC-continuous coax lead. Verify loaded voltage at the SMA on battery power and confirm an outdoor fix.

## Bill of materials

Quantities are for one prototype. Check the drawing against the actual jack and cable assemblies before ordering multiples.

| Part | Specification | Qty |
| --- | --- | --- |
| Radio | [WisBlock Meshtastic Starter Kit](https://store.rakwireless.com/products/wisblock-meshtastic-starter-kit), EU868, RAK4631 and RAK19007 | 1 |
| GNSS | [RAK12501](https://store.rakwireless.com/products/wisblock-rak12501-gnss-module) with M1.2 × 3 mm fixing screw | 1 |
| LoRa | [Taoglas TD.95.6H31](https://www.digikey.ie/en/products/detail/taoglas-limited/TD-95-6H31/13534304) blade, N male, plus a nominal 100 mm I-PEX to N female bulkhead lead and seal | 1 set |
| GNSS antenna | [Taoglas TS.16.0111](https://www.taoglas.com/datasheets/TS.16.0111.pdf), active, nominal Ø27.25 × 60 mm, standard SMA male | 1 |
| GNSS lead | Standard SMA female rear bulkhead, nut, washer and nominal 150 mm DC-continuous 50 Ω I-PEX pigtail for J8 | 1 set |
| USB-C | [CAZN](https://www.caznelectrics.com/) E10T-FT3.1-PWF/MT3.1-NWA-0.1FPC socket with 100 mm ribbon, gasket and E10T-VP-ST cap | 1 set |
| Enclosure | [Hammond 1455J1201BK](https://www.hammfg.com/part/1455j1201bk), both bezels, printed Tracker top and blank bottom, eight #6 × 1/2-inch countersunk screws | 1 set |
| Carrier | Printed sled, four 3 mm spacers, four M2.5 × 8 mm countersunk screws and nuts | 1 set |
| Battery | Protected 3.7 V flat LiPo with JST PH 2.0 plug and thin mounting tape. The model allows 60 × 40 × 8 mm for the pouch. Check fit with tape and room for the lead | 1 |
| Battery extension | Insulated two-pin extension matching the battery and board. Allow about 55–60 mm from the board to the link and about 95–100 mm on the cell side. Check polarity end to end | 1 |
| Bluetooth | Kit PCB antenna inside the plastic bottom plate | 1 |

### Shared print files

The [blank bottom plate]({{ '/assets/files/lora/hammond1455J_endplate_D_blank.stl' | relative_url }}) and [RAK19007 carrier sled]({{ '/assets/files/lora/hammond1455J_carrier_sled_RAK19007.stl' | relative_url }}) are unchanged. The sled holds the board with USB-C facing the top plate and the cell underneath. Check the ribbon fold and space for both coax leads before closing the case.

## Assembly

[Open the 3D assembly guide]({{ '/assets/mockups/tracker/' | relative_url }}?model=assembly){: .btn .btn-primary .mr-2 .mb-2 }
[Print the five-page A4 guide]({{ '/assets/files/tracker/tracker-assembly.pdf' | relative_url }}){: .btn .mb-2 }

Choose a step from **1 to 8**. Drag to turn, pinch or scroll to zoom, and clear **Exploded view** to seat the parts. The reset arrow restores the camera. Each viewer opens at the relevant step and can show the whole build.

{: .warning }
Keep USB power and the battery disconnected through step 7. Tracker has no external switch. The short battery extension leaves a connection you can reach through the open bottom after both antennas are on. [RAK warns against powering the radio without its antenna](https://docs.rakwireless.com/product-categories/wisblock/rak4631/installation-guide/).

### Carrier sled

<iframe src="{{ '/assets/mockups/tracker/' | relative_url }}?model=assembly&amp;step=1" class="asm-mockup" title="Tracker assembly steps 1 to 3, WisBlock modules, carrier screws and battery cradle" loading="lazy"></iframe>

1. **Fit the modules.** Press the RAK4631 into the core socket and secure its four screws. Align the RAK12501 with **slot A (J4)**. Press straight down at the connector and fit the single screw in the edge notch. Leave slot B empty.
2. **Mount the board.** Point USB-C towards the finger notch. Match the offset corner hole and put a 3 mm spacer under each mounting hole. Push four M2.5 × 8 mm countersunk screws up from the cradle side. Tighten the nuts above the PCB. Check that the screw heads sit flush.
3. **Seat the cell.** Turn the sled over. Check the protected pouch and tape fit without squeezing the cell. Tape it inside the cradle, lead towards the notch. Pass its plug up through the slot, then take it back along the edge towards the blank end. Leave it unplugged.

### Top plate and leads

<iframe src="{{ '/assets/mockups/tracker/' | relative_url }}?model=assembly&amp;step=4" class="asm-mockup" title="Tracker top plate and cable routing, steps 4 and 5" loading="lazy"></iframe>

{: start="4" style="counter-reset: step-counter 3"}
4. **Fit the sockets.** Face the countersinks towards you, flats up. From behind, insert the N jack with its O-ring on the left, the CAZN on its gasket in the centre and the SMA jack on the right. Fit a washer and nut outside each RF jack. Slip the cap ring over the CAZN thread before its nut, with the tether over the long edge. Feed the three leads through the top bezel.
5. **Route the leads.** Rest the plate at the notched end. Select **5** above or [open the cable view]({{ '/assets/mockups/tracker/' | relative_url }}?model=assembly&amp;step=5). Choose **LoRa**, **GNSS** or **USB-C** to isolate a run. Centre each coax plug over the socket marked on the real board and press vertically.

![The blue N lead terminates on the RAK4631, the violet SMA lead on J8 and the amber ribbon at the base board USB-C port]({{ '/assets/images/tracker/step-5.jpg' | relative_url }})

| Run | Route with the top plate on the right |
| --- | --- |
| Blue · LoRa | N jack along the near edge, then back to the **LoRa** socket on the RAK4631. Keep the loop outside the board edge |
| Violet · GNSS | SMA along the far edge. Curve back across the receiver to **J8** on the RAK12501. Leave room above the shield for the plug |
| Amber · USB-C | CAZN to the RAK19007. Lay two rounded returns above the deck, then slide the plug straight into the board |
| Grey · Bluetooth | Core **BLE** socket to the antenna patch. Leave the patch loose for the blank plate |
| Red and black · Battery | Plug the extension into the battery socket on the RAK19007. Bring both loose ends to the bottom, away from the screw channels |

![Side view of the CAZN ribbon with two rounded turns and the plug aligned with the RAK19007 USB-C port]({{ '/assets/images/tracker/ribbon.jpg' | relative_url }})

The 100 mm CAZN assembly is drawn with **78 mm of free ribbon** between stiffeners. Keep its wide faces parallel. Check the actual fold radius, coax slack and plug heights before sliding anything into the case. The colours identify the routes in the model. The curves show a proposed fit and the exploded views move the leads for clarity.

### Closing the box

<iframe src="{{ '/assets/mockups/tracker/' | relative_url }}?model=assembly&amp;step=6" class="asm-mockup" title="Tracker steps 6 to 8, sliding the sled in, fitting the antennas and closing the base" loading="lazy"></iframe>

{: start="6" style="counter-reset: step-counter 5"}
6. **Slide in the sled.** Feed the Bluetooth patch through the case from the top. With the cell down, slide the board end of the carrier into the second pair of slots from the bottom. Support the top plate as you push. Keep the leads clear of the rails and stop if a cable catches.
7. **Close the top.** Seat the bezel and plate. Fit all four #6 × 1/2-inch screws before the antenna bodies cover the screw heads. Fit the TD.95 blade to N and the TS.16.0111 to SMA. Check the cap opens and an unpowered USB-C plug fits between them.
8. **Close the base.** Pass the BLE patch through the bottom bezel and stick it inside the blank plate. [Check battery polarity](https://docs.rakwireless.com/product-categories/wisblock/rak19007/quickstart/) through the extension. With both antennas fitted, join the battery plugs. The radio can start immediately. Tuck the link clear of the screws, seat the bezel and fasten the blank plate with the remaining four screws.

## Models and drawings

The following STLs represent bought parts for checking the layout. Print the two plates and the sled.

| Reference mesh | Source and limits |
| --- | --- |
| [Taoglas TS.16.0111 STL]({{ '/assets/files/tracker/taoglas_ts16.stl' | relative_url }}) | Converted from Taoglas’s `TS.16.0111_Web.STEP`. The open surface model includes the lower ring and measures 60.75 mm end to end. Use it for layout only. The installed height assumes an uncompressed seat |
| [SMA jack STL]({{ '/assets/files/tracker/sma_bulkhead.stl' | relative_url }}) | Reference envelope for the Amphenol cutout. Threads and crimp are simplified |
| [RAK12501 STL]({{ '/assets/files/tracker/rak12501.stl' | relative_url }}) | Converted from [RAK’s STEP file](https://downloads.rakwireless.com/3D_File/WisBlock/3D_RAK12501.stp). It retains older RAK1910 and MAX-7Q names and shows a 0.75 mm PCB. The [drawing](https://images.docs.rakwireless.com/wisblock/rak12501/datasheet/rak12501-board-dimensions.png) specifies 1 mm. Verify the actual height |
| [RAK4631 shield STL]({{ '/assets/files/tracker/rak4631_shield.stl' | relative_url }}) | Shield from the [RAK4631 STEP](https://downloads.rakwireless.com/3D_File/WisBlock/3D_RAK4631.stp) on the existing core model |

See the [editable plate and model source](https://github.com/tthhaaddddeeuuss/openworks/tree/main/variants/tracker), [RAK12501 datasheet](https://docs.rakwireless.com/product-categories/wisblock/rak12501/datasheet/) and [RAK19007 slot schematic](https://images.docs.rakwireless.com/wisblock/rak19007/datasheet/slots-schematic.png).

## Meshtastic and field checks

Use the RAK4631 firmware, region **EU_868**, and the same modem preset and private channel as the receiving node. For the first test use the **Client** role. In [Position settings](https://meshtastic.org/docs/configuration/radio/position/), enable GPS, turn fixed position off and enable smart position. Turn off the phone’s location sharing so a phone fix cannot mask a receiver problem.

- [ ] Verify the antenna supply under load on battery power and check the receiver’s UART output outdoors with [RAK’s L76K test](https://docs.rakwireless.com/product-categories/wisblock/rak12501/quickstart/).
- [ ] Confirm the installed Meshtastic version detects the receiver. With the phone disconnected, walk between two known points and check for fresh positions on a second node.
- [ ] Compare time to first fix with the case open and closed. Check for lost fixes during LoRa transmissions.
- [ ] Check USB-C data and charging with both antennas attached. Verify Bluetooth range through the blank bottom plate.
- [ ] Log battery use for 24 hours at the intended fix and broadcast intervals. Include the active antenna in the measurement.

For a phone display, the [Apple integration notes]({% link docs/builds/lora.md %}#apple-integration-step-by-step) cover iTAK. Keep Tracker’s own GNSS enabled. See also [antenna options]({% link docs/hardware/antennas.md %}) and [radio regulations]({% link docs/guides/regulations.md %}).
