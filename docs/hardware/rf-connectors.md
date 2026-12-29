---
title: RF connectors
parent: Hardware
nav_order: 3
description: "N, SMA and TNC antenna jacks on Hammond 1455J top plates for LoRa and Tracker, with pigtails, plate drawings and CAD files."
---

# RF connectors
{: .no_toc }

Draft
{: .label .label-yellow }

N, SMA and TNC jacks on the Hammond 1455J top plates for LoRa and Tracker.
{: .fs-6 .fw-300 }

Match the male plug on your [antenna]({% link docs/hardware/antennas.md %}) to the female jack on the plate. All three families here use standard polarity. An RP-SMA plug will screw onto an SMA jack but leave the centre contacts disconnected.

{% capture repo %}{{ site.gh_edit_repository }}/blob/{{ site.gh_edit_branch }}{% endcapture %}
{% assign n = repo | append: '/variants/lora-top-n-flange' %}
{% assign mixed = repo | append: '/variants/tracker-top-n-sma-flange' %}
{% capture previous %}{{ site.gh_edit_repository }}/blob/c1be6a59aa96f6113f64fb9c5e5581c8378b6d16{% endcapture %}
{% assign old_mixed = previous | append: '/variants/tracker-top-n-sma-flange' %}
{% assign rear = repo | append: '/variants/tracker-top-sma-flange' %}
{% assign sma = repo | append: '/variants/lora-top-sma-flange' %}
{% assign tnc = repo | append: '/variants/lora-top-tnc-flange' %}

## Top plates by antenna end

