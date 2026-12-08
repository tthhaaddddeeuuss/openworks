---
title: Ridar
parent: Builds
nav_order: 3
has_children: true
---

# Ridar
{: .no_toc }

Draft
{: .label .label-yellow }

A DIY receive-only box that puts Remote ID drones and ADS-B aircraft on an ATAK map, over one USB-C cable to an Android phone.
{: .fs-6 .fw-300 }

This build guide (RIDAR-U style, v0.1) was written for builders in France: suppliers, prices and rules are French. The firmware and apps have not yet been compiled or tested on hardware.

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
1. TOC
{:toc}
</details>

---

## TL;DR

You can build a receive-only clone of the GoTAK RIDAR-U for roughly €270–330 in parts. Like the original, it is a sealed aluminium box with two antennas and one USB-C cable to your phone, and it puts Remote ID drones and ADS-B aircraft on your ATAK map.

- **Remote ID side:** a Seeed XIAO ESP32-S3 listens for Remote ID broadcasts over Wi-Fi (beacon and NAN) and Bluetooth (legacy and long-range). It is also the USB-C device the phone sees.
- **ADS-B side:** an open-source ADSBee 1090U decodes 1090 MHz ADS-B on the board itself and feeds decoded aircraft to the XIAO over a serial link. No SDR dongle and no Raspberry Pi are needed.
- **Enclosure:** a Hammond extruded-aluminium box about the size of the RIDAR-U, with two SMA antenna bulkheads (2.4 GHz and 1090 MHz) and a sealed USB-C panel connector.
- **Phone:** a small Android bridge app (code in section 5) reads the USB stream and sends Cursor-on-Target (CoT) to ATAK. Before you write it, a laptop script lets you test the hardware.
- **Effort:** one day for the hardware, one evening to flash and test the firmware, and one to two weeks for the Android app if you are new to Android.

What you won't get compared with the $1,500 original:

- GoTAK's proprietary spoof-scoring algorithm (section 8 suggests your own heuristics).
- iPhone support on day one. iOS needs a Bluetooth link instead of USB, which is planned as a later phase.

**Legal (France).** The device only receives. Remote ID and ADS-B are public broadcasts, and passive reception is fine. Never add anything that transmits, spoofs or jams. A pilot's position is personal data under the GDPR, so don't publish or share logs beyond your team.
![3D view of the finished box: black Hammond enclosure, two white antennas on the front panel, USB-C cable at the rear]({{ '/assets/images/ridar/finished-box.jpg' | relative_url }})
**The finished box.** One black Hammond enclosure, two antennas on the front panel and one sealed USB-C cable at the rear. The antennas are drawn in the form of Alfa's mini outdoor omnis (the [AOA-868-5ACM](https://www.alfa.com.tw/products/aoa-868-5acm) is 22 × 180 mm with an N-male connector), fitted through SMA-to-N adapters.

The AOA-868 itself can't be used on this box. It is tuned for 863–870 MHz, and the two ports need a 2.4 GHz antenna and a 1090 MHz antenna. Section 2 still lists SMA whip antennas, so N-male antennas of this style would also need two SMA-male-to-N-female adapters.

The 3D views in this guide are renders of a model built from the dimensions in sections 2 and 3. The ADSBee layout follows the maker's board render, and small parts are simplified.

## 1. Architecture

Two receivers share one box. The XIAO ESP32-S3 is the only device the phone sees: it decodes Remote ID itself, and passes through the aircraft that the ADSBee has already decoded.
![System architecture - 2 radios in the box, 1 cable to the phone]({{ '/assets/images/ridar/architecture.svg' | relative_url }})
Power flows from the phone into the box, and text lines flow back out on the same USB-C cable. Inside, the ADSBee sends one `#A:` line per aircraft per second to the XIAO over a 115200-baud serial link. The XIAO adds one JSON line per drone report and a heartbeat every 5 s.

| Function | RIDAR-U (GoTAK) | This build |
|:---|:---|:---|
| Remote ID over Wi-Fi and Bluetooth | Yes, 1–5 km claimed | Yes: Wi-Fi beacon and NAN, Bluetooth 4 and 5 long range (XIAO ESP32-S3) |
| ADS-B 1090 MHz | Yes, about 100 miles claimed | Yes (ADSBee 1090U, about 100 miles reported by an owner with a 2.1 dB antenna) |
| Wi-Fi network and Bluetooth device mapping | Yes | Not in v0.1 (the radio sees them, the firmware drops them) |
| Power | USB-C from the phone, no battery | Same, about 0.2–0.3 A at 5 V |
| Enclosure | Aluminium, 5.0 × 2.7 × 1.3 in (127 × 69 × 33 mm) | Hammond 1455J, 120 × 78 × 27 mm |
| Spoof detection | Proprietary, on device | Your own heuristics (section 8) |
| Price | $1,500 | about €270–330 in parts |

## 2. Bill of materials (delivery to France)

The parts cost about €270–330 delivered, and over half of that is the ADSBee, which ships from the US. Everything else ships from France or the EU in 2–5 days. Prices are approximate, include VAT where known and were looked up on 9 November 2026, so check them before ordering.

### Core electronics

