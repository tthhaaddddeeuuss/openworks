---
title: Knobs
parent: Hardware
nav_order: 2
---

# Knobs
{: .no_toc }

Draft
{: .label .label-yellow }

Black industrial knobs for the Grayhill 56 series rotary switch, the power switch on the LoRa radio.
{: .fs-6 .fw-300 }

This procurement report (December 2026) lists knobs with a 1/8" bore that can be bought one at a time for delivery in France.

---

## Recommendation

**Default choice for the power switch: Kilo DDS-50-4-6**, the knob used in the [LoRa build]({% link docs/builds/lora.md %}). It is black matte anodised aluminium with a knurled grip and an arrow on its 17.4 mm skirt, made for a 1/8" shaft and clamped with two 6-32 set screws. It costs €14.44 at DigiKey France, with 14 in stock. The skirt hides the bushing nut, and the arrow shows ON or OFF at a glance.

- **Plastic alternative:** Grayhill 11K5028-JMNB, Grayhill's own black nylon bar-pointer knob, €12.53 at DigiKey France (225 in stock). It was designed for Grayhill's 1/8" shafts and clamps with set screws, and its 27.7 mm bar makes ON and OFF easy to read, even with gloves.
- **True mil-spec look:** EHC MS91528-1P1B, a matte-black pointer, €9.49 at Farnell France. Farnell France showed only 1 unit (US stock, 25-week lead time), so order it now or treat it as a bonus. The MS91528-1F1B (skirted, arrow on a dial, €11.87, 30 in stock) is the in-stock mil-spec fallback.
- **Cheapest test part:** Davies 1400-R, a black phenolic pointer for €2.61 (484 in stock).

One DigiKey France basket of those (about €62) passes the €50 free-delivery threshold and arrives duty-paid in about 3 days.

## What the knob has to fit

The Grayhill 56 has a **1/8" (3.175 mm) flatted shaft** on a 1/4-28 bushing. Only knobs sold with a 1/8" bore will fit. A 3 mm metric bore is too tight, and 4 mm or 6 mm bores are too loose. Check two numbers with calipers before ordering a batch: how far the shaft sticks out, and the panel thickness.

