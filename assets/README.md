# 3D printing and CNC inventory

**Main builds** are in bold. Choose one version of each part per radio. Tracker shares the LoRa bottom plate and sled. [Variants](../variants/README.md) are alternatives.

## Top plate

[Top plates and RF connectors · one-page A3 guide](drawings/top-plates/OW-1455J-connectors.pdf) · [All nine A3 sheets](drawings/top-plates/OW-1455J-top-plates.pdf) · [Drawing template](../_templates/top-plates/README.md)

| Build | Part | Specs | Files |
| --- | --- | --- | --- |
| **Main · [LoRa](../docs/builds/lora.md)** | N bulkhead, switch, USB-C | [Print](drawings/top-plates/OW-1455J-101.pdf) · [CNC](drawings/top-plates/OW-1455J-102.pdf) · [Stock](drawings/top-plates/OW-1455J-103.pdf) | [STL](files/lora/hammond1455J_endplate_D_top_LORA-PWR-USB.stl) · [STEP](files/lora/hammond1455J_endplate_D_top_LORA-PWR-USB_CNC.step) |
| **Main · [Tracker](../docs/builds/tracker.md)** | Rev C · N, USB-C, GNSS SMA | [PDF](drawings/top-plates/OW-1455J-201.pdf) | [STL](files/tracker/hammond1455J_tracker_top.stl) · [STEP](files/tracker/hammond1455J_tracker_top.step) |
| Variant · [LoRa N flange](../variants/lora-top-n-flange/README.md) | Flanged N, switch, USB-C | [PDF](drawings/top-plates/OW-1455J-111.pdf) | [STL](../variants/lora-top-n-flange/files/hammond1455J_endplate_top_LORA-PWR-USB_N-flange.stl) |
| Variant · [LoRa SMA flanges](../variants/lora-top-sma-flange/README.md) | Twin front SMA and switch | [IMS PDF](drawings/top-plates/OW-1455J-112.pdf) | [IMS STL](../variants/lora-top-sma-flange/files/hammond1455J_endplate_top_SMA-PWR-SMA.stl) · [Amphenol STL](../variants/lora-top-sma-flange/files/hammond1455J_endplate_top_SMA-PWR-SMA_Amphenol.stl) |
| Variant · [LoRa TNC flanges](../variants/lora-top-tnc-flange/README.md) | Twin TNC and switch · fit study | [PDF](drawings/top-plates/OW-1455J-113.pdf) | [STL](../variants/lora-top-tnc-flange/files/hammond1455J_endplate_top_TNC-PWR-TNC.stl) |
| Variant · [Tracker N and SMA flanges](../variants/tracker-top-n-sma-flange/README.md) | IMS N, rotary, Amphenol SMA · both front mounted · fit study | [PDF](drawings/top-plates/OW-1455J-114.pdf) | [STL](../variants/tracker-top-n-sma-flange/files/hammond1455J_endplate_top_N-PWR-SMA.stl) · [STEP](../variants/tracker-top-n-sma-flange/files/hammond1455J_endplate_top_N-PWR-SMA.step) |
| Variant · [Tracker rear SMA flange](../variants/tracker-top-sma-flange/README.md) | N bulkhead, USB-C, GNSS SMA flange · fit study | [PDF](drawings/top-plates/OW-1455J-211.pdf) | [STL](../variants/tracker-top-sma-flange/files/hammond1455J_tracker_top_SMA-flange.stl) · [STEP](../variants/tracker-top-sma-flange/files/hammond1455J_tracker_top_SMA-flange.step) |

The three LoRa USB-C cutouts differ. Send the STEP with the **CNC** spec for machining. The **Stock**, **Tracker Rev C** and **Tracker rear SMA flange** specs include 1:1 outlines.

## Bottom plate

