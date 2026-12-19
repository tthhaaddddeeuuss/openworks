---
title: Tracker
parent: Builds
nav_order: 1.5
description: "An EU868 Meshtastic tracker with a RAK12501 GNSS receiver, a Taoglas blade and a Waveshare Q23 on the Hammond 1455J."
---

# Tracker
{: .no_toc }

Draft
{: .label .label-yellow }

A body-worn 868 MHz Meshtastic radio designed to report its own position when the phone is out of range.
{: .fs-6 .fw-300 }

Tracker keeps the [LoRa build]({% link docs/builds/lora.md %})’s Hammond case, sled and radio. A RAK12501 on the RAK19007 adds satellite positioning. Looking at the top plate from outside, the **Taoglas blade** sits on the left, **CAZN USB-C** in the middle and the **Waveshare Q23** on the right.

<iframe src="{{ '/assets/mockups/tracker/' | relative_url }}" title="Tracker with the LoRa blade, capped USB-C and Q23 antenna" style="display:block;width:100%;height:clamp(410px,63vw,540px);border:1px solid #eeebee;border-radius:4px;"></iframe>

Drag to turn the radio. Choose **Top end** for a close-up or **Sockets** to take both antennas and the cap off. [Open the 3D view full screen]({{ '/assets/mockups/tracker/' | relative_url }}) or [view a still of the top plate]({{ '/assets/images/tracker/top.jpg' | relative_url }}).

