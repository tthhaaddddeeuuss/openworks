---
title: HaLow
parent: Builds
nav_order: 2
has_children: true
---

# HaLow
{: .no_toc }

Draft
{: .label .label-yellow }

A two-node OpenMANET Wi-Fi HaLow mesh for France and the EU: Raspberry Pi 4, Gateworks GW16167 radio, 868 MHz antennas and a battery UPS.
{: .fs-6 .fw-300 }

This build plan (October 2026) is written for builders in France: suppliers, prices and radio rules are French and EU. The EU HaLow mesh itself is still unproven, so treat it as an experiment with a go/no-go after the bench test. For ways to link this mesh with LoRa radios, see [HaLow ↔ LoRa bridging]({% link docs/builds/halow-bridging.md %}).

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
1. TOC
{:toc}
</details>

---

## TL;DR

Build each node on a Raspberry Pi 4 with a Gateworks GW16167 (MM8108) radio, a Delock mini‑PCIe → M.2 adapter, a Seeed WM1302 HAT and an 868 MHz antenna.

- **Cost:** about €650–750 for two nodes with UPS and batteries, at October 2026 prices.
- **Regulation:** EU HaLow is limited to 863–868 MHz, 1 MHz channels, about 16 dBm EIRP and a 10% (AP) / 2.8% (station) duty cycle. Expect a few hundred kbps: chat, positions, short voice bursts, not video.
- **Main risk:** nobody has publicly shown an OpenMANET 802.11s mesh working on EU channels, and Morse Micro says it does not support 802.11s in the EU. Treat the HaLow mesh as an experiment, with a go/no‑go after the two‑node bench test.
- **Apple side:** the easy part. Each node runs its own 2.4/5 GHz Wi‑Fi and DHCP on `10.41.0.0/16`; you manage it from Safari and SSH using names like `manet01.local`.
- **Assembly:** section 4A walks through the hardware build step by step, about 60–90 minutes per node the first time (an estimate).

## Key findings