[All four A3 sheets](drawings/bottom-plates/OW-1455J-bottom-plates.pdf) · [Drawing template](../_templates/top-plates/README.md#bottom-plates-and-sleds)

| Build | Part | Specs | Files |
| --- | --- | --- | --- |
| **Main · LoRa and Tracker** | Blank plastic plate for BLE | [PDF](drawings/bottom-plates/OW-1455J-301.pdf) | [STL](files/lora/hammond1455J_endplate_D_blank.stl) |
| Variant · [LoRa CAZN](../variants/lora-bottom-cazn-hex/README.md) | USB-C in a hex recess | [PDF](drawings/bottom-plates/OW-1455J-311.pdf) | [STL](../variants/lora-bottom-cazn-hex/files/hammond1455J_endplate_bottom_CAZN-hex.stl) |
| Variant · [LoRa Amphenol](../variants/lora-bottom-usbc/README.md) | Flush MUSBR-M5C1 USB-C | [PDF](drawings/bottom-plates/OW-1455J-312.pdf) | [STL](../variants/lora-bottom-usbc/files/hammond1455J_endplate_bottom_MUSBR-M5C1.stl) |
| Archived · [LoRa locking USB-C](../variants/lora-bottom-usbc/README.md#options-explored-and-set-aside) | MUSBR-M1CB · button heads | [PDF](drawings/bottom-plates/OW-1455J-313.pdf) | [Study STL](../variants/lora-bottom-usbc/explored/locking-MUSBR-M1CB/hammond1455J_endplate_bottom_MUSBR-M1CB_button-heads.stl) |

## Sled

[Both A3 sheets](drawings/sleds/OW-sleds.pdf) · [Drawing template](../_templates/top-plates/README.md#bottom-plates-and-sleds)

| Build | Part | Specs | Files |
| --- | --- | --- | --- |
| **Main · LoRa and Tracker** | 1455J · RAK19007 and LiPo | [PDF](drawings/sleds/OW-1455J-401.pdf) | [STL](files/lora/hammond1455J_carrier_sled_RAK19007.stl) |
| Variant · [HaLow vertical](../variants/halow-vertical/README.md) | 1455N · Pi 4 and UPS | [PDF](drawings/sleds/OW-1455N-411.pdf) | [Fit STL](../variants/halow-vertical/files/sled.stl) · [DXF](../variants/halow-vertical/files/sled.dxf) · [1:1 A4](../variants/halow-vertical/files/template.svg) |

Use the HaLow **DXF** for the structural sled. The STL is for fit checks. Print the **1:1 A4** template at 100% and check both 50 mm bars.

## Others

| Build | Part | Qty | Print | CNC |
| --- | --- | ---: | --- | --- |
| Variant · [LoRa N flange](../variants/lora-top-n-flange/README.md) | Optional 1 mm TPU gasket | 1 | [STL](../variants/lora-top-n-flange/files/N-flange_gasket_TPU_1mm.stl) | — |
| Variant · [Tracker N and SMA flanges](../variants/tracker-top-n-sma-flange/README.md) | N flange · 1 mm TPU gasket | 1 | [STL](../variants/lora-top-n-flange/files/N-flange_gasket_TPU_1mm.stl) | — |
| Variant · [LoRa SMA flanges](../variants/lora-top-sma-flange/README.md) | IMS only · 1 mm TPU gasket | 2 | [STL](../variants/lora-top-sma-flange/files/SMA-flange_gasket_TPU_1mm.stl) | — |
| Variant · [LoRa CAZN](../variants/lora-bottom-cazn-hex/README.md#the-cap) | Slotted USB-C cap · resin | 1 | [Fit STL](../variants/lora-bottom-cazn-hex/files/CAZN_slotted_cap_5-8-27_UNS.stl) | — |
| Variant · [HaLow vertical](../variants/halow-vertical/README.md) | 1455N slot gauge | 1 | [Fit STL](../variants/halow-vertical/files/gauge.stl) | [DXF](../variants/halow-vertical/files/gauge.dxf) |

**Pending CNC file** · The [CAZN slotted cap](../variants/lora-bottom-cazn-hex/README.md#the-cap) has a threaded fit STL. A shop drawing or STEP is still pending.

This inventory excludes purchased hardware, assembly mockups and duplicate display meshes.