| # | Part | Qty | Approx. price | Where (ships to FR) | Notes |
|:---|:---|:---|:---|:---|:---|
| 1 | [ADSBee 1090U](https://pantsforbirds.com/product/adsbee-1090u/) | 1 | $140 + shipping, then ~20% import VAT and a carrier fee | Pants for Birds (US) | Board and Wi-Fi flex antenna only. The 1090 MHz input is U.FL. |
| 2 | Seeed XIAO ESP32-S3 (113991114, **not** the Sense version) | 1 | €9–14 | [Gotronic](https://www.gotronic.fr/art-carte-xiao-esp32s3-36954.htm) or [OpenELAB](https://openelab.io/fr/products/seeed-studio-xiao-esp32s3) | Comes with a U.FL connector and a small antenna (kept as a spare). |
| 3 | Pin headers 2.54 mm (male, 1×7, ×2) | 1 set | €1 | Gotronic | Usually supplied with the XIAO. |

### Enclosure and RF path

| # | Part | Qty | Approx. price | Where (ships to FR) | Notes |
|:---|:---|:---|:---|:---|:---|
| 4 | Hammond **1455J1201BK** extruded aluminium, black, 120 × 78 × 27 mm | 1 | €20–25 | [RS France (773-2953)](https://fr.rs-online.com/web/p/boitiers-pour-usage-general/7732953), Mouser.fr (546-1455J1201BK) | Same footprint as the RIDAR-U (127 × 69 × 33 mm), slightly thinner. IP54 as delivered. Includes 2 aluminium end panels, bezels and screws. |
| 5 | [Pigtail U.FL to **SMA female** bulkhead, RG178, 15 cm](https://www.passion-radio.com/ufl-i-pex/sma-ufl-872.html) | 2 | €6 each | Passion Radio (Paris) | Plain SMA, **not RP-SMA**. Alternative: WiMo 40350.SF (20 cm). |
| 6 | [1090 MHz ADS-B antenna, SMA male (Nooelec 3.5 dBi, 11 cm)](https://passion-radio.com/adsb/antenne-adsb-765.html) | 1 | €10 | Passion Radio | Or the ADSBee [1090 MHz 2.2 dBi dipole](https://pantsforbirds.com/product/1090mhz-2-2dbi-sleeve-dipole-antenna/) ($10) if you are already ordering there. Check its connector. |
| 7 | [2.4 GHz antenna, SMA male, swivel 0–90°](https://www.wimo.com/fr/17012-sma) (WiMo 17012.SMA, 3 dBi) | 1 | €11 | WiMo (DE, ships to FR) | Most Wi-Fi antennas are RP-SMA and won't mate with SMA. Order the **SMA** version. |
| 8 | IP67 USB-C panel-mount extension (female panel socket to male plug, USB 2.0 is enough, 10 cm, 16 mm round hole) | 1 | €8–15 | Amazon.fr / AliExpress (search « USB-C étanche passe-cloison 16 mm »), or [Atlavox](https://atlavox.com/products/usb-c-waterproof-bulkhead-connector) (US) | **Measure the nut before drilling.** Inside the 1455J the nut must be 21 mm across or less (section 3). |
| 9 | Waterproof USB-C to USB-C cable, 0.5–1 m | 1 | €10–20 | Amazon.fr | It must carry data (not charge-only) and power to the phone. |

### Mounting and wiring

| # | Part | Qty | Approx. price | Where | Notes |
|:---|:---|:---|:---|:---|:---|
| 10 | FR4 perfboard, 1.6 mm, cut to 74 × 110 mm | 1 | €3 | Gotronic | Slides into the 1455's internal PCB slots and acts as the carrier plate. |
| 11 | M2.5 nylon standoffs 6 mm + M2.5 screws | 4 + 8 | €4 (kit) | Gotronic / Amazon.fr | Hold the ADSBee (4 × M2.5 holes). |
| 12 | Silicone wire 26 AWG (red, black, yellow) | 30 cm each | €3 | Gotronic | For 5 V, GND and UART. |
| 13 | 2-pin JST-XH or Dupont plug | 1 | €1 | Gotronic | Lets you disconnect the ADSBee's 5 V feed before plugging its own USB (section 3.5). |
| 14 | Kapton tape, heat-shrink, 3M double-sided foam pads | — | €5 | Any | Insulation and antenna-cable strain relief. |

### Optional

| Part | Why |
|:---|:---|
| [1090 MHz SAW band-pass filter (F1OPA)](https://passion-radio.com/adsb/adsb-saw-804.html), €23 | Inline on the antenna in a noisy city, where out-of-band signals can deafen the ADSBee front end. |
| [ADSBee 1090U developer breakout board](https://pantsforbirds.com/product/adsbee-1090u-developer-breakout-board/), $50 | Easier wiring on the bench. Not needed inside the box. |
| Second XIAO ESP32-S3 | A spare for firmware experiments, or a second radio dedicated to BLE later. |

### Tools

- Drill with 3 mm pilot, 6.5 mm bit (SMA bulkheads) and a step drill up to 16 mm (USB-C), plus a deburring tool.
- Soldering iron (fine tip, 320–350 °C), solder, flux, and a multimeter.
- Calipers, centre punch, masking tape and a fine marker.
- Small Phillips screwdriver (#1) for the 1455 end panels, 2.0 mm hex key for the ADSBee screws, and 8 mm spanner for the SMA nuts.
- A laptop with a USB-C data cable for flashing and configuration (macOS, Windows or Linux).

## 3. Hardware build

Build and test everything on the bench first, then drill the box and close it up. The ADSBee's own USB port becomes hard to reach once the box is closed, so it must be configured (section 4.1) before final assembly.
![Exploded view - 10 parts, isometric]({{ '/assets/images/ridar/exploded-view.svg' | relative_url }})
The carrier plate (8) holds both boards and drops into the extrusion's slots (9). The end panels close each end: the front one (3) takes both antennas, the rear one (10) the USB-C to the phone. The dashed pigtails (4) are the only links to the front panel.

### 3.1 Bench layout (before any drilling)

- [ ] Unpack and inspect both boards. Find the three RF connectors on the ADSBee: **1090 MHz RF in (U.FL)**, Sub-GHz (U.FL) and Wi-Fi (W.FL). Only the first one is used.
- [ ] On the ADSBee, find the 13-pin GPIO header (J5). The [1090U schematic](https://github.com/PantsForBirds/adsbee/tree/main/kicad/adsbee_1090u) puts COMMS_UART_TX on pin 3 and COMMS_UART_RX on pin 4. Confirm against the TX, RX, GND and 5V labels on the silkscreen.
- [ ] Plug the ADSBee alone into the laptop over USB-C. With a multimeter, confirm which header pin reads 5 V and which is GND (continuity to the USB-C shell). Write it down.
- [ ] Solder the male headers to the XIAO ESP32-S3. Remove its stock antenna and keep it as a spare.
- [ ] Do sections 4.1 to 4.4 now (configure the ADSBee, flash the XIAO, bench test) with temporary jumper wires and both antennas on short pigtails.

### 3.2 Wiring

Four wires connect the boards. The XIAO's 5V pin carries the phone's USB power straight through ([Seeed wiki](https://wiki.seeedstudio.com/xiao_esp32s3_pin_multiplexing/)), and the ADSBee accepts 5 V on its 5V pin.
![3D view of the wiring between the ADSBee 1090U and the XIAO ESP32-S3, with each pin labelled]({{ '/assets/images/ridar/wiring.jpg' | relative_url }})
The four wires, seen from above with both boards in their final positions. Pin 1 of the ADSBee header is the square pad marked 5V IN.

| From (ADSBee 1090U) | To (XIAO ESP32-S3) | Wire | Purpose |
|:---|:---|:---|:---|
| 5V pin | 5V pin, through the 2-pin plug | red, 26 AWG | Powers the ADSBee from the phone (about 120 mA with its Wi-Fi off) |
| GND | GND | black | Common ground |
| J5 pin 3, COMMS_UART **TX** | **D7 = GPIO44** (UART RX) | yellow | Decoded aircraft, CSBee text at 115200 baud, 3.3 V logic |
| J5 pin 4, COMMS_UART RX | D6 = GPIO43 (UART TX) | green, optional | Only needed if you later want the XIAO to send AT commands |

- [ ] Cross TX to RX. The ADSBee's TX goes to the XIAO's RX.
- [ ] Put the 2-pin plug in the 5 V/GND pair so you can unplug the ADSBee's power in one move.
- [ ] Keep wires short (8–10 cm) and twist the UART wire with its ground.

**Never power the ADSBee from two sources.** Before plugging a cable into the ADSBee's own USB-C (to reconfigure or update it), unplug the 2-pin power plug. Otherwise the phone and the laptop end up connected through the 5 V line.

### 3.3 Enclosure layout

The Hammond 1455J1201BK is 120 × 78 × 27 mm, with internal slots for a horizontal board about 75 mm wide and a belly plate that [slides out](https://datasheets.globalspec.com/ds/Hammond-Manufacturing/1455k1201bk/8b1bdebb-c764-4c93-91dc-553dddf2deec) for access. The ADSBee board is about 50 × 31 mm, scaled from the maker's [board render](https://github.com/PantsForBirds/adsbee/blob/main/images/adsbee_1090u_pic.png) using its 2.54 mm pin pitch, and the XIAO is 21 × 17.5 mm. Everything fits on one carrier plate.
![3D view of the layout inside the enclosure with the belly plate removed]({{ '/assets/images/ridar/enclosure-layout.jpg' | relative_url }})
The layout with the belly plate removed. Both boards sit in the rear two-thirds of the plate, and each cable runs along a wall.

- **Front end panel (RF end):** two SMA bulkheads, 6.5 mm holes, centred vertically and 22 mm either side of the centre line (44 mm apart). Facing the panel from outside, left is 1090 MHz and right is 2.4 GHz. Label them.
- **Rear end panel:** one USB-C bulkhead in a 16 mm hole, centred.
- **Carrier plate:** both boards sit in the rear two-thirds, because the SMA bulkheads reach about 20 mm into the box. The ADSBee goes on the 1090 MHz side and the XIAO on the 2.4 GHz side, both with USB-C facing the front. The 10 cm USB-C lead from the rear bulkhead makes a U-turn into the XIAO. Each 15 cm pigtail runs back along its side wall and loops round to its U.FL connector.
- Keep holes at least 6 mm from the panel edges so the bezels and the extrusion clear them.

### 3.4 Carrier plate
![3D view of the carrier plate with both boards mounted]({{ '/assets/images/ridar/carrier-plate.jpg' | relative_url }})
The finished carrier plate, seen from the 1090 MHz side.

- [ ] Measure the slot-to-slot width inside the extrusion (about 75 mm). Cut the perfboard to that width minus 0.5 mm, and 110 mm long. Sand the edges until it slides freely.
- [ ] Lay the ADSBee on the 1090 MHz side of the plate, 35 mm from the front edge and 4 mm from the side edge, with its USB-C facing the front. Mark its 4 holes, drill 2.7 mm and fit the M2.5 nylon standoffs.
- [ ] Place the XIAO on the 2.4 GHz side, 21 mm from the rear edge and 6 mm from the side edge, with its USB-C facing the front. Solder its headers into the perfboard, or glue it on foam tape and wire it point to point.
- [ ] Put Kapton tape under both boards wherever bare pads could touch the plate's copper.
- [ ] Solder the four wires from 3.2. Check each with the multimeter (continuity, and no short between 5 V and GND).
- [ ] Slide the plate in and check the clearance under the lid above the tallest part (headers, U.FL plugs). You want at least 2 mm.

### 3.5 Drill the end panels
![3D view of the two drilled end panels with hole sizes and positions]({{ '/assets/images/ridar/end-panels.jpg' | relative_url }})
Both end panels as drilled, seen from outside.

- [ ] Cover the aluminium end panels with masking tape and mark the hole centres (3.3).
- [ ] **USB-C first:** measure the across-flats size of your bulkhead's nut. With the panel held in place, check that the nut fits inside the extrusion (21 mm or less in the 1455J). If it doesn't fit, switch to the 43 mm-tall 1455K1201BK or a smaller connector *before* drilling.
- [ ] Centre punch, drill a 3 mm pilot, then 6.5 mm for the SMA holes and a step drill to 16 mm for the USB-C hole. Deburr both sides.
- [ ] Test-fit each connector, with the anti-rotation washer inside and the nut outside, or as the part is designed.

### 3.6 Final assembly
![3D view of final assembly: rear panel fitted, belly plate sliding in, front panel pulled forward]({{ '/assets/images/ridar/final-assembly.jpg' | relative_url }})
Closing the box: rear panel first, then the belly plate, then the front panel.

- [ ] Slide the belly plate out of the extrusion. The body is then an open channel, so the carrier plate can go in with both panels already cabled to it.
- [ ] Fit both SMA bulkhead pigtails to the front panel. Add a lock washer and a drop of medium thread-locker, and tighten with the 8 mm spanner. Don't over-tighten (this twists the coax).
- [ ] Fit the USB-C bulkhead to the rear panel with its O-ring on the outside.
- [ ] Click the 1090 MHz pigtail onto the ADSBee's **1090 MHz RF in** U.FL, and the 2.4 GHz pigtail onto the XIAO's U.FL. Press straight down until it clicks. Never pull a U.FL by its cable.
- [ ] Plug the USB-C bulkhead's lead into the XIAO. The lead runs forward from the bulkhead and makes a U-turn into the XIAO's USB-C.
- [ ] Lay each pigtail flat along its side wall and hold it with foam tape. Nothing should be strained when you slide the plate in.
- [ ] Slide the carrier plate into the board slots, carrying both panels along above the open channel. Screw on the rear panel with its bezel.
- [ ] Slide the belly plate back in from the front end, then screw on the front panel with its bezel. The pigtails leave about 25 mm of slack for this.
- [ ] Screw on the antennas: 1090 MHz on the left, 2.4 GHz on the right.

The 1455 is IP54 as delivered, so it is splash-resistant but not submersible. For heavy rain, run a thin bead of neutral-cure silicone around each end panel, and keep the USB-C cap on when nothing is plugged in.

### 3.7 First power-up

- [ ] Plug the box into the laptop through a USB power meter. Expect about 0.2–0.3 A at 5 V.
- [ ] The XIAO appears as a USB serial port (vendor 303A, Espressif USB-Serial/JTAG).
- [ ] Open the port in any serial monitor. A `{"t":"hb",...}` heartbeat line arrives every 5 s, with `adsb` counting up once aircraft are in range (section 4.4).
- [ ] The ADSBee's 1090 LED flashes as packets arrive. (You can turn the LEDs off later with `AT+LED_ENABLE=0` if you want the box dark.)

## 4. Firmware

Two boards are configured: the ADSBee once with text commands, and the XIAO with a small PlatformIO program that merges everything into one USB stream. The XIAO code (v0.1.0) was written for this guide and **has not yet been compiled or run on hardware**. Plan an evening for the first build and small fixes. Full listings are on the [Ridar code](ridar-code) page.

### 4.1 Configure the ADSBee 1090U (on the bench)

The ADSBee is set to send decoded aircraft as CSBee text on its UART, with its own Wi-Fi off. That saves about 280 mA and keeps the box receive-only, because the ADSBee's ESP32 runs a Wi-Fi access point by default.

- [ ] Update the firmware first. Download the latest `combined.uf2` from the [ADSBee releases](https://github.com/CoolNamesAllTaken/adsbee/releases). Hold **BT**, tap **RST**, release BT, then drag the file onto the USB drive that appears. Wait about a minute, until the orange NETWORK LED flashes steadily ([quick start](https://pantsforbirds.com/adsbee/quick-start/)).
- [ ] Open a serial terminal on the ADSBee's USB port, with line ending set to **CR+LF**. Use [serialterminal.com](https://www.serialterminal.com) in Chrome, or `picocom --omap crcrlf /dev/cu.usbmodem*` on a Mac. The baud rate doesn't matter on this port.
- [ ] Paste these commands one at a time. Each should answer `OK`.

```
AT+DEVICE_INFO?
AT+PROTOCOL_OUT=COMMS_UART,CSBEE
AT+PROTOCOL_OUT=CONSOLE,NONE
AT+BAUD_RATE=COMMS_UART,115200
AT+WIFI_AP=0,,,
AT+WIFI_STA=0,,
AT+SUBG_ENABLE=0
AT+ESP32_ENABLE=0
AT+SETTINGS=SAVE
AT+SETTINGS?
```

- [ ] Check the `AT+SETTINGS?` reply: `COMMS_UART: CSBEE` and `ESP32: DISABLED`.
      - The datasheet's table for `AT+ESP32_ENABLE` lists 0 as "on". Its own settings-dump example shows `=1` as enabled, so 0 is off. Trust the `AT+SETTINGS?` reply.
      - If `ESP32` still reads ENABLED, send `AT+ESP32_ENABLE=1`, check again and save.
- [ ] Optional sanity check: send `AT+PROTOCOL_OUT=CONSOLE,CSBEE` and watch `#A:` lines scroll with the 1090 MHz antenna near a window. Set it back to `NONE` and save.

`AT+SUBG_ENABLE=0` turns off the 978 MHz UAT receiver, which only exists in the US. With the ESP32 off, the web console and over-the-air updates are gone too, so later changes go through the ADSBee's USB-C. Unplug the 5 V plug first (section 3.2).

### 4.2 Set up the build tools (laptop)

- [ ] Install [VS Code](https://code.visualstudio.com) and the **PlatformIO IDE** extension. Or, from a terminal: `pip install platformio`.
- [ ] Create a `firmware` folder with the files from the [Ridar code](ridar-code) page.
- [ ] Run `./get_deps.sh` once. It copies the Open Drone ID decoder ([opendroneid-core-c](https://github.com/opendroneid/opendroneid-core-c), Apache-2.0) into `lib/opendroneid`.
- [ ] Run `./test/run_host_test.sh` (the host test files are not published here yet). It builds Wi-Fi NAN, Wi-Fi beacon, Bluetooth 4 and Bluetooth 5 frames with the reference encoder and checks the parser decodes them. It should end with `all host tests passed`.

The project uses the community **pioarduino** platform (Arduino-ESP32 3.x) and **NimBLE-Arduino 2.x** with Bluetooth 5 extended scanning switched on (`-DCONFIG_BT_NIMBLE_EXT_ADV=1`). The first build downloads about 500 MB of toolchain.

### 4.3 Flash the XIAO ESP32-S3

- [ ] Plug the XIAO into the laptop on its own, with the ADSBee unplugged.
- [ ] Run `pio run -t upload`. If the port isn't found, hold **BOOT**, plug in the XIAO, release BOOT and try again.
- [ ] Run `pio device monitor`. A heartbeat appears every 5 s:

```
{"t":"hb","fw":"0.1.0","up":15,"drones":0,"rid":0,"adsb":0,"drop":0}
```

What the firmware does (`src/main.cpp`):

- **Wi-Fi:** station mode with promiscuous capture of management frames only. It never connects or scans, so it never transmits. It hops channels 6 → 1 → 6 → 11 → … with 250 ms dwell. NAN Remote ID is on channel 6, and beacon Remote ID can sit on the drone's own channel.
- **Bluetooth:** passive scan (no scan requests), duplicates kept, on the 1M and coded (long-range) PHYs.
- **Decoding:** every frame goes to the Open Drone ID decoder. Messages are merged per transmitter address, so the ID, position, pilot location and operator ID end up in one record.
- **Output:** at most 2 reports per second per drone, one JSON line each. ADSBee `#A:` aircraft lines are forwarded unchanged, and a heartbeat goes out every 5 s.

Example of a drone line:

```
{"t":"rid","src":"ble5","mac":"60:60:1F:12:34:56","rssi":-71,"id":"1581F5FJD239C00DW22E","idt":1,"uat":2,"lat":48.8566123,"lon":2.3522456,"alt":160.5,"hgt":95.0,"hgtref":0,"spd":7.50,"hdg":215.0,"st":2,"ts":1234.5,"op_lat":48.8500000,"op_lon":2.3400000,"op_loc":0,"eu_cat":2,"eu_cls":2,"op_id":"FRAtestoperator01"}
```

### 4.4 Bench test, all together

- [ ] Connect the four wires (3.2) and both antennas, then plug the XIAO into the laptop. The ADSBee powers up from the XIAO, and its 1090 LED starts flashing.
- [ ] **ADS-B:** within a few minutes near a window, `#A:` lines appear and `adsb` climbs in the heartbeat. Compare a callsign with a public flight-tracking map.
- [ ] **Remote ID:** you need a real broadcaster. Power on a Remote ID drone outdoors on the ground (a recent DJI, or any drone with an add-on module), and check `rid` lines appear. Cross-check with the free OpenDroneID or Drone Scanner app on your phone.
- [ ] Don't use Remote ID "spoofer" or transmitter firmware to test. Transmitting fake Remote ID breaks radio and aviation rules.
- [ ] Note the `drop` counter. It should stay at 0. If it climbs, raise the queue size or lower `WIFI_DWELL_MS`.

**If the build fails,** the usual causes are small API differences:

- NimBLE-Arduino 2.x callback signatures (`onResult(const NimBLEAdvertisedDevice*)`, `getPayload()`).
- Arduino-ESP32 3.x Wi-Fi names.
- Extended advertising not enabled in the Bluetooth stack.

Remove `-DCONFIG_BT_NIMBLE_EXT_ADV=1` as a last resort. Everything still works except Bluetooth 5 long range.

## 5. Phone and ATAK software

The box speaks plain text lines, and ATAK speaks Cursor-on-Target (CoT) XML, so a small bridge sits in between. Start with the laptop bridge (minutes to set up), then move to the Android app for the real "one cable to the phone" setup.

### 5.1 Laptop bridge (first end-to-end test)

`host/ridar_bridge.py` reads the box over USB and sends CoT over UDP. By default it uses the ATAK mesh multicast group `239.2.3.1:6969`, so any ATAK phone on the same Wi-Fi shows the tracks with no plugin.

```
pip install pyserial
python3 host/ridar_bridge.py --port /dev/cu.usbmodem1101              # macOS
python3 host/ridar_bridge.py --port COM5 --target 192.168.1.50:4242   # one phone, unicast
```

- [ ] Laptop and phone on the same Wi-Fi network (an OpenMANET or other mesh network works too).
- [ ] If your Mac has several network interfaces, add `--iface <laptop Wi-Fi IP>` so multicast leaves on the right one.
- [ ] Aircraft appear in ATAK within seconds. A Remote ID drone shows as a `UAS xxxxxx` marker, with a `PILOT xxxxxx` marker at the operator or take-off point.

The same script runs on a Raspberry Pi if you'd rather keep a fixed sensor on a mast.

### 5.2 ATAK setup (Android)

- [ ] Install **ATAK-CIV** from the Play Store (free).
- [ ] Open **Settings → Network Preferences → Network Connection Preferences → Manage Inputs**. Make sure an input with address `0.0.0.0`, protocol **UDP**, port **4242** exists and is ticked. If it doesn't, add it. This is how the bridge app on the same phone reaches ATAK ([example of this setting](https://docs.auterion.com/vehicle-operation/auterion-mission-control/useful-resources/situational-awareness/atak-communications-setup)).
- [ ] Leave the default SA multicast (`239.2.3.1:6969`) enabled so laptop and teammate feeds also appear.

### 5.3 Android bridge app (the USB-only setup)

The app in `android/` is about 250 lines of Kotlin. A foreground service opens the box with [usb-serial-for-android](https://github.com/mik3y/usb-serial-for-android), turns each line into CoT and sends it to ATAK on `127.0.0.1:4242` and to `239.2.3.1:6969` for the team.

- [ ] Install [Android Studio](https://developer.android.com/studio). Open the `android/` folder and let it sync. It fetches Gradle, the Android plugin and the USB-serial library from JitPack.
- [ ] On the phone, enable **Developer options → USB debugging**, connect it to the laptop and press **Run**.
- [ ] Unplug the laptop and plug the box into the phone with the waterproof USB-C cable. Android asks to open **RIDAR bridge**. Tick **Always** so later plug-ins start it automatically.
- [ ] The screen shows `Status: connected` and counters going up. A notification stays while it runs.
- [ ] Open ATAK. Drones, pilots and aircraft appear on the map.
- [ ] In Android settings, set RIDAR bridge battery use to **Unrestricted**. Some brands (Xiaomi, OnePlus, Oppo) also have an **OTG** switch that must be on.

The box shows up as Espressif's USB-Serial/JTAG device (VID `0x303A`, PID `0x1001`), a standard CDC-ACM port. The app adds that ID to the library's probe table and sets DTR, without which the ESP32-S3 holds its output.

### 5.4 How tracks look in ATAK

| Detection | CoT type | Callsign | Disappears after | Notes |
|:---|:---|:---|:---|:---|
| Remote ID drone | `a-u-A-M-H-Q` (unknown, air, rotary-wing UAV) | `UAS` + last 6 characters of its ID | 30 s without updates | Remarks: full ID, source (ble4, ble5, wifi_beacon, wifi_nan), RSSI, operator ID, height |
| Pilot or take-off point | `a-u-G` (unknown, ground) | `PILOT` + same 6 characters | 60 s | Depending on the drone, this is the controller or the take-off point |
| Aircraft (ADS-B) | `a-n-A-C-F` civil, `a-n-A-C-H` helicopter, `a-u-A-M-F` military format | Flight callsign, or ICAO hex | 30 s | Remarks: ICAO, squawk, altitude in ft, emitter category |

UIDs are stable (`ridar-uas-<id>`, `ridar-op-<id>`, `ICAO-<hex>`), so each track moves instead of piling up markers. Adjust the type strings in `Cot.kt` (`ridar_bridge.py` on the laptop) if your team uses other symbols.

### 5.5 iPhone and iTAK

iOS doesn't let normal apps open a generic USB serial device. Two options:

- **Today:** run the laptop or Pi bridge, and iTAK receives the multicast over Wi-Fi.
- **Later phase:** add a Bluetooth LE service to the XIAO firmware that streams the same lines, plus a small iOS reader. RIDAR-U offers Bluetooth for the same reason.

## 6. Testing and validation

The box passes when it runs an hour on a phone without dropping out, shows aircraft at 100 km or more and shows a Remote ID drone at 1 km or more. GoTAK claims 1–5 km for Remote ID and about 100 miles for ADS-B. Published field figures are lower for Remote ID: roughly 300 m to 1.5 km for Bluetooth 5 long range and 100–500 m for Wi-Fi NAN, depending on the environment ([overview](https://www.jaredwatkins.com/research/drone-detection/open-source/opendroneid/)).

### 6.1 Acceptance checklist

- [ ] Current from the phone at 5 V: 0.2–0.3 A (USB meter between phone and box).
- [ ] Case temperature after 1 hour indoors: warm, under 45 °C.
- [ ] Unplug and replug the box: the Android app reconnects (it reopens when Android shows the "open with" prompt), and ATAK tracks resume within 10 s.
- [ ] Stale tracks vanish from ATAK 30 s (drones, aircraft) or 60 s (pilots) after the last report.
- [ ] Two drones at once show as two separate tracks, each with its own pilot marker.
- [ ] The heartbeat `drop` counter stays at 0 over 1 hour in a busy Wi-Fi area.
- [ ] With the lid closed and antennas on, results match the open-bench results. If they don't, check the U.FL connections and pigtail routing.
- [ ] Receive-only check: with a Wi-Fi analyser app on another phone, the box creates no network (no "ADSBee1090-…" SSID).

### 6.2 Range log

Test outdoors with the box at chest height and antennas vertical. Fill in one row per run.

| Date | Place | Target | Link (ble4, ble5, wifi_nan, wifi_beacon, adsb) | Max distance (km) | RSSI at max (dBm) | Notes |
|:---|:---|:---|:---|:---|:---|:---|
|  |  | Drone (model) |  |  |  |  |
|  |  | Drone (model) |  |  |  |  |
|  |  | Aircraft (farthest seen) | adsb |  |  |  |

Tips:

- Measure distance in ATAK with the range-and-bearing tool, from your own position to the `UAS` marker.
- For the farthest aircraft, keep the box running for 30 minutes and note the farthest track in ATAK.
- Repeat one run with the antennas folded or the box in a chest pouch to see how much carrying position costs.

## 7. Phased action plan

The decisive gate is the end of phase 2: if a Remote ID drone doesn't show up in ATAK with the parts on the bench, fix that before you drill anything.
![Phased plan - 7 phases, go/no-go after phase 2]({{ '/assets/images/ridar/phased-plan.svg' | relative_url }})
Order the ADSBee first, because it is the only part with a long lead time. You can do phases 1 and 2 for Remote ID with just the XIAO while it ships.

## 8. Troubleshooting, pitfalls and next steps

### 8.1 Troubleshooting

| Symptom | Likely cause | Fix |
|:---|:---|:---|
| Phone doesn't power the box | The USB-C bulkhead extension doesn't pass the CC line, so the phone never sees a device; or the phone's OTG is off | Test the extension on the bench before drilling: XIAO plugged through it into the phone. Turn on the OTG switch on Xiaomi, OnePlus and Oppo phones. |
| No serial port on the laptop | Charge-only cable, or the XIAO is stuck in a bad state | Use a data cable. Hold BOOT while plugging in, then reflash. |
| Heartbeat OK but no `#A:` lines | ADSBee not on CSBEE, TX/RX not crossed, 5 V not connected, or antenna on the Sub-GHz U.FL | Check `AT+SETTINGS?`, swap the UART wire, check 5 V at the ADSBee, and move the pigtail to **1090 MHz RF in**. |
| Few aircraft, short range | Antenna horizontal or indoors, strong nearby transmitters, terrain | Antenna vertical with a clear sky view. Add the 1090 MHz SAW filter in town. |
| No Remote ID while a drone flies nearby | Drone not broadcasting standard Remote ID (older DJI models only send proprietary DroneID), or Bluetooth 5 scanning not compiled in | Confirm with the OpenDroneID or Drone Scanner phone app. Check the build kept `CONFIG_BT_NIMBLE_EXT_ADV`. |
| The same drone shows twice | It broadcasts on both Bluetooth and Wi-Fi with different addresses | Expected in v0.1. Next step: merge by the drone's ID in the bridge. |
| Nothing in ATAK | UDP input 4242 not enabled, or multicast not on Wi-Fi | Check 5.2. Run `adb logcat -s RidarBridge` while the box is plugged in. |
| `drop` counter climbing | Very busy RF, so radio callbacks fill the queue | Increase the queue length in `setup()` (24 frames) or shorten `WIFI_DWELL_MS`. |
| Box reboots when a drone appears | Power dip from a weak phone port | Try another phone or a powered USB-C hub. The box needs about 0.3 A at peak. |

### 8.2 Pitfalls

- **SMA vs RP-SMA.** Most 2.4 GHz antennas sold for Wi-Fi are RP-SMA. They screw on but make no contact with an SMA bulkhead. Buy SMA throughout.
- **Two USB power sources.** Never plug the ADSBee's USB while the box is powered through the XIAO (3.2).
- **The ADSBee's ESP32 transmits by default.** Until you run 4.1 it hosts a Wi-Fi access point, so the box is not passive.
- **U.FL wear.** These connectors survive about 30 mating cycles. Connect them once, at final assembly.
- **Remote ID is not authenticated.** Anyone can broadcast a fake drone, so treat each track as a claim, not proof.
- **Privacy.** Logged pilot positions are personal data under the GDPR. Keep logs off by default, share them only with your team, and delete them after the operation.

### 8.3 Next steps

1. **Your own spoof scoring** in the bridge, giving each track an AUTHENTIC / SUSPECT flag like RIDAR's:
   - Impossible motion: jumps or speeds beyond the airframe.
   - RSSI that doesn't match the claimed distance from you.
   - One ID seen from two addresses in two places at once.
   - Timestamps (`ts`) that freeze or run backwards.
   - A pilot that never moves while the drone does.
2. **Merge duplicates** across Bluetooth and Wi-Fi by the drone's ID.
3. **Meshtastic relay.** A MESH-API extension could forward compact drone alerts over your LoRa mesh, as Mesh-Mapper does, giving off-grid alerts to the whole team.
4. **Bluetooth output** from the XIAO for iTAK and iPhone (5.5).
5. **A real ATAK plugin** (ATAK-CIV SDK) with detection cards and the spoof verdict, replacing the bridge app.
6. **DJI DroneID** (proprietary, older drones) needs an SDR such as the AntSDR E200 with [DragonSync](https://github.com/alphafox02/DragonSync). That is out of scope for a phone-powered box.

## Sources

**Reference product**

- [GoTAK RIDAR-U product page](https://getgotak.com/products/ridar-u): size, RX-only design, claimed ranges, USB-C power.

**Hardware**

- [ADSBee GitHub repository](https://github.com/PantsForBirds/adsbee): firmware, 1090U schematic, enclosure files.
- [ADSBee 1090U product page](https://pantsforbirds.com/product/adsbee-1090u/): price, connectors, supply current.
- [ADSBee 1090 datasheet (PDF, v20261102, firmware 0.9.0)](https://github.com/PantsForBirds/adsbee/blob/main/word/exports/datasheet_adsbee_1090.pdf): AT commands, CSBee format, UART settings.
- [ADSBee quick start](https://pantsforbirds.com/adsbee/quick-start/): USB console, firmware update, wiring labels.
- [Seeed XIAO ESP32-S3 pin multiplexing](https://wiki.seeedstudio.com/xiao_esp32s3_pin_multiplexing/): D6/D7 UART pins, 5V pin behaviour.
- [Hammond 1455J1201 specification](https://www.hammfg.com/es/part/1455J1201): 120 × 78 × 27 mm.
- [RS France 773-2953 (1455J1201BK)](https://fr.rs-online.com/web/p/boitiers-pour-usage-general/7732953).
- [Gotronic XIAO ESP32-S3](https://www.gotronic.fr/art-carte-xiao-esp32s3-36954.htm), [OpenELAB XIAO ESP32-S3](https://openelab.io/fr/products/seeed-studio-xiao-esp32s3).
- [Passion Radio U.FL to SMA pigtail](https://www.passion-radio.com/ufl-i-pex/sma-ufl-872.html), [Nooelec ADS-B antenna](https://passion-radio.com/adsb/antenne-adsb-765.html), [1090 MHz SAW filter](https://passion-radio.com/adsb/adsb-saw-804.html).
- [WiMo 2.4 GHz SMA antenna 17012.SMA](https://www.wimo.com/fr/17012-sma).
- [Atlavox IP67 USB-C bulkhead](https://atlavox.com/products/usb-c-waterproof-bulkhead-connector): 15.8 mm hole, USB 2.0.

**Software and protocols**

- [opendroneid-core-c](https://github.com/opendroneid/opendroneid-core-c): ASTM F3411 decoder and Wi-Fi frame layouts (`wifi.c`).
- [usb-serial-for-android](https://github.com/mik3y/usb-serial-for-android): USB serial driver used by the bridge app.
- [NimBLE-Arduino](https://github.com/h2zero/NimBLE-Arduino): Bluetooth stack for the XIAO.
- [PyTAK quick start](https://pytak.readthedocs.io/en/latest/quickstart/) and [configuration](https://pytak.readthedocs.io/en/latest/configuration/): ATAK ports 4242 and 239.2.3.1:6969.
- [Auterion: ATAK inputs setup](https://docs.auterion.com/vehicle-operation/auterion-mission-control/useful-resources/situational-awareness/atak-communications-setup): UDP input 0.0.0.0:4242.
- [OpenDroneID overview and ranges](https://www.jaredwatkins.com/research/drone-detection/open-source/opendroneid/).

**Prior art**

- [Mesh-Mapper / Mesh-Detect](https://www.hackster.io/colonelpanic/mesh-mapper-drone-remote-id-mapping-and-mesh-alerts-8e7c61): ESP32-S3 Remote ID over USB serial.
- [DragonSync](https://github.com/alphafox02/DragonSync): Remote ID and ADS-B to CoT on WarDragon.

**3D views and antennas**

- [ADSBee 1090U board render](https://github.com/PantsForBirds/adsbee/blob/main/images/adsbee_1090u_pic.png): board outline, connector positions and pin labels used for the 3D model.
- [Hammond 1455 series features](https://datasheets.globalspec.com/ds/Hammond-Manufacturing/1455k1201bk/8b1bdebb-c764-4c93-91dc-553dddf2deec): slide-removable belly plate on all sizes above A to D.
- [Alfa AOA-868-5ACM](https://www.alfa.com.tw/products/aoa-868-5acm) and its [Rokland listing](https://store.rokland.com/products/alfa-aoa-868-5acm-5-dbi-omni-outdoor-868-mhz-802-11ah-mini-antenna-for-lora-halow-application): 863–870 MHz, 5 dBi, N-male, 22 × 180 mm.
