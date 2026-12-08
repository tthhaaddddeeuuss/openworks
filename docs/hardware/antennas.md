---
title: Antennas
parent: Hardware
nav_order: 1
---

# Antennas
{: .no_toc }

Draft
{: .label .label-yellow }

Screw-on antennas for OpenMANET nodes: 868 MHz LoRa and HaLow, Wi-Fi, Bluetooth, GPS and ADS-B.
{: .fs-6 .fw-300 }

This procurement survey (December 2026) compares Taoglas, Southwest Antennas (SWA) and a few specialist parts, with prices from EU distributors for builders in France.

---

## Top picks

Taoglas covers every band here for €4–€51 a piece. Southwest Antennas (SWA) is rugged but costs US$150–525 and is mostly built for the US 902–928 MHz band.

- **LoRa / HaLow:** keep the Alfa AOA-868-5ACM for fixed nodes. Use the Taoglas TD.95.6H31 for the same screw-on N mount.
- **Wi-Fi:** Taoglas GW.49.A153 covers 2.4, 5 and 6 GHz in one IP67 dipole.
- **Bluetooth:** Taoglas GW.15.2113 for SMA sockets, or GW.39.A153 for RP-SMA and outdoor use.
- **GPS:** keep the Waveshare Q23 used in the [LoRa build]({% link docs/builds/lora.md %}) (L1/L2/L5, US$15.99); the Taoglas TS.16.0111 is the screw-on Taoglas alternative.
- **ADS-B (RIDAR):** the Taoglas PC1900 plugs straight into the ADSBee 1090U's U.FL inside a plastic case (€3.43 at Mouser FR). Outside, use the ADSBee maker's IP67 sleeve dipole on an SMA bulkhead.

Prices are per piece at quantity 1, ex VAT, from EU distributor listings in December 2026. SWA prices are US list prices before shipping and import duty.

## LoRa / HaLow (868 MHz)

The Taoglas TD.95.6H31 matches the Alfa's screw-on N mount at lower gain and needs no ground plane. The Meteor FW.86.B.NTY.M also screws onto N, but needs a metal ground plane.