1. **What OpenMANET is.** OpenWrt firmware that turns a Raspberry Pi plus a Morse Micro Wi‑Fi HaLow (802.11ah) radio into a mesh radio. HaLow radios link with 802.11s mesh, and BATMAN‑V routes traffic on top. Recent releases add a Web UI, push‑to‑talk voice, GNSS/CoT position sharing, camera streaming and BLOS linking over Tailscale/Headscale.
2. **The docs are partly out of date.** The landing page still centres on the Seeed board, while the [hardware page](https://openmanet.github.io/docs/hardware/raspberry-pi) now recommends the GW16167 for new Pi 4 / CM4 builds. Check which release is marked *Latest* on GitHub before you flash.
3. **The docs assume the US band.** Every default (channel 42 at 923 MHz, 27 dBm, 902–928 MHz antennas) is US‑only and not legal for this use in France.
4. **EU mesh operation is unproven.** Morse Micro staff say 802.11s is not supported in the EU, one user's EU mesh would not start, and the OpenMANET "modules for the EU?" discussion is unanswered.
5. **Raspberry Pi prices rose sharply in 2026.** A Pi 4 4 GB now costs about €117–123 in France.

## 1. How OpenMANET works

Two nodes give you a working mesh: one Mesh Gate connected to the internet and one Mesh Point carrying its own Wi‑Fi into the field.

| Layer | What OpenMANET uses |
| --- | --- |
| Radio | Wi‑Fi HaLow 802.11ah, sub‑GHz, Morse Micro MM6108 or MM8108 |
| Link / mesh | 802.11s mesh point; every HaLow radio shares the same mesh ID, password, channel and width |
| Routing | batman‑adv BATMAN\_V (`bat0`) on top of 802.11s |
| OS | OpenWrt 24.10 base, Linux 6.6, Morse drivers 2.x |
| Addressing | Flat `10.41.0.0/16`; a fresh flash boots at `10.41.254.1`; gates sit in `10.41.0.0/24` |
| Client access | `br-ahwlan` bridges `bat0`, Ethernet and the local 2.4/5 GHz access point; 16 DHCP leases per node |
| Discovery | mDNS reflected across the mesh (`hostname.local`) |
| Gateway | One Mesh Gate in router/NAT mode; only one gate is supported today |

- **Node 1, Mesh Gate:** plugged into your home router or a phone/4G/Starlink uplink, it shares the internet with the mesh.
- **Node 2, Mesh Point:** carries its own Wi‑Fi access point into the field.
- Any Apple device on either node gets a `10.41.x.x` address and can reach the other node and its services by name. If the gate goes offline, each node keeps serving DHCP, so local services keep working.

## 2. Bill of materials for two nodes

The parts below are the ones settled on so far; budget about €650–750 for two complete nodes. Prices are approximate and change quickly.

| # | Item (per node) | Qty for 2 nodes | Approx. price | Where (France/EU) | Notes |
| --- | --- | --- | --- | --- | --- |
| 1 | Raspberry Pi 4 Model B 4 GB | 2 | €117–123 | Kubii | Best‑supported board; the MM8108 USB image targets Pi 4 / CM4 |
| 2 | [Gateworks GW16167](https://www.gateworks.com/products/wireless-options/gw16167-mm8108-802-11ah-halow-wifi-m2-card/) MM8108, M.2 2230 E‑Key | 2 | about €40–46 + shipping | Round Solutions (EU), DigiKey | The EU‑capable radio; not the US‑only GW16170 |
| 3 | Seeed WM1302 Pi HAT | 2 | about €25 | OpenELAB, Seeed, DigiKey | Carrier with a mini‑PCIe slot and a USB‑C port |
| 4 | [Delock mini‑PCIe → M.2 Key E adapter](https://www.ldlc.com/en/product/PB00685078.html) (64338 / 63909) | 2 | €19.56–28.50 | LDLC €24.95, Amazon.de, Reichelt | Must carry USB 2.0; GLOTRENDS WA03 is the docs‑tested alternative |
| 5 | Short USB‑A → USB‑C **data** cable (or 75 mm C‑C cable + A‑male→C‑female data adapter) | 2 | €8–12 | Amazon.fr | Required: the 40‑pin header carries no radio data |
| 6 | Right‑angle MMCX male → SMA female bulkhead pigtail, 15 cm | 2 | €6.90–8.90 | [antennes-wifi.com](https://www.antennes-wifi.com/pigtails/mmcx/), [antenne-vhf-uhf.com](https://www.antenne-vhf-uhf.com/mini-cordons/mmcx/droit-male-vers-sma-femelle-coude-avec-ecrou.html) | Standard SMA, not RP‑SMA |
| 7 | 868 MHz antenna, SMA male | 2 | €5–30 | [Hexaspot gooseneck 4 dBi](https://hexaspot.com/products/hexaspot-tactical-gooseneck-antenna-868mhz) €29.95; Passion Radio Nagoya NA‑868 2 dBi €14.69 | A 4 dBi antenna means lowering TX power to about 12 dBm |
| 8 | Waveshare UPS HAT (D) | 2 | €40–60 with cells | Waveshare EU, Amazon.fr | Powers the Pi from below through pogo pins; ships with standoffs and screws |
| 9 | Samsung INR21700‑50E, flat top, unprotected (2 per node) | 4 | €3.45 each | NKON | Or Molicel P45B (\~€14.50, French vape shops); never mix cells |
| 10 | microSD 32–64 GB, high endurance | 2 | €10–15 | Kubii, Amazon.fr |  |
| 11 | 5 V / 3 A USB‑C power supply | 2 | €10–13 | Kubii | Plugs into the UPS's own USB‑C |
| 12 | Ventilated plastic enclosure | 2 | €15–30 | Amazon.fr, 3D print | Metal blocks the Pi's 2.4/5 GHz access point |
| 13 | Spare M.2 screw kit (M2 × 3) and M2.5 standoff kit | 1 | about €10 | Amazon.fr | The adapter and HATs normally include their screws |

**Gate node extras (mast antenna):** an [Alfa AOA‑868‑5ACM](https://alfa-network.eu/antennas/lora-antennas/aoa-868-5acm) 5 dBi N‑male (€13.85) or a Sirio SO 868‑915 2.2 dBi (€41.54, Passion Radio), plus a [MikroTik ACMMCX](https://www.wifi-france.com/mikrotik/acmmcx) MMCX → N female bulkhead pigtail (about €5).

**For the Mac:** a [Belkin USB‑C → 2.5 Gb Ethernet adapter](https://www.apple.com/fr/shop/product/hrg32zm/a/adaptateur-usb-c-vers-ethernet-25-gbit-s-de-belkin) (€34.95, Apple Store) or a UGREEN equivalent, and a [flat Cat 6 cable](https://www.ldlc.com/fiche/PB00223350.html) (€1.50 for 1 m at LDLC).

**Tools:** a precision driver with PH00, PH0, PH1 and 1.5 / 2.0 mm hex bits (the HOTO electric set covers all of them), an 8 mm spanner, a 5 mm spanner and an antistatic wrist strap.

**Do not buy for France:**

- **Seeed Wio‑WM6108:** 902–928 MHz only; The Pi Hut lists it as discontinued and not permitted in Europe.
- **Gateworks GW16170:** the US high‑power version.
- **HaLowLink 2 / Heltec HT‑HD01 V2 with OpenMANET:** documented for 915 MHz (US).
- **Pulse W1063 antenna** (listed in the docs): a 902–928 MHz part.
- **Protected or button‑top 21700 cells:** usually 73–76 mm long, too long for the UPS holders.

## 3. Regulation in France and the EU

Set the EU country code on every node before the radio ever transmits, and use a fixed 1 MHz channel. ARCEP decision n° 2014‑1263 (amended by n° 2021‑1589) and ETSI EN 300 220‑2 apply; the figures below come from [Gateworks' GW16167 guide](https://trac.gateworks.com/wiki/expansion/gw16167).

| Parameter | EU / France | US OpenMANET defaults |
| --- | --- | --- |
| Band | 863–868 MHz | 902–928 MHz |
| 1 MHz channels (op class 66) | ch 1 / 3 / 5 / 7 / 9 = 863.5 / 864.5 / 865.5 / 866.5 / 867.5 MHz | 1–8 MHz widths |
| 2 MHz channels (op class 67) | ch 2 / 6 = 864.0 / 866.0 MHz (avoid in France: ARCEP caps wideband data at 1 MHz) | ch 42 at 923 MHz |
| Power | 16.13 dBm EIRP | about 26–27 dBm |
| Duty cycle | 10% for an AP, 2.8% for a station, per hour (360 s / about 100 s of transmit) | none |

- **EIRP rule of thumb:** transmit power + antenna gain − cable loss ≤ 16 dBm. With the 4 dBi gooseneck, set about 12 dBm.
- **No legal shortcut:** France's 915–921 MHz SRD slices are too narrow for HaLow, and there is no 900 MHz amateur band in Europe.
- **Your responsibility:** a home‑built Pi + HAT + radio falls under the EU Radio Equipment Directive. Keep power at or below the limit and antennas low‑gain.

**Setting and checking the country code** (radio names may differ; check `/etc/config/wireless`):

```sh
# 1. Check what the radio allows
ls /sys/class/ieee80211/
cat /sys/class/ieee80211/phyN/device/countries   # must list EU
iw reg get                                        # look for 863-868 entries

# 2. Set EU in UCI
uci set wireless.radio0.country='EU'
uci set wireless.radio0.channel='5'     # 865.5 MHz, 1 MHz wide
uci commit wireless

# 3. Set the Morse driver country too (Gateworks calls this critical)
cat /etc/modules.d/morse*               # add or edit: country=EU
reboot
```

If `countries` does not list EU, the radio's calibration file does not allow EU use: stop and ask Gateworks or Morse Micro. Never use 8 MHz width or the *auto* channel.

## 4A. Build: hardware assembly

Build node 1 completely, power it up and check the radio before you start node 2. Assemble with the UPS switched OFF and no batteries fitted, and never power the radio without its antenna. Expect about 60–90 minutes per node the first time (an estimate).

### 4A.1 Tools and workspace

- **Precision driver bits:** PH0 or PH00 for the M2 screws on the radio and the adapter; PH1 for the M2.5 screws on the Pi, HATs and standoffs; 1.5 / 2.0 mm hex if your standoffs use socket screws. On an electric driver, use the lowest torque and finish by hand.
- **Spanners:** 8 mm for the SMA bulkhead nut, 5 mm for M2.5 nuts and hex standoffs.
- **Static:** wear an antistatic wrist strap, or touch a grounded metal object before handling each board. Work on a hard surface, not carpet.
- **Enclosure drilling (if needed):** 6.5 mm for an SMA bulkhead (¼‑inch thread); about 16 mm for an N bulkhead on the gate node (check the connector's drawing).
- **Labels:** mark the boxes *manet01 GATE* and *manet02 POINT*.

### 4A.2 Parts check (per node)

Flash the microSD first (section 4B.1): the Pi's card slot is easier to reach before the stack is built.

- [ ] Raspberry Pi 4 (4 GB) with the flashed microSD card
- [ ] Waveshare UPS HAT (D) with its standoffs, screws and acrylic panel
- [ ] Two new, identical 21700 cells (same model, same batch)
- [ ] Seeed WM1302 Pi HAT with its screws
- [ ] Delock mini‑PCIe → M.2 Key E adapter with its screws
- [ ] Gateworks GW16167 radio
- [ ] Right‑angle MMCX → SMA female bulkhead pigtail
- [ ] Right‑angle MMCX → N‑female bulkhead pigtail (gate node only)
- [ ] 868 MHz SMA male antenna
- [ ] 868 MHz N‑male antenna (gate node only)
- [ ] Short USB‑A → USB‑C **data** cable
- [ ] 5 V / 3 A USB‑C power supply
- [ ] Plastic enclosure

### 4A.3 Stack order and connections

![Node stack: five layers, their fasteners and the outside links]({{ '/assets/images/halow/node-stack.svg' | relative_url }})

Radio data runs from the GW16167 down through the M.2 and mini‑PCIe slots into the HAT, then along the USB cable to the Pi; the 40‑pin header carries none of it.

### 4A.4 Prepare the enclosure

- [ ] Assemble the stack loosely first (steps 4A.5–4A.8 without screws) and measure its height; choose a box with at least 10 mm spare above the radio.
- [ ] Drill the antenna hole on the top or the side nearest the radio, so the 15 cm pigtail reaches the MMCX socket without tension.
- [ ] Cut openings for the UPS's USB‑C charging port and the Pi's Ethernet port; add one for a Pi USB‑A port if you plan a GPS.
- [ ] Add ventilation slots near the radio. The MM8108 disables its transmitter once the chip reaches 85 °C internally.
- [ ] Use plastic, not metal: the Pi 4 does have built-in 2.4/5 GHz Wi-Fi, with an antenna on the board that serves your iPhone and Mac, and a metal box would block it.

### 4A.5 Radio sub‑assembly: GW16167 into the adapter

Do this on the bench, before the adapter goes into the HAT.

- [ ] Ground yourself and hold both cards by their edges.
- [ ] Find the adapter's **30 mm** mounting point. The Delock takes 2242, 2230, 3042 and 3030 cards; the GW16167 is a 2230 card (22 × 30 mm). If the standoff or nut can be moved, put it at 30 mm.
- [ ] Leave the adapter's PCIe jumper as shipped: the radio talks over USB.
- [ ] Slide the GW16167 into the M.2 E‑Key slot at about 20–30°, component side and MMCX socket facing up. The key only fits one way; never force it.
- [ ] Press the card flat so its half‑moon notch sits over the standoff.
- [ ] Fit **one M2 × 3 mm screw** (supplied with the adapter) with the PH0 bit. Stop as soon as it is snug: M2 threads strip easily.
- [ ] Check that the card lies flat and is not bowed. The Delock allows components up to 1.5 mm tall on the card's underside.
- [ ] Attach the pigtail now, while there is room: press the right‑angle MMCX plug straight onto the radio's socket until it clicks. It can swivel; that is normal. To remove it, pull straight up by the plug body, never by the cable.

### 4A.6 Fit the radio sub‑assembly into the WM1302 HAT

- [ ] Slide the adapter's gold fingers into the HAT's mini‑PCIe slot at about 30°.
- [ ] Press the far end down flat onto the HAT's mounting posts.
- [ ] Secure it with the screws supplied with the HAT (usually M2 or M2.5). If a screw does not bite easily, stop and check the size rather than forcing it.
- [ ] Route the pigtail away from the 40‑pin header and the HAT's edge, so nothing pinches it when the HAT goes on the Pi.

### 4A.7 Build the power base: UPS HAT (D) and Pi

- [ ] Set the UPS switch to **OFF**. Waveshare warns that assembling with it ON can short and damage the board.
- [ ] Leave the batteries out for now.
- [ ] Fit the UPS's standoffs, then lower the Pi onto them so the UPS's pogo pins meet the pads on the Pi's underside.
- [ ] Screw the Pi down firmly (PH1). Loose screws are the usual cause of poor pogo‑pin contact.

### 4A.8 Mount the WM1302 HAT on the Pi

- [ ] Fit the HAT's M2.5 standoffs to the Pi (use the ones supplied with the HAT, because they set the right header height).
- [ ] Line up the HAT's 40‑pin socket with all 40 GPIO pins; check that it is not shifted by one row or one column.
- [ ] Press down evenly on both ends of the header until it is fully seated.
- [ ] Screw the HAT to the standoffs (PH1, snug only).
- [ ] Check that the HAT and the radio do not touch the Pi's USB and Ethernet block.

### 4A.9 Connect the USB data link

This cable is the only data path between the radio and the Pi; the 40‑pin header carries no radio data.

- [ ] Plug the short USB‑A → USB‑C data cable into a Pi USB‑A port and the HAT's USB‑C port. Any Pi port works; a black USB 2.0 port leaves the blue USB 3 ports free.
- [ ] If the cable is too bulky for the box, use the 75 mm C‑C cable with an A‑male → C‑female **data** adapter at the Pi end, as the OpenMANET docs suggest.
- [ ] Charge‑only cables look identical and do not work. If the radio is missing at first boot, swap this cable first.

### 4A.10 Antenna path

- [ ] Pass the pigtail's SMA female bulkhead through the enclosure hole: lock washer inside, nut outside.
- [ ] Hold the connector body still and tighten the nut with the 8 mm spanner, so the thin cable does not twist.
- [ ] Screw on the 868 MHz SMA male antenna finger‑tight. Mount the heavy gooseneck on a stiff wall.

### 4A.11 Batteries and charging

- [ ] With the UPS still OFF, insert two identical cells, following the polarity marks on the holders.
- [ ] Wake the protection circuit: connect 5 V to the **UPS's own USB‑C port** (not the Pi's), or press its BOOT button. Until then there is no output.
- [ ] Charge fully before the first field use: the blue LED stays on while charging and goes out when full.
- [ ] The UPS can charge and power the Pi at the same time, so you can run on the bench from the charger.
- [ ] As the cells run down, the UPS delivers less current; under heavy load at low charge the Pi can reboot in a loop. Recharge before that point.

### 4A.12 Checks before first power‑on

- [ ] Antenna fitted and tight
- [ ] Radio flat, screwed down, MMCX clicked in
- [ ] HAT seated on all 40 pins and screwed down
- [ ] USB data cable fitted, Pi to HAT
- [ ] Cells inserted the right way round
- [ ] Flashed microSD in the Pi
- [ ] No loose screws or metal debris in the box
- [ ] Power only through the UPS's USB‑C; do not also feed the Pi's own USB‑C port (a precaution)

### 4A.13 First power‑up and hardware check

1. Switch the UPS **ON**. The Pi's red LED lights and the green one flickers as it boots.
2. After 2–3 minutes, connect the Pi's Ethernet to your Mac and run `ssh root@10.41.254.1` (blank password on a fresh flash).
3. Check the radio is on the USB bus: `lsusb` should list `325b:8100 Morse Micro MM81xx`.
4. Check the driver loaded: `dmesg | grep -i morse` should show the firmware and calibration file loading.
5. Check the interface: `iw dev` should show a MAC address starting `0c:bf:74` (Morse Micro).
6. Optional temperature check: `morse_cli -i wlan0 stats | grep Temp` (the interface name may differ on OpenMANET).
7. Optional UPS check: `i2cdetect -y 1` shows `0x43` (battery monitor) and `0x2d` (UPS controller), if `i2c-tools` is installed.
8. **Before any wizard or radio setup, set the EU country code (section 3).**

**If the radio does not appear:** reseat and then swap the USB data cable; confirm the adapter carries USB; check the card is fully seated. Gateworks notes that the card's two W\_DISABLE pins (54 and 56) must not be pulled low by the host.

## 4B. Build: software and mesh bring‑up

Flash both cards before assembly, set the EU country code before the setup wizard, then bring up the gate first.

### 4B.1 Flash the microSD cards on your Mac

"Flashing" means copying the OpenMANET system onto a microSD card so the Pi can start from it. You will use **Raspberry Pi Imager**, the free app the [OpenMANET docs](https://openmanet.github.io/docs/initial-setup/raspberry-pi) point to. Allow about 10–15 minutes per card; both cards get the same file, because the gate/point role is chosen later in the wizard.

**What you need**

- Your Mac, connected to the internet.
- The two microSD cards.
- A way to plug a microSD card into the Mac: a USB‑C card reader, or the SD slot some Macs have plus the microSD → SD adapter that usually comes with the card. On that adapter, slide the small lock tab up (unlocked).

**Step 1 — Download the OpenMANET file (once)**

1. Open the [OpenMANET releases page](https://github.com/OpenMANET/firmware/releases).
2. Find the release with the green **Latest** label: **1.7.0** at the time of writing. Ignore anything marked **Pre-release**, such as 1.7.1‑RC1.
3. Under **Assets**, click `openmanet-1.7.0-rpi4-mm8108-usb-squashfs-sysupgrade.img.gz` (about 53 MB), or use this [direct link](https://github.com/OpenMANET/firmware/releases/download/1.7.0/openmanet-1.7.0-rpi4-mm8108-usb-squashfs-sysupgrade.img.gz).
4. Check the three parts of the name: `rpi4` (your board), `mm8108` (the GW16167's chip) and `usb` (how the radio connects). With any other file, the Pi will not see the radio.
5. The file lands in your **Downloads** folder. Leave it as it is: Imager reads the `.gz` file directly. If Safari unzipped it into a `.img` file, that works too.

**Step 2 — Check the download (optional, 1 minute)**

1. Open **Terminal**: press ⌘ + Space, type `Terminal`, press Enter.
2. Paste this line and press Enter:

```sh
shasum -a 256 ~/Downloads/openmanet-1.7.0-rpi4-mm8108-usb-squashfs-sysupgrade.img.gz
```

3. The long code it prints must match the one GitHub lists for that file: `95d347b1e9b0125de942edd9a03a0b9a6c98a51e58b8ee8df6374629cc5a04f8`. If it differs, delete the file and download it again.

**Step 3 — Install Raspberry Pi Imager (once)**

1. Go to [raspberrypi.com/software](https://www.raspberrypi.com/software/) and download the macOS version.
2. Open the downloaded `.dmg` file and drag **Raspberry Pi Imager** into **Applications**.
3. Open it from Applications. If macOS asks about an app downloaded from the internet, click **Open**.

**Step 4 — Only for a card used before: wipe it fully**

Skip this for new cards. OpenWrt keeps its settings in a separate area that a normal re‑flash does not always clear, so the OpenMANET docs recommend a full format first:

1. Download [SD Card Formatter](https://www.sdcard.org/downloads/formatter/) and open it.
2. Select your card, choose **Overwrite format**, and click **Format**.

**Step 5 — Write the card with Imager**

1. Plug the microSD card into your Mac. If macOS says the disk is not readable, click **Ignore**, never **Initialize**.
2. In Imager's **Device** tab, choose **Raspberry Pi 4**, then **Next**.
3. In the **OS** tab, scroll down, choose **Use Custom**, select the OpenMANET file in Downloads, then **Next**.
4. In the **Storage** tab, pick your microSD card, then **Next**. Check the size matches (a 64 GB card shows as roughly 63–64 GB). Keep **Exclude system drives** ticked: it stops you from erasing your Mac's own disk.
5. If a **Customisation** tab appears, choose **Skip customisation**. Those settings are for Raspberry Pi OS, not OpenWrt.
6. On the **Writing** tab, check the summary (Raspberry Pi 4, your OpenMANET file, your card) and click **Write**.
7. Confirm with **I understand, erase and write**, and enter your Mac password if asked.
8. Wait while Imager writes and then verifies the card, a few minutes each. Do not unplug the card meanwhile.
9. When the **Done** tab appears, click **Finish**. If the card still shows in Finder, click the eject button (⏏) next to it before pulling it out.
10. Put a label on the card (*manet01*), then repeat Step 5 with the second card (*manet02*), using the same file.

**If something goes wrong**

| Problem | What to do |
| --- | --- |
| The card does not appear in **Storage** | Reseat it, try another reader, and check the adapter's lock tab is up |
| "Write error" or verification failed | Try again; if it repeats, swap the card or the reader |
| The OpenMANET file cannot be selected | Make sure you chose **Use Custom**, and that the file ends in `.img.gz` or `.img` |
| macOS says the disk is not readable | Normal after flashing: click **Ignore** or eject it, never **Initialize** |

**Alternatives:** balenaEtcher does the same job (**Flash from file** → **Select target** → **Flash!**). Terminal users can use `dd`, but one wrong disk number erases the wrong drive:

```sh
diskutil list                      # find /dev/diskN: the SD card, by its size
diskutil unmountDisk /dev/diskN
gunzip -c ~/Downloads/openmanet-*.img.gz | sudo dd of=/dev/rdiskN bs=4m
diskutil eject /dev/diskN
```

### 4B.2 First boot of node 1 (Mesh Gate)

1. Connect the Pi's Ethernet to your Mac through the USB‑C adapter, set to DHCP. The Mac can stay on home Wi‑Fi at the same time.
2. Open `http://10.41.254.1` in Safari (LuCI, user `root`, blank password) or `ssh root@10.41.254.1`.
3. **Set the EU country code first** (section 3) and check it.
4. Run the wizard: role **Mesh Gate**; a mesh ID (e.g. `fr-manet-01`); a strong mesh password; a fixed EU 1 MHz channel; TX power within the EIRP limit; a unique access point name (`manet01-24G`) with a WPA2/WPA3 password; a strong root password.
5. Let it reboot, renew DHCP on the Mac, then check: an address in `10.41.0.x`, `ssh root@manet01.local` works, and the Web UI opens at `http://manet01.local:8080`.
6. Plug the gate's Ethernet (WAN) into your home router or another uplink.

### 4B.3 Node 2 (Mesh Point)

Repeat 4B.2 with role **Mesh Point**, hostname `manet02` and access point `manet02-24G`. The mesh ID, password, channel and width must match node 1 exactly.

### 4B.4 Verify the mesh on the bench (nodes 3–10 m apart, low power)

- `batctl n`: each node lists the other as a neighbour.
- `iw dev` and `iw dev <iface> station dump`: the mesh peer, signal strength and bit rate.
- From a Mac on `manet02-24G`: `ping manet01.local` and open `http://manet01.local:8080`, then try the internet through the gate.
- Web UI → **Topology**: two nodes with a link.
- `logread | grep -i -E "morse|duty|reg"`: no regulatory or duty‑cycle errors.

### 4B.5 Range testing

- Run the docs' GPS range‑test script (`rangetest.sh`, in `tmux`); it logs ping, signal and noise against position.
- Keep tests short and light (`iperf3 -t 10 -b 200k`): every test uses the hourly duty‑cycle budget.
- Raise the gate antenna and walk node 2 out in 100–200 m steps, noting where pings start to drop.

### 4B.6 Firmware updates

Upgrade all nodes to the same release, through LuCI, the Web UI or `sysupgrade`. Re‑flash cleanly for big jumps (for example 1.6 → 1.7), and re‑check the EU country code after every upgrade.

## 5. Apple ecosystem integration

Your Mac, iPhone and iPad join a node's Wi‑Fi (or the Mac uses Ethernet), get a `10.41.x.x` address, and reach nodes and services by `.local` name.

| Device | Best connection | Notes |
| --- | --- | --- |
| Mac | USB‑C Ethernet to any node, or that node's Wi‑Fi | With Ethernet on the mesh and Wi‑Fi at home, the Mac uses both; set the service order so internet goes where you want |
| iPhone / iPad | Join `manet0X-24G` | A USB‑C iPad can also use the Ethernet adapter |

**iOS and iPadOS settings**

- **Private Wi‑Fi Address:** set to *Fixed* or *Off* for the mesh networks; each node has only 16 DHCP leases.
- **Local Network permission:** turn it on for every app that talks to the mesh (TAK, SSH, VLC, Mumble).
- **"No Internet Connection":** expected when the gate has no uplink; stay joined. Local traffic stays on Wi‑Fi.
- **Self‑signed HTTPS:** accept the certificate at `https://<node>:8081` before Web UI push‑to‑talk can use the microphone.
- **Bonjour chatter:** AirPlay and AirDrop traffic uses scarce EU airtime; consider turning those off in the field.

**Managing nodes:** LuCI at `http://manet01.local` for full OpenWrt settings; the Web UI at `http://manet01.local:8080` for dashboard, topology, GPS and firmware; SSH from Terminal, Termius or Blink with your key installed.

| Need | Apple‑friendly option | Fit for EU HaLow |
| --- | --- | --- |
| Positions / situational awareness | iTAK with a TAK server on the mesh (OpenTAKServer / FreeTAKServer) | Good, with a longer reporting interval |
| Push‑to‑talk | OpenMANET Web UI Comms in Safari (Opus, 32 kbps per talker) | Short bursts only |
| Voice server | Mumble client + Murmur server on a mesh host | Moderate |
| Chat | Matrix or XMPP server; Element, Monal or Siskin | Excellent |
| Files | SMB/SFTP to a mesh Pi | Small files only |
| Camera | MediaMTX RTSP from a Pi camera; VLC | Not over EU HaLow |

**Internet backhaul:** plug the gate's WAN into your home router, a 4G/5G router (a GL.iNet Mudi works on battery) or a Starlink.

## 6. Phased action plan

The decisive gate is the end of Phase 2: if the two nodes will not form an EU‑legal mesh, switch to a fallback before buying more hardware.

| Phase | Duration | Cost | Tasks | Exit criteria |
| --- | --- | --- | --- | --- |
| 0 – Research & ordering | Weeks 1–2 | €650–750 | Re‑read docs and release notes; order the BOM; join OpenMANET GitHub discussions and the Morse Micro forum | All parts in hand, including 868 MHz antennas |
| 1 – Node 1 (Gate) | 1 weekend | — | Flash, assemble (4A), set EU, run the wizard, uplink | `countries` lists EU; Mac gets `10.41.x.x`; `manet01.local` resolves; internet through the gate |
| 2 – Node 2 + bench mesh | 1 weekend | — | Build node 2 with identical mesh settings; nodes 3–10 m apart at low power | `batctl n` shows the peer; < 5% ping loss; no duty‑cycle errors |
| 3 – Apple integration | 3–5 evenings | €0–50 | iPhone/iPad on each AP; fixed MAC; Local Network on; SSH keys; TAK server + iTAK; Web UI push‑to‑talk | iPhone on `manet02` opens `manet01.local:8080`; iTAK shows both devices |
| 4 – Field / range test | 2–3 outings | €0–30 | GPS range script; gate antenna raised; walk test | Usable range and kbps known at 3 distances |
| 5 – Hardening & expansion | Ongoing | €300+ per node | SSH keys only; update routine; enclosures, solar; third node; BLOS | A repeatable deployment checklist |

**If the EU mesh will not form** after checking country code, op class, calibration file and identical settings:

1. Report it on the OpenMANET discussions and the Morse Micro forum, and wait for fixes.
2. Fall back to a HaLow access point ↔ station link, which Morse Micro supports in the EU.
3. Build the mesh on 2.4/5 GHz 802.11s cards (QCA6174, MT7915/MT7916): legal in France, shorter range, same Apple integration.

Do not switch to US channels.

## 7. Pitfalls, troubleshooting and security

Most first‑build failures come from four things: the wrong image, a charge‑only USB cable, mismatched mesh settings, or US channel defaults copied from guides.

**Common pitfalls**

- Image name not matching board, chip and interface (`rpi4-mm8108-usb`).
- No USB data cable between Pi and HAT, or a charge‑only cable.
- Mesh ID, password, channel or width not identical on every node.
- Forgetting the reboot and DHCP renew after the wizard.
- Leftover settings on a reused card: wipe with *Overwrite format* and re‑flash.
- More than one Mesh Gate: only one is supported today.
- Known instability: issue #56 reports communication problems on Pi 4 with 1.7.0, and a Morse forum thread measured 10–20% multicast loss on an MM8108 mesh.

**Troubleshooting commands:** `lsusb`, `dmesg | grep -i morse`, `batctl n`, `batctl o`, `iw dev`, `iw reg get`, `logread -f`, `avahi-browse -a`. If the Web UI will not load, check the client really has a `10.41.x.x` address.

**Security**

- Set a root password in the wizard; a fresh flash has none.
- Always set a mesh password (SAE/WPA3), and WPA2/WPA3 on the client access points.
- Install SSH keys and turn off password SSH; keep LuCI and SSH on the LAN.
- Verify image checksums before flashing.
- With BLOS, protect your Tailscale/Headscale keys.

**Next steps:** a third node (multi‑hop tests; more airtime contention on 1 MHz EU channels), a solar/battery field node, a TAK server on a mesh Pi, and BLOS linking a home mesh to a field mesh over 4G or Starlink.

## Caveats

- **EU HaLow mesh is the main risk.** No public report shows OpenMANET's 802.11s mesh working on 863–868 MHz.
- **Not verified:** current iTAK mesh‑multicast support; Safari support for Web UI push‑to‑talk; whether the stock image ships an EU‑enabled GW16167 calibration file; the exact screw sizes on your WM1302 HAT and the exact USB‑C port positions on the HAT and UPS.
- **Prices** are approximate and changing fast; duty‑cycle interpretations from forum members are opinions, not legal advice.

## Sources

- [OpenMANET docs](https://openmanet.github.io/docs/) · [Raspberry Pi hardware](https://openmanet.github.io/docs/hardware/raspberry-pi) · [Initial setup](https://openmanet.github.io/docs/initial-setup/raspberry-pi) · [Networking](https://openmanet.github.io/docs/networking) · [Web UI](https://openmanet.github.io/docs/web-ui) · [Comms](https://openmanet.github.io/docs/comms) · [Range testing](https://openmanet.github.io/docs/range-testing.html)
- [OpenMANET firmware releases](https://github.com/OpenMANET/firmware/releases) · [Issue #56](https://github.com/OpenMANET/firmware/issues/56) · [EU modules discussion](https://github.com/orgs/OpenMANET/discussions/9)
- [Gateworks GW16167 wiki](https://trac.gateworks.com/wiki/expansion/gw16167) · [GW16167 product page](https://www.gateworks.com/products/wireless-options/gw16167-mm8108-802-11ah-halow-wifi-m2-card/)
- [Morse Micro forum: 802.11s on HaLowLink hardware](https://community.morsemicro.com/t/802-11s-support-on-halowlink-hardware/1859) · [EU band restrictions](https://community.morsemicro.com/t/eu-band-restrictions-for-halow/782) · [MM8108 multicast loss](https://community.morsemicro.com/t/mm8108-mesh-multicast-loss-at-light-load-help-distinguishing-phy-errors-from-firmware-drops/2058)
- [ARCEP decision 2021‑1589 (Légifrance)](https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000044388410) · [ETSI EN 300 220](https://wiki.radimation.com/wiki/index.php/ETSI_EN_300_220)
- [Waveshare UPS HAT (D) wiki](<https://www.waveshare.com/wiki/UPS_HAT_(D)>) · [Delock 62858 / 63909 adapter](https://www.delock.com/produkt/62858/merkmale.html) · [Samsung 50E at NKON](https://www.nkon.nl/en/samsung-inr21700-50e.html)
- [Hexaspot tactical gooseneck 868 MHz](https://hexaspot.com/products/hexaspot-tactical-gooseneck-antenna-868mhz) · [Passion Radio 868 MHz antennas](https://www.passion-radio.fr/868/143) · [Alfa AOA‑868‑5ACM](https://alfa-network.eu/antennas/lora-antennas/aoa-868-5acm)
- [MMCX pigtails, antennes-wifi.com](https://www.antennes-wifi.com/pigtails/mmcx/) · [MikroTik ACMMCX, Wifi France](https://www.wifi-france.com/mikrotik/acmmcx)
- [Belkin USB‑C to 2.5 Gb Ethernet, Apple FR](https://www.apple.com/fr/shop/product/hrg32zm/a/adaptateur-usb-c-vers-ethernet-25-gbit-s-de-belkin) · [LDLC flat Cat 6 cable](https://www.ldlc.com/fiche/PB00223350.html)
