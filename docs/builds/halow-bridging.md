---
title: HaLow ↔ LoRa bridging
parent: HaLow
grand_parent: Builds
nav_order: 1
---

# HaLow ↔ LoRa bridging
{: .no_toc }

Draft
{: .label .label-yellow }

Six ways to join a HaLow IP mesh with LoRa radios, from a simple MQTT bridge to one Reticulum network across both.
{: .fs-6 .fw-300 }

These notes (October 2026) build on the [HaLow build]({% link docs/builds/halow.md %}) and the [RNode]({% link docs/builds/rnode.md %}) research.

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
1. TOC
{:toc}
</details>

---

## Summary

Start with Setup A, a Wi-Fi Meshtastic gateway on each HaLow node, linked through an MQTT broker on the gate. It needs no new protocol, costs about €20 plus an antenna per node, and keeps the RAK4631 EUDs and iTAK working exactly as planned. Add Reticulum later (Setup D) only for what Meshtastic can't do: forward-secret encryption, store-and-forward, files, and one network spanning HaLow, LoRa and the internet.

The six setups fall into two groups:

- **No Reticulum:** A (MQTT bridge), B (MESH-API application bridge) and C (TAK/CoT common picture). These bridge at the application layer. Something on a HaLow Pi always translates between LoRa packets and IP.
- **With Reticulum:** D (hybrid, alongside Meshtastic EUDs), E (everything on Reticulum, EUDs reflashed as RNodes) and F (future dual-radio handheld points). Here Reticulum is the common layer and HaLow is just one more medium it routes over.

No setup makes a Meshtastic EUD and a Reticulum node talk to each other on air. The three LoRa systems (Meshtastic, MeshCore, Reticulum/RNode) are incompatible on air, so any merge between them happens on a host.

All charts are theoretical topologies, not tested deployments. Every setup also assumes the EU HaLow 802.11s mesh works, which is still unproven.

## Building blocks

Every setup reuses the same parts: the HaLow nodes from the [HaLow build]({% link docs/builds/halow.md %}) and a planned set of Meshtastic LoRa end-user devices (EUDs). Only the firmware and the software on the Pis change.

| Part | Hardware | Role in the bridge | Notes |
| --- | --- | --- | --- |
| HaLow Mesh Gate | Pi 4 + Gateworks GW16167 (MM8108), OpenWrt/OpenMANET | Hub: uplink, broker, servers, bridge software | Fixed access point: 10% duty cycle in EU. Flat `10.41.0.0/16`, local 2.4/5 GHz Wi-Fi AP |
| HaLow Mesh Points (fixed, later handheld) | Same as gate | Extends the IP mesh, hosts a LoRa gateway radio | Non-gate devices: 2.8% duty cycle in EU |
| LoRa EUDs (×4) | RAK4631 + RAK19007 + GNSS | Body-worn radio paired to an iPhone | Planned on Meshtastic EU\_868 with iTAK through the Meshtastic app's TAK server. Can also run RNode firmware |
| LoRa relay | RAK3401 + RAK13302 1 W kit | Elevated repeater | Meshtastic only: no working RNode build found |
| Gateway LoRa board | Heltec V4 (ESP32-S3 + SX1262, Wi-Fi) or a spare RAK4631 on USB | The LoRa radio at each HaLow node | Heltec runs Meshtastic or RNode (supported upstream from firmware 1.86); its Wi-Fi lets it join the node's AP |
| MESH-API | Python gateway on a Pi | Dashboard, chat bridges, alerts, AI | Port 5000 has no authentication today; needs security patches before use on the mesh |
| Reticulum (`rnsd`) | Any Pi, laptop or Android phone | Routing across HaLow, LoRa and internet | Android apps: Sideband, Columba. iOS: unofficial apps only |

Only the Heltec V4 has Wi-Fi among our LoRa boards. That matters: a Wi-Fi gateway can talk to the broker or a phone over the HaLow IP mesh by itself, while a RAK4631 needs a host on USB.

## Ground rules for every setup

These constraints apply whichever setup you pick:

- **One firmware per board.** A RAK4631 or Heltec runs Meshtastic, MeshCore or RNode, never two at once. A node that must speak two LoRa protocols needs two radios.
- **Spectrum is shared and small.**
  - EU HaLow sits in 863–868 MHz.
  - The useful LoRa sub-band is 869.40–869.65 MHz: 500 mW ERP at 10% duty cycle. Our Meshtastic preset (SHORT\_FAST, 250 kHz) fills all of it.
  - A second LoRa network (Setup D) therefore needs either a narrower Meshtastic preset with a 125 kHz RNode channel beside it, or a move to 868.0–868.6 MHz. That lower band allows less power and duty cycle, and sits right against HaLow's top edge.
  - Check every channel against ERC Rec. 70-03 and ARCEP before deploying.