| Buy | Part | Coverage, gain, size | Connector | Pros | Cons | Price (ex VAT, qty 1) |
| :-: | --- | --- | --- | --- | --- | --- |
|  | [Alfa AOA-868-5ACM](https://www.alfa.com.tw/products/aoa-868-5acm) (used in the LoRa build) | 863–870 MHz omni, 5 dBi, 180 × 22 mm | N-male, screws straight on | Compact, 5 dBi, no cable, very cheap | VSWR spec only ≤ 2.0 | €8.58 ([Getic](https://www.getic.com/product/alfa-lora-halow-antenna-868mhz-5-dbi), VAT status not shown) |
| ✓ | [Taoglas TD.95.6H31 Blade](https://www.digikey.ie/en/products/detail/taoglas-limited/TD-95-6H31/13534304) | 868/915 MHz dipole, 1.33 dBi, 57% efficiency, 228 mm, IP67 | N-male, screws straight on | Same setup as the Alfa, no ground plane needed, Taoglas lists mesh networks as a use | About 3.7 dB less peak gain than the Alfa | €14.21 (DigiKey IE) |
| ✓ | [Taoglas TI.89.B](https://www.mouser.li/new/taoglas/taoglas-ti-89-b-antennas) (new) | 860–930 MHz dipole, 1.8–2.07 dBi listed, Ø13 × 180 mm, IP67; also sold in white | SMA-male, fixed straight | Ground-independent dipole, so no metal plate needed; one part covers 863–870 and 902–928 MHz; 23 mm shorter than the TI.82 | Not hinged; efficiency not published on the pages checked; new part, not yet priced at the EU distributors checked | Not listed yet |
| ✓ | [Taoglas TI.82.A113](https://www.taoglas.com/product/860-870mhz-ip67-terminal-antenna-smam-hinged-2/) | 862–874 MHz hinged terminal antenna, 86.3% efficiency and 2.0 dBi in free space (straight), 84–88% and up to 2.98 dBi on a 15 × 9 cm ground plane, 203 mm, IP67 | SMA-male, hinged | Same size, IP67 and hinged SMA as the older TI.84.A113, but about 1 dB more gain in free space; covers all EU HaLow channels | New part (datasheet July 2026), not yet listed at the EU distributors checked | Not listed yet; the TI.84.A113 is €9.92 (RS BE) as a fallback |
| ✓ | [Taoglas TI.85.2113](https://ie.rs-online.com/web/p/multi-band-antennas/2883890) | 860–870 MHz hinged dipole, up to 76% efficiency, 198 mm | SMA-male, hinged | Cheapest decent dipole | No IP rating, indoor use | €5.67 (RS IE) |
| ✓ | [Taoglas FW.86.B.SMA.M Meteor](https://www.digikey.it/en/products/detail/taoglas-limited/FW-86-B-SMA-M/6362785) | 850–890 MHz flexible whip monopole, 2.82 dBi and over 70% efficiency on a 30 × 30 cm ground plane, 240 mm, IP65 | SMA-male, screws straight on | Flexible steel-core whip shrugs off knocks; fits SMA radios directly | Needs a metal enclosure or plate as ground plane; Taoglas recommends the TI.18 where there is none | €14.10 (DigiKey IT) |
| ✓ | [Taoglas FW.86.B.NTY.M Meteor](https://www.digikey.gr/en/products/detail/taoglas-limited/FW-86-B-NTY-M/7035227) | Same 868 MHz whip, 3.5 dBi listed, 243 mm, IP67 | N-male, screws straight on | Same N mount as the Alfa, fully weatherproof | Needs a metal ground plane, unlike the Alfa | €18.11 (DigiKey GR) |
| ✓ | [Taoglas FW.79.SMA.A Meteor](https://www.mouser.co.uk/taoglas-fw-79-meteor-antennas) (new) | 700–930 MHz flexible monopole, 1.54–3.25 dBi peak across its bands, overmoulded polyurethane, IP67 | SMA-male, screws straight on | One part covers 863–870 MHz and 902–928 MHz; fully weatherproof | Monopole, so it relies on a ground plane; new part with few stockists | €15.72 (Mouser BE) |
| ✓ | [Taoglas GSK.868.A.1E1 gooseneck](https://www.taoglas.com/product/gsk-868-ism-lora-868-mhz-flexible-gooseneck-antenna/) | 862–874 MHz omni dipole on a flexible gooseneck, 92.2% efficiency, 1.77 dBi peak, 370 mm long, Ø18 mm, 126 g, IP68 | SMA-male, screws straight on | Omni dipole, so no aiming; bends upright from any socket angle; covers all EU HaLow channels; IP68 | 370 mm long; new part (released Nov 2026), not yet listed at the EU distributors checked; gain test setup not stated | Not listed yet |
|  | [SWA 1001-244](https://southwestantennas.com/products/omni-antennas/omni-antenna-half-wave-dipole-698-970-mhz-20-dbi-integrated-sealed-rf-coaxial-gooseneck) | 698–970 MHz half-wave dipole, 2.0 dBi, sealed gooseneck waterproof to 20 m | N-male, non-rotating | Very rugged, covers 868 MHz fully | 2 dBi at about 20× the Alfa's price | US$189 list (SWA) |
|  | [SWA 1001-387 Ultra-Flex 863–928 MHz](https://southwestantennas.com/products/dipole/omni-antenna-half-wave-dipole-969-1206-mhz-19-dbi-1001-387) | 863–928 MHz half-wave dipole, 2.2 dBi peak at 903 MHz but about 1 dBi peak (about −0.4 dBi at the horizon) near 868 MHz | N-male, non-rotating | Spring base survives knocks on portable and vehicle nodes; no ground plane needed; same N mount as the Alfa | Tuned towards 900 MHz: about 1 dBi peak at 868 MHz, roughly 4 dB below the Alfa; price not published | US$279 list (SWA) |
|  | [SWA Ultra-Flex 700–970 MHz](https://southwestantennas.com/) | Half-wave dipole, 2.07 dBi, sealed spring base | Not published | Same spring base, wider band that includes 868 MHz | Only a homepage listing so far | Ask SWA |

The Meteor FW.95 is the 915 MHz version of the FW.86 and does not cover EU 868 MHz.

## Wi-Fi (2.4 GHz and dual-band)

The Taoglas GW.49.A153 is the best all-round Wi-Fi pick: three bands, IP67 and €12. SWA's options are worth it only for the 6 dBi collinear or a 2×2 MIMO radome.

| Buy | Part | Coverage, gain, size | Connector | Pros | Cons | Price (ex VAT, qty 1) |
| :-: | --- | --- | --- | --- | --- | --- |
| ✓ | [Taoglas GW.49.A153](https://www.digikey.es/en/products/detail/taoglas-limited/GW-49-A153/21777718) | 2.4 / 4.9–5.85 / 5.925–7.125 GHz dipole, 2.58 / 3.8 / 1.54 dBi, 123.7 mm, IP67 | RP-SMA-male, hinged | Covers Wi-Fi 6/7 bands, weatherproof, very efficient at 2.4 GHz | RP-SMA only | €12.31 (DigiKey ES) |
| ✓ | [Taoglas GW.39.A153](https://www.taoglas.com/datasheets/GW.39.A153.pdf) (new) | 2.4–2.5 GHz dipole, 95.7% efficiency and 2.63 dBi in free space (straight), up to 3.94 dBi bent; 75–88% on a 15 × 9 cm ground plane; Ø12.9 × 123 mm, IP67 | RP-SMA-male, hinged | More efficient than the GW.29.A153 it replaces (95.7% vs 83.5% in free space), outdoor-rated | 2.4 GHz only, RP-SMA only; new part (datasheet July 2026), not yet listed at the EU distributors checked | Not listed yet; the [GW.29.A153](https://www.digikey.fr/en/products/detail/taoglas-limited/GW-29-A153/21777704) is €14.27 (DigiKey FR) as a fallback |
| ✓ | [Taoglas GW.34.5153](https://www.digikey.fr/en/products/detail/taoglas-limited/GW-34-5153/11197048) | 2.4–2.5 GHz dipole, sold as 5 dBi (some listings say 4.22 dBi), 198 mm | RP-SMA-male, tilt | Most gain in a screw-on antenna, about €4 | No IP rating, gain figures disagree | €4.32 (DigiKey FR) |
| ✓ | [Taoglas TU.66.3131](https://www.digikey.ie/en/products/detail/taoglas-limited/TU-66-3131/27533713) | 600–7125 MHz wideband, 43.6–53.2% efficiency at 2.3–2.69 GHz on a metal box, 125 mm, IP67 | SMA-male | One antenna for cellular, Wi-Fi and Bluetooth | About 2 dB less efficient than a dedicated 2.4 GHz dipole | €17.87 (DigiKey IE) |
|  | [SWA 1001-102](https://southwestantennas.com/omni-antennas/dual-band/1001-102) | 2.1–2.5 / 4.4–5.9 GHz half-wave dipole, 2.1 / 2.5 dBi | SMA-male | Rugged, covers 2.4 and 5 GHz | Over 10× the price of the GW.49 | US$189 list (SWA) |
|  | [SWA 1085-157](https://southwestantennas.com/omni-antennas/4-section-collinear/1085-157) | 2.2–2.5 GHz 4-section collinear, 6 dBi, weatherproof sealed spring base | N-male | Most 2.4 GHz gain here, built for vehicles and masts | N connector, high price | US$338 list (SWA) |
|  | [SWA 1055-278](https://southwestantennas.com/mimo-antennas/omni-mimo/1055-278) | 2×2 MIMO omni, ±45° slant, 2.1–2.5 GHz, 2.6 dBi | 2 × SMA-female | Both MIMO antennas in one radome for a 2×2 Wi-Fi radio | SWA's own listings disagree on gain (2.6 vs 2.9 dBi) and price | US$525 list (SWA product page) |

## Bluetooth (2.4 GHz)

The Taoglas GW.15.2113 is the pick for an SMA socket at about €4. Every antenna in the Wi-Fi table also covers Bluetooth: the GW.39.A153 is the outdoor RP-SMA choice, and the TU.66.3131 works but loses about 2 dB.

| Buy | Part | Coverage, gain, size | Connector | Pros | Cons | Price (ex VAT, qty 1) |
| :-: | --- | --- | --- | --- | --- | --- |
| ✓ | [Taoglas GW.15.2113](https://www.digikey.it/en/products/detail/taoglas-limited/GW-15-2113/2332689) | 2.4–2.5 GHz dipole, about 2 dBi, up to 85% efficiency, 108 mm | SMA-male, hinged | Cheap and efficient, works with or without a ground plane | No IP rating; datasheet versions disagree on gain (2 vs 6 dBi) | €4.21 (DigiKey IT) |
| ✓ | [Taoglas GW.11.A113](https://www.digikey.ie/en/products/detail/taoglas-limited/GW-11-A113/11197113) | 2.4 GHz dipole, 2.3 dBi, 84 mm | SMA-male, tilt | Shortest option here | No IP rating | €4.72 (DigiKey IE) |
| ✓ | Taoglas GW.11.A153 | RP-SMA version of the GW.11, 80% efficiency across 2401–2480 MHz | RP-SMA-male | Compact, for RP-SMA radios | No IP rating | Price not checked |
|  | [SWA 1001-068 Ultra-Flex](https://southwestantennas.com/omni-antennas/ultra-flex-dipole/1001-068) | 2.1–2.5 GHz dipole, 2.1 dBi, about 6 in tall, sealed spring base | SMA-male, non-rotating | Survives knocks, submersible once mated | US$164 for 2 dBi | US$164 list (SWA) |
|  | [SWA 1001-048](https://southwestantennas.com/products/omni-antennas/omni-antenna-half-wave-dipole-21-25-ghz-25-dbi) | 2.1–2.5 GHz half-wave dipole, 2.5 dBi, compact | Recessed SMA-male | Small and rugged | High price for a plain dipole | US$153 list (SWA) |

Avoid the tiny Taoglas GW.26 monopole: it measured 35.6% efficiency and 0.99 dBi on a 150 × 90 mm ground plane.

## GPS / GNSS

The Waveshare Q23 used in the [LoRa build]({% link docs/builds/lora.md %}) is the cheapest option here at US$15.99, and the only screw-on antenna covering L1, L2 and L5. The Taoglas TS.16.0111 is the closest Taoglas equivalent, but it is L1 only and costs over 3× as much.

| Buy | Part | Coverage, gain, size | Connector | Pros | Cons | Price (ex VAT, qty 1) |
| :-: | --- | --- | --- | --- | --- | --- |
|  | [Waveshare Q23 GNSS Helical Antenna](https://www.waveshare.com/gnss-helical-antenna.htm?sku=35087) (used in the LoRa build) | Active quadrifilar helix, GPS L1/L2/L5 plus BDS, GLONASS and Galileo; 2 dB antenna gain, 28 dB LNA, noise figure < 1.5 dB; 56 × 23 mm, IP67 | SMA-male, screws straight on | Triple-band in a slim screw-on body, cheapest here, accepts 3.3–16 V bias at 13 mA | Needs bias voltage; bought from Waveshare in US$ plus shipping; magnetic base and cable sold separately | US$15.99 (Waveshare) |
| ✓ | [Taoglas TS.16.0111 Accura](https://www.digikey.it/en/products/detail/taoglas-limited/TS-16-0111/22470063) | Active GPS/GLONASS/Galileo/BeiDou L1 plus L-band, direct mount, IP67 | SMA-male, screws straight on | No cable, all four constellations | Needs bias voltage; L1 band only; over 3× the Q23's price | €50.58 (DigiKey IT) |
| ✓ | [Taoglas TS.15.0111](https://www.digikey.at/en/products/detail/taoglas-limited/TS-15-0111/22470051) | Passive version of the TS.16: GPS L1, Galileo E1, GLONASS G1, BeiDou B1 plus L-band | SMA-male, screws straight on | Needs no bias voltage | Passive: keep it right at the receiver; out of stock at DigiKey AT | €50.63 (DigiKey AT) |
|  | [SWA 1027-010](https://southwestantennas.com/gps-antennas/gps-passive-l1/1027-010) | Passive GPS L1 (±10.23 MHz) quadrifilar helix, +1.5 dBic, sealed 3.42 in gooseneck, waterproof to 20 m | SMA-male, non-rotating | Very rugged, no ground plane or bias needed | GPS L1 only, over 4× the TS.16 | US$261 list (SWA) |

## ADS-B (1090 MHz)

For the [Ridar build]({% link docs/builds/ridar.md %}). The ADSBee 1090U takes its 1090 MHz antenna on a U.FL socket. Inside a plastic case, a Taoglas PC1900 or FXUB1900 plugs straight in. On a metal case, or for more range, fit a U.FL-to-SMA bulkhead pigtail once and screw an SMA-male antenna onto it. Mount any of them vertical: ADS-B is vertically polarised.

| Buy | Part | Coverage, gain, size | Connector | Pros | Cons | Price (ex VAT, qty 1) |
| :-: | --- | --- | --- | --- | --- | --- |
|  | [Taoglas PC1900.07.0100AQ](https://www.mouser.fr/c/?q=PC1900) (new) | 978/1090 MHz rigid PCB antenna, 80 × 12 × 0.86 mm, vertical feed. Its horizontal-feed twin, the PC1910, measures 58.2% efficiency and 1.71 dBi peak at 1090 MHz on 3 mm ABS | U.FL (I-PEX MHF I) on a 100 mm cable | Plugs straight into the ADSBee's U.FL: no pigtail or bulkhead; goes in the same Mouser FR order as the other Taoglas parts | Only inside a plastic case; about 2.4 dB average loss at 1090 MHz; the figures are the PC1910's | €3.43 (Mouser FR, 217 in stock) |
|  | [Taoglas FXUB1900.07.0100AQ](https://www.mouser.fr/c/?q=FXUB1900) (new) | 978/1090 MHz flexible PCB antenna, 80 × 12 × 0.24 mm, vertical feed, up to 57% efficiency | U.FL (I-PEX MHF I) on a 100 mm cable | Thin and flexible, so it follows a curved case wall | Only inside a plastic case; efficiency figure comes from a reseller page | €3.05 (Mouser FR, 215 in stock) |
|  | [ADSBee 1090 MHz PCB antenna](https://pantsforbirds.com/product/1090mhz-pcb-antenna/) | 1090 MHz PCB antenna, 9 × 1 cm, 0 dBi listed, foam adhesive backing | U.FL | From the ADSBee's maker | 0 dBi; US shop, so shipping and import VAT come on top | US$6 (PantsForBirds) |
|  | [ADSBee 1090 MHz waterproof sleeve dipole](https://pantsforbirds.com/product/1090mhz-waterproof-sleeve-dipole-antenna/) | 1090 MHz sleeve dipole, 2 dBi, IP67 | SMA-male | The ADSBee maker's own outdoor antenna; IP67; cheap | Length not listed; US shop, so shipping and import VAT come on top; needs the U.FL-to-SMA pigtail | US$10 (PantsForBirds, 245 in stock) |
|  | [Nooelec 1090 MHz ADS-B antenna](https://www.nooelec.com/store/1090mhz-ads-b-antenna-5dbi-sma.html) | 1090 MHz, 5 dBi listed, VSWR ≤ 1.5, 19 cm, 20 g | SMA-male, flexible elbow | Most gain in a screw-on size; light and cheap | No weatherproofing stated; US shop, free shipping only over US$100 | US$9.95 (Nooelec) |
|  | [WiMo TEN-90](https://www.wimo.com/en/antennas/receive-antennas/ads-b-antennas/ten-90) | Small outdoor ADS-B antenna, about 6 dB gain, steel sleeve over the base, wall clamp included | SMA-female (socket) | German seller, so no import duties; outdoor-rated; ships in 1–2 days | Needs an SMA male-to-male adapter or short cable to fit an SMA bulkhead | €49.90 incl. VAT (WiMo) |
|  | [SWA 1001-216 Ultra-Flex](https://rfmw.com/products/detail/1001216-southwest-antennas/695091/) | 1.0–1.5 GHz half-wave dipole, 2.15 dBi peak, 77° vertical beamwidth, 223 mm, 68 g | SMA-male, non-rotating | Sealed spring base bends ±90° and springs back; submersible once mated; no ground plane needed | Wideband, so it lets nearby cellular signals through; price not published | Ask RFMW or SWA |

- **868 MHz antennas don't reach 1090 MHz.** The wideband TU.66.3131 (600–7125 MHz) on the buying list does, so it can be a first test antenna once it arrives. Its efficiency at 1090 MHz isn't published.
- **Filter:** near GSM 900 or LTE masts, an inline band-pass filter can restore range. FlightAware's 1090-only filter passes 1080–1100 MHz with under 2.5 dB loss and over 30 dB rejection, SMA female to male. With no interference it only adds loss, so compare range with and without it.
- **Fixed site:** on a mast, a collinear such as the Jetvision A3 (4.8 dBi, from Germany) or the FlightAware 60 cm (5.5 dBi) reaches further toward the horizon but hears less overhead. Both have N-female connectors and are outside this page's screw-on scope.

## Notes before ordering

- **EU 868 MHz power:** most of 863–870 MHz is capped at 25 mW ERP, so check your sub-band. Extra antenna gain mainly helps reception, and transmit power should drop to stay legal.
- **HaLow band:** EU HaLow channels sit around 863–868 MHz. Check an antenna covers that range, not just 868–870 MHz.
- **Connector gender:** the Alfa, TD.95.6H31 and SWA 1001-244 are N-male and screw onto N-female.
- **SMA vs RP-SMA:** most Taoglas Wi-Fi parts are RP-SMA. Check the radio's socket before ordering.
- **Module gain limits:** some Wi-Fi and Bluetooth modules are certified only up to a set antenna gain. Check before fitting the 5 dBi GW.34 or a 6 dBi collinear.
- **Active GNSS antennas** need DC bias, typically 3–5 V, sent up the coax by the receiver. Check the GNSS module supplies it. Passive antennas need a very short cable.
- **SWA pricing:** US list prices for 1–9 units, before shipping, duty and VAT to France. For the 863–928 MHz Ultra-Flex, ask sales@southwestantennas.com for a price.
- **Distributor prices** vary by country site. Check DigiKey FR, Mouser FR or RS FR before ordering.
- **Prototype order:** every part with a ✓ in the Buy column can come from Mouser FR, which stocks or has on order all of them, ships DDP (customs duties included) and delivers free over €75.

## Sources

Each part name in the tables links to the distributor or maker page its price comes from. Datasheets and spec pages used for performance figures:

- [Alfa AOA-868-5ACM spec sheet (Rokland)](https://store.rokland.com/collections/helium-868-mhz-antennas-eu868/products/alfa-aoa-868-5acm-5-dbi-omni-outdoor-868-mhz-802-11ah-mini-antenna-for-lora-halow-application)
- [Taoglas TD.95.6H31 datasheet](https://www.farnell.com/datasheets/3797212.pdf)
- [Taoglas TU.66.3131 datasheet](https://www.taoglas.com/datasheets/TU.66.3131.pdf)
- [Taoglas GW.29.A153 datasheet](https://www.taoglas.com/datasheets/GW.29.A153.pdf)
- [Taoglas GW.49.A153 datasheet](https://docs.rs-online.com/d600/A700000014456738.pdf)
- [Taoglas GW.15.2113 datasheet](https://static.chipdip.ru/lib/935/DOC044935051.pdf)
- [Taoglas GW.11.A113 datasheet](https://www.farnell.com/datasheets/3797208.pdf)
- [Taoglas Accura GNSS direct-mount series](https://www.mouser.in/en/c/?marcom=114677557)
- [SWA homepage (863–928 and 700–970 MHz Ultra-Flex listings)](https://southwestantennas.com/)
- [SWA omni MIMO range](https://southwestantennas.com/products/omni-mimo)
- [Taoglas FW.86.B.SMA.M datasheet](https://static6.arrow.com/aropdfconversion/61c2f8ba8b366f05992ae822858944ef5bad57be/fw.86.b.sma.m.pdf)
- [Taoglas FW.79.SMA.A datasheet](https://www.taoglas.com/datasheets/FW.79.SMA.A.pdf)
- [Waveshare GNSS helical antenna (Q23) specs](https://openelab.io/pl/products/waveshare-gnss-multi-band-quadrifilar-helix-antenna)
- SWA 1001-387 datasheet, doc 217-0001-1353 Rev 0 (13 Aug 2026), supplied by SWA
- [Taoglas TI.82.A113 datasheet](https://www.taoglas.com/datasheets/TI.82.A113.pdf)
- [Taoglas GSK.868.A.1E1 datasheet](https://www.taoglas.com/datasheets/GSK.868.A.1E1.pdf)
- [Taoglas GW.39.A153 datasheet](https://www.taoglas.com/datasheets/GW.39.A153.pdf)
- [Taoglas TI.89.B series page (Mouser)](https://www.mouser.li/new/taoglas/taoglas-ti-89-b-antennas)
- [Taoglas PC1910 datasheet (1090 MHz efficiency and gain)](https://www.taoglas.com/datasheets/PC1910.07.0100AQ.pdf)
- [Taoglas FXUB1910 product page (Westward Sales)](https://westwardsales.com/taoglas-fxub1910-ads-b-antenna)
- [SWA 1001-216 datasheet](https://www.rfmw.com/datasheets/southwest/217-0001-1227_Rev_0_Data_Sheet_for_1001-216.pdf)
- [FlightAware 1090 MHz-only band-pass filter announcement](https://discussions.flightaware.com/t/announcing-the-new-1090-mhz-only-bandpass-filter/45287)
- [RTL-SDR.com review of the FlightAware antenna and filter](https://www.rtl-sdr.com/review-flightaware-ads-b-antenna-and-filter/)
- [Jetvision A3 product sheet](https://webshop.jetvision.de/wp-content/uploads/Productsheet_1090_67305.pdf)
