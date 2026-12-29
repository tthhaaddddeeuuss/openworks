# OpenWorks drawing template

Use the [LoRa print sheet](../../assets/drawings/top-plates/OW-1455J-101.pdf) as a worked example. The [nine-sheet set](../../assets/drawings/top-plates/OW-1455J-top-plates.pdf) has one bookmark per part. The [fabrication inventory](../../assets/README.md#top-plate) links each sheet to its model and any shop documents.

## One-page connector guide

[Sheet 100](../../assets/drawings/top-plates/OW-1455J-connectors.pdf) shows the LoRa and Tracker plates from outside at 3:4. A, B and C correspond to openings 1, 2 and 3. Select a plate to open its drawing or alternate STL. Select a checked RF part to open the corresponding [connector table](../../docs/hardware/rf-connectors.md).

[connectors.py](connectors.py) reuses the nine faces in [plates.py](plates.py). The twin Amphenol STL uses the Ø6.60 and 8.64 square pattern from 114 on the centres from 112. The separate [archived 114 index 02](https://github.com/tthhaaddddeeuuss/openworks/blob/c1be6a59aa96f6113f64fb9c5e5581c8378b6d16/variants/tracker-top-n-sma-flange/README.md) retains the QAXIAL and Telegärtner holes. Keep that row pinned to its original files.

Check marks follow the build notes for each plate. The SMA alternatives compare nominal barrel and screw clearances with the panel, bezel and extrusion. A 2.5 mm screw centred on an 8.60 square is about 0.028 mm off centre in each Ø2.70 hole on an 8.64 square. Allow for printing tolerances. Check seals, thread engagement, DC continuity for GNSS and cable routing on real parts.

## Reading the top plate sheets

The principal view looks at the outside face. X increases to the right, Y increases towards the upper long edge and the origin is at the centre of the plate. The rear view reverses X. In section A-A the outer face is up. Dimensions are in mm. The three circled numbers refer to the opening schedule.

The border is zoned for review. The title block shows the drawing number, issue date, drawing index, source commit and design status. These A3 sheets use third-angle projection and a nominal scale of 2:1. Detail views carry their own scale. Sheets 103, 201 and 211 include a 1:1 outside outline. Print at actual size and verify the 100 mm bar before using that outline. All other views are for reference.

### Source map

The first seven sheets use [source revision 85992f7](https://github.com/tthhaaddddeeuuss/openworks/tree/85992f7f28b157eb04c3e0f2afb847d9fad24247). Index 02 consolidates the machining notes on 102 and the full-size outlines on 103 and 201. The three main LoRa plates have distinct USB-C cutouts. H runs from the lower tangent to the flat.

| Drawing | Part and source | Interface to check |
| --- | --- | --- |
| 101 | [LoRa Rev D print](../../assets/files/lora/hammond1455J_endplate_D_top_LORA-PWR-USB.stl) | USB-C Ø16.00, H 15.15 |
| 102 | [Rev D STEP](../../assets/files/lora/hammond1455J_endplate_D_top_LORA-PWR-USB_CNC.step) and [CNC spec](../../assets/drawings/top-plates/OW-1455J-102.pdf) | USB-C Ø15.85, H 15.05, both +0.05/0 after anodising |
| 103 | [Stock spec](../../assets/drawings/top-plates/OW-1455J-103.pdf) and [supplied panel model](../../assets/mockups/models/hammond1455J_end_panel.stl) | USB-C Ø15.80, H 15.00. Panel thickness 1.50 nominal, 1.524 modelled |
| 201 | [Tracker Rev C](../../docs/builds/tracker.md) and [Tracker spec](../../assets/drawings/top-plates/OW-1455J-201.pdf) | GNSS SMA at X +26.50. Confirm both antennas clear the cap |
| 111 | [N flange](../../variants/lora-top-n-flange/README.md) | Confirm flange pattern and nut clearance |
| 112 | [Twin SMA](../../variants/lora-top-sma-flange/README.md) | IMS jacks only. The twin Amphenol STL uses Ø6.60 bores. |
| 113 | [Twin TNC](../../variants/lora-top-tnc-flange/README.md) | Fit study. Verify the assumed flange pitch and O-ring squeeze |
| [114](../../assets/drawings/top-plates/OW-1455J-114.pdf) | [Tracker N and SMA flanges](../../variants/tracker-top-n-sma-flange/README.md) · [source 3ca8a9c](https://github.com/tthhaaddddeeuuss/openworks/tree/3ca8a9c11828de4f51eda87eccbc01d2dbb85941/variants/tracker-top-n-sma-flange) | Index 03 uses front-mounted IMS N and Amphenol SMA flanges. Check the 23.75 spacings and the rotary at X +2.75. |
| [211](../../assets/drawings/top-plates/OW-1455J-211.pdf) | [Tracker rear SMA flange](../../variants/tracker-top-sma-flange/README.md) · [source 5876b59](https://github.com/tthhaaddddeeuuss/openworks/tree/5876b59667c68f19fb2d389d10db1f443f307547/variants/tracker-top-sma-flange) | Check the Ø6.60 opening and four Ø2.70 holes on an 8.64 square. Use the 1:1 outline to check the flange. |

The [LoRa build guide](../../docs/builds/lora.md) describes the enclosure, switch and socket. For machining Rev D send the STEP and sheet 102 together. Prototype dimensions are nominal. The drawings do not establish physical fit, a seal rating or machining tolerances for the other plates.

## Bottom plates and sleds

The [four bottom plates](../../assets/drawings/bottom-plates/OW-1455J-bottom-plates.pdf) and [two carrier sleds](../../assets/drawings/sleds/OW-sleds.pdf) use the same frame and title block. Index 01 records [source revision e1881d6](https://github.com/tthhaaddddeeuuss/openworks/tree/e1881d638ca3a9445e399af7919719f13b2486ea). Select the matching build files in the [inventory](../../assets/README.md#bottom-plate).

| Drawing | Part and source | Interface to check |
| --- | --- | --- |
| [301](../../assets/drawings/bottom-plates/OW-1455J-301.pdf) | [Blank BLE plate](../../assets/files/lora/hammond1455J_endplate_D_blank.stl) for LoRa and Tracker | Keep the antenna area clear. Check pairing with the case closed. |
| [311](../../assets/drawings/bottom-plates/OW-1455J-311.pdf) | [CAZN E10T](../../variants/lora-bottom-cazn-hex/README.md) | Check the 23.70 cup across flats, nut seat and Ø16.10 round floor bore. |
| [312](../../assets/drawings/bottom-plates/OW-1455J-312.pdf) | [Amphenol MUSBR-M5C1](../../variants/lora-bottom-usbc/README.md) | Check the gasket and flush fit in the 0.80 rear pocket. |
| [313](../../assets/drawings/bottom-plates/OW-1455J-313.pdf) | [Archived MUSBR-M1CB](../../variants/lora-bottom-usbc/README.md#options-explored-and-set-aside) | The study STL has an 18.80 × 5.30 opening and plain screw holes. Button heads protrude. |
| [401](../../assets/drawings/sleds/OW-1455J-401.pdf) | [RAK19007 carrier](../../assets/files/lora/hammond1455J_carrier_sled_RAK19007.stl) for LoRa and Tracker | Check the offset hole, 1.50 tongues and clearance for the protected cell and tape. |
| [411](../../assets/drawings/sleds/OW-1455N-411.pdf) | [HaLow Rev B](../../variants/halow-vertical/README.md) | Trial the gauge and holder first. Drill all 20 holes and use one UPS pattern. |

The bottom plates use the top plate coordinates. For the deep CAZN well, read the 1:1 edges and the 2:1 sections separately. Section A-A passes through the hex corners. The second section shows the wall across the flats. The USB-C variants still need a trial assembly with the internal parts.

The sleds use 1:1 principal views. Read each coordinate table from the named face.

- **401** looks at the board side with the notch on the right. X starts at the left edge and Y increases up from the centreline. The STL prints board side down, so drawing Y is the negative of STL Y. The cell view reverses X. The cradle dimensions use the board coordinates.
- **411** keeps the [DXF](../../variants/halow-vertical/files/sled.dxf) coordinates. On A3 the component view is turned clockwise, with the antenna end to the right. X increases down the page and Y increases to the right. Use the separate [A4 drill template](../../variants/halow-vertical/files/template.svg) at actual size after checking both 50 mm bars. The structural part is sheet stock. The STL is for fit checks.

## Rebuild

Run from the repository root with Python 3.10 or later. These drawings were rendered with ReportLab 4.4.9 and checked with pdfplumber 0.11.9.

```sh
python3 -m pip install reportlab==4.4.9 pdfplumber==0.11.9 fonttools==4.61.1
python3 _templates/top-plates/drawing.py
python3 _templates/top-plates/connectors.py
python3 _templates/top-plates/check.py
python3 _templates/top-plates/parts.py
python3 _templates/top-plates/check_parts.py
```

The renderer looks for DIN Alternate Bold, Arial Narrow and Arial in the macOS supplemental fonts directory. Set `OW_FONTS` to a directory with the corresponding TTF files on another system. Without local TTF files, [sheet_fonts.py](sheet_fonts.py) reuses the print subsets embedded in the bottom plate and sled sets in memory. Rendering stops if a required character is missing. Supply the original fonts for additional characters.

- [plates.py](plates.py) holds each part's opening geometry, manufacturing route, revision and notes.
- [drawing.py](drawing.py) generates the six orthographic views, isometric, section, details, title block and table as vectors. It writes one PDF per drawing and a combined set under `assets/drawings/top-plates/`.
- [check.py](check.py) compares the drawing data with selected STL and STEP features. For sheet 103 it checks the uncut Hammond panel model and the three drilling dimensions separately. It measures the exported PDF view boxes, opening profiles, 1:1 scale bars and mounting patterns in both the individual sheets and the set. These checks cover the present family of centred plates.

[parts.py](parts.py) holds the additional part records and writes the two companion sets and individual sheets. [bottom.py](bottom.py) and [sleds.py](sleds.py) define their views and sections. [check_parts.py](check_parts.py) reads the six STLs, the HaLow DXF, each PDF and both sets. It checks selected profile dimensions, hole patterns, sheet sizes and labels. These checks cover nominal geometry. They do not establish physical fit, a seal or electrical performance.

To add a top plate, start from the nearest record in `PLATES`. Keep stations in left-to-right order as seen from outside. Update the source revision, index, sections and data checks for any new features. Rebuild, review the dimension leaders at A3 size and link the new PDF in the inventory.
