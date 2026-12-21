# 3D printing and CNC inventory

**Main builds** are in bold. Choose one version of each part per radio. Tracker shares the LoRa bottom plate and sled. [Variants](../variants/README.md) are alternatives.

## Top plate

[All seven A3 sheets](drawings/top-plates/OW-1455J-top-plates.pdf) · [Drawing template](../_templates/top-plates/README.md)

| Build | Part | A3 specs | Print | STEP / STP | Shop drawing or template |
| --- | --- | --- | --- | --- | --- |
| **Main · [LoRa](../docs/builds/lora.md)** | N bulkhead, switch, USB-C | [Print](drawings/top-plates/OW-1455J-101.pdf) · [CNC](drawings/top-plates/OW-1455J-102.pdf) · [Stock](drawings/top-plates/OW-1455J-103.pdf) | [STL](files/lora/hammond1455J_endplate_D_top_LORA-PWR-USB.stl) | [CNC STEP](files/lora/hammond1455J_endplate_D_top_LORA-PWR-USB_CNC.step) | [CNC drawing](files/lora/hammond1455J_endplate_D_top_LORA-PWR-USB_CNC.pdf) · [Drill template](files/lora/hammond1455J_drilling_template_1to1.pdf) |
| **Main · [Tracker](../docs/builds/tracker.md)** | Rev C · N, USB-C, GNSS SMA | [PDF](drawings/top-plates/OW-1455J-201.pdf) | [STL](files/tracker/hammond1455J_tracker_top.stl) | [STEP](files/tracker/hammond1455J_tracker_top.step) | [Drawing + template](files/tracker/tracker-top-plate.pdf) |
| Variant · [LoRa N flange](../variants/lora-top-n-flange/README.md) | Flanged N, switch, USB-C | [PDF](drawings/top-plates/OW-1455J-111.pdf) | [STL](../variants/lora-top-n-flange/files/hammond1455J_endplate_top_LORA-PWR-USB_N-flange.stl) | — | — |
| Variant · [LoRa SMA flanges](../variants/lora-top-sma-flange/README.md) | Twin SMA and switch | [PDF](drawings/top-plates/OW-1455J-112.pdf) | [STL](../variants/lora-top-sma-flange/files/hammond1455J_endplate_top_SMA-PWR-SMA.stl) | — | — |
| Variant · [LoRa TNC flanges](../variants/lora-top-tnc-flange/README.md) | Twin TNC and switch · fit study | [PDF](drawings/top-plates/OW-1455J-113.pdf) | [STL](../variants/lora-top-tnc-flange/files/hammond1455J_endplate_top_TNC-PWR-TNC.stl) | — | — |

For the machined LoRa plate, send the **CNC STEP and original CNC drawing** together. For the supplied 1.5 mm Hammond plate, use the **Stock** sheet and 1:1 drill template. All three LoRa versions have different USB-C cutouts.

## Bottom plate

| Build | Part | Print |
| --- | --- | --- |
| **Main · LoRa and Tracker** | Blank plastic plate for BLE | [STL](files/lora/hammond1455J_endplate_D_blank.stl) |
| Variant · [LoRa CAZN](../variants/lora-bottom-cazn-hex/README.md) | USB-C in a hex recess | [STL](../variants/lora-bottom-cazn-hex/files/hammond1455J_endplate_bottom_CAZN-hex.stl) |
| Variant · [LoRa Amphenol](../variants/lora-bottom-usbc/README.md) | Flush MUSBR-M5C1 USB-C | [STL](../variants/lora-bottom-usbc/files/hammond1455J_endplate_bottom_MUSBR-M5C1.stl) |
| Archived · [LoRa locking USB-C](../variants/lora-bottom-usbc/README.md#options-explored-and-set-aside) | MUSBR-M1CB · button heads | [Study STL](../variants/lora-bottom-usbc/explored/locking-MUSBR-M1CB/hammond1455J_endplate_bottom_MUSBR-M1CB_button-heads.stl) |

## Sled

| Build | Part | Print | CNC | Template |
| --- | --- | --- | --- | --- |
| **Main · LoRa and Tracker** | 1455J · RAK19007 and LiPo | [STL](files/lora/hammond1455J_carrier_sled_RAK19007.stl) | — | — |
| Variant · [HaLow vertical](../variants/halow-vertical/README.md) | 1455N · Pi 4 and UPS | [Fit STL](../variants/halow-vertical/files/sled.stl) | [DXF](../variants/halow-vertical/files/sled.dxf) | [1:1 A4](../variants/halow-vertical/files/template.svg) |

## Others

| Build | Part | Qty | Print | CNC |
| --- | --- | ---: | --- | --- |
| Variant · [LoRa N flange](../variants/lora-top-n-flange/README.md) | Optional 1 mm TPU gasket | 1 | [STL](../variants/lora-top-n-flange/files/N-flange_gasket_TPU_1mm.stl) | — |
| Variant · [LoRa SMA flanges](../variants/lora-top-sma-flange/README.md) | 1 mm TPU gasket | 2 | [STL](../variants/lora-top-sma-flange/files/SMA-flange_gasket_TPU_1mm.stl) | — |
| Variant · [LoRa CAZN](../variants/lora-bottom-cazn-hex/README.md#the-cap) | Slotted USB-C cap · resin | 1 | [Fit STL](../variants/lora-bottom-cazn-hex/files/CAZN_slotted_cap_5-8-27_UNS.stl) | — |
| Variant · [HaLow vertical](../variants/halow-vertical/README.md) | 1455N slot gauge | 1 | [Fit STL](../variants/halow-vertical/files/gauge.stl) | [DXF](../variants/halow-vertical/files/gauge.dxf) |

**Pending CNC file** · The [CAZN slotted cap](../variants/lora-bottom-cazn-hex/README.md#the-cap) has a threaded fit STL. A shop drawing or STEP is still pending.

This inventory excludes purchased hardware, assembly mockups and duplicate display meshes.
