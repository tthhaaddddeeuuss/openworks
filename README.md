# OpenWorks

Open source builds for off-grid communications.

**Read the site: <https://tthhaaddddeeuuss.github.io/openworks/>**

## Builds

- **[LoRa](https://tthhaaddddeeuuss.github.io/openworks/docs/builds/lora.html)**: one body-worn 868 MHz Meshtastic radio in a rugged aluminium box, paired to an iPhone or iPad through iTAK.
- **[Tracker](https://tthhaaddddeeuuss.github.io/openworks/docs/builds/tracker.html)** pairs the 868 MHz radio with an on-board GNSS receiver and a separate Taoglas TS.16.0111 antenna.
- **[HaLow](https://tthhaaddddeeuuss.github.io/openworks/docs/builds/halow.html)**: a two-node Wi-Fi HaLow mesh on OpenMANET, built on a Raspberry Pi 4.
- **[Ridar](https://tthhaaddddeeuuss.github.io/openworks/docs/builds/ridar.html)**: a receive-only box that puts Remote ID drones and ADS-B aircraft on an ATAK map.
- **[RNode](https://tthhaaddddeeuuss.github.io/openworks/docs/builds/rnode.html)**: Reticulum over a €20 LoRa radio, spanning HaLow, LoRa and the internet.

Variants of the builds that are not on the site yet are kept in [`variants/`](variants/).

All builds are drafts written for builders in France and the EU. Ideas and corrections are welcome: see [Contributing](https://tthhaaddddeeuuss.github.io/openworks/docs/contributing.html).

## Working on the site

The site is built with [Jekyll](https://jekyllrb.com/) and [Just the Docs](https://just-the-docs.com/), and published to GitHub Pages by `.github/workflows/pages.yml` on every push to `main`. Pages live in `docs/`, and downloadable files and 3D views in `assets/`.

```bash
bundle install
bundle exec jekyll serve
```

Then open <http://localhost:4000/openworks/>.