- **Duty cycle is per node and counts everything the node sends.** The gate's HaLow radio has 10%; mobile HaLow nodes have 2.8%. A LoRa gateway that rebroadcasts MQTT or Reticulum traffic spends its own 10% budget.
- **Co-located antennas.** Each HaLow node would carry an 863–868 MHz HaLow antenna and an 869.5 MHz LoRa antenna only a few MHz apart. Expect receive desense: separate the antennas vertically and test before building enclosures.
- **iPhones.** Meshtastic has an official iOS app with a built-in TAK server for iTAK. Reticulum has only unofficial iOS apps, so iPhone users reach Reticulum through a Pi or over Wi-Fi, not with an RNode in the pocket.
- **Security.** Anything listening on `10.41.0.0/16` is reachable by every node on the mesh. Brokers, dashboards and TAK servers need authentication, and MESH-API needs its security patches first.

## Setup A: Meshtastic gateways + MQTT over HaLow (no Reticulum)

Each HaLow node gets a Heltec V4 running Meshtastic, joined to that node's Wi-Fi AP, and the gate runs an MQTT broker. Every gateway sends its team channel up to the broker and takes the other gateways' traffic back down. LoRa islands around separate HaLow nodes become one Meshtastic network, with HaLow as the backhaul.

![Setup A: Meshtastic gateways and MQTT over HaLow]({{ '/assets/images/halow/bridge-a.svg' | relative_url }})

A message from an EUD near the point reaches EUDs near the gate through Heltec, HaLow, broker, Heltec. An iPhone on a node's Wi-Fi can also open the Meshtastic app over TCP to the nearest gateway and join the mesh without carrying a LoRa radio.

- **Good for:** keeping the planned EUD and iTAK stack untouched, linking LoRa teams that are out of LoRa range of each other but each near a HaLow node, and feeding traffic to other software through the broker.
- **Costs:** about €20 per Heltec plus an 868 MHz antenna, and Mosquitto on the gate.
- **Watch out:**
  - Downlink re-sends every remote message on each island's LoRa airtime. Enable it only on the channel that needs it.
  - With several gateways on one channel, test duplicate and loop behaviour before adding a third.
  - Lock the broker with credentials: anyone on `10.41.0.0/16` could otherwise read or inject traffic.
  - A RAK4631 has no Wi-Fi, so it can only be a gateway here with extra software on its host Pi.

## Setup B: MESH-API on the gate as an application bridge (no Reticulum)

A Meshtastic node on the gate Pi's USB port feeds MESH-API, which turns LoRa traffic into a web dashboard, a map, chat-room bridges and alerts for anyone on the HaLow mesh. HaLow users need only a browser or a chat app, and EUD users keep Meshtastic and iTAK.

![Setup B: MESH-API on the gate]({{ '/assets/images/halow/bridge-b.svg' | relative_url }})

An EUD message appears in the dashboard and in a bridged Matrix or Mattermost room; a reply typed there goes back out over LoRa. With Setup A in place, MESH-API can connect over TCP to the gate's Heltec gateway instead of using a separate USB node.

- **Good for:** HaLow users who carry no LoRa radio, a command-post view of every EUD message and position, and automations (hazard feeds, webhooks, a local AI help desk).
- **Watch out:**
  - Don't run it on the mesh until it is patched. Today port 5000 has no login, returns every secret in plain text and accepts cross-site requests, and every OpenMANET node can reach it.
  - Bind MESH-API to `127.0.0.1` and publish it only through Caddy with authentication and TLS.
  - It's an application bridge: EUD users and HaLow users meet in rooms and the dashboard, not as peers on one network.
  - Single maintainer, largely AI-written, no tests.

## Setup C: one TAK picture across HaLow and LoRa (no Reticulum)

The goal is for iTAK users on EUD-paired iPhones and iTAK users on the HaLow mesh to see each other's positions and chat. The LoRa side already works through the Meshtastic app's built-in TAK server; the question is how a HaLow-only iPhone joins. There are two variants:

- **C1, no extra software:** the HaLow iPhone runs the Meshtastic app over TCP to a Wi-Fi gateway from Setup A, with iTAK on the same phone. To the mesh it is just another Meshtastic client.
- **C2, TAK server plus bridge:** a TAK server on the gate serves HaLow iPhones over IP, and a bridge translates between Meshtastic packets and CoT so EUD positions and chat appear there.

![Setup C: C1 Meshtastic client over TCP, C2 TAK server and bridge]({{ '/assets/images/halow/bridge-c.svg' | relative_url }})

C1 keeps everything inside Meshtastic: any iPhone gets the team picture, but each takes a gateway connection and sees only what fits in LoRa (positions, short chat, markers). C2 gives HaLow users a normal TAK server with richer data, and decides what goes down to LoRa.

