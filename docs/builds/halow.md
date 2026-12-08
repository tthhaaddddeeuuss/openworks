---
title: HaLow
parent: Builds
nav_order: 2
---

# HaLow
{: .no_toc }

Draft
{: .label .label-yellow }

Long-range Wi-Fi in sub-GHz bands, fast enough to carry ordinary IP traffic between off-grid nodes.
{: .fs-6 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
1. TOC
{:toc}
</details>

---

## Overview

Wi-Fi HaLow is the IEEE 802.11ah standard. It runs below 1 GHz, which gives it much longer range and better penetration through walls and foliage than ordinary 2.4 GHz or 5 GHz Wi-Fi.

Unlike LoRa, HaLow carries normal IP networking at speeds from hundreds of kilobits to several megabits per second. That makes it possible to run familiar applications such as chat, file sharing, maps and voice over a local network with no internet connection. Projects such as OpenMANET use HaLow to build mobile mesh networks.

## Why it suits off-grid comms

- **IP networking:** standard apps and protocols work over it.
- **Range:** around a kilometre or more between nodes, depending on antennas and terrain.
- **Bandwidth:** much higher than LoRa, enough for voice and small images.
- **Mesh:** with mesh routing, nodes can relay traffic to cover a wider area.

## Hardware

| Component | Purpose | Notes |
|:----------|:--------|:------|
| HaLow radio module | 802.11ah link | Choose the frequency band that is legal where you live |
| Single-board computer | Runs the node's operating system and routing | |
| Antenna | Range | Must match the radio's frequency band |
| Power | Battery or solar | Budget for the computer as well as the radio |

## Software

Operating system, mesh routing and the applications this build runs. List them here.

{: .warning }
HaLow channels, bandwidths and transmit power limits differ between countries. Check the rules where you live before transmitting.

## Status and next steps

- [ ] Choose radio and computer
- [ ] Set up a two-node link
- [ ] Add mesh routing
- [ ] Range and throughput tests
- [ ] Document the build