| Feature | Grayhill 56 value | What the knob needs |
| --- | --- | --- |
| Shaft diameter | Ø 0.125" ± 0.002 (3.18 mm), zinc die-cast ([datasheet](https://www.mouser.com/datasheet/2/626/grhls00363_1-2289344.pdf)) | 1/8" (3.175 mm) bore. Tighten set screws gently: zinc is soft |
| Shaft profile | Flatted. The flat sits opposite pole 1's contact position | A set screw on the flat lines the pointer up. Push-on D-bore knobs must match Grayhill's flat |
| Shaft length | 9.53 mm "actuator length" ([DigiKey](https://www.digikey.com/en/products/detail/grayhill-inc/56SDP36-01-1-AJS/4118982), [Arrow](https://www.arrow.com/en/products/56sd36-01-1-ajs/grayhill.html)) | Grip depth of about 8 mm is enough. Collet knobs also fit |
| Bushing and nut | 1/4-28 UNF, 6.35 mm thread length. Nut is 0.375" (9.5 mm) across flats and 2.26 mm thick, with a tooth lockwasher | A skirt whose recess is wider than about 11 mm hides the nut. Without one, the nut stays visible |
| Operating torque | 0.064 N·m max ([Arrow](https://www.arrow.com/en/products/56sd36-01-1-ajs/grayhill.html)) | Knobs of 12 to 18 mm are plenty. Larger skirts help with gloves and look more "mil" |
| Detent | 30° or 36° between positions | For on/off, use a pointer or arrow so the state reads at a glance |

A set screw is the safer choice for prototypes. It bites on the flat, survives re-fitting, and needs no special tool.

## All the options

Eleven black knobs are made with a 1/8" bore and can be bought one at a time for delivery in France. They are grouped as Grayhill, mil-spec, metal, then budget and other. Prices are per piece at quantity 1, excluding VAT, and were checked on 2 December 2026. Stock changes daily.

| Knob | Style | Body | Size (mm) | Fixing | €/pc ex VAT | Stock seen | Where to buy (order code) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Grayhill 11K5028-JMNB](https://www.digikey.fr/en/products/detail/grayhill-inc/11K5028-JMNB/1860233) — plastic alternative | Bar pointer | Black nylon | 27.7 long, about 18 tall ([dims](https://www.arrow.com/en/products/11k5028-kmnb/grayhill)) | Metal insert, set screws | 12.53 | 225 | DigiKey FR GH7662-ND; RS 878-0268 |
| [Grayhill 11K5015-JMNB](https://www.digikey.fr/en/products/detail/grayhill-inc/11K5015-JMNB/1534742) | Knurled, skirt with arrow | Black nylon | 22.7 skirt, 16.8 tall | Metal insert, set screws | 9.91 | 152 | DigiKey FR GH7337-ND |
| [Grayhill 11K5015-JCNB](https://www.digikey.fr/en/products/detail/grayhill-inc/11K5015-JCNB/2677916) | Same as above | Black nylon | 22.7 skirt, 16.8 tall | Push-on spring clip | 5.98 | 405 | DigiKey FR GH7630-ND; Mouser 706-11K5015-JCNB |
| [EHC MS91528-1P1B](https://fr.farnell.com/ehc-electronic-hardware/ms91528-1p1b/pointer-bar-knob-3-175mm/dp/3848899) — mil-spec | MIL pointer, matte | Black plastic | 17.8 body, about 26 long, about 15.5 tall | 2 set screws | 9.49 | 1 (US stock), 25-week lead time | Farnell FR 3848899 |
| [EHC MS91528-1F1B](https://fr.farnell.com/ehc-electronic-hardware/ms91528-1f1b/round-skirted-knob-w-arrow-ind/dp/4690760) — mil-spec | Skirted, dial with arrow | Black plastic | 17.8 | 2 set screws | 11.87 | 30 | Farnell FR 4690760 |
| [EHC MS91528-1K1B](https://fr.farnell.com/ehc-electronic-hardware/ms91528-1k1b/round-pointer-skirted-knob-3-175mm/dp/4690783) — mil-spec | Skirted bar pointer | Black plastic | 17.8 | 2 set screws | 9.60 | 0, 24-week lead time | Farnell FR 4690783 |
| [Kilo DDS-50-4-6](https://www.digikey.fr/en/products/detail/kilo-international/DDS-50-4-6/305314) — default | Knurled, skirt with arrow | Black matte anodised aluminium | 12.7 grip, 17.4 skirt, 15.9 tall | 2 × 6-32 set screws | 14.44 | 14 | DigiKey FR 226-4020-ND |
| [Kilo DDS-75-4-6](https://www.digikey.fr/en/products/detail/kilo-international/DDS-75-4-6/305217) — metal | Same, larger | Black matte anodised aluminium | 19.1 grip, 25.4 skirt, 15.9 tall | 2 × 6-32 set screws | 15.53 | 22 | DigiKey FR 226-4038-ND |
| TE Alcoswitch KPN500B1/8 (9-1437622-3) — metal | Knurled with bar pointer | Black aluminium | 12.7 | Set screw | 35.91, minimum 3 | Partner stock | [Farnell FR 2974292](https://fr.farnell.com/c/fasteners-mechanical/knobs-accessories/knobs/prl/resultats/17) |
| [Davies 1400-R](https://www.digikey.fr/en/products/detail/davies-molding-llc/1400-R/6566344) — budget | Small knurled pointer | Black phenolic | 16.8, 10.4 tall | 8-32 set screw | 2.61 | 484 | DigiKey FR 1722-1121-ND; Mouser 5164-1400-R |
| [Elma 021-3220](https://fr.farnell.com/elma/021-3220/knob-black/dp/1209783) — European | Round collet knob with line | Gloss black nylon | 14.5 | Collet, no visible screw | 8.46 | 129 (+500) | Farnell FR 1209783 |

The mil-spec dimensions come from EHC's [MS91528 catalogue](https://www.scribd.com/document/642114708/Military-Knobs). In that part number, the "1" after the style letter means a 1/8" bore and "B" means matte black. The 1/4" versions (for example MS91528-1P2B) need the adapter described under fitting notes.

## Where to buy in France

All four big distributors sell single pieces with no minimum order. What differs is delivery cost on small orders. DigiKey is the easiest for this shortlist: it stocks the Grayhill, Kilo and Davies knobs and ships duty-paid.

| Distributor | Small-order delivery | Free above | Carries from the list |
| --- | --- | --- | --- |
| [DigiKey France](https://www.digikey.fr/en/maker/profiles/2c78e3833cc1422ba1029bcdef034066) | €18 under €50. Duty-paid (DDP) by UPS, about 3 days | €50 | Grayhill 11K, Kilo, Davies |
| [Mouser France](https://www.mouser.fr/allianceelectronics) | Fee under €50 (amount shown at checkout). Duty-paid (DDP) | €50 (most orders) | Grayhill 11K, Davies |
| [Farnell France](https://fr.farnell.com/elma/021-3220/knob-black/dp/1209783) | Free standard delivery from €50 on EU-stock items. EHC knobs ship from US stock in 5 to 7 working days, and their pages show €18 per order | €50 (EU stock) | EHC MS91528, Elma, TE Alcoswitch |
| [RS France](https://fr.rs-online.com/web/sc/) | €9.50 handling fee under €50 ex VAT for business accounts ([private-buyer site](https://fr.rs-online.com/web/content/a-propos-rs/sommaire/conditions-generales-vente-particuliers): €10.20 up to €60 incl. VAT) | €50 ex VAT | Grayhill 11K5028-JMNB (878-0268), TE KR104 adapter (782-1277) |
| [Don-Audio](https://www.don-audio.com/Shaft-Adapter-1-8-inch-to-1-4-inch) (Germany) | Shipping calculated at checkout | — | 1/8" → 1/4" adapter only |

The mil-spec EHC knobs have 24 to 25-week factory lead times. Whatever Farnell has in stock is all you can get quickly. Buy spares of whichever one you settle on.

## Fitting notes

- **Lining up the pointer:** turn the switch to OFF first. Then fit the knob so the pointer faces your OFF legend, and tighten the screw that sits on the flat. A second set screw, where the knob has one, goes on the round part of the shaft.
- **Imperial hex keys:** the Kilo and EHC knobs use 6-32 set screws, which take a 1/16" key. The Davies knob uses 8-32, which takes a 5/64" key. Order the keys with the knobs if your workshop is all-metric.
- **Push-on vs set screw:** the Grayhill "C" (spring clip) knobs press onto the flat. They are quick to swap, but test how well they grip on your shaft before trusting them in a field unit. The "M" versions (metal insert with set screws) are the robust choice.
- **Collet (Elma):** gives a clean top with no visible screw. It is tightened through the top with a small tool before the cap goes on, so plan the cap and nut cover from the Elma range.
- **Hiding the nut:** the MS91528-1P pointer has only a shallow recess (about 12.3 mm wide × 0.7 mm deep), so the nut and bushing stay visible beneath it. If you want the nut hidden, use a skirted knob (Kilo DDS, Grayhill 5015, MS91528-1F/1K).
- **Weather:** the knob does not seal anything. For an outdoor radio, use a 56-series switch with an "S" in the part number (shaft and panel seal). The "S" adds an O-ring inside the bushing and a seal washer at its base.
- **On/off stops:** if your switch is an adjustable-stop version (a "D" in the part number), set the stops to two positions so the pointer can't move past ON.
- **If you fall in love with a 1/4" knob:** a sleeve turns the 1/8" shaft into 1/4". Options are the TE KR104 (RS 782-1277, pack of 5 for about £5.87) or the Don-Audio ESA18T14 (aluminium, 5 mm tall, €0.85 ex VAT). That opens up the full 1/4" MS91528 range, such as MS91528-1P2B. The trade-off is a little play and a taller stack, so use it only for a knob you can't get in 1/8".

## Suggested prototype order

Two baskets let you put every style family on the panel side by side for about €112 ex VAT. The DigiKey basket ships free. The Farnell basket is optional, for the mil-spec look.

| Basket | Line | Qty | €/pc | Line € |
| --- | --- | --- | --- | --- |
| DigiKey France | Grayhill 11K5028-JMNB pointer | 2 | 12.53 | 25.06 |
| DigiKey France | Kilo DDS-50-4-6 aluminium | 2 | 14.44 | 28.88 |
| DigiKey France | Davies 1400-R phenolic | 3 | 2.61 | 7.83 |
| **DigiKey total** | Free delivery (≥ €50), duty-paid |  |  | **61.77** |
| Farnell France (optional) | EHC MS91528-1P1B mil pointer | 1 | 9.49 | 9.49 |
| Farnell France (optional) | EHC MS91528-1F1B mil skirted arrow | 2 | 11.87 | 23.74 |
| Farnell France (optional) | Elma 021-3220 collet | 2 | 8.46 | 16.92 |
| **Farnell total** | Expect the €18 US-stock charge for the EHC lines |  |  | **50.15** |

- [ ] Measure how far the shaft sticks out past the bushing, and the panel thickness
- [ ] Order the DigiKey basket, plus a 1/16" and a 5/64" hex key
- [ ] Decide on the mil-spec look now: Farnell held only 1 MS91528-1P1B, and restocks take about 25 weeks
- [ ] After the fit test, order 5 to 10 of the winner (price breaks at 5 and 10) plus spares

## Sources

- Grayhill Series 56 datasheet (shaft, bushing, nut, seal): [Mouser PDF](https://www.mouser.com/datasheet/2/626/grhls00363_1-2289344.pdf)
- Series 56 actuator length, torque, thread length: [DigiKey 56SDP36-01-1-AJS](https://www.digikey.com/en/products/detail/grayhill-inc/56SDP36-01-1-AJS/4118982), [Arrow 56SD36-01-1-AJS](https://www.arrow.com/en/products/56sd36-01-1-ajs/grayhill.html)
- Grayhill 11K knob ordering code (J = 1/8", C = spring clip, M = set screw): [Grayhill control knob datasheet](https://www.mouser.com/datasheet/2/626/Control%20Knob%20Accessories%20Encoder-349350.pdf)
- MS91528 dimensions and part-number key: [EHC military knob catalogue](https://www.scribd.com/document/642114708/Military-Knobs)
- Product, price and stock pages: linked from each row of the options table (checked 2 Dec 2026)
- Adapters: [RS KR104](https://uk.rs-online.com/web/p/rotary-switch-knobs/7821277), [Don-Audio ESA18T14](https://www.don-audio.com/Shaft-Adapter-1-8-inch-to-1-4-inch)