[N female](#n-female) · [SMA female](#sma-female) · [TNC female](#tnc-female)

**Main builds** are in bold. Variant links open the build notes on GitHub. Left and right are as seen from outside. All three Tracker plates have an N jack for LoRa and an SMA jack for GNSS.

See **Specs** for drawings and **Files** for STL and STEP models. Links marked **Adapter** cover the connector itself.

[tracker-pdf]: {% link assets/drawings/top-plates/OW-1455J-201.pdf %}
[tracker-stl]: {% link assets/files/tracker/hammond1455J_tracker_top.stl %}
[tracker-step]: {% link assets/files/tracker/hammond1455J_tracker_top.step %}
[old-pdf]: {{ previous }}/assets/drawings/top-plates/OW-1455J-114.pdf
[old-stl]: {{ old_mixed }}/files/hammond1455J_endplate_top_N-PWR-SMA.stl
[old-step]: {{ old_mixed }}/files/hammond1455J_endplate_top_N-PWR-SMA.step
[mixed-pdf]: {% link assets/drawings/top-plates/OW-1455J-114.pdf %}
[mixed-stl]: {{ mixed }}/files/hammond1455J_endplate_top_N-PWR-SMA.stl
[mixed-step]: {{ mixed }}/files/hammond1455J_endplate_top_N-PWR-SMA.step
[rear-pdf]: {% link assets/drawings/top-plates/OW-1455J-211.pdf %}
[rear-stl]: {{ rear }}/files/hammond1455J_tracker_top_SMA-flange.stl
[rear-step]: {{ rear }}/files/hammond1455J_tracker_top_SMA-flange.step

[Top plates and RF connectors · one-page A3 guide]({% link assets/drawings/top-plates/OW-1455J-connectors.pdf %}) · [All nine A3 drawings]({% link assets/drawings/top-plates/OW-1455J-top-plates.pdf %}) · [Fabrication inventory]({{ repo }}/assets/README.md#top-plate)

The guide shows each outside face with openings A, B and C from left to right. Check marks identify the preferred RF parts. The alternatives table lists nominal fits for existing holes. Verify the actual hardware before assembly.

The jack models below are fit references. Print only the plates and gaskets.

## N female

| Build | Mount and use | Manufacturer part number | Specs | Files |
| --- | --- | --- | --- | --- |
| **Main · [LoRa]({% link docs/builds/lora.md %})** | Rev D · [Bulkhead]({% link docs/builds/lora.md %}#assembly) for the 868 MHz blade | HELTEC-IPEX-TYPEN-F-1M-3212<br>Currently fitted | [Print]({% link assets/drawings/top-plates/OW-1455J-101.pdf %}) · [CNC]({% link assets/drawings/top-plates/OW-1455J-102.pdf %}) · [Stock]({% link assets/drawings/top-plates/OW-1455J-103.pdf %}) | [STL]({% link assets/files/lora/hammond1455J_endplate_D_top_LORA-PWR-USB.stl %}) · [STEP]({% link assets/files/lora/hammond1455J_endplate_D_top_LORA-PWR-USB_CNC.step %}) |
| **Main · [Tracker]({% link docs/builds/tracker.md %})** | Rev C · [Left bulkhead]({% link docs/builds/tracker.md %}#top-plate) for LoRa | [Unspecified]({% link docs/builds/tracker.md %}#bill-of-materials)<br>100 mm lead | [PDF][tracker-pdf] | [STL][tracker-stl] · [STEP][tracker-step] |
| Variant · [Tracker rear SMA flange]({{ rear }}/README.md) | Left · same LoRa bulkhead as Rev C | [Unspecified]({% link docs/builds/tracker.md %}#bill-of-materials)<br>100 mm lead | [PDF][rear-pdf] | [STL][rear-stl] · [STEP][rear-step] |
| Variant · [LoRa N flange]({{ n }}/README.md) | Four-bolt flange to stop the jack turning · concept | [IMS 198.62.2218.095](https://www.imscs.com/en/eCatalog/product/198-62-2218-095) jack | [PDF]({% link assets/drawings/top-plates/OW-1455J-111.pdf %}) | [STL]({{ n }}/files/hammond1455J_endplate_top_LORA-PWR-USB_N-flange.stl) |
| Variant · [LoRa N flange]({{ n }}/README.md) | N to SMA option · requires a new plate | [Amphenol RF 242163](https://www.amphenolrf.com/part/242163) | [Adapter drawing](https://www.amphenolrf.com/assets/file/4065787427) | [Adapter STEP](https://www.amphenolrf.com/assets/file/4067546371?returnUrl=%2Fpart%2F242163) (sign-in) |
| Variant · [LoRa N flange]({{ n }}/README.md) | N to SMA · rear mount, requires a new plate | [Telegärtner 100024200](https://www.telegaertner.com/en/product/online-catalogue-coax/inter-series-adaptors/n-to-sma/n-to-sma-f-f-panel-100024200) | [Adapter drawing](https://www.telegaertner.com/fileadmin/pdms_files/J01027b0008kp.pdf) · [Rear cutout](https://www.telegaertner.com/fileadmin/pdms_files/Z0053RP.pdf) | [Adapter STEP](https://www.telegaertner.com/fileadmin/pdms_files/J01027B0008.STEP) |
| Variant · [LoRa N flange]({{ n }}/README.md) | N to SMA · gasket on the N side | [Centric RF C3643](https://www.centricrf.com/adapters/n-adapters/n-to-sma-flange-adapters/c3643-sma-to-n-f-f-flange-gasket-n-side-11ghz-vswr-1-3-brass-ip67/) | [Adapter drawing](https://www.centricrf.com/content/pdf/C3643.pdf) | — |
| Variant · [LoRa N flange]({{ n }}/README.md) | N to SMA · O-ring on the SMA side | [Centric RF C3641](https://www.centricrf.com/adapters/n-adapters/n-to-sma-flange-adapters/c3641-sma-to-n-f-f-flange-oring-sma-side-11ghz-vswr-1-3-brass-ip67/) | [Adapter drawing](https://www.centricrf.com/content/pdf/C3641rev1.pdf) | — |
| Variant · [LoRa N flange]({{ n }}/README.md) | N to SMA · stainless steel, O-ring on the SMA side | [Centric RF C3659](https://www.centricrf.com/adapters/n-adapters/n-to-sma-flange-adapters/c3659-sma-to-n-f-f-flange-adapter-18ghz-vswr-1-15-s-steel-ip68/) | [Adapter drawing](https://www.centricrf.com/content/pdf/C3659rev1.pdf) | — |
| Variant · [Tracker N and SMA flanges]({{ mixed }}/README.md) | Left · front-mounted LoRa N with solder pin · default | [IMS 198.62.2218.095](https://www.imscs.com/en/eCatalog/product/198-62-2218-095) jack | [Plate PDF][mixed-pdf] | [Plate STL][mixed-stl] · [Plate STEP][mixed-step] · [Gasket STL]({{ n }}/files/N-flange_gasket_TPU_1mm.stl) |
| Variant · [LoRa N flange]({{ n }}/README.md) and [Tracker N and SMA flanges]({{ mixed }}/README.md) | Front-mounted solder cup option · revised cutout required | [Radiall R161410037](https://www.radiall.com/n-3-4-inch-square-flange-jack-receptacle-with-solder-pot-contact-r161410037.html) | [Jack drawing and cutout](https://radiall-files.s3.amazonaws.com/tds/coaxialconnectors/R161410037%20D.pdf) | [Jack STEP](https://radiall-files.s3.amazonaws.com/step/coaxialconnectors/R161.410.037D.STEP) |
| Variant · [Tracker N and SMA flanges · index 02]({{ old_mixed }}/README.md) | Left · LoRa N to SMA · previous | [QAXIAL N-SMA46-01](https://www.rf-microwave.com/en/qaxial/n-sma46-01/4-holes-flange-n-female-to-sma-female-coaxial-adapter/ada-50f/) | [Plate PDF][old-pdf] · [Adapter drawing](https://www.rf-microwave.com/resources/products_attachments/67587382cf496.pdf) | [Plate STL][old-stl] · [Plate STEP][old-step] · [Approximate fit model]({{ old_mixed }}/models/N.stl) |
| Variant · [Tracker N and SMA flanges · index 02]({{ old_mixed }}/README.md) | N to SMA · shared Ø13.2 mm cutout | [HUBER+SUHNER 22543458][hs-22543458]<br>[HUBER+SUHNER 22643564][hs-22643564] | [Adapter drawing][hs-standard-drawing] · [ML 13 cutout][hs-ml13] | [Adapter STEP][hs-standard-step] |
| Variant · [Tracker N and SMA flanges · index 02]({{ old_mixed }}/README.md) | Precision N to SMA · check centre opening | [HUBER+SUHNER 22645162][hs-22645162] | [Adapter drawing][hs-precision-drawing] | [Adapter STEP][hs-precision-step] |
| Variant · [Tracker N and SMA flanges · index 02]({{ old_mixed }}/README.md) | N to SMA · Ø16.1–16.3 mm cutout | [Radiall R191381000][radiall-381] | [Adapter drawing and cutout][radiall-381-drawing] | [Adapter STEP][radiall-381-step] · [IGES][radiall-381-iges] |
| Variant · [Tracker N and SMA flanges · index 02]({{ old_mixed }}/README.md) | N-18 to SMA · Ø16.2 mm minimum cutout | [Radiall R191382000][radiall-382] | [Adapter drawing and cutout][radiall-382-drawing] | — |
| Variant · [Tracker N and SMA flanges · index 02]({{ old_mixed }}/README.md) | N to SMA · four-hole flange, dimensions unverified | Radiall R191331016 | [Product specs][radiall-331] | — |

[hs-22543458]: https://www.hubersuhner.com/en/shop/product/connectors-adapters/coaxial-adapters/22543458/coaxial-adapter-n-sma-50-ohm-panel-jack-jack-female-female-flange-mount
[hs-22643564]: https://www.hubersuhner.com/en/shop/product/connectors-adapters/coaxial-adapters/22643564/coaxial-adapter-n-sma-50-ohm-panel-jack-jack-female-female-flange-mount
[hs-standard-drawing]: https://www.hubersuhner.com/Asset/eyJpZGVudGlmaWVyIjo2MTU0MiwidHlwZSI6ImFzc2V0In0/-nU8_JBf5CmT2kNo/57833F74-B16E-11EB-982B-005056831ED1.PDF
[hs-ml13]: https://www.hubersuhner.com/Asset/eyJpZGVudGlmaWVyIjo4MTA3NCwidHlwZSI6ImFzc2V0In0/RfsO6eApLh4zxJ_d/DOU-00013979_D.PDF
[hs-standard-step]: https://brand.hubersuhner.com/api/asset/eyJjbGllbnRJZCI6bnVsbCwiaWQiOjY2NDI0LCJ0aW1lc3RhbXAiOjE3MTg2NDA3NDUsInZlcnNpb24iOjE2ODI3NTkxMDV9:huber-suhnerag:N-VzSY-zQ_pYMKccjMPJmzevk0iaPItvsa8-MYW1G-k/download
[hs-22645162]: https://www.hubersuhner.com/en/shop/product/connectors-adapters/coaxial-adapters/22645162/coaxial-adapter-n-precision-sma-50-ohm-panel-jack-jack-female-female-flange-mount
[hs-precision-drawing]: https://www.hubersuhner.com/Asset/eyJpZGVudGlmaWVyIjo2MTUzMywidHlwZSI6ImFzc2V0In0/iNx09aKaEEIMMO1b/911198ED-B16D-11EB-982B-005056831ED1.PDF
[hs-precision-step]: https://brand.hubersuhner.com/api/asset/eyJjbGllbnRJZCI6bnVsbCwiaWQiOjY2NDE5LCJ0aW1lc3RhbXAiOjE3MTg2NDA3NDUsInZlcnNpb24iOjE2ODI3NTkwOTl9:huber-suhnerag:LOY-zMi4GNE0KnM3nXP1O0sEP2_L25BAc1JCNa0V_-Q/download
[radiall-381]: https://www.radiall.com/n-female-sma-female-square-flange-straight-adapter-r191381000.html
[radiall-381-drawing]: https://radiall-files.s3.amazonaws.com/tds/coaxialconnectors/R191381000_06-12-16D.pdf
[radiall-381-step]: https://radiall-files.s3.amazonaws.com/step/coaxialconnectors/R191.381.000D.STEP
[radiall-381-iges]: https://radiall-files.s3.amazonaws.com/igs/coaxialconnectors/R191.381.000%20D.IGS
[radiall-382]: https://www.radiall.com/n-18-female-sma-female-square-flange-straight-adapter-r191382000.html
[radiall-382-drawing]: https://radiall-files.s3.amazonaws.com/tds/coaxialconnectors/R191382000%20B.pdf
[radiall-331]: https://www.radiall.com/n-female-sma-female-straight-square-flange-adapter-r191331016.html

**Tracker N and SMA flanges.** [Plate 114, index 03][mixed-pdf] pairs the IMS N solder jack for LoRa with the Amphenol SMA adapter for GNSS. Both mount from the front, 23.75 mm either side of the rotary. Fit the IMS jack on the 1 mm TPU gasket and the Amphenol directly on the 3 mm plate. See the [assembly notes]({{ mixed }}/README.md#assembly) for the solder tag and fasteners.

**Radiall solder cup option.** The R161410037 shares the IMS jack’s 17.5 mm square flange outline and 12.7 mm square screw pattern. Its solder cup needs a **Ø9.2–9.4 mm centre opening**. Plates 111 and 114 and the IMS gasket have Ø4.3 mm openings. Revise the plate and gasket before printing. Radiall specifies Ø3.2–3.3 mm screw holes in the panel. The IMS plates use Ø3.4 mm. Check the fit with the thicker 2.4 mm flange.

**Earlier Tracker N to SMA options.** [Index 02][old-pdf] paired the QAXIAL N-SMA46-01 with the Telegärtner 100024791. Use its archived files for that combination. The other six N to SMA adapters need a separate fit check. The three HUBER+SUHNER adapters and both Radiall models with drawings have 25.4 mm square flanges with holes on an 18.25 mm square. They exceed the 24 mm available behind the plate. For a front mount, check the centre hole, screws and seal before printing. Radiall lists R191331016 without a dimensioned drawing.

**LoRa N to SMA options.** The five alternatives for the [LoRa N flange]({{ n }}/README.md) take an N male antenna outside and an SMA male to U.FL pigtail inside. All need a different cutout from the IMS jack on plate 111 (Ø4.3 mm on a 12.7 mm square). Amphenol specifies Ø16.1 mm on an 18.24 mm square. The Telegärtner 100024200 O-ring faces the N end, so the flange mounts behind the plate using Z053 (Ø18 mm on an 18.2 mm square). Its 25.4 mm flange exceeds the 24 mm clear height of the stock Hammond box.

**Can the Centric RF adapters share a plate?** All three have four holes on a 0.72″ (18.29 mm) square. The flange holes are Ø0.125″ (3.18 mm) on C3643 and C3641 and Ø0.13″ (3.30 mm) on C3659. The drawings give no common centre cutout. The C3643 gasket seats against the panel from inside the box, while the other two seal from outside. Verify the centre opening and seal contact before treating them as interchangeable.

For machining, send the Rev D STEP with the **CNC** drawing (102). The USB-C cutout differs on all three LoRa bulkhead plates. For the stock panel, print the **Stock** drawing (103) at 100%, check the 100 mm bar and use the 1:1 outline.

**Rear bulkhead.** LoRa and Tracker specify a rear-mount N female jack with a 5/8″-24 D-flat thread for the Taoglas TD.95.6H31 blade. Fit the O-ring inside and the washer and nut outside. Check the jack's D-flat against the Ø16.3 mm opening, 15.25 mm to the flat. The [jack model (GLB)]({% link assets/mockups/models/n_bulkhead.glb %}) is approximate.

The [I-PEX pigtail]({% link docs/builds/lora.md %}#bill-of-materials) plugs into the **LoRa U.FL** on the RAK4631. The [socket labels]({% link assets/images/lora/rak-stack.jpg %}), [cable route]({% link assets/images/lora/enclosure-layout.jpg %}) and [RAK4631 schematic](https://docs.rakwireless.com/product-categories/wisblock/rak4631/datasheet/#schematic-diagram) distinguish LoRa from Bluetooth.

**Four-hole flange.** The IMS jack mounts from outside with four M3 screws. It takes a bare-ended 100–150 mm U.FL (I-PEX MHF1) lead. Solder the centre conductor to the pin and the braid to a tag under the lower inner nut. The tag connects the braid to the flange across the plastic plate.

[Jack STL]({{ n }}/models/IMS_198.62.2218.095_N_jack.stl) · [Optional gasket STL]({{ n }}/files/N-flange_gasket_TPU_1mm.stl) · [Inside view and solder tag]({{ n }}/images/02-inside.png)

## SMA female

| Build | Mount and use | Manufacturer part number | Specs | Files |
| --- | --- | --- | --- | --- |
| **Main · [Tracker]({% link docs/builds/tracker.md %})** | Rev C · [Right bulkhead]({% link docs/builds/tracker.md %}#assembly) for active GNSS | [Amphenol RF 336313-12-0150](https://www.amphenolrf.com/part/336313-12-0150)<br>150 mm assembly | [PDF][tracker-pdf] | [STL][tracker-stl] · [STEP][tracker-step] |
| Variant · [LoRa SMA flanges]({{ sma }}/README.md) | One flange on each side of the switch · concept | IMS 3924.42.2418.01 jack<br>[K-2145 assembly](https://www.imscs.com/en/eCatalog/product/K-2145) | [PDF]({% link assets/drawings/top-plates/OW-1455J-112.pdf %}) | [STL]({{ sma }}/files/hammond1455J_endplate_top_SMA-PWR-SMA.stl) |
| Variant · [Tracker N and SMA flanges]({{ mixed }}/README.md) | Right · front-mounted GNSS SMA flange · default | [Amphenol SV Microwave M55339/28-30002](https://www.svmicrowave.com/sma-female-flange-mount-adapter-4-hole) | [Plate PDF][mixed-pdf] · [Adapter drawing](https://www.svmicrowave.com/Attachment/DownloadFile?downloadId=8038&productId=2899) | [Plate STL][mixed-stl] · [Plate STEP][mixed-step] · [Adapter STEP](https://www.svmicrowave.com/Attachment/DownloadFile?downloadId=8039&productId=2899) |
| Variant · [Tracker N and SMA flanges · index 02]({{ old_mixed }}/README.md) | Right · GNSS SMA flange · previous | [Telegärtner 100024791](https://www.telegaertner.com/en/product/online-catalogue-coax/sma/sma-panel-adaptor/sma-panel-adaptor-f-f-100024791) | [Plate PDF][old-pdf] · [Adapter drawing](https://www.telegaertner.com/fileadmin/pdms_files/J01154A0011KP.pdf) · [Cutout](https://www.telegaertner.com/fileadmin/pdms_files/Z0029RP.pdf) | [Plate STL][old-stl] · [Plate STEP][old-step] · [Adapter STEP](https://www.telegaertner.com/fileadmin/pdms_files/J01154A0011.STEP) |
| Variant · [Tracker rear SMA flange]({{ rear }}/README.md) | Right · rear-mounted GNSS SMA flange · default | [Amphenol SV Microwave M55339/28-30002](https://www.svmicrowave.com/sma-female-flange-mount-adapter-4-hole) | [Plate PDF][rear-pdf] · [Adapter drawing](https://www.svmicrowave.com/Attachment/DownloadFile?downloadId=8038&productId=2899) | [Plate STL][rear-stl] · [Plate STEP][rear-step] · [Adapter STEP](https://www.svmicrowave.com/Attachment/DownloadFile?downloadId=8039&productId=2899) |
| Variant · [LoRa SMA flanges]({{ sma }}/README.md#twin-amphenol-option) | Two front-mounted SMA adapters · option | [Amphenol SV Microwave M55339/28-30002](https://www.svmicrowave.com/sma-female-flange-mount-adapter-4-hole) | [Adapter drawing](https://www.svmicrowave.com/Attachment/DownloadFile?downloadId=8038&productId=2899) | [Amphenol plate STL]({{ sma }}/files/hammond1455J_endplate_top_SMA-PWR-SMA_Amphenol.stl) · [Adapter STEP](https://www.svmicrowave.com/Attachment/DownloadFile?downloadId=8039&productId=2899) |

**Front-mounted Amphenol SMA.** Use one M55339/28-30002 on [Tracker plate 114][mixed-pdf] or two in place of the IMS K-2145 assemblies on the [twin SMA variant]({{ sma }}/README.md#twin-amphenol-option). Pass the long end through from outside and attach an SMA male to U.FL lead inside each jack. Each flange needs a Ø6.6 mm opening and four Ø2.7 mm holes on an 8.64 mm square. Use the Amphenol plate STL for the pair. The IMS plate (112) and gaskets have smaller openings.

**Tracker rear SMA flange.** [Plate 211][rear-pdf] keeps the Rev C N bulkhead and USB-C socket. Fit the Amphenol M55339/28-30002 from behind, with the longer end through the Ø6.6 mm opening. The four Ø2.7 mm holes are on an 8.64 mm square. Use [low screw heads]({{ rear }}/README.md#assembly) no higher than 1.3 mm under the GNSS antenna.

**Tracker Rev C rear bulkhead.** The Amphenol jack takes a Ø6.5 mm opening, 6 mm to the flat. Check the [drawing (PDF)](https://www.amphenolrf.com/assets/file/4065789678) against your jack. Run a 150 mm, 50 Ω DC-continuous lead to **J8 on the RAK12501**. The receiver powers the active Taoglas TS.16.0111 through the same coax that carries the GNSS signal back.

[Jack STL]({% link assets/files/tracker/sma_bulkhead.stl %}) · [GNSS feed]({% link assets/images/tracker/gnss-feed.svg %}) · [RAK12501 schematic](https://images.docs.rakwireless.com/wisblock/rak12501/datasheet/rak12501-schematic.png) · [Assembly guide (PDF)]({% link assets/files/tracker/tracker-assembly.pdf %})

**Twin IMS flanges.** Each K-2145 comes with about 126 mm of cable ending in a U.FL plug. Pass the plug through the 4.2 mm hole first. Each jack mounts from outside on a 1 mm gasket with four M2.5 screws.

[Jack STL]({{ sma }}/models/IMS_3924.42.2418.01_SMA_jack.stl) · [Gasket STL, print two]({{ sma }}/files/SMA-flange_gasket_TPU_1mm.stl) · [Exploded view]({{ sma }}/images/03-parts.png)

## TNC female

| Build | Mount and use | Manufacturer part number | Specs | Files |
| --- | --- | --- | --- | --- |
| Variant · [LoRa TNC flanges]({{ tnc }}/README.md) | Two rear flanges with a central switch · fit study | IMS 4636.02.2319.045 jack<br>[K-2601 assembly](https://www.imscs.com/en/eCatalog/product/K-2601) | [PDF]({% link assets/drawings/top-plates/OW-1455J-113.pdf %}) | [STL]({{ tnc }}/files/hammond1455J_endplate_top_TNC-PWR-TNC.stl) |

**Twin flanges.** Each K-2601 comes with an AGK-2952 O-ring and a 150 mm lead to U.FL. The flange sits inside the plate with four M3 screws. Check the assumed 12.7 mm square hole pattern and O-ring recess against the actual jack before printing. The closest nut clears the case by just 0.47 mm in the model.

[Jack STL]({{ tnc }}/models/IMS_4636.02.2319.045_TNC_jack.stl) · [Clearance section]({{ tnc }}/images/04-section.png) · [Dimensions to confirm]({{ tnc }}/README.md#open-points)

## Wiring the twin plates

On both twin plates the **left** lead goes to the RAK4631 LoRa socket. The **right** jack has no fixed role. Options include the RAK4631 BLE socket or a separate GNSS module with its own U.FL socket. For an active antenna, check the module supplies bias and the cable passes DC.

The second jack takes the USB-C position. For charging and data, see the [CAZN]({{ repo }}/variants/lora-bottom-cazn-hex/README.md) and [Amphenol]({{ repo }}/variants/lora-bottom-usbc/README.md) bottom plates.
