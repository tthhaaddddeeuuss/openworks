---
title: For Dummies
parent: Guides
nav_order: 1
---

# For Dummies
{: .no_toc }

OpenMANET from zero: every concept and acronym explained.
{: .fs-6 .fw-300 }

**Who this is for:** someone who has never configured a network, does not know what an IP address is, and wants to understand what OpenMANET is and how it works — completely, without being sent to ten other pages.

**How to read it:** top to bottom, once. Nothing here assumes you have read anything else on this site. Every term is defined the first time it appears, and there is a full glossary at the end. It is long on purpose: the alternative is a short page that only makes sense if you already knew the answer.

**On sourcing:** general networking and radio background (parts 1–3) is standard textbook material and is not individually cited. Every claim specific to OpenMANET — numbers, defaults, filenames, commands, limitations — comes from the project's own documentation and repositories and **is** cited, as `(src: gh-openmanet-docs @ path)` and similar. If a statement about OpenMANET has no citation, treat it as this guide's interpretation rather than as upstream fact.

---

## Part 0 — The one-paragraph version

OpenMANET is **free software you install on a small computer to turn it into a radio that makes its own internet.** You build two or more of them. They find each other over a long-range radio signal and automatically form a network. Phones, tablets and laptops connect to them over ordinary Wi-Fi or an Ethernet cable, and can then talk to each other — messages, maps, voice, video — with **no phone company, no internet provider, and no cables between the boxes**. If one of the boxes happens to have internet (a satellite dish, a phone tethered, a hotel's Wi-Fi), it can share it with everyone. If it doesn't, everything still works locally.

That is the whole idea. The rest of this page is why each piece is necessary.

---

## Part 1 — Networking from absolutely nothing

If you already know what NAT and DHCP are, skip to Part 2. If not, this part is the foundation and skipping it will make everything later feel arbitrary.

### 1.1 What a network actually is

A **network** is two or more devices that have agreed on a way to send each other chunks of data. That's it. The agreement is called a **protocol** — a set of rules both sides follow, like a language.

Data is sent in **packets**: small chunks, each wrapped in a label saying where it came from and where it's going, like an envelope with a from-address and a to-address. Big things (a photo, a voice call) are chopped into many packets, sent, and reassembled at the other end. If a packet goes missing, the receiver notices a gap and asks for it again — or, for live voice, just shrugs and carries on, because a re-sent sound arriving late is useless.

Two numbers describe how good a link is, and people constantly confuse them:

- **Bandwidth** (or throughput, or "speed") — how *much* data per second. Measured in **bits per second**: kbps (thousands), Mbps (millions), Gbps (billions). Note **bits**, not bytes: 8 bits = 1 byte, so a "100 Mbps" link moves about 12.5 megabytes per second.
- **Latency** (or "ping", or delay) — how *long* one packet takes to get there, measured in **milliseconds (ms)**. A satellite link can have huge bandwidth and still feel sluggish because every packet takes a long trip.

A third, less famous but critical one:

- **Packet loss** — the percentage of packets that never arrive. 1 % loss is barely noticeable for a file download (it just gets re-sent); 1 % loss makes a voice call sound chopped. **Jitter** is the variation in latency, and it damages voice even more than loss does.

### 1.2 Addresses: MAC and IP

Every device needs a name on the network. There are two layers of naming, and understanding why there are two unlocks most of what follows.

**MAC address** — a permanent serial number burned into each network chip, like `b8:27:eb:a8:a7:22`. Six pairs of hex digits. It identifies *this exact piece of hardware* and is used for talking to things on the *same local wire or radio*. Think of it as "the physical thing in this room".

**IP address** — a logical address assigned by the network, like `10.41.113.1`. Four numbers 0–255 separated by dots (this is IPv4; there's a newer IPv6 with longer addresses, which OpenMANET doesn't lean on). An IP address says *where you are in the network's structure*, not what hardware you are — so it can change when you move, the way a postal address changes when you move house while your name doesn't.

Why both? Because MAC addresses have no structure — there's no way to look at one and know which direction to send a packet. IP addresses are hierarchical, so routers can make decisions from them. MAC gets a packet across one hop; IP gets it across the world.

### 1.3 Subnets and the slash notation

A **subnet** is a group of IP addresses that are "local to each other" — they can talk directly without anything in between.

Written as `10.41.0.0/16`. The `/16` means **the first 16 bits of the address are fixed and identify the network; the rest identify the device.** An IPv4 address is 32 bits total (four 8-bit numbers), so:

- `/16` → first two numbers fixed. `10.41.x.x` — anything from `10.41.0.0` to `10.41.255.255`. About **65,000 addresses.**
- `/24` → first three numbers fixed. `10.41.0.x` — 256 addresses. This is the most common size for a home network.
- `/32` → all four fixed. Exactly one address, one specific device.

So when OpenMANET says "the mesh is `10.41.0.0/16`", it means **every node and every connected device anywhere on the mesh has an address starting `10.41.`** and they all consider each other local (src: gh-openmanet-docs @ docs/networking.md).

**Private address ranges.** Some addresses are reserved for internal use and never appear on the public internet: `10.x.x.x`, `172.16–31.x.x`, and `192.168.x.x`. Your home router almost certainly hands out `192.168.1.x`. OpenMANET uses `10.41.x.x` precisely because it is private, and because `192.168.x.x` would collide with nearly every home and hotel network you might plug into.

### 1.4 The boxes: switch, router, bridge, access point

These four words get used interchangeably by shops and interchangeably wrongly by people. They are different jobs:

- A **switch** connects devices on the *same* subnet. It looks at MAC addresses and forwards each packet out of the one port where that MAC lives. Dumb, fast, invisible.
- A **router** connects *different* subnets and decides which way to send packets between them. It looks at IP addresses. Your home "router" is really a router plus a switch plus an access point in one plastic box.
- A **bridge** glues two network segments together so they behave as **one** subnet — as if you had soldered the wires together. A bridge is not a router: it does not divide anything, it merges. **This word matters enormously for OpenMANET**, which bridges its radio, its Ethernet port and its Wi-Fi into one thing.
- An **access point (AP)** is the Wi-Fi part: it lets wireless devices join a wired network. When your laptop "connects to Wi-Fi", it is associating with an access point.

A fifth concept that will come up:

- **Broadcast domain** — the set of devices that will all hear a packet addressed to "everyone here". A switch or bridge passes broadcasts along; a router stops them. Many useful things (finding a printer, discovering a device, some chat and mapping apps) work by shouting to everyone and listening for an answer — so **whether two devices are in the same broadcast domain decides whether those features work at all.**

### 1.5 DHCP: how a device gets an address

You don't type an IP address into your phone. Instead:

1. The phone joins the network and shouts "does anyone give out addresses?" (a broadcast).
2. A **DHCP server** — usually running on the router — answers "yes, use `10.41.113.52`, for the next 12 hours, and by the way your gateway is `10.41.113.1` and your DNS server is this".
3. The phone uses it, and asks to renew before it expires.

**DHCP** = Dynamic Host Configuration Protocol. A single assignment is a **lease**, with a **lease time** after which the device must renew. A **DHCP pool** or **scope** is the range of addresses the server is allowed to hand out.

This is why "turn Wi-Fi off and on again" fixes so much: it forces a new DHCP request.

### 1.6 DNS: names instead of numbers

Humans don't remember `142.250.74.110`, so **DNS** (Domain Name System) translates names to addresses. Type `openmanet.net`, your device asks a DNS server, gets back an IP, and connects to that.

A related, much simpler, and very relevant mechanism: **mDNS** (multicast DNS), also called Bonjour or Avahi or just "`.local` names". There is **no server**. A device wanting to find `manet01` simply shouts the question to the local network, and the device called `manet01` answers directly. This works with no infrastructure at all — which is exactly what you want on a network that may have no servers. It only works **inside** the local broadcast domain, and only on devices that support it (Macs, iPhones, most Linux, modern Windows, most Androids).

OpenMANET uses mDNS so you can type `https://manet01.local` instead of remembering which node got which address. The project also tells you the limit: "`nslookup` typically will not resolve mDNS names" (src: gh-openmanet-docs @ docs/networking.md) — meaning the classic DNS troubleshooting tool is blind to it, so don't conclude mDNS is broken because `nslookup` fails.

### 1.7 NAT: why your devices hide behind one address

There are only about 4 billion IPv4 addresses and far more devices, so almost nothing has its own public address. Instead:

**NAT** (Network Address Translation) lets many devices share one public address. The router rewrites outgoing packets to say "from me", remembers who actually sent each one, and rewrites the replies back on the way in. Your laptop thinks it has an address; the internet only ever sees the router's.

The consequence that matters: **NAT works outward, not inward.** Your laptop can start a conversation with any server. **Nothing on the internet can start a conversation with your laptop**, because there is no address to aim at and the router has no entry in its table yet. This is incidentally a decent firewall, and a genuine obstacle when you *want* to be reachable.

**Double NAT** is when there are two NAT routers in a row — your router behind another router. Outbound still works. Inbound becomes twice as impossible, and some applications behave strangely. It is generally considered something to avoid.

**CGNAT** (Carrier-Grade NAT) is when your *internet provider* NATs you too, so even your "public" address is shared with other customers. Then inbound is impossible no matter what you configure on your own router. This is exactly what Starlink does on its ordinary plans, and we'll come back to it, because it shapes a whole OpenMANET feature.

### 1.8 Unicast, broadcast, multicast

Three ways to address a packet, and the third is the one OpenMANET depends on:

- **Unicast** — to one specific device. Almost all normal traffic.
- **Broadcast** — to *every* device in the broadcast domain. Used by DHCP requests, mDNS, device discovery. Cheap on a cable, expensive on a radio, because every node must transmit it onward.
- **Multicast** — to *everyone who has subscribed to a particular group*. The group is written as an IP address in a special range (e.g. `239.2.3.1`). A sender transmits once; everyone listening to that group receives it.

Multicast is how you send one voice stream to twenty radios without sending twenty copies, and how mapping software shares everyone's position with everyone at once. **OpenMANET's voice system and its mapping integration both run on multicast**, which is why so much of its design is about making sure multicast actually crosses the whole mesh.

### 1.9 Ports and protocols above IP

IP gets a packet to a machine. **Ports** get it to the right program on that machine — numbered 0–65535. Web servers conventionally listen on port 80 (plain) or 443 (encrypted); OpenMANET's management interface listens on 8080 and 8081, and its API on 8087 (src: gh-openmanet-docs @ docs/web-ui.md; gh-openmanetd @ README.md).

Two transports sit on top of IP:

- **TCP** — reliable. Guarantees everything arrives in order, re-sending what's lost. Used for web pages, files, SSH. The cost is waiting for re-sends.
- **UDP** — unreliable and fast. Fire and forget, no ordering, no re-sends. Used for live voice and video, where a late packet is worthless anyway, and for broadcast/multicast, which cannot be acknowledged by definition.

So: **voice and position reporting use UDP multicast; management interfaces use TCP.** That isn't arbitrary — it follows from what each one can tolerate.

### 1.10 Encryption, authentication, and the difference

- **Encryption** scrambles data so only the intended recipient can read it.
- **Authentication** proves who someone is.
- **End-to-end encryption** means only the two endpoints can read the content; every machine in between carries it blind.
- **Link encryption** (or hop-by-hop) means each individual radio link is encrypted, but each node **decrypts and re-encrypts** as it passes the data along. So every node in the path can read everything.

That distinction will matter later: OpenMANET's radio links are encrypted with **WPA3-SAE** (strong, modern Wi-Fi encryption), but that is **link** encryption. It protects you from someone listening to the airwaves. It does **not** protect you from a compromised node on the path. Anything needing end-to-end secrecy must add its own encryption on top (Signal, a VPN, Reticulum).

---

## Part 2 — What makes a mesh different

### 2.1 The normal internet is a tree with you at the bottom

Your phone talks to a cell tower. The tower talks to the carrier's network. That talks to the internet backbone. Every message, even to your neighbour, goes up this tree and back down. Remove the tower and nothing works — not even talking to someone standing next to you.

This is **infrastructure-dependent** communication. It is fantastically efficient and it has exactly one failure mode: the infrastructure.

### 2.2 Peer-to-peer and the mesh

A **mesh network** inverts it. Every node talks directly to the nodes it can reach, and relays for the others. There is no centre. Remove any node and the network finds another path.

Key vocabulary:

- A **node** is one participant — one of your boxes.
- A **hop** is one node-to-node transmission. If A reaches C only through B, then C is "two hops away".
- **Routing** is deciding which path a packet should take.
- **Self-forming** means nodes discover each other and build the network with no configuration.
- **Self-healing** means when a node disappears, the others re-route around it automatically.

The cost is real and worth stating plainly: **every hop costs bandwidth and adds latency.** A radio can either transmit or receive, not both, so a node relaying for others spends its airtime doing that instead of carrying your own traffic. Three hops does not mean a third of the speed, but it is in that neighbourhood.

### 2.3 MANET — what the acronym means

**MANET** = **Mobile Ad-hoc NETwork.** Taking it apart:

- **Mobile** — the nodes can move, and the network copes.
- **Ad-hoc** — formed on the spot, for the purpose, with no pre-existing infrastructure. (In Wi-Fi terminology "ad-hoc" also specifically means devices talking directly rather than through an access point.)
- **Network**.

So a MANET is a network of moving devices that organises itself. The military use the term constantly; the commercial radios that do it cost thousands of dollars each. OpenMANET's entire premise is doing it with a $70 single-board computer and a $100 radio card.

OpenMANET's own framing of who it's for: "search and rescue, disaster response, airsoft events, and any disconnected communications scenario" (src: gh-openmanet-firmware @ README.md).

### 2.4 Why Wi-Fi mesh isn't just "Wi-Fi with more boxes"

Ordinary Wi-Fi has exactly two roles: **access point** (the base) and **station** (your laptop). Stations talk to the AP, never to each other. That is useless for a mesh.

So there is a separate Wi-Fi mode, **802.11s**, in which nodes are "mesh points" that talk directly to each other as peers and forward each other's frames. `802.11s` is an amendment to the Wi-Fi standard — the numbers after the dot are just chapter names: `802.11n`, `802.11ac`, `802.11ax` are the fast home Wi-Fi generations; `802.11s` is meshing; `802.11ah` is the long-range low-power one we'll meet in Part 3.

802.11s handles *forming* the mesh at the radio level. It is not very good at *deciding routes* across many hops. So OpenMANET lets 802.11s form the links and hands routing to something better — which is the next piece.

### 2.5 batman-adv: the thing that actually does the meshing

**B.A.T.M.A.N.** = **Better Approach To Mobile Ad-hoc Networking.** The `-adv` version ("advanced") is a Linux kernel module.

What it does, in plain terms: each node constantly tells its neighbours "I'm here, and here's how good my links are". Every node builds a picture of the whole mesh from these messages and works out the best next hop toward any destination. When conditions change — a node moves, a link degrades, someone walks behind a wall — the picture updates and traffic re-routes with nobody doing anything.

The important and slightly mind-bending part: **batman-adv works at the MAC layer, not the IP layer.** It pretends the entire multi-hop mesh is a single piece of wire. From the perspective of your laptop, every device on the mesh — three hops away, in the next valley — looks like it's on the same local network segment. **That is why broadcast and multicast applications work across an OpenMANET mesh at all.** A normal IP router would have blocked them at the first hop.

Vocabulary you will see:

- **`bat0`** — the virtual network interface batman-adv creates. Your system sends packets to `bat0` as if it were one network card; batman-adv works out which radio and which neighbour they actually go to. ("`bat`" from BATMAN, "`0`" because it's the first one.)
- **Hard interface** — a real interface handed *to* batman-adv to use as a mesh link (your radio). You can give it more than one.
- **Originator** — batman-adv's word for a node it knows about. `batctl o` lists them.
- **TQ (Transmit Quality)** — a 0–255 link-quality score used by the older BATMAN-IV algorithm.
- **BATMAN-V** — the newer algorithm, which measures **actual throughput in Mbps** instead of a TQ score. OpenMANET uses BATMAN-V (src: gh-openmanet-docs @ docs/networking.md). You can tell them apart in a user interface: BATMAN-V shows link metrics in Mbps, BATMAN-IV shows TQ (src: gh-openmanet-docs @ docs/web-ui.md).
- **Gateway mode** — batman-adv's notion of "this node has internet; others should route through it". Nodes announce it; others pick the best one.
- **`batctl`** — the command-line tool for inspecting all of this.

OpenMANET's stated reason for moving to BATMAN-V is forward-looking: it "opens the door to uplink bonding (HaLow + Wi-Fi or multiple USB Ethernet adapters) in future builds", and a second batman-adv interface already ships for that work (src: gh-openmanet-docs @ docs/networking.md).

### 2.6 ALFRED: gossiping things that aren't routing

batman-adv moves packets. It doesn't know anything about node names, GPS positions or who owns which IP address. For that, the same project provides **ALFRED** — "a user space daemon for distributing arbitrary local information over the mesh/network in a decentralized fashion… originally designed to replace the batman-adv visualization, you may distribute hostnames, phone books, administration information, DNS information, the local weather forecast…" (src: gh-openmanet-protobufs @ README.md).

In other words: ALFRED is a gossip bus. Any program can publish a blob of data under a numeric type ID, and it spreads across the mesh; any program on any node can ask for all the blobs of that type. OpenMANET uses it to spread node identity, GPS position, internet-gateway announcements and IP reservations.

---

## Part 3 — The radio: Wi-Fi HaLow

### 3.1 Frequency, and why lower goes further

Radio is an electromagnetic wave. **Frequency** is how many times per second it oscillates, measured in **hertz (Hz)**; a million is a **megahertz (MHz)** and a billion a **gigahertz (GHz)**.

Normal Wi-Fi uses **2.4 GHz** and **5 GHz**. HaLow uses roughly **900 MHz** — about a quarter of the frequency, which means about four times the **wavelength** (the physical length of one oscillation).

Longer waves behave better in the real world:

- They **bend around obstacles** more readily and **pass through walls and foliage** with less loss. A 5 GHz signal is stopped by a brick wall; a 900 MHz signal is merely weakened.
- They spread with distance more slowly in practical terms, so the same transmit power reaches further.

The price is bandwidth. There is simply less room at low frequencies: the whole 900 MHz band is a few tens of MHz wide, where 5 GHz Wi-Fi has hundreds. **Less spectrum means less data.** So HaLow trades speed for reach: single-digit Mbps over a kilometre, where Wi-Fi gives you hundreds of Mbps over thirty metres.

### 3.2 802.11ah / Wi-Fi HaLow

**802.11ah** is the Wi-Fi standard for sub-gigahertz operation. The Wi-Fi Alliance's marketing name for it is **Wi-Fi HaLow** (pronounced "halo"). It is real Wi-Fi: same IP networking, same security, same software — just on a lower frequency with narrower channels.

That "it's just Wi-Fi" point is the single biggest practical advantage over other long-range radio technologies. Anything that works over a network works over HaLow, unchanged: web pages, file transfers, video streams, voice calls, mapping software. Competing long-range options like **LoRa** reach much further but carry only a trickle of data — enough for text and GPS coordinates, not a video feed.

**S1G** is another term you'll see in the standards and driver documentation: "Sub-1-GHz". Same thing.

### 3.3 Channels and channel width: the single most important setting

Radio spectrum is divided into **channels**. A channel has a **centre frequency** (where it sits) and a **width** or **bandwidth** (how much spectrum it occupies, in MHz).

HaLow supports channel widths of **1, 2, 4, 8 and 16 MHz**. The trade-off is absolutely direct:

| Channel width | Data rate | Range and robustness |
|---|---|---|
| **1 MHz** | lowest | **best** — energy concentrated in a narrow slice, so the receiver can pick it out of the noise much further away |
| 2 MHz | low | very good |
| 4 MHz | medium | medium |
| **8 MHz** | **highest in practice** | **worst** — same power spread thinner, and more noise picked up |

Why: a receiver's job is to hear your signal above the background noise. Noise is proportional to how much spectrum you're listening to. Halve the width and you halve the noise you let in, which is a 3 dB improvement for free — equivalent to doubling your transmit power.

**This is the knob you will tune most, and it has no right answer**, only a trade. OpenMANET ships channel **28 (916 MHz) at 8 MHz width** as the default on its appliance-style boards (src: gh-openmanet-docs @ docs/hardware/halowlink2.md) — and then its own setup page says in bold: "It is strongly recommend to NOT use 8Mhz for bandwidth or auto channel" (src: gh-openmanet-docs @ docs/initial-setup.md). Upstream contradicts itself here. The practical reading: 8 MHz is what ships, 1–2 MHz is what you want for range, and you should choose deliberately rather than accept the default.

**Every radio in the mesh must use the same channel and the same width**, along with the same network name and password, or the mesh will not form at all (src: gh-openmanet-docs @ docs/initial-setup/raspberry-pi.md). This is the single most common reason a second node never appears.

### 3.4 Measuring signal: dB, dBm, RSSI, SNR

These four show up constantly and are easy to misread.

**dB (decibel)** is a *ratio*, not an amount — it compares two things on a logarithmic scale. The useful mental arithmetic:

- **+3 dB = twice as much power. −3 dB = half.**
- **+10 dB = ten times. −10 dB = one tenth.**
- **+20 dB = a hundred times.**

Logarithmic because radio power spans an absurd range: a transmitter puts out a fraction of a watt and a receiver detects something a billion billion times weaker.

**dBm** *is* an absolute amount: decibels relative to one milliwatt. 0 dBm = 1 mW. +20 dBm = 100 mW. +30 dBm = 1 W. Transmit power is quoted in dBm — OpenMANET's radios run **21 to 28.5 dBm** depending on the card and configuration (src: gh-openmanet-docs @ README.md, docs/hardware.md).

**Negative dBm means less than a milliwatt**, which is what received signals always are. So received strength is quoted as a negative number, and **closer to zero is stronger**:

- −30 dBm — extremely strong, you're next to it
- −67 dBm — good, solid for most things
- −80 dBm — weak but workable
- −90 dBm — at the edge
- −100 dBm — probably noise

**RSSI** (Received Signal Strength Indicator) is the measured received power, in dBm.

**SNR** (Signal-to-Noise Ratio) is the gap in dB between your signal and the background noise. **SNR matters more than RSSI.** A −85 dBm signal with a −100 dBm noise floor (15 dB SNR) works; the same −85 dBm signal in a noisy industrial area with −88 dBm noise (3 dB SNR) does not. This is why a link that worked at one site fails at another with identical distance and identical RSSI.

### 3.5 Antennas: gain, polarisation, and why height beats everything

An **antenna** converts electrical signal into radio waves and back. It cannot amplify — it can only **focus**.

**Gain**, in **dBi** (decibels relative to an isotropic radiator, a theoretical antenna radiating equally in all directions), measures that focusing. A 2 dBi whip radiates nearly equally in all horizontal directions. A 12 dBi directional antenna concentrates energy into a beam — much further in that direction, nearly deaf everywhere else. **Gain is not free power; it is power taken from the directions you aren't pointing.**

**Polarisation** is the orientation of the wave — usually vertical or horizontal. Two antennas must match, or you lose a great deal of signal. Two vertical whips: fine. One vertical, one horizontal: dreadful. This is why antennas are mounted consistently.

**SWR** (Standing Wave Ratio) measures how well antenna and radio are matched. A bad match reflects power back into the transmitter instead of radiating it — wasted, and potentially damaging. 1.0:1 is perfect, under 2:1 is generally fine. A **NanoVNA** is the cheap instrument that measures it.

**Line of sight (LOS)** — whether the two antennas can "see" each other. Radio needs more than a bare sightline: the **Fresnel zone**, an elliptical volume around the straight path, should be mostly clear. An obstacle grazing the path still costs you, even though you can see over it.

And the rule that outweighs all the others: **height beats gain, every time.** Getting an antenna above the obstructions does more than any amount of antenna shopping. Every field result we have seen points the same way.

### 3.6 Regulation: the part you cannot configure your way out of

Radio spectrum is law, not preference. Transmitting outside what your country permits is illegal regardless of what your software lets you type.

- **ISM bands** — Industrial, Scientific and Medical bands, usable without a licence under power and behaviour limits. HaLow runs in the sub-GHz ISM bands: **902–928 MHz in the US**, **863–870 MHz in the EU**, with other allocations elsewhere. **These do not overlap**, so a US radio and an EU radio are not on the same frequencies.
- **EIRP** (Effective Isotropic Radiated Power) — transmitter power *plus* antenna gain, minus cable losses. **The limit applies to EIRP, not to the radio.** A legal radio with a high-gain antenna can be an illegal installation.
- **Duty cycle** — a cap on what fraction of time you may transmit. The EU enforces this on these bands; the US generally does not. A 10 % duty cycle means transmitting at most 6 minutes per hour, which changes what applications are even possible.

In OpenMANET, the regulatory controls are not in a menu — they are **driver module parameters and a board calibration file**. The driver takes a `country` parameter (an ISO two-letter code) which **defaults to `US`**, and an `enable_auto_duty_cycle` parameter which defaults on and "automatically appl[ies] regulatory duty-cycle limits (relevant in EU S1G bands)" (src: gh-openmanet-packages @ morse-micro/MODULE_PARAMETERS.md).

**Read that twice if you are not in the United States: the default is US.** A node flashed and used elsewhere is non-compliant until the country is set — in the setup wizard, which does ask.

---

## Part 4 — The hardware

### 4.1 SBC, Pi, HAT

**SBC** = **Single-Board Computer**: a whole computer on one board — processor, memory, ports — no case, no screen, typically palm-sized and 5–20 watts. The **Raspberry Pi** is the famous one.

**GPIO** = General-Purpose Input/Output: the double row of 40 metal pins along one edge of a Pi, for connecting electronics.

**HAT** = **Hardware Attached on Top**: an add-on board that sits on those 40 pins, Pi-shaped, stacking like a sandwich. A HaLow HAT is how a radio gets added to a Pi.

**CM4** = **Compute Module 4**: the Pi as a bare module with no ports, meant to be plugged into a **carrier board** that provides whatever ports you actually want (two Ethernet jacks, an M.2 slot, etc.). More flexible, slightly more work.

OpenMANET's supported boards, with the project's own capability notes (src: gh-openmanet-docs @ docs/index.md):

| Board | Voice | Mesh bridging | Camera | Note |
|---|---|---|---|---|
| **Raspberry Pi 4 / CM4** | ✅ | ✅ | ✅ | the reference platform |
| Raspberry Pi 3B | ❓ | ❓ | ✅ | "not tested well" for voice/bridging |
| Raspberry Pi Zero 2 W | ❓ | ❓ | ✅ | same caveat; uses the `rpi3` images |
| HaLow Link 2 | ❌ | ✅ | ❌ | an appliance, "extremely storage limited" |
| Heltec HT-HD01 **V2** | ❌ | ❌ | ❌ | V1 unsupported; "CPU performance is bad" |
| Gateworks Venice | ✅ | ✅ | ❌ | industrial SBC |

**There is no Raspberry Pi 5 support** anywhere in OpenMANET's tables — surprising, since it's the newest Pi, and worth knowing before you buy one for this.

### 4.2 The radio chips, and the one gotcha that bites everyone

Essentially all Wi-Fi HaLow hardware uses chips from one company, **Morse Micro**. Two generations:

| | **MM6108** | **MM8108** |
|---|---|---|
| Peak data rate | 32.5 Mbps | **43.3 Mbps** |
| Receive sensitivity | baseline | **1–3 dB better** |
| Connection to host | SPI or SDIO | adds **USB** |
| Transmit power seen here | ~21 dBm stock, **~27 dBm** tuned | **+26 dBm** (GW16167), **+28.5 dBm** (GW16170) |
| Calibration file | **you must specify it manually** | **detected automatically** |

(src: gh-openmanet-docs @ docs/hardware/raspberry-pi.md; gh-openmanet-firmware @ README.md)

Upstream's own balanced read, which cuts against the instinct to chase transmit power: an MM6108 with OpenMANET's tuning "may transmit at slightly higher power than the standard MM8108, [but] the MM8108 can decode weaker signals and retain faster data rates at lower signal levels" (src: gh-openmanet-docs @ docs/hardware/raspberry-pi.md). **Hearing better usually beats shouting louder**, because the link is only as good as its weaker direction.

#### The buses: SPI, SDIO, USB

A **bus** is how a chip is wired to the computer. Three options here, and the choice has a consequence nobody expects:

- **SPI** (Serial Peripheral Interface) — simple, slower. Used by the common Seeed HAT.
- **SDIO** (Secure Digital Input Output) — the SD-card bus, faster.
- **USB** — what the newer MM8108 cards use.

**The consequence:** on **SDIO** builds, the Raspberry Pi's own built-in Wi-Fi **shares that bus and becomes unusable**. On **SPI** builds it still works as an access point for your phone and laptop (src: gh-openmanet-docs @ docs/index.md). So the bus you choose silently decides whether your node can offer Wi-Fi to people.

#### BCF — the file that decides whether your radio works at all

**BCF** = **Board Configuration File**: a small binary holding calibration and regulatory parameters for one specific board design — how much power this particular layout can actually produce, what the antenna path looks like, which frequencies are permitted.

The rule, stated plainly by upstream: "**MM6108 boards must set `bcf` explicitly.** The MM610x family has no OTP board-type auto-detect, so the BCF filename has to be delivered via UCI → modparam. **MM8108 auto-detects its BCF from OTP** and needs no override." (src: gh-openmanet-packages @ morse-micro/MODULE_PARAMETERS.md) — **OTP** here means One-Time Programmable memory, a tiny read-only area burned into the chip at the factory.

Three things follow:

1. **An MM6108 board with no BCF, or the wrong BCF, will behave badly or not work.** It may associate and then perform terribly, which is much harder to diagnose than a clean failure.
2. **The famous "OpenMANET unlocks 27 dBm" is a different BCF**, not clever code: "A different BCF raises TX power to ~27 dBm versus Seeed defaults" (src: gh-openmanet-docs @ README.md).
3. **Regulatory limits travel inside the BCF.** So using someone else's BCF is not only a performance question.

### 4.3 Choosing hardware, concretely

Two paths, and you pick **one radio per node** — not both:

**Path A — MM6108 over SPI.** Seeed **Wio-WM6108** radio module + Seeed **WM1302 Pi HAT** as the carrier + an 868/915 MHz antenna + a U.FL-to-SMA pigtail. Works on every supported Pi, cheapest, broadest compatibility, and OpenMANET rates this combination "best performance for the 6108 chipset" (src: gh-openmanet-firmware @ README.md). You must manage the BCF.

**Path B — MM8108 over USB.** A Gateworks **GW16167** (+26 dBm, global) or **GW16170** (+28.5 dBm, North America) M.2 card, a USB-capable mini-PCIe-to-M.2 adapter, the same WM1302 HAT as a carrier, a 900 MHz antenna and an MMCX pigtail. Better sensitivity, higher peak rate, no BCF to manage. Pi 4 and CM4 only.

**The Path B trap, which upstream flags twice in bold:** the card needs a **real USB data cable from a USB-A port on the Pi to the USB-C port on the HAT**. "The Pi's 40-pin header does not carry the MM8108 radio's USB data connection." (src: gh-openmanet-docs @ docs/hardware/raspberry-pi.md) A charge-only cable looks exactly like a dead radio. Also: the adapter's bundled 2.4/5 GHz antennas are **useless at 900 MHz** — wrong band entirely.

**Connector names** you'll encounter: **SMA** and **RP-SMA** (the screw-on antenna connectors, and they are deliberately incompatible with each other), **U.FL** and **MMCX** (tiny snap-on connectors on radio cards), **pigtail** (a short cable converting one to the other).

**Optional but recommended:** a **u-blox USB GPS receiver** (needed for position features), a **WaveShare UPS HAT D** with 21700 lithium cells (battery backup), a CSI camera, a **Panda PAU06** USB Wi-Fi adapter (a second Wi-Fi radio) (src: gh-openmanet-docs @ docs/hardware.md).

---

## Part 5 — The software, bottom to top

### 5.1 Linux, OpenWrt, and firmware

**Linux** is the operating system. **OpenWrt** is a small Linux distribution built specifically for routers — stripped down, designed to run from a few megabytes of flash, and the standard base for projects like this.

**OpenMANET is a fork of OpenWrt** with the HaLow drivers, the meshing stack and its own management software added (src: gh-openmanet-firmware @ README.md). Release 1.6.x is built on OpenWrt **24.10**, Linux kernel **6.6.138**, Wi-Fi drivers backported from 6.12.61, Morse Micro drivers **2.0.x**, with the filesystem grown to 4 GB (src: gh-openmanet-docs @ docs/firmware.md).

**Firmware** here means the complete system image you write to the node's storage — kernel, drivers, programs, defaults, all in one file. You don't install OpenMANET onto an existing system; you replace everything with its image.

**`sysupgrade`** is OpenWrt's image format and upgrade mechanism. OpenMANET's releases are named like `...-squashfs-sysupgrade.img.gz`: **squashfs** is a compressed read-only filesystem, and **gz** means gzip-compressed. They serve as both the SD-card image and the in-place upgrade file (src: gh-openmanet-docs @ docs/firmware.md).

**Why a full wipe is sometimes necessary:** OpenWrt keeps your settings in a writable **overlay** on top of the read-only system image. Re-flashing does not necessarily clear the overlay. So when a node's configuration gets into a strange state, upstream's advice is to **fully format the SD card** with SD Card Formatter in "Overwrite format" mode and start clean, because "changing/rewriting the SD card partition table alone may not remove all prior state" (src: gh-openmanet-docs @ docs/firmware.md).

#### Reading an image filename

```
openmanet-1.6.0-rpi4-mm6108-spi-squashfs-sysupgrade.img.gz
           │     │    │      │
           │     │    │      └── bus: spi / sdio / usb
           │     │    └───────── chipset: mm6108 / mm8108
           │     └────────────── board: rpi4 / rpi3 / halowlink2 …
           └──────────────────── version
```

Three independent choices, all of which must match your hardware (src: gh-openmanet-docs @ docs/firmware.md). One trap: **the Raspberry Pi Zero 2 W uses the `rpi3` images**, not an image named after itself.

### 5.2 The configuration tools you will actually touch

- **LuCI** — OpenWrt's traditional web interface. Comprehensive, dense, and where the advanced settings still live.
- **UCI** (Unified Configuration Interface) — OpenWrt's configuration system: plain text files under `/etc/config/` plus a `uci` command to read and write them. `uci get network.ahwlan.ipaddr` reads one value. This is what LuCI edits underneath.
- **opkg** — OpenWrt's package installer, like `apt` on Ubuntu. To install anything from OpenMANET's own package feed you must first add its signing key, which is how the system knows the packages are genuine:

```bash
wget -O /tmp/openmanet.pub https://openmanet.github.io/packages-repo/openmanet.pub
opkg-key add /tmp/openmanet.pub
opkg update
```

(src: gh-openmanet-docs @ docs/firmware.md)

- **SSH** (Secure Shell) — an encrypted remote command line. `ssh root@manet01.local` gets you a shell on the node.
- **`logread`** — reads the system log. `logread | grep openmanetd` is how you see what the management daemon is complaining about.

### 5.3 The network OpenMANET builds

This is the heart of it. OpenMANET makes a deliberate choice: hide the complexity behind one opinionated design so that "anyone — especially folks with limited networking experience — can assemble a working MANET without guesswork" (src: gh-openmanet-docs @ docs/networking.md).

#### The stack on one node

```
   HaLow radio  ──→  802.11s forms raw radio links between nodes
        │
      bat0      ──→  batman-adv (BATMAN-V) decides routes across hops
        │
   br-ahwlan    ──→  a BRIDGE merging bat0 + the Ethernet jack + the local Wi-Fi AP
        │
   your phone, laptop, tablet
```

**`br-ahwlan`** is the name of that bridge — `br` for bridge, `ahwlan` for "802.11**ah** **WLAN**". Because the radio mesh, the Ethernet port and the local Wi-Fi are all inside one bridge, **everything on the entire mesh behaves as one flat local network**. Which is exactly what makes multicast applications — mapping, voice, discovery — work across several radio hops without configuration.

Upstream states the design goal and the consequence together: "Because `bat0`, `eth0`, and the local AP ports sit inside the same bridge, clients see a single flat LAN no matter which node they use. This makes service discovery painless and lets multicast applications work across hops." (src: gh-openmanet-docs @ docs/networking.md)

#### Two roles: gate and point

| | **Mesh gate** | **Mesh point** |
|---|---|---|
| Job | the one node with internet; NATs the whole mesh into it | extends the mesh; serves local clients |
| Mode | **router + NAT, mandatory** | bridges radio + Ethernet + Wi-Fi |
| Uplink | `eth0` becomes `wan`, takes DHCP from upstream | none |
| Address | always inside `10.41.0.0/24` | a reserved `10.41.xxx.1` |
| How many | **exactly one, today** | as many as you like |

"Bridge mode and the HaLow AP wizard were removed in this release. The mesh gate always NATs the mesh into whatever upstream you plug into `eth0` (Starlink, LTE modem, hotel Wi-Fi, etc.)" — and "Multiple gates will return in a future release, but for now run a single router so default routes are predictable" (src: gh-openmanet-docs @ docs/networking.md).

**`eth0`** is just the Linux name for the first Ethernet port. **`wan`** (Wide Area Network) means "the side facing the outside world", as opposed to **LAN** (Local Area Network), the inside.

#### Addressing, and why your node reboots during setup

| Thing | Value |
|---|---|
| The whole mesh | **`10.41.0.0/16`** |
| A freshly flashed node, before setup | **`10.41.254.1`** |
| Mesh gate | somewhere in `10.41.0.0/24` |
| Mesh point | a reserved `10.41.xxx.1` |
| DHCP pool on **every** node | start 351, limit 16 → **16 leases each** |
| Safe for manual static addresses | `10.41.253.0/24` and `10.41.254.0/24` only |

(src: gh-openmanet-docs @ docs/networking.md, docs/firmware.md)

**Addresses are negotiated, not configured.** After you run the setup wizard, the node asks the other nodes what addresses and DHCP ranges they already hold, picks a free one, and **reboots to apply it**. If it doesn't reboot by itself, reboot it manually; afterwards your laptop may need to renew its DHCP lease to get a fresh address (src: gh-openmanet-docs @ docs/networking.md). That mid-setup reboot is expected behaviour, not a fault.

**Every node runs its own DHCP server.** This is unusual and deliberate: "Tablets, TAK devices, or laptops plugged in via Ethernet or Wi-Fi still receive an address when the mesh gate is offline" (src: gh-openmanet-docs @ docs/networking.md). A node cut off from everything still works as a local network for the people standing next to it.

**A node silent for 24 hours loses its reservation** — `alfred.nodeExpiry` defaults to 24h, after which "a node that left the mesh releases its address and pool" (src: gh-openmanetd @ example_config.yml).

The operator's rule of thumb: **if your phone got a `10.41.x.x` address, it is on the mesh.** If it got `192.168.something`, it is not, and nothing else will work until that's fixed.

#### Multicast, and the one setting that makes voice and maps work

Earlier we said multicast sends one copy to everyone subscribed. On a mesh there's a complication: batman-adv can be clever about it (tracking who subscribed and only delivering there) or dumb about it (flooding everything everywhere).

OpenMANET chooses dumb, deliberately. `batman.multicastForceflood` defaults to **true**, which sets `bat0.multicast_mode=0`, so "every node classic-floods every multicast frame — comms RTP stays audible without listeners gossiping IGMP/MLD membership across the mesh" (src: gh-openmanetd @ example_config.yml). **IGMP** and **MLD** are the protocols devices use to announce multicast subscriptions; on a lossy multi-hop radio mesh, relying on them is fragile.

So: voice and mapping work with zero tuning, at the cost of flooding every hop whether anyone is listening. On a 1–2 MHz channel that is a real cost, and it is a knob you can turn off if you understand the consequence.

#### Finding things

- **mDNS with reflection** across the whole mesh: `https://manet01.local`, `ssh root@manet01.local`. List what's out there with `avahi-browse -a` or `ubus call umdns browse`. Remember `nslookup` won't see it.
- **`batctl dc`** — the "distributed ARP table", the fastest answer to *who is actually on this mesh*. **ARP** (Address Resolution Protocol) is how a device finds the MAC address behind an IP; batman-adv keeps a mesh-wide copy. In the output, **rows ending `_br-ahwlan` are nodes; bare MAC addresses are people's devices** behind a node (src: gh-openmanet-docs @ docs/networking.md).
- **`batctl n`** lists direct neighbours; **`batctl o`** lists every node known, including ones reached across a tunnel.

#### A detail with real security weight

**Give every node a different Wi-Fi network name.** Upstream recommends `manet01-24G`, `manet02-24G` and so on, because otherwise "clients [will] roam to a distant node when you are diagnosing a specific radio" (src: gh-openmanet-docs @ docs/networking.md). You will chase ghosts otherwise: your phone silently reattaches to a node 500 m away and nothing behaves as you expect.

### 5.4 `openmanetd` — the brain

**`openmanetd`** is one program that runs everything above the raw networking. The `d` is a Unix convention for **daemon**: a program that runs in the background with no user interface.

What it does (src: gh-openmanetd @ README.md; gh-openmanet-docs @ docs/openmanetd.md):

- negotiates the node's address and DHCP range
- publishes and receives node identity, GPS position and gateway announcements over ALFRED
- picks the best internet gateway
- runs the push-to-talk voice system
- runs the inter-site bridging (BLOS)
- reads the GPS
- serves a web interface
- exposes an **API** so anything the web interface can do, a script can do too

| | |
|---|---|
| Configuration | `/etc/openmanetd/config.yml`, **re-read automatically when changed** |
| Database | SQLite at `/etc/openmanetd/openmanetd.db` |
| Service control | `/etc/init.d/openmanetd {status,restart}` |
| Logs | `logread \| grep openmanetd` |
| **API** | port **8087** |
| **Web interface** | **8080** (plain) and **8081** (encrypted — required for microphone access) |

**YAML** is the configuration file format — indentation-based, human-readable. **SQLite** is a database that is just a file, needing no server.

#### The API, and why a beginner should care

**API** = Application Programming Interface: a defined way for programs to talk to each other. OpenMANET's is built on **gRPC** and **ConnectRPC** — modern protocols that use **Protocol Buffers** ("protobuf") to define messages precisely. Protobuf is like JSON but compact, binary, and strictly typed; you write the message shape once and tools generate code for any language.

You don't need any of that to use it, because it also speaks plain JSON over HTTP:

```bash
curl -X POST http://<node-ip>:8087/openmanet.service.v1.StatusService/GetServiceStatus \
  -H "Content-Type: application/json" -d '{}'
# → {"status":{"isConnected":true,"connectedNeighbors":3,
#              "activeMeshInterfaces":2,"isMeshGateway":false}}
```

(src: gh-openmanet-docs @ docs/openmanetd.md)

Four lines, no libraries, and you have the node's health. `ListNodes`, `ListMeshNeighbors` (which gives per-neighbour signal strength and throughput), `ListWirelessInterfaces` work the same way. This is the honest reason to care: **you can script anything** — log link quality to a file, alert when a node disappears, build your own dashboard.

#### Two security facts to act on immediately

1. **A freshly flashed node is user `root` with no password at all.** This is accepted because the system ships with a setting (`pam_unix.so nullok`) that permits empty passwords (src: gh-openmanetd @ docs/api-authentication.md).
2. **`openmanetd`'s `auth.enable` defaults to `false`.** With authentication off, the login endpoints "are **not registered**" and the check endpoint reports you as authenticated (src: gh-openmanetd @ docs/api-authentication.md). The web interface and the API on port 8087 are **wide open to anything that can reach them.**

Also: the API runs over **h2c** — HTTP/2 without encryption (src: gh-openmanet-docs @ docs/openmanetd/protobuf-api.md) — and the 8081 HTTPS interface uses a **self-signed** certificate, which is why your browser warns you and you have to click through.

**Set a password and enable authentication before the node leaves your desk.** On a mesh, "anything that can reach them" means every phone anyone connects.

#### The web interface

Still labelled **experimental** by its authors — it "should be considered experimental" and will become primary "over time as we get to feature parity … with the OpenWRT interface" (src: gh-openmanet-docs @ docs/web-ui.md). What it gives you:

- **Dashboard** — mesh peers, link-quality trend, alerts (lost peers, GPS dropouts, low battery), CPU/memory/uptime, interfaces.
- **Comms** — push-to-talk voice, in the browser.
- **Topology** — a drawn map of the mesh: who can reach whom, with link metrics. Click a node to inspect it.
- **GPS** — live position, satellite sky plot, accuracy figures, **MGRS** (Military Grid Reference System — a grid-square coordinate format used by military and emergency services instead of latitude/longitude).
- **BLOS** — inter-site bridging status.
- **Settings** — hostname, radio settings (network name, channel, transmit power, country), network, firmware upload, **an in-browser terminal**, and live logs.

There is also a **mesh-join QR code**: a configured node renders its mesh credentials as a QR code, another node's setup wizard scans it, and it joins. The node refuses to share unless the mesh uses WPA3-SAE with a passphrase — and the warning is apt: "**The QR is the credential.** Anyone who can photograph the screen can join the mesh" (src: gh-openmanetd @ docs/mesh-join-qr.md).

### 5.5 BLOS — joining two meshes over the internet

**BLOS** = **Beyond Line Of Sight.** Two groups of nodes in different places, each a working mesh, joined over any internet connection so they behave as **one** flat network. "A device connected to Mesh Point A1 can reach a device on Mesh Point C1 as if they were on the same local network" (src: gh-openmanet-docs @ docs/blos.md).

**It only runs on gateway nodes.** A plain mesh point will not start it.

#### The vocabulary, from the bottom up

- A **VPN** (Virtual Private Network) is an encrypted tunnel across an untrusted network, making two distant machines behave as though directly connected.
- **WireGuard** is a modern VPN protocol — small, fast, and now the default choice.
- **Tailscale** is a service that sets up WireGuard between your devices automatically, handling the hard part: getting two machines that are both behind NAT to find each other. **Headscale** is an independent open-source implementation of Tailscale's coordination server, so you can run that part yourself instead of trusting a company.
- A **tunnel** carries one network's traffic inside another's packets. **Encapsulation** is the wrapping.
- **VXLAN** (Virtual Extensible LAN) tunnels *Layer 2* — raw Ethernet frames — across a Layer 3 (IP) network. That's what lets a distant mesh look local rather than merely reachable.
- **MTU** (Maximum Transmission Unit) is the largest packet an interface will carry, normally 1500 bytes on Ethernet. **Every layer of wrapping steals bytes**, so tunnels must use a smaller MTU than what carries them, or packets get fragmented and throughput collapses.
- **DERP** is Tailscale's relay system, used when two machines cannot connect directly. It works, with worse latency.

#### The stack

```
Internet (Starlink / LTE / Ethernet)
      ↓
tailscale0    WireGuard tunnel,     MTU 1500
      ↓
vxlan0        Layer-2 over it,      MTU 1450   ← ~50 bytes of VXLAN overhead
      ↓
battunnel0    presented to batman-adv as an ordinary mesh link
      ↓
bat0  →  br-ahwlan  →  your devices
```

(src: gh-openmanet-docs @ docs/blos.md)

**The elegant part:** `battunnel0` is a `batadv_hardif` — batman-adv treats the internet tunnel **exactly like a radio link**. Routing metrics, node tables and gateway selection all work across it with no special handling, and remote nodes simply appear as ordinary mesh nodes.

**It maintains itself.** A worker polls Tailscale every 30 seconds, adds tunnel endpoints for new peers, removes departed ones. A new site joining the tailnet is bridged in with no configuration anywhere else (src: gh-openmanet-docs @ docs/blos.md).

#### Why it is built this way — the CGNAT connection

Remember CGNAT: on Starlink's ordinary plans "the public IPv4 address is shared with other customers and **inbound traffic is dropped**" (src: ext-starlink-third-party-integration). So you **cannot** run a VPN server on your mesh gate and dial into it. Nothing can reach it.

An overlay like Tailscale works precisely because **both ends dial outward** to a coordination server. Outbound is the one thing NAT and CGNAT always permit. That is almost certainly why BLOS is built on Tailscale rather than a plain WireGuard listener — and it is also how you get remote SSH and web access to a gate behind CGNAT, as a side effect.

#### Set-up and the trap

In the web interface: BLOS page → paste a Tailscale or Headscale **pre-auth key** → toggle on → Update. **The node reboots the first time** you enable it, by design, "to clear out any potential route issues" (src: gh-openmanet-docs @ docs/blos.md).

**The trap:** setting `blos.enable: true` in the config file by hand **requires Tailscale to already be authenticated and running**. Use the web interface or the API for the first enable — they do authentication and setup in one step (src: gh-openmanet-docs @ docs/blos.md).

**The honest limitation:** BLOS needs the internet. It extends your *reach*; it does not extend your *independence*. Lose the backhaul and you lose the bridge — the local mesh keeps working, which is the right failure mode, but don't mistake BLOS for part of the off-grid story. And flooding a Layer-2 domain across a metered LTE link sends every mesh broadcast over your data plan.

### 5.6 Comms — push-to-talk voice

A walkie-talkie system built into the node: hold a button, talk, everyone on the channel hears it. No server anywhere.

#### Vocabulary

- **PTT** (Push To Talk) — hold a button to transmit. One person at a time, like a radio.
- **Codec** — the thing that compresses sound into data and back. **Opus** is the modern open one, excellent at low bitrates.
- **RTP** (Real-time Transport Protocol) — the standard wrapper for live audio and video over UDP. **RTCP** is its companion for statistics.
- **Half-duplex** — one direction at a time (walkie-talkie). **Full-duplex** — both at once (telephone).
- **Talk group** — a channel. Technically one multicast address and port.
- **Jitter buffer** — a small store of arriving audio that smooths out uneven arrival times, at the cost of a little delay.
- **FEC** (Forward Error Correction) — sending deliberate redundancy so the receiver can reconstruct lost packets without asking for a re-send. Essential when re-sending is pointless because it would arrive too late.
- **PLC** (Packet Loss Concealment) — synthesising plausible audio to paper over a short gap.
- **IP TTL** (Time To Live) — decremented at routed IP hops, not every bridged radio hop. Inner packets and the tunnel packets carrying them have separate counters.
- **VOX** (Voice-Operated eXchange) — transmit automatically when you start speaking, instead of pressing a button.

#### The numbers

| Parameter | Value |
|---|---|
| Codec | **Opus**, 48 kHz, mono |
| Bitrate | **32 kbps** |
| Frame size | 20 ms |
| Transport | **RTP over multicast UDP** |
| In-band FEC | on, adaptive — rises from 20 % to 30 % to 40 % redundancy as loss increases |
| Multicast TTL | **32** in newer daemon code; older docs say 1 (src: gh-openmanetd @ internal/config/multicast.go) |
| Known talk-group ports | 38801 / 38803 / 38805 / 38807 / 38809 |

(src: gh-openmanet-docs @ docs/comms.md, docs/comms/how-it-works.md)

**32 kbit/s is the codec rate.** Packet, link and tunnel overhead add to it; loss, jitter and regional airtime limits also matter. No universal voice capacity or distance threshold has been measured here.

**Half-duplex is enforced.** If someone else is talking on the channel, your PTT press is rejected with "channel busy" — you cannot talk over them (src: gh-openmanet-docs @ docs/comms/how-it-works.md).

#### Three ways to key the microphone

- **`openvlm`** (the default) — a small USB device called the **OpenVLM** (Open Voice Link Module), which exists so you can use a push-to-talk handset you already own. It's a USB audio chip (CM108B) wired to a real PTT button, with a standard Kenwood radio connector. The button is read over USB with no driver (src: gh-openvlm @ docs/vlm-overview.md). Note: **its volume buttons do not work yet** — "Currently these are not configured or working in Open Manet."
- **`web`** — the browser is the microphone and speaker. The audio system is never even started, so **this works on a node with no sound card at all**. You must use **HTTPS on port 8081** and accept the self-signed certificate, because browsers refuse microphone access otherwise (src: gh-openmanet-docs @ docs/comms/setup.md, docs/web-ui.md).
- `roip` and `nanoptt` are two further modes; `roip` has internal-daemon documentation and `nanoptt` remains sparse (src: gh-openmanetd @ internal/comms/README.md).

The browser option also brings a mic level meter, an incoming-audio waveform, per-channel controls, transmitting an audio file, VOX, and **offline speech-to-text** using whisper.cpp compiled to run in the browser (src: gh-openmanet-docs @ docs/web-ui.md).

#### It interoperates with ATAK's voice plugin

ATAK (next section) has a **Voice plugin** whose "Multicast" channel type speaks RTP over multicast UDP — the same transport. Match the multicast address, the port, and set the protocol to **RTP** (never UDP, which sends raw audio with no RTP header), and an Android tablet joins the same channel as the nodes, **with no gateway in between** (src: gh-openmanet-docs @ docs/comms/atak-voice-plugin.md).

Upstream is honest that this is not fully verified: "**Codec parity is not verified in writing.** … We have tested with the Vx plugin, and audio does work, but updates to the plugin may break compatability." Test both directions before relying on it.

#### The failure mode that will fool you

**Capture-side stalls are heard by everyone except you.** If the node's audio thread gets delayed, samples are dropped *before* they reach the encoder. Your own monitor sounds perfect while every listener hears stuttering. Upstream's advice: "always ask a peer, not just yourself" (src: gh-openmanet-docs @ docs/comms/how-it-works.md).

#### One thing to be clear-eyed about

**The voice is not end-to-end encrypted.** RTP here is unencrypted on the wire; confidentiality rests entirely on the WPA3-SAE encryption of each radio hop. That protects you from someone listening to the airwaves. It does not protect you from a compromised node in the path, because each node decrypts and re-encrypts. If you need end-to-end secrecy, you need something else on top.

### 5.7 GPS, and getting onto a map

#### Vocabulary

- **GPS** is the American satellite positioning system. **GNSS** (Global Navigation Satellite System) is the generic term covering GPS plus Russia's GLONASS, Europe's Galileo, China's BeiDou and others. Modern receivers use several at once, which is why they're faster and more accurate than old ones.
- **`gpsd`** is the Linux service that talks to a GPS receiver and lets multiple programs share it.
- **NMEA** is the ancient, universal text format GPS devices speak. A **GGA** sentence carries a position fix. It looks like `$GPGGA,123045.00,3746.4946,N,12225.1640,W,1,08,1.0,50.0,M,0.0,M,,*47`.
- **A fix** is a successful position calculation. **Mode 2** is a 2D fix (position, no reliable altitude); **mode 3** is 3D.
- **DOP** (Dilution of Precision) describes how favourably the satellites are arranged — lower is better. **HDOP** is the horizontal component.
- **CoT** (Cursor on Target) is the XML message format the TAK family uses to say "this thing is at this place". Position reports, chat, markers, sensors — all CoT.
- **ATAK** (Android Team Awareness Kit) is a mapping and situational-awareness app: a shared live map showing everyone's position, with offline maps, chat and plugins. Originally military, now widely used in search and rescue and emergency response. **TAK** is the family; **ATAK** is Android, **iTAK** iOS, **WinTAK** Windows.
- **EUD** (End User Device) is TAK-speak for the phone or tablet a person is carrying.

#### What OpenMANET does with it

| Direction | How |
|---|---|
| **Node → map** | a node with a fix sends position CoT to the multicast group **`239.2.3.1:6969`**, so every TAK device on the mesh sees it |
| **Node → device, as GPS** | the position is converted to an **NMEA GGA** sentence and sent by UDP to every device holding a DHCP lease, on **port 4349** (ATAK's standard port) — so the tablet can use the node as its GPS |
| **Device → node** | a node with *no* receiver can adopt the position broadcast by a directly attached tablet (`gnss.source: external_cot`) |
| **Node → mesh** | position rides along in the 60-second node announcements over ALFRED, which is how the topology view can place nodes geographically |

(src: gh-openmanet-docs @ docs/gnss.md)

**A nice security detail:** in external mode, the node "accepts position only from an EUD found in the node's active DHCP leases, so CoT relayed from elsewhere on the mesh is ignored" (src: gh-openmanet-docs @ docs/gnss.md). It will only believe a device actually plugged into it.

**Hardware:** on Seeed boards the GPS is automatic at `/dev/ttyACM0`; any gpsd-compatible **u-blox** USB receiver should work. Upstream's own warning is worth heeding: "The GPS antenna that comes with the Wio-WM6108 is not that great. Consider getting a better antenna," and don't expect a fix indoors (src: gh-openmanet-docs @ docs/gnss.md).

### 5.8 Cameras and aircraft

#### Camera

A Raspberry Pi can carry a camera on its **CSI** connector (Camera Serial Interface — the flat ribbon socket, distinct from USB). **libcamera** is the modern Linux camera stack; **MediaMTX** is a small media server; **RTSP** (Real Time Streaming Protocol) is the standard way to stream video on a local network; **ONVIF** is the standard that security cameras and recorders use to find each other.

With a camera attached, the node automatically serves `rtsp://<node-ip>:554/rpicamera`, openable in VLC from anywhere on the mesh. And if the node *also* has a position, it sends a **Sensor CoT** so the camera appears **as a geo-located camera icon on the ATAK map**, with its video linked — rate-limited to once every 30 seconds (src: gh-openmanet-docs @ docs/hardware/cameras.md).

Tested camera: an Arducam 8 MP IMX219. Drivers for the official Pi Camera Modules 1/2/3 and the HQ camera are included. **USB webcams are not** automatically configured — CSI only. Connect the camera with the Pi **powered off**.

#### Aircraft

**ADS-B** (Automatic Dependent Surveillance–Broadcast) is the system by which aircraft continuously broadcast their identity, position, altitude and heading in the clear on 1090 MHz. Anyone with a receiver can listen.

**SDR** (Software-Defined Radio) means a radio whose signal processing is done in software; an **RTL-SDR** is a ~$30 USB dongle that does it. Plug one into a node, install the `adsbtocot` package, and aircraft appear on every TAK device on the mesh (src: gh-openmanet-docs @ docs/adsb-to-cot.md). `dump1090` decodes the signal; `adsbcot` converts it to CoT.

### 5.9 Starlink as the uplink

If a mesh gate is to share internet, something must provide it. Starlink is the common answer off-grid, and it needs four specific things understood.

**1. Getting Ethernet out of it depends on the hardware generation.** A Gen 2 router needs the separate **Starlink Ethernet Adapter**, inserted inline between the dish cable and the router. A Gen 3 router has Ethernet ports on the back. The **Starlink Mini** has one built-in latching Ethernet port (src: ext-starlink-third-party-integration).

**2. Bypass mode, and it is nearly one-way.** The Starlink router NATs by default, and your gate NATs too — double NAT. **Bypass mode** turns the Starlink router's Wi-Fi and routing off so yours does the job: "Bypass mode will completely disable the built-in Starlink WiFi router functionality." But **undoing it requires a manual factory reset** of the Starlink router. Decide before you flip it (src: ext-starlink-third-party-integration).

**3. CGNAT means nothing can reach you.** On Residential and Roam plans, inbound traffic is dropped. No port forwarding, no inbound SSH, no VPN server on the gate. A public IP is an opt-in option on Priority-class plans. Otherwise use an outbound-dialled overlay — which is what BLOS already is (src: ext-starlink-third-party-integration).

**4. Power, which is the number that decides portable builds.** The **Starlink Mini** draws **25–40 W average** and accepts **12–48 V DC at 60 W** — so a 12 V battery runs it **directly, with no inverter**. Idle is ~11–15 W and startup can surge to **60 W**, so size the supply for the surge or it won't boot. It is IP67 rated, works from −30 to 50 °C, and weighs 1.10 kg. A Standard dish draws roughly 50–75 W (src: ext-starlink-third-party-integration).

At 25–40 W the dish will usually dominate a small node's power budget. That is the trade for having internet at all.

---

## Part 6 — Putting one together

### 6.1 The shortest honest path

1. **Buy for one radio path, not both.** Easiest and cheapest: a Raspberry Pi 4, a Seeed WM1302 HAT, a Wio-WM6108 module, a 915 MHz (or 868 MHz in Europe) antenna and a U.FL-to-SMA pigtail. Buy **two of everything** — one node proves nothing.
2. **Download the matching image.** Check the filename: board, chipset, bus. For the above, something with `rpi4-mm6108-spi`. **Verify the SHA256** on the release page — a checksum proving the file downloaded intact.
3. **Format the SD card properly first** — SD Card Formatter, "Overwrite format" — then write the image.
4. **Build the gate first.** Plug your laptop into the node's Ethernet with DHCP on, browse to `http://10.41.254.1`, log in as `root` with **no password**, run the wizard in **gate** mode. Set your **country**. Choose a channel and width — start at 1 or 2 MHz, not 8.
5. **Let it reboot.** It reserves its address and restarts. Renew your laptop's lease.
6. **Set a password and enable authentication.** Before anything else touches it.
7. **Build the second node as a mesh point**, with **identical** mesh name, password, channel and width. Or use the QR code from the first node.
8. **Confirm they see each other** before going outside: `batctl n` on either node should list the other.
9. **Then** test range, add voice, add a camera, add the internet uplink.

### 6.2 Verifying, in order of usefulness

```bash
# Are you on the mesh? — any 10.41.x.x address on your laptop means yes.

# On a node: who else is here?
batctl n            # direct neighbours
batctl dc           # everything, nodes and client devices
batctl o            # all known nodes, including across a BLOS tunnel

# Does the daemon think it's healthy?
curl -X POST http://127.0.0.1:8087/openmanet.service.v1.StatusService/GetServiceStatus \
  -H "Content-Type: application/json" -d '{}'

# Per-neighbour signal and throughput — the number that matters for range work
curl -X POST http://127.0.0.1:8087/openmanet.service.v1.MeshNeighborService/ListMeshNeighbors \
  -H "Content-Type: application/json" -d '{}'

# What is the radio ACTUALLY configured as? The driver prints its whole
# parameter table to the kernel log at startup — BCF, country, power:
dmesg | grep -i morse

# Names working across the mesh?
avahi-browse -a
ssh root@manet01.local
```

(src: gh-openmanet-docs @ docs/networking.md, docs/openmanetd.md; gh-openmanet-packages @ morse-micro/MODULE_PARAMETERS.md)

### 6.3 Misconceptions that cost people days

- **"It's a mesh, so I don't need to configure the radios identically."** Wrong, and it is the number one reason a second node never appears. Mesh name, password, channel and width must match exactly.
- **"8 MHz is the default, so it must be best."** It is the fastest and the shortest-range, and upstream's own setup page tells you not to use it.
- **"The node has no password, I'll set one later."** The API on 8087 is unauthenticated by default and the web interface is open. "Later" is after someone else found it.
- **"More transmit power will fix my range problem."** Height fixes range problems. Then antenna. Then narrower channel width. Transmit power is the small lever, and the one with legal limits attached.
- **"It's encrypted, so it's private."** The radio link is encrypted hop by hop. Every node in the path reads everything in clear. That is a completely different guarantee from end-to-end.
- **"The MM8108 card isn't working."** Check the USB data cable. The 40-pin header does not carry it, and a charge-only cable looks identical to a dead radio.
- **"Weird behaviour means a software bug."** Upstream's troubleshooting page leads with **power**: a weak supply or thin cable causes "random reboots, radios dropping, services failing to start, flaky USB devices, or SD card corruption" (src: gh-openmanet-docs @ docs/troubleshooting.md). Try a known-good supply and a short thick cable first.
- **"I'll fix the configuration by hand."** Upstream says the opposite: when a node gets strange, **wipe the card and re-flash** rather than tuning outside the wizard.
- **"I'll add a second gate for redundancy."** Only one is supported today.
- **"BLOS makes my network independent of the internet."** BLOS *needs* the internet. The local mesh is the independent part.

### 6.4 What OpenMANET is not

Being clear about this saves disappointment:

- **Not a replacement for the internet.** It is a local network that *can* share one internet connection if one exists.
- **Not long-range in the LoRa sense.** Hundreds of metres to a kilometre or two per hop, not tens of kilometres. The trade is that it carries real data.
- **Not fast.** Expect low single-digit Mbps at distance. Upstream's own field test on a 2 MHz channel measured ~2.8 Mbps at 620 m and **0.37 Mbps at 1.5 km**, with ~15 Mbps only measured locally at 8 MHz (src: gh-openmanet-docs @ docs/range-testing.md).
- **Not end-to-end encrypted.** Link encryption only.
- **Not covert.** It transmits continuously at up to 28.5 dBm on a known band.
- **Not finished.** The web interface is "experimental", the daemon is "beta", multi-gate is unimplemented, and link bonding is future work.
- **Not legal everywhere by default.** The country code defaults to US.

---

## Part 7 — Full glossary

Every abbreviation and jargon term used above, in one place.

| Term | Expansion | Meaning in one line |
|---|---|---|
| **802.11ah** | — | the Wi-Fi standard for sub-1-GHz long-range operation; marketed as Wi-Fi HaLow |
| **802.11s** | — | the Wi-Fi mode where nodes link directly as peers to form a mesh |
| **ADS-B** | Automatic Dependent Surveillance–Broadcast | aircraft continuously broadcasting their position in the clear |
| **ALFRED** | — | batman-adv's companion daemon for gossiping arbitrary data across a mesh |
| **AP** | Access Point | the Wi-Fi base station devices connect to |
| **API** | Application Programming Interface | a defined way for programs to talk to each other |
| **ARP** | Address Resolution Protocol | finds the MAC address behind an IP address |
| **ATAK** | Android Team Awareness Kit | shared live-map situational-awareness app |
| **bandwidth** | — | how much data per second; also, how much radio spectrum a channel occupies |
| **bat0** | — | the virtual interface batman-adv presents to the system |
| **batman-adv** | Better Approach To Mobile Ad-hoc Networking (advanced) | the Linux mesh routing module OpenMANET uses |
| **BATMAN-V** | — | the newer batman-adv algorithm, metrics in Mbps rather than TQ |
| **BCF** | Board Configuration File | per-board radio calibration and regulatory data |
| **BLE** | Bluetooth Low Energy | short-range low-power Bluetooth |
| **BLOS** | Beyond Line Of Sight | OpenMANET's feature for joining distant meshes over the internet |
| **br-ahwlan** | bridge, 802.11**ah** WLAN | the bridge merging mesh, Ethernet and local Wi-Fi into one network |
| **bridge** | — | glues network segments into one; does not route |
| **broadcast** | — | a packet sent to everyone on the local network |
| **broadcast domain** | — | the set of devices that hear each other's broadcasts |
| **CGNAT** | Carrier-Grade NAT | your ISP NATs you too, so inbound connections are impossible |
| **CM4** | Compute Module 4 | the Raspberry Pi as a module for a carrier board |
| **codec** | coder-decoder | compresses audio or video and decompresses it |
| **ConnectRPC** | — | a modern API protocol speaking gRPC, gRPC-Web and plain HTTP/JSON |
| **CoT** | Cursor on Target | the XML message format the TAK family uses for positions and events |
| **CSI** | Camera Serial Interface | the Raspberry Pi's ribbon camera connector |
| **daemon** | — | a background program with no user interface (the `d` in `openmanetd`) |
| **dB** | decibel | a logarithmic *ratio*; +3 dB is double, −3 dB is half |
| **dBi** | decibels isotropic | antenna gain — how much it focuses, relative to a theoretical omnidirectional antenna |
| **dBm** | decibels relative to 1 mW | an absolute power level; 0 dBm = 1 mW, 30 dBm = 1 W |
| **DERP** | — | Tailscale's relay, used when two machines can't connect directly |
| **DHCP** | Dynamic Host Configuration Protocol | hands out IP addresses automatically |
| **DNS** | Domain Name System | translates names to IP addresses |
| **DOP** | Dilution of Precision | how favourably GPS satellites are arranged; lower is better |
| **duty cycle** | — | the fraction of time you are permitted to transmit |
| **EIRP** | Effective Isotropic Radiated Power | transmitter power plus antenna gain — what the law limits |
| **eth0** | — | Linux's name for the first Ethernet port |
| **EUD** | End User Device | TAK-speak for the phone or tablet a person carries |
| **FEC** | Forward Error Correction | deliberate redundancy so losses can be reconstructed without re-sending |
| **firmware** | — | the complete system image written to a device |
| **Fresnel zone** | — | the volume around a radio path that should be clear of obstacles |
| **full-duplex** | — | both directions at once (a telephone) |
| **gain** | — | an antenna's focusing, in dBi; not amplification |
| **gateway** | — | the router a device sends traffic to when the destination isn't local |
| **GGA** | — | the NMEA sentence carrying a GPS position fix |
| **GNSS** | Global Navigation Satellite System | the generic term for GPS, GLONASS, Galileo, BeiDou etc. |
| **GPIO** | General-Purpose Input/Output | the Raspberry Pi's 40 pins |
| **gpsd** | — | the Linux service that shares a GPS receiver between programs |
| **gRPC** | — | a modern high-performance API protocol using Protocol Buffers |
| **h2c** | HTTP/2 cleartext | HTTP/2 without encryption |
| **half-duplex** | — | one direction at a time (a walkie-talkie) |
| **HaLow** | — | the Wi-Fi Alliance's marketing name for 802.11ah |
| **HAT** | Hardware Attached on Top | a Raspberry Pi add-on board |
| **hop** | — | one node-to-node transmission |
| **IGMP / MLD** | Internet Group Management Protocol / Multicast Listener Discovery | how devices announce multicast subscriptions |
| **IP address** | Internet Protocol address | a logical address saying where you are in the network |
| **ISM band** | Industrial, Scientific, Medical | licence-free spectrum, with limits |
| **jitter** | — | variation in latency; worse for voice than plain loss |
| **jitter buffer** | — | a small store that smooths uneven audio arrival, at the cost of delay |
| **LAN / WAN** | Local / Wide Area Network | the inside / the outside of your network |
| **latency** | — | how long one packet takes, in ms |
| **libcamera** | — | the modern Linux camera stack |
| **LoRa** | Long Range | a radio technology with far greater reach but tiny data rates |
| **LOS** | Line Of Sight | whether two antennas can see each other |
| **LuCI** | — | OpenWrt's traditional web interface |
| **MAC address** | Media Access Control | a network chip's permanent hardware serial number |
| **MANET** | Mobile Ad-hoc NETwork | a self-organising network of possibly-moving nodes |
| **mDNS** | multicast DNS | serverless name lookup giving `.local` names |
| **MediaMTX** | — | the small media server that publishes the node's camera stream |
| **MGRS** | Military Grid Reference System | a grid-square coordinate format used instead of lat/long |
| **MM6108 / MM8108** | — | Morse Micro's two generations of HaLow radio chip |
| **MTU** | Maximum Transmission Unit | the largest packet an interface carries, normally 1500 bytes |
| **multicast** | — | one copy sent to everyone subscribed to a group |
| **NanoVNA** | — | a cheap instrument for measuring antenna match (SWR) |
| **NAT** | Network Address Translation | many devices sharing one address; works outward, not inward |
| **NMEA** | — | the standard text format GPS receivers speak |
| **node** | — | one participant in the mesh |
| **ONVIF** | — | the standard by which security cameras and recorders discover each other |
| **openmanetd** | — | OpenMANET's management daemon; runs everything above raw networking |
| **OpenVLM** | Open Voice Link Module | the USB push-to-talk adapter for an existing handset |
| **OpenWrt** | — | the small Linux distribution for routers that OpenMANET forks |
| **opkg** | — | OpenWrt's package installer |
| **Opus** | — | the modern open audio codec; excellent at low bitrates |
| **originator** | — | batman-adv's term for a node it knows about |
| **OTP** | One-Time Programmable | tiny factory-burned read-only memory on a chip |
| **packet** | — | a labelled chunk of data |
| **packet loss** | — | the percentage of packets that never arrive |
| **PLC** | Packet Loss Concealment | synthesising plausible audio over a short gap |
| **polarisation** | — | the orientation of a radio wave; both antennas must match |
| **port** | — | a number identifying which program on a machine a packet is for |
| **protobuf** | Protocol Buffers | a compact, strictly typed message format; like binary JSON |
| **protocol** | — | agreed rules for exchanging data |
| **PTT** | Push To Talk | hold a button to transmit |
| **RSSI** | Received Signal Strength Indicator | measured received power in dBm; closer to zero is stronger |
| **RTL-SDR** | — | a ~$30 USB software-defined radio dongle |
| **RTP / RTCP** | Real-time Transport Protocol / Control Protocol | the standard wrapper for live audio and video, and its statistics channel |
| **RTSP** | Real Time Streaming Protocol | the standard way to stream video on a local network |
| **router** | — | connects different subnets and decides where packets go |
| **S1G** | Sub-1-GHz | the standards term for the HaLow frequency range |
| **SBC** | Single-Board Computer | a whole computer on one board |
| **SDIO / SPI** | Secure Digital IO / Serial Peripheral Interface | two ways a radio chip is wired to the host |
| **SDR** | Software-Defined Radio | a radio whose processing happens in software |
| **self-forming / self-healing** | — | builds itself with no configuration / re-routes around failures |
| **SMA / RP-SMA / U.FL / MMCX** | — | antenna connector types; SMA and RP-SMA are deliberately incompatible |
| **SNR** | Signal-to-Noise Ratio | the gap in dB between signal and noise; matters more than RSSI |
| **SQLite** | — | a database that is just a file, with no server |
| **squashfs** | — | a compressed read-only filesystem |
| **SSH** | Secure Shell | an encrypted remote command line |
| **SSID** | Service Set Identifier | a Wi-Fi network's name |
| **subnet** | — | a group of IP addresses that are local to each other |
| **SWR** | Standing Wave Ratio | how well antenna and radio are matched; under 2:1 is fine |
| **switch** | — | forwards packets within one subnet, by MAC address |
| **sysupgrade** | — | OpenWrt's image format and in-place upgrade mechanism |
| **TAK** | Team Awareness Kit | the family: ATAK (Android), iTAK (iOS), WinTAK (Windows) |
| **Tailscale / Headscale** | — | a service that sets up WireGuard automatically / its self-hostable server |
| **talk group** | — | a voice channel; technically one multicast address and port |
| **TCP / UDP** | Transmission Control / User Datagram Protocol | reliable and ordered / fast and unreliable |
| **TQ** | Transmit Quality | batman-adv's 0–255 link score, used by the older BATMAN-IV |
| **TTL** | Time To Live | a hop counter; at zero the packet is dropped |
| **tunnel** | — | carrying one network's traffic inside another's packets |
| **UCI** | Unified Configuration Interface | OpenWrt's configuration system and `uci` command |
| **unicast** | — | a packet addressed to one device |
| **VOX** | Voice-Operated eXchange | transmit automatically when you speak |
| **VPN** | Virtual Private Network | an encrypted tunnel across an untrusted network |
| **VXLAN** | Virtual Extensible LAN | tunnels raw Ethernet frames across an IP network |
| **wavelength** | — | the physical length of one radio oscillation; longer penetrates better |
| **WireGuard** | — | the modern, small, fast VPN protocol |
| **WPA2 / WPA3 / SAE** | Wi-Fi Protected Access / Simultaneous Authentication of Equals | Wi-Fi encryption; WPA3-SAE is the current strong one |
| **YAML** | — | an indentation-based human-readable configuration format |

---

## Part 8 — Check yourself

If you can answer these without scrolling up, you have what you need to read the rest of this site.

1. Why does OpenMANET bridge the radio, the Ethernet port and the Wi-Fi into one thing instead of routing between them?
2. You set channel width to 1 MHz and your throughput halved. Did something break?
3. Your phone has a `192.168.1.57` address and nothing on the mesh responds. What's wrong?
4. Why can't you run a VPN server on a mesh gate that's behind Starlink?
5. A node reboots by itself right after you finish the setup wizard. Bug or feature?
6. Your MM8108 card doesn't appear at all. What do you check first?
7. Someone says "the mesh is encrypted so our conversation is private". What's the precise correction?
8. You're in Germany with a freshly flashed node. What must you change before transmitting?
9. Your voice sounds fine to you but everyone says you're breaking up. Where do you look?
10. Why is a 32 kbit/s codec rate insufficient to predict wireless airtime?

*Answers: 1 — so broadcast and multicast applications work across hops; a router would block them. 2 — no, that's the trade: narrower channel, less noise, more range, less speed. 3 — it's not on the mesh; a mesh address starts `10.41.`. 4 — CGNAT drops inbound traffic, so nothing can reach it; use an outbound-dialled overlay like BLOS. 5 — feature: it reserved its address and DHCP range and restarted to apply them. 6 — the USB data cable from the Pi to the HAT; the 40-pin header doesn't carry it. 7 — each radio hop is encrypted, but every node decrypts and re-encrypts, so any node in the path can read everything; that is not end-to-end. 8 — the country code, which defaults to US, and therefore the band and duty-cycle behaviour. 9 — capture-side stalls: samples dropped before the encoder, which your own monitor never shows. 10 — because packet/link/tunnel overhead, retransmissions and other traffic also consume capacity; codec bitrate alone does not establish voice reliability.*

---

## What the sources don't cover

Honest gaps, so you know where this guide stops being authoritative:

- **Regional channel tables are now available** from the vendor driver; national applicability and the installed image's driver version still need checking (src: gh-morse-driver @ dot11ah/s1g_channels_rules.c).
- **No `iperf3` throughput figures at any channel width.** The single published field test used a phone speed-test app, and its author says so.
- **The talk-group gap is resolved in code:** five groups share `239.192.41.1` at the listed ports; they are compile-time constants, not a YAML group list (src: gh-openmanetd @ internal/config/multicast.go). Adding groups requires code/build work.
- **Starlink's WAN MTU is unknown**, which matters because BLOS stacks WireGuard (1500) and VXLAN (1450) on top of it.
- **Whole-node measurements remain absent**, but vendor component/kit figures and assumed budgets now exist (src: ext-power-figures).
- **The older source contradictions are now bounded:** 8 MHz default/advice remains contextual; newer code fixes PTT TTL at 32 and the package init script uses `/etc/openmanetd/config.yml`. Installed images may lag (src: gh-openmanetd @ internal/config/multicast.go) (src: gh-openmanet-packages @ openmanetd/files/openmanetd.init).
- **The Raspberry Pi 5 is unsupported**, and no roadmap says when that changes.
- **No measured latency** through either a mesh hop or a BLOS tunnel.

## Sources

All OpenMANET-specific claims come from the project's own repositories and documentation, snapshotted and pinned when this guide was written:

- **gh-openmanet-docs**: the [OpenMANET documentation](https://openmanet.github.io/docs/) (index, firmware, hardware, hardware/raspberry-pi, hardware/halowlink2, hardware/heltec, hardware/cameras, initial-setup, initial-setup/raspberry-pi, networking, blos, comms, comms/how-it-works, comms/setup, comms/atak-voice-plugin, gnss, openmanetd, openmanetd/protobuf-api, web-ui, adsb-to-cot, range-testing, troubleshooting)
- **gh-openmanet-firmware**: the [OpenMANET firmware repository](https://github.com/OpenMANET/firmware) (README)
- **gh-openmanetd**, **gh-openmanet-packages**, **gh-openvlm** and **gh-openmanet-protobufs**: the openmanetd, packages, OpenVLM and protobufs repositories in the [OpenMANET GitHub organisation](https://github.com/OpenMANET) (openmanetd README, example_config.yml, docs/api-authentication.md, docs/mesh-join-qr.md; morse-micro/MODULE_PARAMETERS.md; docs/vlm-overview.md; protobufs README)
- **gh-morse-driver**: the Morse Micro driver source (dot11ah/s1g_channels_rules.c)
- **ext-starlink-third-party-integration** and **ext-power-figures**: Starlink's third-party router integration notes (bypass mode, CGNAT, Mini power and specifications) and vendor power figures

General networking and radio background is standard material and uncited.

## Where to go next

Having read this, the [HaLow build]({% link docs/builds/halow.md %}) will make sense: it puts two OpenMANET nodes together for France and the EU. From there, [HaLow ↔ LoRa bridging]({% link docs/builds/halow-bridging.md %}) links the mesh with LoRa radios, [RNode]({% link docs/builds/rnode.md %}) adds Reticulum on top, and [Regulations]({% link docs/guides/regulations.md %}) covers the radio rules.

