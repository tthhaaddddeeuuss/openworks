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
{% assign sma = repo | append: '/variants/lora-top-sma-flange' %}
{% assign tnc = repo | append: '/variants/lora-top-tnc-flange' %}

## Top plates by antenna end

Left and right are as seen from outside. **Tracker** appears twice because its two jacks share one plate. The numbers link to the OW-1455J drawings (PDF).

| Panel jack | Build and use | Plate drawings and models |
| --- | --- | --- |
| **[N](#n-female)** bulkhead | **[LoRa Rev D]({% link docs/builds/lora.md %}#assembly)** · One 868 MHz blade, with the switch and USB-C alongside | Print [101]({% link assets/drawings/top-plates/OW-1455J-101.pdf %}) · [STL]({% link assets/files/lora/hammond1455J_endplate_D_top_LORA-PWR-USB.stl %})<br>CNC [102]({% link assets/drawings/top-plates/OW-1455J-102.pdf %}) · [STEP]({% link assets/files/lora/hammond1455J_endplate_D_top_LORA-PWR-USB_CNC.step %})<br>Drill stock [103]({% link assets/drawings/top-plates/OW-1455J-103.pdf %}) |
| **[N](#n-female)** bulkhead | **[Tracker Rev C]({% link docs/builds/tracker.md %}#top-plate)** · LoRa blade on the left | [201][tracker-pdf] · [STL][tracker-stl] · [STEP][tracker-step] |
| **[N](#n-female)** flange | [LoRa N flange]({{ n }}/README.md) · Four bolts keep the blade from turning the jack in a printed plate. Concept | [111]({% link assets/drawings/top-plates/OW-1455J-111.pdf %}) · [STL]({{ n }}/files/hammond1455J_endplate_top_LORA-PWR-USB_N-flange.stl) |
| **[SMA](#sma-female)** bulkhead | **[Tracker Rev C]({% link docs/builds/tracker.md %}#assembly)** · Active GNSS antenna on the right | [201][tracker-pdf] · [STL][tracker-stl] · [STEP][tracker-step] |
| **[SMA](#sma-female)** flange × 2 | [LoRa twin SMA]({{ sma }}/README.md) · One jack on each side of the switch. Concept | [112]({% link assets/drawings/top-plates/OW-1455J-112.pdf %}) · [STL]({{ sma }}/files/hammond1455J_endplate_top_SMA-PWR-SMA.stl) |
| **[TNC](#tnc-female)** flange × 2 | [LoRa twin TNC]({{ tnc }}/README.md) · Fit study for two rear flanges and clearance around the knob | [113]({% link assets/drawings/top-plates/OW-1455J-113.pdf %}) · [STL]({{ tnc }}/files/hammond1455J_endplate_top_TNC-PWR-TNC.stl) |

[tracker-pdf]: {% link assets/drawings/top-plates/OW-1455J-201.pdf %}
[tracker-stl]: {% link assets/files/tracker/hammond1455J_tracker_top.stl %}
[tracker-step]: {% link assets/files/tracker/hammond1455J_tracker_top.step %}

[All seven A3 drawings]({% link assets/drawings/top-plates/OW-1455J-top-plates.pdf %}) · [Fabrication inventory]({{ repo }}/assets/README.md#top-plate)

The jack models below are fit references. Print only the plates and gaskets.

For machining, send the Rev D STEP with **102**. The USB-C cutout differs on all three LoRa bulkhead plates. For the stock panel, print **103** at 100%, check the 100 mm bar and use the 1:1 outline.

## N female

**Rear bulkhead.** The Taoglas TD.95.6H31 blade screws onto the same type of jack on LoRa and Tracker. Fit the O-ring inside and the washer and nut outside. Check the jack's D-flat against the Ø16.3 mm opening, 15.25 mm to the flat. The [jack model (GLB)]({% link assets/mockups/models/n_bulkhead.glb %}) is approximate.

The I-PEX pigtail plugs into the **LoRa U.FL** on the RAK4631. Use 100–150 mm for LoRa or a nominal 100 mm for Tracker. The [socket labels]({% link assets/images/lora/rak-stack.jpg %}), [cable route]({% link assets/images/lora/enclosure-layout.jpg %}) and [RAK4631 schematic](https://docs.rakwireless.com/product-categories/wisblock/rak4631/datasheet/#schematic-diagram) distinguish LoRa from Bluetooth.

**Four-hole flange.** The [IMS 198.62.2218.095](https://www.imscs.com/en/eCatalog/product/198-62-2218-095) mounts from outside with four M3 screws. It takes a bare-ended 100–150 mm U.FL (I-PEX MHF1) lead. Solder the centre conductor to the pin and the braid to a tag under the lower inner nut. The tag connects the braid to the flange across the plastic plate.

[Jack STL]({{ n }}/models/IMS_198.62.2218.095_N_jack.stl) · [Optional gasket STL]({{ n }}/files/N-flange_gasket_TPU_1mm.stl) · [Inside view and solder tag]({{ n }}/images/02-inside.png)

## SMA female

**Tracker rear bulkhead.** The [Amphenol 336313-12-0150](https://www.amphenolrf.com/part/336313-12-0150) takes a Ø6.5 mm opening, 6 mm to the flat. Check the [drawing (PDF)](https://www.amphenolrf.com/assets/file/4065789678) against your jack. Run a 150 mm, 50 Ω DC-continuous lead to **J8 on the RAK12501**. The receiver powers the active Taoglas TS.16.0111 through the same coax that carries the GNSS signal back.

[Jack STL]({% link assets/files/tracker/sma_bulkhead.stl %}) · [GNSS feed]({% link assets/images/tracker/gnss-feed.svg %}) · [RAK12501 schematic](https://images.docs.rakwireless.com/wisblock/rak12501/datasheet/rak12501-schematic.png) · [Assembly guide (PDF)]({% link assets/files/tracker/tracker-assembly.pdf %})

**Twin flanges.** Each [IMS K-2145](https://www.imscs.com/en/eCatalog/product/K-2145) assembly pairs a 3924.42.2418.01 jack with about 126 mm of cable and a U.FL plug. Pass the plug through the 4.2 mm hole first. Each jack mounts from outside on a 1 mm gasket with four M2.5 screws.

[Jack STL]({{ sma }}/models/IMS_3924.42.2418.01_SMA_jack.stl) · [Gasket STL, print two]({{ sma }}/files/SMA-flange_gasket_TPU_1mm.stl) · [Exploded view]({{ sma }}/images/03-parts.png)

## TNC female

**Twin flanges.** Each [IMS K-2601](https://www.imscs.com/en/eCatalog/product/K-2601) assembly has a 4636.02.2319.045 jack, an AGK-2952 O-ring and a 150 mm lead to U.FL. The flange sits inside the plate with four M3 screws. Check the assumed 12.7 mm square hole pattern and O-ring recess against the actual jack before printing. The closest nut clears the case by just 0.47 mm in the model.

[Jack STL]({{ tnc }}/models/IMS_4636.02.2319.045_TNC_jack.stl) · [Clearance section]({{ tnc }}/images/04-section.png) · [Dimensions to confirm]({{ tnc }}/README.md#open-points)

## Wiring the twin plates

On both twin plates the **left** lead goes to the RAK4631 LoRa socket. The **right** jack has no fixed role. Options include the RAK4631 BLE socket or a separate GNSS module with its own U.FL socket. For an active antenna, check the module supplies bias and the cable passes DC.

The second jack takes the USB-C position. For charging and data, see the [CAZN]({{ repo }}/variants/lora-bottom-cazn-hex/README.md) and [Amphenol]({{ repo }}/variants/lora-bottom-usbc/README.md) bottom plates.
