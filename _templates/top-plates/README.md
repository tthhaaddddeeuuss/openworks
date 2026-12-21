# OpenWorks top plate drawing template

Use the [LoRa print sheet](../../assets/drawings/top-plates/OW-1455J-101.pdf) as a worked example. The [seven-sheet set](../../assets/drawings/top-plates/OW-1455J-top-plates.pdf) has one bookmark per part. The [fabrication inventory](../../assets/README.md#top-plate) links each sheet to its model and any shop documents.

## Reading the sheets

The principal view looks at the outside face. X increases to the right, Y increases towards the upper long edge and the origin is at the centre of the plate. The rear view reverses X. In section A-A the outer face is up. Dimensions are in mm. The three circled numbers refer to the opening schedule.

The border is zoned for review. The title block shows the drawing number, issue date, drawing index, source commit and design status. These A3 sheets use third-angle projection and a nominal scale of 2:1. Detail views carry their own scale. Sheets 103 and 201 include a 1:1 outside outline. Print at actual size and verify the 100 mm bar before using that outline. All other views are for reference.

### Source map

The sheets use [source revision 85992f7](https://github.com/tthhaaddddeeuuss/openworks/tree/85992f7f28b157eb04c3e0f2afb847d9fad24247). Index 02 consolidates the machining notes on 102 and the full-size outlines on 103 and 201. The three main LoRa plates have distinct USB-C cutouts. H runs from the lower tangent to the flat.

| Drawing | Part and source | Interface to check |
| --- | --- | --- |
| 101 | [LoRa Rev D print](../../assets/files/lora/hammond1455J_endplate_D_top_LORA-PWR-USB.stl) | USB-C Ø16.00, H 15.15 |
| 102 | [Rev D STEP](../../assets/files/lora/hammond1455J_endplate_D_top_LORA-PWR-USB_CNC.step) and [CNC spec](../../assets/drawings/top-plates/OW-1455J-102.pdf) | USB-C Ø15.85, H 15.05, both +0.05/0 after anodising |
| 103 | [Stock spec](../../assets/drawings/top-plates/OW-1455J-103.pdf) and [supplied panel model](../../assets/mockups/models/hammond1455J_end_panel.stl) | USB-C Ø15.80, H 15.00. Panel thickness 1.50 nominal, 1.524 modelled |
| 201 | [Tracker Rev C](../../docs/builds/tracker.md) and [Tracker spec](../../assets/drawings/top-plates/OW-1455J-201.pdf) | GNSS SMA at X +26.50. Confirm both antennas clear the cap |
| 111 | [N flange](../../variants/lora-top-n-flange/README.md) | Confirm flange pattern and nut clearance |
| 112 | [Twin SMA](../../variants/lora-top-sma-flange/README.md) | Check plug passage through the Ø4.20 bores |
| 113 | [Twin TNC](../../variants/lora-top-tnc-flange/README.md) | Fit study. Verify the assumed flange pitch and O-ring squeeze |

The [LoRa build guide](../../docs/builds/lora.md) describes the enclosure, switch and socket. For machining Rev D send the STEP and sheet 102 together. Prototype dimensions are nominal. The drawings do not establish physical fit, a seal rating or machining tolerances for the other plates.

## Rebuild

Run from the repository root with Python 3.10 or later. These drawings were rendered with ReportLab 4.4.9 and checked with pdfplumber 0.11.9.

```sh
python3 -m pip install reportlab==4.4.9 pdfplumber==0.11.9
python3 _templates/top-plates/drawing.py
python3 _templates/top-plates/check.py
```

The renderer looks for DIN Alternate Bold, Arial Narrow and Arial in the macOS supplemental fonts directory. Set `OW_FONTS` to a directory with the corresponding TTF files on another system. The fallback uses ReportLab's Vera fonts. Review the labels after a font change.

- [plates.py](plates.py) holds each part's opening geometry, manufacturing route, revision and notes.
- [drawing.py](drawing.py) generates the six orthographic views, isometric, section, details, title block and table as vectors. It writes one PDF per drawing and a combined set under `assets/drawings/top-plates/`.
- [check.py](check.py) compares the drawing data with selected STL and STEP features. For sheet 103 it checks the uncut Hammond panel model and the three drilling dimensions separately. It measures the exported PDF view boxes, opening profiles, 1:1 scale bars and mounting patterns in both the individual sheets and the set. These checks cover the present family of centred plates.

To add a plate, start from the nearest record in `PLATES`. Keep stations in left-to-right order as seen from outside. Update the source revision, index, sections and data checks for any new features. Rebuild, review the dimension leaders at A3 size and link the new PDF in the inventory.
