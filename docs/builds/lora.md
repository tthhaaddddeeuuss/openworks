---
title: LoRa
parent: Builds
nav_order: 1
---

# LoRa
{: .no_toc }

Draft
{: .label .label-yellow }

Long-range, low-power radio for sending short messages over several kilometres without any infrastructure.
{: .fs-6 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
1. TOC
{:toc}
</details>

---

## Overview

LoRa (short for *long range*) is a radio modulation designed for sending small amounts of data over long distances using very little power. It runs in licence-free sub-GHz bands, such as 868 MHz in Europe and 915 MHz in North America.

The trade-off is speed: LoRa carries kilobits per second, not megabits. That is plenty for text messages, GPS positions and sensor readings, but not for voice or video.

## Why it suits off-grid comms

- **Range:** a few kilometres between handheld nodes, and much further between well-placed antennas with a clear line of sight.
- **Low power:** nodes can run for days on a small battery, or indefinitely on a small solar panel.
- **Cheap hardware:** ready-made boards with a LoRa radio, a microcontroller and often GPS are widely available.
- **Mesh-friendly:** open source firmware lets nodes relay messages for each other, extending coverage.

## Hardware

| Component | Purpose | Notes |
|:----------|:--------|:------|
| LoRa board | Radio and microcontroller | Choose the frequency band that is legal where you live |
| Antenna | Range | Must match the board's frequency band |
| Battery | Portable power | |
| Solar panel | Fixed or relay nodes | Optional |

## Software

Open source firmware and messaging apps for LoRa mesh networks. List the firmware and apps this build uses here.

{: .warning }
LoRa uses shared licence-free bands with limits on transmit power and duty cycle. Check the rules for your country before transmitting.

## Status and next steps

- [ ] Choose hardware
- [ ] Flash firmware and test between two nodes
- [ ] Range test
- [ ] Document the build
