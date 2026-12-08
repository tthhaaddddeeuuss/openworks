---
title: RNode
parent: Builds
nav_order: 4
---

# RNode
{: .no_toc }

Draft
{: .label .label-yellow }

Reticulum over cheap LoRa radios: an encrypted overlay that spans HaLow, 868 MHz LoRa and the internet, with a €20 Heltec v4 as the RNode.
{: .fs-6 .fw-300 }

These are research notes for adding Reticulum to an OpenMANET HaLow mesh (October 2026). Hardware, prices and radio rules are for Europe (EU 868 MHz). Nothing here has been tested on hardware yet; the build plan at the end is the test plan.

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
1. TOC
{:toc}
</details>

---

## Verdict

**Add Reticulum to OpenMANET as an encrypted overlay that spans HaLow, 868 MHz LoRa and the internet, but keep OpenMANET's IP services as the primary path and don't plan on iPhones as first-class Reticulum clients yet.** Reticulum (RNS 1.5.5, Sep 2026) is a userland network stack that routes by public-key identity instead of IP, so one message identity works over any medium. It slots in cleanly because OpenMANET's mesh is a single layer-2 broadcast domain, which Reticulum's `AutoInterface` discovers with zero configuration.

- **What we gain:** automatic failover from HaLow to LoRa, store-and-forward messaging (LXMF), signed senders, and a cheap long-range layer: a €20 Heltec v4 becomes an RNode.
- **What it costs:** about €250–300 of hardware for the full pilot, a Linux host per node (or a Python install on OpenWrt), and learning a new model of identities, announces and transport nodes.
- **Main risks:** no vetted iOS client; a single maintainer; app churn (MeshChatX ends 1 Jan 2027); 869 MHz LoRa is only about 3 kbit/s at a 10% duty cycle.
- **Next step:** Phase 1 bench test with two Heltec v4 RNodes, then the HaLow overlay (see [Build plan](#build-plan-and-next-steps)).

Data Slayer's videos are a useful proof point: the first local Reticulum tests in them ran over WiFi HaLow, with LoRa and Tailscale-tunnelled links between countries added later.

## Core concepts

Reticulum (RNS) is a complete network stack that addresses cryptographic identities instead of IP hosts, so the same address works over LoRa, HaLow, Ethernet or the internet. It runs in userland on anything with Python 3 and needs no kernel modules ([README](https://github.com/markqvist/Reticulum)). The current release is **RNS 1.5.5 (29 Sep 2026)**; 1.0.0 left beta in July 2025 and the API and wire format are declared stable ([changelog](https://github.com/markqvist/Reticulum/blob/master/Changelog.md)).

| Concept | What it is | Why it matters for us |
| --- | --- | --- |
| Identity | A 512-bit keyset: X25519 for key exchange plus Ed25519 for signatures | A node or user keeps the same identity when it moves from HaLow to LoRa |
| Destination | A 128-bit address hashed from an identity plus an app name and aspects | No DHCP, DNS or address plan; addresses never collide in practice |
| Announce | A signed broadcast saying "this destination is reachable via me" | Transport nodes learn next hops from announces; nobody holds the full map |
| Transport node | An instance with `enable_transport = yes` that forwards for others | Off by default; only a few well-placed nodes should forward |
| Link | A verified, encrypted session: 3 packets, 297 bytes to set up, about 0.44 bit/s to keep open | Cheap enough for LoRa; gives forward secrecy |
| Resource | Chunked, compressed, checksummed bulk transfer over a link | Files and images, from a few bytes to gigabytes |
| IFAC | Interface access code: a `network_name` and `passphrase` per interface | Lets us run a private network segment on a shared channel |

Encryption uses ephemeral X25519 ECDH keys, HKDF, AES-256-CBC with PKCS7 and HMAC-SHA256 (Fernet-style tokens without version or timestamp fields). Packets carry **no source address**, which gives initiator anonymity. Delivery proofs are signed, so they can't be forged ([README](https://github.com/markqvist/Reticulum)).

Routing is announce-driven. Each transport node keeps only a next-hop table and forwards toward the destination. Bandwidth for announces is capped at 2% of each interface by default, and nodes that announce too often are pushed down the queue ([interfaces chapter](https://reticulum.network/manual/interfaces.html)). Practical rule from the manual: announce at start-up and then every few hours; applications that announce more than hourly are probably wrong.

The protocol is defined by the Python reference implementation itself; there is no separate RFC or formal spec, and the maintainer has said there never will be ([README](https://github.com/markqvist/Reticulum)).

## Interfaces and transport media

Reticulum works over any half-duplex channel faster than 5 bit/s with a 500-byte MTU; links negotiate a larger MTU automatically where every hop supports it (since 0.9.x). The usable range today is roughly 150 bit/s to 1 Gbit/s on modest hardware ([README](https://github.com/markqvist/Reticulum)).

| Interface | Carrier | Use in our build |
| --- | --- | --- |
| `AutoInterface` | Any Ethernet or WiFi segment; IPv6 link-local multicast discovery, UDP data on ports 29716 and 42671 | **Primary candidate over the HaLow mesh** and the 2.4 GHz client AP. No DHCP or routing needed |
| `BackboneInterface` | TCP over IPv4/IPv6, kernel-event I/O, Linux and Android only | Gate-to-gate links, Tailscale/WireGuard backhaul, links to public entrypoints |
| `TCPServerInterface` / `TCPClientInterface` | TCP; also KISS over TCP for soundmodems | macOS/iOS-side clients, or where Backbone isn't available |
| `UDPInterface` | UDP unicast or broadcast | Fallback if multicast is filtered; the manual prefers AutoInterface on WiFi |
| `I2PInterface` | I2P overlay | Globally reachable node without a public IP; not needed off-grid |
| `RNodeInterface` | LoRa via an RNode over USB, BLE, WiFi or Ethernet | **868 MHz long-range layer** alongside HaLow |
| `RNodeMultiInterface` | RNodes with several transceivers, e.g. sub-GHz plus 2.4 GHz | Optional for OpenCom XL-class hardware |
| `SerialInterface`, `KISSInterface`, `AX25KISSInterface` | Serial lines, packet TNCs, ham modems | Ham or wired links; AX.25 only when licence rules need it |
| `PipeInterface` | Any program over stdin/stdout | Glue for custom carriers (ICMP, DNS and HTTP tunnels exist) |
| `WeaveInterface` | Weave devices (added in 1.0.1) | Not evaluated yet |

Source: [Configuring Interfaces](https://reticulum.network/manual/interfaces.html), [Programs Using Reticulum](https://reticulum.network/manual/software.html).

**Interface modes** decide how announces and path requests flow. They matter only on transport nodes.

| Mode | Behaviour | Where we'd use it |
| --- | --- | --- |
| `full` (default) | All discovery, meshing and transport | HaLow mesh interface on each node |
| `gateway` | Also resolves unknown paths for clients on this interface | Client-facing AP interface on the Mesh Gate |
| `access_point` | Doesn't broadcast announces; short path expiry; resolves paths for clients | LoRa interface serving handhelds that come and go |
| `roaming` | Marks a physically mobile interface; paths expire faster | LoRa on a vehicle or backpack node |
| `boundary` | Faces a very different segment, such as the internet backbone | Tailscale or public-entrypoint link from the gate |
| `internal` | Announces from `boundary` don't flow in; paths still resolve on request (since 1.3.7) | Keep internet announce noise off LoRa |

Other knobs that matter for EU LoRa:

- `airtime_limit_short` and `airtime_limit_long` on `RNodeInterface` cap airtime in percent over about 15 s and a rolling 60 min. This is how we enforce a duty cycle.
- `announce_cap` (2% default) limits upkeep traffic per interface.
- `network_name` plus `passphrase` (IFAC) authenticates every packet on a segment.
- **Interface discovery** (since 1.1.0) lets nodes publish signed, proof-of-work-stamped interface details, optionally encrypted to a `network_identity`, so peers can auto-connect. `bootstrap_only` drops a slow bootstrap link once better local links appear.
- Ingress and egress controls for announces and path requests (1.2.5, 1.5.x) protect transport nodes from spam and broken apps.

## Software ecosystem

The stack is RNS for networking, LXMF for store-and-forward messaging and LXST for real-time voice; every app below interoperates over LXMF. The weak spot for us is Apple mobile: no official or community-vetted iOS client exists, so iPhones and iPads join through TCP to a node.

### Protocols and built-in tools

- **LXMF**: encrypted, delay-tolerant messaging with forward secrecy. Messages can also travel as QR codes or `lxm://` links. **Propagation nodes** (`lxmd`, or Nomad Network) store messages for offline recipients ([LXMF](https://github.com/markqvist/lxmf)).
- **LXST**: real-time audio over Reticulum. Includes `rnphone` for command-line calls and hardware phones ([LXST](https://github.com/markqvist/lxst)).
- **Bundled utilities** in `pip install rns`: `rnsd` (daemon), `rnstatus`, `rnpath`, `rnprobe`, `rncp` (file copy), `rnx` (remote command), `rnid` (identities, signing), `rnsh` (remote shell, bundled since 1.2.0), `rngit` (Git hosting over Reticulum, since 1.2.0) and `rnodeconf` (RNode flasher) ([README](https://github.com/markqvist/Reticulum)).

### End-user applications

| App | Platforms | Status (Oct 2026) | Notes for us |
| --- | --- | --- | --- |
| [Sideband](https://github.com/markqvist/Sideband) | Android, Linux, macOS, Windows, Raspberry Pi | v1.9.6; by the RNS author; CC BY-NC-SA 4.0 | Messaging, voice calls, PTT, telemetry, offline maps, plugins, built-in RNode flasher. Unsigned macOS DMG; never on app stores |
| [MeshChatX](https://meshchatx.com/) | Windows, macOS, Linux, Android, Docker, Python | v4.10.7; **end of life 1 Jan 2027** after a final v5.0.0 in Dec 2026 | All-in-one: messaging, calls, NomadNet browser, maps, interface discovery. Made fork-ready at EOL |
| [Nomad Network](https://github.com/markqvist/nomadnet) | Terminal (any Python host) | Maintained by the RNS author | Messaging, page server, file sharing, propagation node, RRC client. Good fit for a headless Pi |
| [Columba](https://github.com/torlando-tech/columba/) | Android | Listed in the manual | Native Material 3 LXMF app with LXST calls and a NomadNet browser |
| [Partyline](https://github.com/RFnexus/partyline) | Desktop | Listed | Mumble-style group voice; needs more than 6 kbit/s, so HaLow yes, LoRa no |
| [Reticulum Relay Chat](https://rrc.kc1awv.net/) | NomadNet, MeshChatX, web, GUI | Listed | IRC-style rooms, no history |
| [RetiBBS](https://github.com/kc1awv/RetiBBS) | Python | Listed | Bulletin board for a camp or club |
| [LXMFy](https://lxmfy.quad4.io/) | Python | Listed | Bot framework; Home Assistant and LLM bots exist |

Every app in this table is listed in the manual's [Programs Using Reticulum](https://reticulum.network/manual/software.html) chapter.

### iPhone and iPad

The manual lists no iOS client. Several independent ones exist; none is on the README's recognized list, so treat them as experimental.

| iOS client | How you get it | Notes |
| --- | --- | --- |
| [Retichat](https://apps.apple.com/us/app/retichat/id6762225314) | App Store (iPhone, iPad) | Rust stack. On iOS it supports TCP only; AutoInterface needs a multicast entitlement the app lacks ([repo](https://github.com/jrl290/Retichat-ios)). Early reviews report unreliable receive |
| [Columba-iOS](https://github.com/torlando-tech/Columba-iOS) | Build from source | Port of the manual-listed Android app; ships embedded Python RNS/LXMF; TCP, local WiFi, BLE and LoRa |
| [RetiOS](https://github.com/SullivanPrell/RetiOS) | Build with Xcode 26 | Swift ports of RNS, LXMF, LXST and NomadNet; iOS/iPadOS 17+, macOS 14+ |
| [reticulum-mobile-app](https://github.com/thatSFguy/reticulum-mobile-app) | Sideload (AltStore); free-ID builds expire after 7 days | Kotlin Multiplatform; not on the App Store |

On the Mac, Sideband and MeshChatX both run natively, and `pip install rns` gives the full toolset.

### Implementations

- **Reference:** Python RNS. The README says it *is* the specification. Development now happens over Reticulum itself; GitHub is a mirror, and releases are signed by identity `bc7291552be7a58f361522990465165c` and verifiable with `rnid` or `rngit release` ([changelog](https://github.com/markqvist/Reticulum/blob/master/Changelog.md)).
- **Recognized community implementations:** [microReticulum](https://github.com/attermann/microReticulum/) (C++ for 32-bit MCUs; basis of transport-node firmwares) and [Reticulum-Go](https://reticulum-go.quad4.io/) ([README](https://github.com/markqvist/Reticulum)).
- **Everything else** (several Rust, Swift and Kotlin stacks) is unvetted. The maintainer warns that many recent implementations are largely LLM-generated, some incompatible or harmful to shared networks, and gives an evaluation checklist in [Brandolini's Reference](https://reticulum.network/manual/brandolinis.html). Our rule: reference Python RNS on every node; anything else only on test identities.

## Hardware

For our build, Reticulum needs no new radio for the HaLow side: it runs as software on the existing Pi 4 nodes. LoRa reach comes from an **RNode**, which is not one product but open firmware that turns a cheap LoRa dev board into a raw-LoRa modem for Reticulum (it does not use LoRaWAN) ([hardware chapter](https://reticulum.network/manual/hardware.html)).

### Boards supported by `rnodeconf --autoinstall`

| Board | Radio | MCU | Fit for us |
| --- | --- | --- | --- |
| Heltec LoRa32 v4 | SX1262 (with PA/FEM) | ESP32-S3 | **Cheapest good start**, about €20 for the 868 MHz version ([ReticulumNet NL](https://www.reticulumnet.nl/en/heltec-v4-setup/)); WiFi lets it attach to `rnsd` over TCP |
| Heltec LoRa32 v3 / v2 | SX1262 / SX1276 | ESP32-S3 / ESP32 | Fine; v3 has no PSRAM, which matters for standalone transport firmware |
| Heltec T114 | SX1262 | nRF52 | Low power for solar or handheld |
| LilyGO T-Beam Supreme | SX1262 | ESP32-S3 | GPS, 18650 holder; about €70–100 at French retailer [Passion Radio](https://www.passion-radio.com/tracker/lora-gps-898.html) |
| LilyGO T-Beam (classic) | SX1262/1276 | ESP32 | Older but common |
| LilyGO T3S3 | SX1262/1276 | ESP32-S3 | Compact; also 2.4 GHz SX1280 variants |
| LilyGO LoRa32 v1.0–v2.1 | SX1276 | ESP32 | Legacy, cheap |
| LilyGO T-Deck | SX1262 | ESP32-S3 | Has keyboard and screen, but still an RNode for a host |
| LilyGO T-Echo | SX1262 | nRF52 | E-paper, low power |
| RAK4631-based (WisBlock) | SX1262 | nRF52 | Modular, low power; EU starter kits around €46 ([openelab](https://openelab.io/collections/brands-rak-wirelss)) |
| openCom XL | SX1262 + SX1280 | nRF52 | Dual-band ready-made unit (see DIY vs ready-made) |
| Unsigned RNode v2.x | SX1276 | ESP32 | Original handheld by the RNS author; shop currently closed |

Source: [Communications Hardware](https://reticulum.network/manual/hardware.html). High-power PA/LNA boards are supported since RNS 1.0.2.

### Firmware options

| Firmware | What it does | Status |
| --- | --- | --- |
| [RNode\_Firmware](https://github.com/markqvist/RNode_Firmware) (official) | Modem for a host running `rnsd`, over USB, BLE, WiFi or Ethernet | Reference; bug and security fixes only ([community wiki](https://reticulum.miraheze.org/wiki/RNode)) |
| deuxyeux/RNode\_Firmware | Fork adding boards, wired Ethernet, OTA updates, on-screen menu | Active community fork (per wiki) |
| [RNode\_Firmware\_CE](https://github.com/liberatedsystems/RNode_Firmware_CE) | Liberated Embedded Systems fork; more boards | Less active (per wiki) |
| [microReticulum\_Firmware](https://github.com/attermann/microReticulum/) | RNode that is itself a **standalone transport node**, no host computer | Built on the recognized C++ implementation |
| [RTNode-HeltecV4](https://github.com/jrl290/RTNode-HeltecV4) | Standalone transport node bridging LoRa to a TCP backbone over WiFi | Used in Data Slayer's drone relay; README says it was mostly AI-assisted, so test before trusting |

Flashing: `rnodeconf --autoinstall` (bundled with RNS), browser flashers from [RNS Moscow](https://flasher.rns.moscow/) and [Aetherlab](https://flasher.aetherlab.org/), or the offline flashers inside Sideband and MeshChatX ([software chapter](https://reticulum.network/manual/software.html)).

### EU 868 MHz rules (ETSI EN 300 220 sub-bands)

| Sub-band | Max power | Duty cycle | Use |
| --- | --- | --- | --- |
| 865.0–868.0 MHz (L) | 25 mW ERP | 1% | Low-power links |
| 868.0–868.6 MHz (M) | 25 mW ERP | 1% | Crowded by LoRaWAN |
| 868.7–869.2 MHz (N) | 25 mW ERP | 0.1% | Avoid |
| **869.4–869.65 MHz (P)** | **500 mW ERP** | **10%** | **Best band for an RNode backbone** |
| 869.7–870.0 MHz (Q) | 25 mW ERP | 1% | Low-power links |

Source: [The Things Network, EU868](https://www.thethingsnetwork.org/docs/lorawan/regional-parameters/eu868/). France applies the same harmonised short-range-device rules; confirm the current ARCEP text before going above 25 mW.

Practical settings:

- Every RNode on a channel must share **frequency, bandwidth, spreading factor and coding rate** exactly, or they can't hear each other.
- Dutch and Scottish Reticulum groups use about **869.463 MHz, 125 kHz, SF8, CR5**, which gives roughly **3.1 kbit/s** ([ReticulumNet NL](https://www.reticulumnet.nl/en/heltec-v4-setup/), [ScotMesh firmware notes](https://github.com/A13xB0/microReticulum_Firmware/releases)). Matching a neighbouring community makes interop easier; check [rmap.world](https://rmap.world/) for nodes in our area.
- Set `airtime_limit_long = 9` (percent per rolling 60 min) on the RNode interface to stay under the 10% duty cycle with margin.
- Keep ERP at or below 500 mW: subtract antenna gain and cable loss from the board's TX power, especially on 1 W boards.

## Node roles and topologies

A Reticulum network needs only a few transport nodes: stationary, well-connected and always on. The manual warns that making every node a transport node usually degrades the network ([Building Networks](https://reticulum.network/manual/networks.html)).

| Role | What it does | Typical hardware | `enable_transport` |
| --- | --- | --- | --- |
| Instance (client) | Creates destinations, sends and receives; reachable by anyone | Phone, laptop, sensor | no |
| Transport node | Forwards packets, rebroadcasts announces, answers path requests, caches public keys | Pi or server that stays up | yes |
| Gateway / bridge | Transport node joining two media, e.g. LoRa to WiFi or LAN to internet | Pi with an RNode plus Ethernet/WiFi | yes |
| Propagation node | Stores LXMF messages for offline recipients and syncs with peer propagation nodes | `lxmd` or Nomad Network on a Pi | usually yes |
| Standalone MCU transport | LoRa relay with no host computer | Heltec v4 or T-Beam running microReticulum firmware | built in |
| Boundary node | Links our segment to the wider Reticulum backbone, filtering what flows in | Gate with Backbone/TCP link in `boundary` mode | yes |

Patterns worth copying:

- **Fast backbone, slow coverage.** The manual's recommended design: high-capacity WiFi or microwave links for the backbone and LoRa RNodes for wide client coverage ([hardware chapter](https://reticulum.network/manual/hardware.html)). In our build, HaLow is the backbone and 868 MHz LoRa is the coverage layer.
- **Overlay on an existing IP mesh.** Any bridged Ethernet or WiFi segment works with `AutoInterface`, with no DHCP or DNS needed ([hardware chapter](https://reticulum.network/manual/hardware.html)).
- **Internet tunnel between islands.** Data Slayer linked meshes in Florida and Venezuela, about 4,000 km apart, by carrying Reticulum over Tailscale. His first local tests ran over **WiFi HaLow** through concrete walls, before he moved to LoRa for neighbourhood range; Heltec LoRa nodes held stable pings past 4.8 km with line of sight ([Notebookcheck, Apr 2026](https://www.notebookcheck.org/YouTuber-construye-una-Internet-global-privada-con-placas-de-radio-de-20-dolares-y-Reticulum.1272913.0.html); [video](https://www.youtube.com/watch?v=6ibr7gm8uVA)).
- **Temporary high relay.** In a later video one message crossed LTE, a cloud TCP node, Starlink, a Linux bridge and 915 MHz LoRa. When the ground path failed at about 4 km, a Heltec V4 running RTNode firmware was lifted on a drone above the tree canopy and the path recovered ([summary, Aug 2026](https://yage.ai/share/reticulum-drone-offline-network-en-20260811.html); [video](https://www.youtube.com/watch?v=V3kZwsysuqQ)). A mast, kite or balloon does the same job.
- **Bootstrap, then go local.** An interface marked `bootstrap_only` is dropped automatically once enough discovered local interfaces are connected ([interfaces chapter](https://reticulum.network/manual/interfaces.html)).

## DIY vs ready-to-buy

DIY wins for us: a flashed Heltec v4 is a full RNode for about €20 plus an antenna, and flashing takes minutes with `rnodeconf` or a browser flasher. Ready-made units mostly buy you a case, a battery and support; the RNS author's own shop is closed.

| Option | Type | Approx. cost per node | Effort | Good for | Watch out |
| --- | --- | --- | --- | --- | --- |
| Heltec LoRa32 v4, 868 MHz | DIY board | \~€20 board + €15–40 antenna + case ([ReticulumNet NL](https://www.reticulumnet.nl/en/heltec-v4-setup/)) | Flash and configure; 3D-print or buy a case | Fixed node on each Pi, bench tests, WiFi-attached RNode | Bare board; set TX power for EU ERP |
| LilyGO T-Beam Supreme, 868 MHz | DIY board, near-complete | \~€70–100 ([Passion Radio](https://www.passion-radio.com/tracker/lora-gps-898.html)) | Flash; add 18650 cell and case | Handheld or vehicle node with GPS | Unprotected flat-top 18650 only |
| RAK4631 WisBlock kit | DIY modular | \~€46 EU kit ([openelab](https://openelab.io/collections/brands-rak-wirelss)) | Assemble modules, flash | Solar or low-power relay | Standalone transport firmware on nRF52 needs external storage ([microReticulum](https://github.com/Reticulum-Community/microReticulum)) |
| Retail Meshtastic device on a supported board (WisMesh, T-Beam-based) | Ready-made, reflashed | Varies | Reflash to RNode firmware | Quick rugged handheld | Check the board is on the supported list first |
| [openCom XL](https://store.liberatedsystems.co.uk/product/opencom-xl/) (Liberated Embedded Systems, UK) | Ready-made RNode | £167–188 (about €195–220) | None | Polished dual-band handheld (sub-GHz plus 2.4 GHz LoRa) | UK shipping; includes a donation to the RNS author |
| [Simply Equipped RNode](https://www.simplyequipped.com/products/rnode) (US) | Ready-made RNode | $135, 868 MHz option | None | BLE handheld for Sideband | SX1276, 17 dBm max; import VAT and shipping |
| Unsigned handheld RNode | Ready-made by the RNS author | n/a | None | — | [Shop closed](https://unsigned.io/shop/) at time of writing |
| "Prebuilt" premium resellers | Ready-made | Up to $1,099 for a LoRa32 v2.1 | None | Nothing we need | The same board costs about €25; avoid ([example](https://buildwithparallel.com/products/reticulum-rnode-prebuilt)) |

Recommended picks for us:

1. **Two or three Heltec v4 (868 MHz)**, one per OpenMANET node, connected to the Pi by USB or to `rnsd` over WiFi. Total about €100–150 with antennas.
2. **One T-Beam Supreme** as a GPS-equipped handheld or vehicle node, paired by BLE to an Android phone running Sideband or Columba, or carried as a roaming relay.
3. Optional **openCom XL** later, if we want a finished handheld or to test 2.4 GHz LoRa.

iPhones can't drive an RNode with a vetted app today, so on our Apple devices LoRa reach comes through a Pi node, not a radio in the pocket.

## Comparison with Meshtastic, MeshCore and plain IP

Reticulum is the only one of the four that spans every medium we have (HaLow, LoRa, Ethernet, internet) with one addressing and encryption model; its costs are a steeper learning curve and weak iPhone support. Meshtastic and MeshCore are LoRa-first systems with polished phone apps; plain IP over OpenMANET is the fastest but only exists where HaLow reaches.

| Aspect | Reticulum | Meshtastic | MeshCore | Plain IP over OpenMANET |
| --- | --- | --- | --- | --- |
| Media | Any: LoRa, HaLow/WiFi, Ethernet, serial, packet radio, internet, I2P | LoRa (plus MQTT/IP bridging) | LoRa | HaLow 802.11ah plus local WiFi/Ethernet |
| Routing | Announce-learned next hops via a few transport nodes; multi-medium | Managed flooding with a hop limit | Flood to discover, then direct routed paths via repeaters | 802.11s plus BATMAN-V at layer 2, one flat /16 |
| Addressing | 128-bit hash of a public key; no source address on packets | Node number | Public-key based | IPv4 `10.41.0.0/16`, mDNS names |
| Encryption | End-to-end by default, forward secrecy, signed delivery proofs | Channel PSK; PKI direct messages since firmware 2.5 | End-to-end for direct messages | Mesh SAE/WPA3; apps bring their own TLS |
| Throughput | \~150 bit/s to 1 Gbit/s, set by the medium | A few kbit/s at best | A few kbit/s at best | Highest; a few hundred kbit/s expected on EU HaLow (planning estimate) |
| Files, voice | Yes: Resources for files, LXST voice where bandwidth allows | Short text only | Short text only | Anything IP: TAK, Matrix, Mumble, video locally |
| Store and forward | LXMF propagation nodes | Limited (store-and-forward module) | Room servers | App-level (Matrix, XMPP) |
| iPhone/iPad | Unofficial apps only; TCP to a node | Official iOS app | iOS companion app | Native: Safari, iTAK, any IP app |
| MCU-only nodes | Yes, via microReticulum firmware | Yes, the norm | Yes, the norm | No; needs a Linux host |
| Ecosystem maturity | 10 years old; 1.0 since Jul 2025; single maintainer | Largest community | Growing fast | Young project |
| Fit in our stack | Unifying overlay across HaLow + LoRa + internet | Bridged today via MESH-API | Bridged today via MESH-API | The base network |

Sources: Reticulum figures from the [README](https://github.com/markqvist/Reticulum) and [manual](https://reticulum.network/manual/networks.html); OpenMANET from its [networking docs](https://openmanet.github.io/docs/networking); Meshtastic PKI note from a separate MESH-API review. Meshtastic and MeshCore rows are general characteristics, not re-verified for this page.

The three LoRa systems are mutually incompatible on air. An RNode, a Meshtastic node and a MeshCore repeater can share hardware models but not a channel, so pick separate frequencies within 869.4–869.65 MHz or other sub-bands.

## Fit with our OpenMANET project

Reticulum fits as an **overlay on top of OpenMANET, not a replacement**: run `rnsd` with transport enabled on each OpenMANET node, let `AutoInterface` carry it across the HaLow mesh, and hang an 868 MHz RNode off each node for long-range fallback. OpenMANET makes this unusually easy because the whole mesh is **one layer-2 broadcast domain**: each node bridges `bat0`, Ethernet and its local AP into `br-ahwlan` ([OpenMANET networking](https://openmanet.github.io/docs/networking)). Reticulum's own IPv6 link-local discovery therefore reaches every node and every client, with no routing to configure.

![Target architecture: two OpenMANET nodes with a Reticulum overlay across HaLow, 868 MHz LoRa and an internet tunnel]({{ '/assets/images/rnode/architecture.svg' | relative_url }})

Both nodes run `rnsd` as transport nodes; the same LXMF identity is reachable over the HaLow link, the LoRa link or the gate's Tailscale tunnel, and Reticulum switches paths without reconfiguration.

### What each piece does

| Our need | Reticulum answer | Notes |
| --- | --- | --- |
| Messaging that survives a dead HaLow link | Same LXMF identity reachable over HaLow **or** LoRa; the stack picks whichever path is up | The main reason to add Reticulum |
| Reach beyond HaLow range | RNode on 869.4–869.65 MHz per node; a standalone microReticulum relay on a high point | \~3 kbit/s; text, telemetry, small files |
| Messages to people who are offline | `lxmd` propagation node on the Mesh Gate | Pairs well with the gate being the always-on box |
| Authenticated senders | Every LXMF message is signed by the sender's identity | Fixes the sender-spoofing problem found in MESH-API, for Reticulum users |
| Remote site link | Backbone interface from the gate over Tailscale or WireGuard, in `boundary` mode | Mirrors Data Slayer's Florida–Venezuela link |
| Voice | LXST calls and Partyline group voice over HaLow | Not over LoRa; Partyline needs >6 kbit/s |
| Remote admin | `rnsh` over Reticulum, even via LoRa in line mode | Keep RNS current: `rnsh` had a critical fix in 1.3.9 |

### Where to run `rnsd`

1. **On the OpenMANET Pi itself (OpenWrt).** The manual's OpenWrt recipe is `opkg install python3 python3-pip python3-cryptography python3-pyserial`, then `pip install rns`; it was verified only on OpenWrt 21.02, and needs overlay space, RAM, a firewall opening and a hand-written init script. Native packages with `uci` integration are in progress in [feed-reticulum](https://github.com/gretel/feed-reticulum) ([manual](https://reticulum.network/manual/gettingstartedfast.html)). The Pi 4 has the RAM; whether OpenMANET's feeds carry `python3-cryptography` is an open question.
2. **On a companion Linux box plugged into the node** (Pi Zero 2 W, old laptop). Because `br-ahwlan` bridges Ethernet and the AP, a box on the node's LAN port is on the same broadcast domain as the whole mesh. This keeps OpenMANET's image untouched and is the safer first step.
3. **Reticulum-Go** builds as a single static binary (`CGO_ENABLED=0`) and is on the README's recognized list ([pkg.go.dev](https://pkg.go.dev/git.quad4.io/Networks/Reticulum-Go)). It could run on OpenWrt without Python, but it's younger than the reference; evaluate later.

### Config sketch (per node)

```ini
[reticulum]
  enable_transport = yes
  share_instance = yes

[interfaces]
  # HaLow mesh + local AP: one broadcast domain
  [[OpenMANET mesh]]
    type = AutoInterface
    enabled = yes
    devices = br-ahwlan
    group_id = openmanet-fr
    network_name = <private segment name>
    passphrase = <long random secret>

  # 868 MHz LoRa coverage layer
  [[LoRa 869]]
    type = RNodeInterface
    enabled = yes
    port = /dev/ttyACM0          # or tcp://<heltec-ip>
    frequency = 869463000
    bandwidth = 125000
    spreadingfactor = 8
    codingrate = 5
    txpower = 14                 # set for <=500 mW ERP incl. antenna gain
    airtime_limit_long = 9
    mode = access_point
    network_name = <lora segment name>
    passphrase = <long random secret>

  # iPhone/iPad clients connect here over TCP
  [[Apple clients]]
    type = BackboneInterface
    enabled = yes
    mode = gateway
    device = br-ahwlan
    port = 4242
```

On the **Mesh Gate only**, add a `BackboneInterface` to a remote node over Tailscale with `mode = boundary`, and run `lxmd` as a propagation node. Values in angle brackets are placeholders; channel parameters follow the EU table in Hardware. Interface options are from the [interfaces chapter](https://reticulum.network/manual/interfaces.html).

Things to verify on our hardware:

- `ip a` on `br-ahwlan` shows an `fe80::` address; AutoInterface needs link-local IPv6.
- The OpenWrt firewall lets UDP 29716 and 42671 through on the mesh zone, and TCP 4242 for Apple clients.
- BATMAN-V's multicast optimisations pass IPv6 link-local multicast between nodes; OpenMANET says multicast works across hops, but test with `rnstatus` on two nodes.
- Reticulum's discovery and announce traffic stays small on EU HaLow (announce cap is 2% per interface by default).

### Apple devices

- **Mac**: join a node's AP, install Sideband or MeshChatX plus `pip install rns`, and the default AutoInterface finds the mesh. Nothing else to configure.
- **iPhone and iPad**: no vetted app. Retichat from the App Store connects over TCP only, so point it at `manet01.local:4242` (the `Apple clients` interface above). Columba-iOS and RetiOS can be built in Xcode on the Mac and sideloaded for testing. Use throwaway identities until one proves reliable.
- **Fallback**: an Android phone with Sideband or Columba plus a BLE-paired RNode is the most mature mobile setup today.

### Relation to MESH-API

MESH-API bridges Meshtastic and MeshCore but has no Reticulum support (per a separate review). The two can coexist on one node: different radios, different channels. If we want MESH-API-style bots on Reticulum, [LXMFy](https://lxmfy.quad4.io/) already has Home Assistant and LLM bot examples, and LXMF's signed senders avoid the spoofing problem. A Meshtastic-to-LXMF bridge would be new work; do it only after MESH-API's security fixes land.

### License check

The Reticulum License is MIT-style plus two conditions: no use in systems built to purposefully harm people, and no use in AI or ML training datasets ([license](https://reticulum.network/manual/license.html)). A civil, SAR or community network is fine. If this project ever feeds a tactical or weapons-adjacent system, re-read the first condition.

## Security, limitations and project status

The cryptography is sound and patches ship fast, but the project rests on one maintainer, the app layer is churning, and metadata is not fully hidden. None of that blocks a pilot; it shapes how we deploy.

### Security model

- **Strong by default:** end-to-end encryption to every single destination, forward secrecy on links and (with ratchets) on packets, signed announces and delivery proofs, no source address on packets. IFAC adds a per-packet authentication code so outsiders can't inject on our segment ([Building Networks](https://reticulum.network/manual/networks.html)).
- **What still leaks:** destination hashes, announces, `PLAIN` traffic and some control packets are visible to anyone listening unless IFAC is on. TCP links over the internet reveal both IP addresses. A discoverable interface advertises that infrastructure exists, even when its details are encrypted ([interfaces chapter](https://reticulum.network/manual/interfaces.html), [Getting Started](https://reticulum.network/manual/gettingstartedfast.html)).
- **A malicious transport node** can drop traffic but can't read, alter or impersonate it; redundant transport nodes limit the damage ([Building Networks](https://reticulum.network/manual/networks.html)).
- **The README itself says** the software is relatively young and could still contain privacy- or security-breaking bugs; it doesn't cite an independent audit ([README](https://github.com/markqvist/Reticulum)).

### Recent security fixes (newest first)

| Release | Date | Fix |
| --- | --- | --- |
| RNS 1.3.9 | 19 Jul 2026 | Critical flaw in `rnsh`; details withheld until operators updated |
| RNS 1.1.9 | 22 Apr 2026 | BZ2 decompression bomb via Resource transfers or Buffer streams could OOM-kill the receiver |
| RNS 0.3.12 | 30 Sep 2022 | Serious flaw in link-establishment key exchange |

Source: [changelog](https://github.com/markqvist/Reticulum/blob/master/Changelog.md). Lesson: keep every node on a current release and verify wheels with `rnid` against the release identity.

### Limitations that affect us

- **LoRa is narrow:** about 3 kbit/s at SF8/125 kHz and 10% duty cycle in the 869 MHz band. Text, telemetry and small images only.
- **iOS is the weak platform:** no vetted client, and at least one App Store client lacks AutoInterface because iOS multicast needs a special entitlement.
- **Python on the node:** full transport needs a Linux host, or microReticulum firmware with storage limits on nRF52.
- **Convergence takes time** on slow segments, because paths are learned from announces that are deliberately rate-limited.
- **Apps are technical:** Sideband and NomadNet assume a user who understands identities and propagation nodes.

### Project status and governance

- **One maintainer, ten years.** Mark Qvist has developed RNS for about a decade with a small contributor group and no corporate or VC backing ([Brandolini's Reference](https://reticulum.network/manual/brandolinis.html)). The bus factor is one.
- **Off GitHub.** Since RNS 1.2.4 (May 2026) development and releases happen over Reticulum via `rngit`; GitHub is a mirror and may stop receiving releases, though PyPI continues ([changelog](https://github.com/markqvist/Reticulum/blob/master/Changelog.md)). The maintainer rejects the idea that this means he "stepped back".
- **Licence change:** MIT until RNS 0.9.4 (15 Apr 2025), Reticulum License since. The protocol itself was dedicated to the public domain in 2016, so independent implementations remain possible ([README](https://github.com/markqvist/Reticulum), [Brandolini's Reference](https://reticulum.network/manual/brandolinis.html)).
- **Ecosystem conflict.** The maintainer warns, in strong terms, about LLM-generated "implementations" and apps, some incompatible or harmful to shared networks, and publishes an evaluation checklist. Expect a heated community tone.
- **App churn.** MeshChatX ends development on 1 Jan 2027; Sideband's source is no longer updated on GitHub but builds still ship there and on PyPI ([MeshChatX roadmap](https://meshchatx.com/roadmap), [Sideband](https://github.com/markqvist/Sideband)).
- **Activity is high:** 34 releases between 13 April and 29 September 2026, with steady transport, discovery and RNode improvements ([changelog](https://github.com/markqvist/Reticulum/blob/master/Changelog.md)).

Mitigations for us: pin a known-good RNS version per node, keep a local cache of signed wheels, stick to the reference implementation and manual-listed apps, and keep OpenMANET IP services as the primary path so Reticulum is additive rather than critical.

## Build plan and next steps

Start with a LoRa-only bench test that doesn't touch the OpenMANET image, then layer Reticulum onto the mesh, then add Apple clients and field tests. Each phase ends with a go/no-go check. Hardware budget for the whole plan is roughly **€250–300**: three Heltec v4 (about €60), 868 MHz antennas (€60–90), one T-Beam Supreme (about €85) and optionally two Pi Zero 2 W companion boxes (about €40).

### Phase 0: desk prep

- [ ] `pip3 install rns lxmf` on the Mac; run `rnsd` and `rnstatus`
- [ ] Install Sideband (DMG) and/or MeshChatX on the Mac
- [ ] Order 3× Heltec LoRa32 v4 (868 MHz) and 868 MHz antennas
- [ ] Flash them with `rnodeconf --autoinstall`, then verify the firmware hash
- [ ] Generate the IFAC names and passphrases for the HaLow and LoRa segments; store them in the password manager

### Phase 1: LoRa bench test (no OpenMANET changes)

- [ ] Mac + RNode A and a Pi + RNode B on 869.463 MHz / 125 kHz / SF8 / CR5, `airtime_limit_long = 9`
- [ ] Exchange LXMF messages; run `rnprobe` and send a 50 kB file with `rncp`
- [ ] Record RSSI/SNR and effective bit rate from `rnstatus`
- [ ] **Go/no-go:** reliable two-way messaging and file transfer over LoRa

### Phase 2: overlay on the HaLow mesh

- [ ] Pick the host: companion box on each node's LAN port first; OpenWrt `pip` install later
- [ ] Confirm `fe80::` on `br-ahwlan`, open UDP 29716/42671 in the firewall
- [ ] Deploy the config sketch with `enable_transport = yes` on both nodes
- [ ] Check that `rnstatus` on each node lists the other over AutoInterface
- [ ] Message from the Mac on `manet01`'s AP to a device on `manet02`'s AP
- [ ] Unplug the HaLow radio on one node and time how long until messages flow over LoRa
- [ ] **Go/no-go:** automatic HaLow-to-LoRa failover with no reconfiguration

### Phase 3: Apple clients and services

- [ ] Add the `Apple clients` Backbone listener on TCP 4242
- [ ] Install Retichat on iPhone; connect to `manet01.local:4242`; test send and receive with a test identity
- [ ] Build Columba-iOS or RetiOS in Xcode and compare
- [ ] Run `lxmd` on the Mesh Gate as a propagation node; test delivery to an offline peer
- [ ] Try an LXST call and a Partyline room over HaLow
- [ ] **Go/no-go:** at least one iOS client receives reliably; otherwise iPhones stay on IP apps (Matrix/XMPP) and Reticulum is for Mac, Android and nodes

### Phase 4: field and backhaul

- [ ] LoRa range test along a known route; compare SF8 with SF10 at the same power
- [ ] Put a standalone microReticulum relay (Heltec v4) on a high point and re-test
- [ ] Link the Mesh Gate to a home node over Tailscale in `boundary` mode
- [ ] Decide on interface discovery: off, or encrypted to our `network_identity` only
- [ ] Check ERP and duty-cycle compliance against the current ARCEP rules

### Phase 5: integration

- [ ] Prototype an LXMFy bot (local Ollama) to replace MESH-API's AI responder for Reticulum users
- [ ] Decide whether a Meshtastic-to-LXMF bridge is worth building (after MESH-API's security fixes land)
- [ ] Write our own runbook from what worked, as a separate page

## Open questions

- [ ] Does the OpenMANET OpenWrt image (Pi 4, MM8108) offer `python3-cryptography` via `opkg`, and is there enough overlay space and RAM for `rnsd` plus `lxmd`?
- [ ] Do BATMAN-V multicast optimisations pass IPv6 link-local multicast so AutoInterface peers across hops?
- [ ] What exactly does the current ARCEP decision allow in 869.4–869.65 MHz (power, duty cycle, antenna)?
- [ ] Which Reticulum LoRa channel do communities near us use, if any? Check rmap.world.
- [ ] Which iOS client, if any, receives reliably? Does MeshChatX's Docker build serve a web UI usable from Safari?
- [ ] Who forks or replaces MeshChatX after 1 Jan 2027?
- [ ] How much EU HaLow airtime do Reticulum announces and AutoInterface discovery use in practice?
- [ ] What TX power setting on the Heltec v4 front end keeps us at or under 500 mW ERP with our antenna?
- [ ] Has Data Slayer published configs or a repo for his HaLow + Reticulum tests? Only the videos and press coverage were found.

## Changelog

| Date | Change |
| --- | --- |
| 2026-10-14 | First version: protocol, interfaces, software, hardware, DIY vs ready-made, comparison, OpenMANET fit, security, build plan |

## Sources

Opened and read for this version:

- [Reticulum README (GitHub mirror)](https://github.com/markqvist/Reticulum) and [Changelog](https://github.com/markqvist/Reticulum/blob/master/Changelog.md)
- Reticulum manual 1.5.5: [Getting Started Fast](https://reticulum.network/manual/gettingstartedfast.html), [Programs Using Reticulum](https://reticulum.network/manual/software.html), [Communications Hardware](https://reticulum.network/manual/hardware.html), [Configuring Interfaces](https://reticulum.network/manual/interfaces.html), [Building Networks](https://reticulum.network/manual/networks.html), [Reticulum License](https://reticulum.network/manual/license.html), [Brandolini's Reference](https://reticulum.network/manual/brandolinis.html)
- [Sideband (GitHub)](https://github.com/markqvist/Sideband)
- [MeshChatX](https://meshchatx.com/) and [MeshChatX roadmap](https://meshchatx.com/roadmap)
- [OpenMANET networking](https://openmanet.github.io/docs/networking)
- [unsigned.io shop](https://unsigned.io/shop/)
- Data Slayer coverage: [Notebookcheck, 14 Apr 2026](https://www.notebookcheck.org/YouTuber-construye-una-Internet-global-privada-con-placas-de-radio-de-20-dolares-y-Reticulum.1272913.0.html) and [drone relay summary, 11 Aug 2026](https://yage.ai/share/reticulum-drone-offline-network-en-20260811.html); videos: [global mesh](https://www.youtube.com/watch?v=6ibr7gm8uVA), [drone relay](https://www.youtube.com/watch?v=V3kZwsysuqQ)

From search results only (re-check before relying on them):

- iOS clients: [Retichat (App Store)](https://apps.apple.com/us/app/retichat/id6762225314), [Retichat-ios repo](https://github.com/jrl290/Retichat-ios), [Columba-iOS](https://github.com/torlando-tech/Columba-iOS), [RetiOS](https://github.com/SullivanPrell/RetiOS), [reticulum-mobile-app](https://github.com/thatSFguy/reticulum-mobile-app)
- Firmware: [RNode\_Firmware](https://github.com/markqvist/RNode_Firmware), [RNode\_Firmware\_CE](https://github.com/liberatedsystems/RNode_Firmware_CE), [microReticulum](https://github.com/attermann/microReticulum/), [RTNode-HeltecV4](https://github.com/jrl290/RTNode-HeltecV4), [ScotMesh microReticulum releases](https://github.com/A13xB0/microReticulum_Firmware/releases), [Reticulum Community Wiki: RNode](https://reticulum.miraheze.org/wiki/RNode)
- Implementations: [Reticulum-Go](https://pkg.go.dev/git.quad4.io/Networks/Reticulum-Go)
- Hardware and prices: [ReticulumNet NL Heltec v4 guide](https://www.reticulumnet.nl/en/heltec-v4-setup/), [openCom XL](https://store.liberatedsystems.co.uk/product/opencom-xl/), [Simply Equipped RNode](https://www.simplyequipped.com/products/rnode), [Passion Radio T-Beam](https://www.passion-radio.com/tracker/lora-gps-898.html), [openelab RAK](https://openelab.io/collections/brands-rak-wirelss), [Parallel prebuilt RNode](https://buildwithparallel.com/products/reticulum-rnode-prebuilt)
- Regulation: [The Things Network, EU868 parameters](https://www.thethingsnetwork.org/docs/lorawan/regional-parameters/eu868/)