- **Watch out:**
  - C1: we haven't checked how many TCP clients one Meshtastic node accepts at once, or how well the iOS app holds a TCP connection.
  - C2: we haven't identified a maintained Meshtastic-to-CoT bridge that works with iTAK. The Meshtastic ATAK plugin is for Android's ATAK, so expect custom glue.
  - Rate-limit CoT before it reaches LoRa, or HaLow-side chatter will use up the 10% airtime.
  - OpenMANET already shares GNSS positions as CoT on the HaLow side; check that nodes aren't reported twice.

## Setup D: hybrid, Reticulum gateways beside Meshtastic EUDs

The EUDs stay on Meshtastic with iTAK. Each HaLow Pi also runs `rnsd` with transport enabled and a Heltec V4 RNode on USB, so Reticulum routes over HaLow as IP and over its own LoRa channel. The gate hosts an LXMF propagation node for store-and-forward, and the Meshtastic side joins HaLow through Setup A or B.

![Setup D: Reticulum gateways beside Meshtastic EUDs]({{ '/assets/images/halow/bridge-d.svg' | relative_url }})

The result is two LoRa networks that never talk on air: Meshtastic for the EUD team picture, Reticulum for encrypted messages, files and store-and-forward that roam between HaLow and LoRa. A Reticulum user on a node's Wi-Fi and one in LoRa range of a point are on the same network with no bridge in between.

- **Good for:** Android users (Sideband or Columba with a BLE RNode), laptops on the nodes' Wi-Fi (MeshChat, NomadNet), messages that must wait for someone out of range, and linking distant sites over the internet, all without touching the EUDs.
- **Costs:** one Heltec V4 per HaLow node (about €20 plus an antenna), and an RNode handheld such as a T-Beam Supreme (about €70–100) per Android user.
- **Watch out:**
  - Two LoRa networks share one small sub-band (see Ground rules). Plan the channels before buying antennas.
  - We found no bridge between Meshtastic and Reticulum messages. EUD users and Reticulum users meet only through Setup B's rooms or similar.
  - iPhones join only through unofficial apps or a web UI served from a Pi.
  - Check that Reticulum's AutoInterface discovery works across OpenMANET's batman-adv bridge; if not, use TCP interfaces between the Pis.

## Setup E: everything on Reticulum

Every radio runs RNode firmware and every device is a Reticulum node. The RAK4631 EUDs are reflashed as RNodes (supported upstream and in the Community Edition) and paired by Bluetooth to an Android phone running Sideband or Columba, which acts as their host. HaLow and LoRa merge into one network with one address per user, so a message finds its recipient whichever medium they're on.

![Setup E: everything on Reticulum]({{ '/assets/images/halow/bridge-e.svg' | relative_url }})

- **Good for:** the cleanest merge, end-to-end encryption with forward secrecy on every path, store-and-forward, and files where bandwidth allows.
- **Costs:** an Android phone per EUD user, a Heltec V4 per HaLow node, and a replacement for the 1 W relay.
- **Watch out:**
  - It drops the Apple and TAK stack the team uses: no official iOS app and no iTAK path. Sideband has its own map and telemetry instead.
  - An RNode EUD does nothing without its phone, while a Meshtastic EUD keeps relaying on its own.
  - The RAK3401 1 W relay has no working RNode build. Replace it with a Heltec V4 on standalone RTNode firmware (beta, 24-path table) or an RNode with a small host.
  - Upstream is in maintenance only: its author stepped back in December 2025, and new board support goes into the Community Edition.

## Setup F: dual-radio handheld points (future)

A future handheld HaLow point, a Pi with an MM8108 radio in a pack, also carries a LoRa radio. One unit then extends both networks: HaLow back to the gate when in range, LoRa to the EUDs around the carrier, and its own Wi-Fi for the carrier's phone.

![Setup F: dual-radio handheld point, F1 Meshtastic or F2 Reticulum]({{ '/assets/images/halow/bridge-f.svg' | relative_url }})

There are two flavours:

- **F1, Meshtastic:** the LoRa radio is a Setup A gateway. Near the mesh, the carrier's LoRa island joins everyone else through the gate's broker; out of HaLow range, it keeps working as a plain Meshtastic node with the EUDs around it.
- **F2, Reticulum:** the handheld Pi runs `rnsd` with an RNode. A destination can be reached over HaLow or LoRa, and Reticulum uses whichever path it has learned, with no manual switching. This is where Reticulum adds most over Setup A.
- **Watch out:**
  - The Pi and HaLow radio draw watts, the LoRa radio milliwatts: size the battery for the Pi.
  - Mobile HaLow nodes get only 2.8% duty cycle, and Reticulum announces or MQTT keep-alives come out of that budget.
  - In F2, test how quickly Reticulum moves to LoRa when HaLow drops before relying on it in the field.
  - Two antennas a few MHz apart on a body-worn unit is the worst case for the co-location risk in Ground rules.