{: .warning }
The active Q23 needs at least 3.3 V at its SMA connector. The receiver’s stock feed falls short on paper. The [antenna power circuit](#power-for-the-q23) still needs a bench test before this build can be used in the field.

## Top plate

The rotary switch and knob are gone. Their place goes to the USB-C socket, leaving the two antennas 48 mm apart. The cap strap loops over the long edge of the plate, clear of the Q23. The battery connects directly to the base board, so there is no external power switch.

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
| SMA female · GNSS | 24 mm right | Ø6.5 mm | 6.0 mm |

Print the A4 drawing at 100% and check the 100 mm scale bar before using the lower outline. The STL is in millimetres, outside face down. The four countersinks match the LoRa plate. The SMA cutout follows drawing 336313-12, rev B, for the [Amphenol rear-mount jack](https://www.amphenolrf.com/part/336313-12-0150). The maximum panel thickness is 3.2 mm. Check the actual jack and the depth of the Q23’s recessed SMA before printing a set.

In the model the cap body clears the blade by 2.0 mm and the Q23 by 1.9 mm. The cap tab comes within **0.65 mm** of the Q23 as it turns. That leaves little room for print variation. Test the tether and cap with both antennas fitted. The flexible strap and finger clearance are outside that calculation.

## Receiver and radio

The RAK4631 handles LoRa and Bluetooth. The green board beside it is the **RAK12501** with a Quectel L76K receiver. Its 24-pin connector uses **slot A (J4)** on the top of the RAK19007. The long board extends over slot B, which stays empty. The small gold socket at the far end of the green board is the GNSS antenna input.

<iframe src="{{ '/assets/mockups/tracker/' | relative_url }}?model=boards" title="RAK19007 with the RAK4631 core and RAK12501 in slot A" class="box-mockup" loading="lazy"></iframe>

[Inspect the board stack full screen]({{ '/assets/mockups/tracker/' | relative_url }}?model=boards). The receiver talks to the core over UART. The Q23 can receive several bands, but the L76K determines which signals Tracker can use.

### Power for the Q23

[Waveshare specifies 3.3–16 V and 13 mA](https://www.waveshare.com/gnss-helical-antenna.htm?sku=35087) for the Q23. The [L76K antenna output](https://files.waveshare.com/upload/d/db/Quectel_L76K_Hardware_Design_V1.0.pdf#page=19) follows its supply. On [RAK’s schematic](https://images.docs.rakwireless.com/wisblock/rak12501/datasheet/rak12501-schematic.png), pin 14 feeds J8 through R24 (10 Ω) and L1. At nominal load, **3.30 V − 0.013 A × 10 Ω = 3.17 V** before losses in the cable.

The proposed fix is a 50 Ω bias tee. It adds DC to the antenna coax while blocking DC towards the receiver. The regulated supply must run from the battery with USB unplugged.

![Proposed feed from a regulated supply through a bias tee to the Q23, with DC blocked on the receiver side]({{ '/assets/images/tracker/gnss-feed.svg' | relative_url }})

A [Mini-Circuits TCBT-6G+](https://www.minicircuits.com/pdfs/TCBT-6G%2B.pdf) is one candidate for a small interface board. The regulator, board layout and mounting are open. Check the loaded voltage at the SMA and confirm DC isolation at the receiver before connecting J8. The 3D views show mechanical fit only and omit this circuit and the cable runs.

## Bill of materials

Quantities are for one Tracker. The antenna feed is provisional, so the final cost and battery life are still open.

| Part | Specification | Qty |
| --- | --- | --- |
| Radio | [WisBlock Meshtastic Starter Kit](https://store.rakwireless.com/products/wisblock-meshtastic-starter-kit), EU868, RAK4631 and RAK19007 | 1 |
| GNSS | [RAK12501](https://store.rakwireless.com/products/wisblock-rak12501-gnss-module) with M1.2 × 3 mm fixing screw | 1 |
| LoRa | [Taoglas TD.95.6H31](https://www.digikey.ie/en/products/detail/taoglas-limited/TD-95-6H31/13534304) blade, N male, plus a 100–150 mm I-PEX to N female bulkhead lead and seal | 1 set |
| GNSS antenna | [Waveshare Q23](https://www.waveshare.com/gnss-helical-antenna.htm?sku=35087), Ø23 × 56 mm, standard SMA male | 1 |
| GNSS feed | Standard SMA female rear bulkhead, nut, washer, 50 Ω coax and I-PEX lead for J8. Allow for the isolated bias tee and regulator | 1 set |
| USB-C | [CAZN](https://www.caznelectrics.com/) E10T-FT3.1-PWF/MT3.1-NWA-0.1FPC socket with 100 mm ribbon, gasket and E10T-VP-ST cap | 1 set |
| Enclosure | [Hammond 1455J1201BK](https://www.hammfg.com/part/1455j1201bk), both bezels, printed Tracker top and blank bottom, eight #6 × 1/2-inch countersunk screws | 1 set |
| Carrier | Printed sled, four 3 mm spacers, four M2.5 × 8 mm countersunk screws and nuts | 1 set |
| Battery | Protected 3.7 V flat LiPo with JST PH 2.0 plug, about 3,000 mAh subject to fit. Check polarity against the base board | 1 |
| Bluetooth | Kit PCB antenna inside the plastic bottom plate | 1 |

### Shared print files

The [blank bottom plate]({{ '/assets/files/lora/hammond1455J_endplate_D_blank.stl' | relative_url }}) and [RAK19007 carrier sled]({{ '/assets/files/lora/hammond1455J_carrier_sled_RAK19007.stl' | relative_url }}) are unchanged. The sled holds the board with USB-C facing the top plate and the cell underneath. Check the ribbon fold and space for both coax leads before closing the case.

### Models and drawings

The following STLs represent bought parts for checking the layout. Print the two plates and the sled.

| Reference mesh | Source and limits |
| --- | --- |
| [Waveshare Q23 STL]({{ '/assets/files/tracker/waveshare_q23.stl' | relative_url }}) | [Outline drawing](https://www.waveshare.com/img/devkit/accessories/Q25-GNSS-Helical-Antenna/Q25-GNSS-Helical-Antenna-details-size-3.jpg) with Ø10 and Ø13 mm details under the radome. Recess depths and seating height are estimated |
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
- [ ] Log battery use for 24 hours at the intended fix and broadcast intervals. Include the active antenna and regulator in the measurement.

For a phone display, the [Apple integration notes]({% link docs/builds/lora.md %}#apple-integration-step-by-step) cover iTAK. Keep Tracker’s own GNSS enabled. See also [antenna options]({% link docs/hardware/antennas.md %}) and [radio regulations]({% link docs/guides/regulations.md %}).
