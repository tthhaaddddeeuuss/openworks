---
title: Builds
nav_order: 3
has_children: true
permalink: /docs/builds/
---

# Builds

Five off-grid communication builds. Start with LoRa for a phone-paired radio or explore Tracker for on-board positioning.

| Build | What it is | Status |
| --- | --- | --- |
| [LoRa]({% link docs/builds/lora.md %}) | A body-worn 868 MHz Meshtastic radio in a Hammond aluminium box, paired to iPhone or iPad through iTAK | Build plan, print files ready |
| [Tracker]({% link docs/builds/tracker.md %}) | An 868 MHz Meshtastic radio with on-board GNSS and a Taoglas TS.16.0111 antenna | Interactive assembly guide and Rev C print files available |
| [HaLow]({% link docs/builds/halow.md %}) | A two-node OpenMANET Wi-Fi HaLow mesh on Raspberry Pi 4, with [LoRa bridging]({% link docs/builds/halow-bridging.md %}) options | Experiment: EU HaLow is unproven |
| [Ridar]({% link docs/builds/ridar.md %}) | A receive-only Remote ID and ADS-B box that feeds an ATAK map on Android, with its [code]({% link docs/builds/ridar-code.md %}) | Firmware not yet tested on hardware |
| [RNode]({% link docs/builds/rnode.md %}) | Reticulum over a €20 Heltec LoRa radio, as an encrypted layer across HaLow, LoRa and the internet | Research notes and test plan |

{: .tip }
To add a new build, copy `_templates/build-template.md` from the repository into `docs/builds/` and fill it in.