## Comparison

Only Setup E gives up iTAK on the EUDs; every other setup keeps the planned Meshtastic EUD stack and adds something beside it.

| Setup | Reticulum | EUD firmware | iTAK on EUDs | How HaLow users reach EUD users | Extra hardware | Maturity | Main risk |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A: MQTT gateways | No | Meshtastic | Yes | Meshtastic app over TCP to a gateway | Heltec V4 per HaLow node, broker on gate | Built-in Meshtastic features | Downlink airtime, duplicates |
| B: MESH-API | No | Meshtastic | Yes | Browser dashboard, chat rooms | USB node, or A's gateway | Beta, single maintainer | Unauthenticated until patched |
| C: TAK picture | No | Meshtastic | Yes | iTAK: C1 via Meshtastic app, C2 via TAK server | A's gateways; TAK server for C2 | C1 simple; C2 bridge not identified | CoT flooding LoRa airtime |
| D: hybrid | Yes, beside | Meshtastic | Yes | Reticulum users share one network; EUD users via A or B | Heltec V4 RNode per node, RNode handhelds for Android | RNode + `rnsd` stable | Two LoRa networks in one sub-band |
| E: full Reticulum | Yes, only | RNode | No | Same Reticulum network | Android phone per user, relay replacement | Stable core, beta repeater | Loses iOS and TAK |
| F: dual-radio handheld | F2 only | F1 Meshtastic; F2 needs RNode radios | F1 yes | Through the handheld | Handheld HaLow builds | Future | Battery, 2.8% duty, co-location |

## Suggested phasing

Each step reuses the hardware from the one before, so nothing bought early is wasted.

1. **Bench Setup A at the gate.** One Heltec V4 on Meshtastic joined to the gate's Wi-Fi, Mosquitto on the gate, one RAK4631 EUD. Measure antenna co-location against the HaLow radio and try the iOS app over TCP (C1).
2. **Add a second gateway on a Mesh Point.** Check MQTT duplicates and how much LoRa airtime the downlink uses.
3. **Add Setup B if a command-post view is wanted**, only after patching MESH-API (authentication, CSRF and secret handling, plus the Twilio and webhook fixes if those features are enabled).
4. **Pilot Setup D.** Fix the LoRa channel plan first, then flash a second Heltec V4 as an RNode (firmware 1.86 or later) on the gate and pair one Android phone running Sideband.
5. **Choose F1 or F2 when building handheld HaLow points**, based on what the Setup D pilot showed.

Setup E only makes sense if the team moves off iOS and TAK.

## Open questions

- [ ] Does an 802.11s mesh actually form on EU HaLow channels with our GW16167 boards? Every setup depends on it.
- [ ] How many simultaneous TCP clients does one Meshtastic node accept, and does the iOS app hold a TCP session reliably? (A, C1)
- [ ] How do several MQTT gateways on one channel handle duplicates and loops? (A)
- [ ] Is there a maintained Meshtastic-to-CoT bridge that works with iTAK and OpenTAKServer? (C2)
- [ ] Can a Meshtastic channel and an RNode channel share 869.40–869.65 MHz, or must Reticulum move to 868.0–868.6 MHz? (D, F2)
- [ ] How much receive desense does a LoRa antenna suffer next to the HaLow antenna on one Pi? (all)
- [ ] Does Reticulum's AutoInterface work across OpenMANET's batman-adv bridge, and how much HaLow airtime do announces use? (D, E, F2)
- [ ] Do a Heltec V4 and a RAK4631 interoperate reliably on RNode firmware 1.86? (D, E)
- [ ] How fast does Reticulum fall back to LoRa when a handheld leaves HaLow range? (F2)

## Sources

Opened for these notes:

- [markqvist/RNode\_Firmware](https://github.com/markqvist/RNode_Firmware): supported boards, including Heltec V4 and RAK4631
- [liberatedsystems/RNode\_Firmware\_CE](https://github.com/liberatedsystems/RNode_Firmware_CE): Community Edition boards and status
- [ReticulumNet NL: Heltec V4 setup](https://www.reticulumnet.nl/en/heltec-v4-setup/): RNode on Wi-Fi with `rnsd`, EU settings
- [RTNode-HeltecV4](https://github.com/jrl290/RTNode-HeltecV4): standalone transport firmware, V4.2/V4.3 front ends, 24-path limit
- [unsigned.io: RNode](https://unsigned.io/hardware/RNode.html) and [Carrier Switch](https://unsigned.io/articles/2025_12_28_Carrier_Switch.html)
- [OpenMANET networking docs](https://openmanet.github.io/docs/networking): flat IP mesh and the `br-ahwlan` bridge
