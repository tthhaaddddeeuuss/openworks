---
title: Regulations
parent: Guides
nav_order: 2
---

# Regulations
{: .no_toc }

Draft
{: .label .label-yellow }

Radio rules for off-grid builds in France and the EU.
{: .fs-6 .fw-300 }

---

## 868 MHz LoRa in France and the EU

These limits apply to the [LoRa build]({% link docs/builds/lora.md %}) and any other Meshtastic radio on the EU\_868 region.

Meshtastic's EU\_868 region uses 869.40–869.65 MHz at up to 27 dBm ERP with a 10% duty cycle, which is licence-free in France as a short-range device band. The firmware enforces the duty cycle on a rolling hour; never enable "Override Duty Cycle Limit" ([Meshtastic LoRa config](https://meshtastic.org/docs/configuration/radio/lora/)).

| Parameter | Value | Practical effect |
| --- | --- | --- |
| Sub-band | ETSI band P, 869.40–869.65 MHz ([TTN EU868 summary](https://www.thethingsnetwork.org/docs/lorawan/regional-parameters/eu868/)) | One frequency slot only, centre 869.525 MHz ([radio settings](https://meshtastic.org/docs/overview/radio-settings/)) |
| Max power | 500 mW (27 dBm) ERP | RAK4631 tops out at 22 dBm, so EUDs are always compliant with normal antennas |
| Duty cycle | 10% per rolling hour | 360 s of airtime per node per hour; TAK traffic must stay lean |
| Bandwidth | 250 kHz wide | SHORT\_TURBO and LONG\_TURBO (500 kHz) cannot be used; SHORT\_FAST and MEDIUM\_FAST (250 kHz) fit |

ERP check, used for every antenna choice:

```text
ERP (dBm) = TX power (dBm) + antenna gain (dBi) − cable loss (dB) − 2.15
```

- LoRa EUD with the Taoglas TD.95.6H31: 22 dBm + 1.33 dBi − 0.3 dB − 2.15 ≈ 20.9 dBm ERP, under the 27 dBm limit. On the RAK4631's 22 dBm, antennas up to about 7 dBi stay legal.

Preset airtime matters because of the 10% limit: SHORT\_FAST moves about 10.9 kbps and MEDIUM\_FAST about 3.5 kbps, against 1.1 kbps for the default LONG\_FAST ([preset table](https://d-central.tech/fr/meshtastic-modem-presets/)). A faster preset means shorter packets, more messages per hour, and less range per hop.

This is a summary of published limits, not legal advice; check ARCEP's current SRD decision before raising TX power or fitting a higher-gain antenna.
