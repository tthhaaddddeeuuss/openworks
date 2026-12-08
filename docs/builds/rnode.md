---
title: RNode
parent: Builds
nav_order: 4
---

# RNode
{: .no_toc }

Draft
{: .label .label-yellow }

An open source LoRa radio interface for the Reticulum network stack.
{: .fs-6 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
1. TOC
{:toc}
</details>

---

## Overview

RNode is open source firmware and hardware that turns a LoRa board into a general-purpose radio modem. It is designed to work with [Reticulum](https://reticulum.network/), an open networking stack for building encrypted, resilient networks over almost any medium, including LoRa, packet radio, Wi-Fi and serial links.

The RNode firmware can be installed on a range of common LoRa development boards, so you can build one from readily available parts instead of buying dedicated hardware.

## Why it suits off-grid comms

- **Encrypted by default:** Reticulum encrypts traffic end to end.
- **No central servers:** nodes find routes to each other on their own.
- **Works over mixed links:** a network can combine LoRa, Wi-Fi and other connections.
- **Apps available:** messaging apps built on Reticulum can use an RNode as their radio.

## Hardware

| Component | Purpose | Notes |
|:----------|:--------|:------|
| Supported LoRa board | Radio | Check the RNode firmware's list of supported boards |
| Antenna | Range | Must match the board's frequency band |
| Computer or phone | Runs Reticulum and apps | Connects to the RNode over USB or Bluetooth |
| Battery | Portable power | Optional |

## Software

- **RNode firmware**, installed on the board with the `rnodeconf` tool.
- **Reticulum**, running on the computer or phone.
- **Messaging and other apps** built on Reticulum.

{: .warning }
RNode transmits in the same licence-free bands as other LoRa devices. Set the frequency and power to values that are legal where you live.

## Status and next steps

- [ ] Choose a supported board
- [ ] Flash the RNode firmware
- [ ] Connect it to Reticulum and send a test message
- [ ] Document the build
