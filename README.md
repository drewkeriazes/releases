# Releases

Downloads for the apps I build. Each app has its own section below, with links to its newest version. Every
version stays on the [Releases page](https://github.com/drewkeriazes/releases/releases), tagged `<app>/...`.

## SnowboardAnywhere

Snowboard on real mountains, rebuilt at 1:1 from public data: lidar terrain, real trees, and the real lifts, runs
and buildings. Ride Vail top to bottom, take the chairs back up, race your own ghost, or outrun the snow monster.

### Browser game (Windows and Apple Silicon Macs)

<!-- latest:snowboardanywhere/web -->
**Latest: 0.1.2** (2026-12-10): [Windows](https://github.com/drewkeriazes/releases/releases/download/snowboardanywhere/web/0.1.2/SnowboardAnywhere-win.zip) | [Mac (Apple Silicon)](https://github.com/drewkeriazes/releases/releases/download/snowboardanywhere/web/0.1.2/SnowboardAnywhere-mac.zip) | [Notes](https://github.com/drewkeriazes/releases/releases/tag/snowboardanywhere/web/0.1.2)
<!-- /latest -->

**Windows** (10 or 11, about 1 GB free):

1. Download **SnowboardAnywhere-win.zip** above.
2. Right-click the zip > **Extract All** > **Extract**.
3. Open the `SnowboardAnywhere-win` folder and double-click **SnowboardAnywhere.exe**.
4. If Windows says "Windows protected your PC": **More info**, then **Run anyway** (the exe is not code-signed).
5. The first launch downloads Vail in a black window (about 270 MB, a few minutes), then the game opens in your
   browser. Leave the black window open while you play; close it to quit. More resorts: **Change resort** on the
   main menu.

**Mac** (Apple Silicon, M1 or newer): download **SnowboardAnywhere-mac.zip**, double-click it, then double-click
**SnowboardAnywhere** in the folder it makes. The first time, macOS blocks it because it is not signed by an Apple
developer: open **System Settings** > **Privacy & Security**, click **Open Anyway** next to "SnowboardAnywhere",
and open it again. Close the Terminal window to quit.

**Updating:** download the newest zip and extract it, then move the `packs` folder from your old folder into the
new one so your resorts don't download again.

### Unity version (work in progress)

The native version, still being built. It opens on an empty sky until its resort list is done, so the browser game
is the one to play for now.

<!-- latest:snowboardanywhere/unity -->
**Latest: 0.3.40** (2026-12-23): [Windows](https://github.com/drewkeriazes/releases/releases/download/snowboardanywhere/unity/0.3.40/SnowboardAnywhere-Unity-0.3.40-win.zip) | [Mac (Apple Silicon)](https://github.com/drewkeriazes/releases/releases/download/snowboardanywhere/unity/0.3.40/SnowboardAnywhere-Unity-0.3.40-mac.zip) | [SHA256 sums](https://github.com/drewkeriazes/releases/releases/download/snowboardanywhere/unity/0.3.40/SHA256SUMS.txt) | [Notes](https://github.com/drewkeriazes/releases/releases/tag/snowboardanywhere/unity/0.3.40)
<!-- /latest -->

### Resorts

The games download resorts by themselves. The resort files are kept here too, as releases tagged
`snowboardanywhere/packs/<resort>/v<N>`.

### Data sources and licences

The resort packs are built from these sources. OpenStreetMap-derived parts of a pack (`features.json`: runs, lifts,
buildings, roads, water, names; the groomed-run and run-direction masks) are a derivative of OpenStreetMap and are
available under the [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/). The rest is public
domain or CC BY 4.0 as listed.

- Elevation and lidar: U.S. Geological Survey 3D Elevation Program (public domain)
- Terrain tiles: Mapterhorn, built from USGS 3DEP in the US and from national elevation models elsewhere (credit per
  pack in `meta.json` attribution)
- Imagery: USDA NAIP via Microsoft Planetary Computer (public domain)
- Vegetation type, cover and height: LANDFIRE, USGS and U.S. Forest Service (public domain)
- Geographic names: USGS GNIS (public domain); town names and sizes: US Census Bureau Gazetteer and population
  estimates (public domain)
- Map data © OpenStreetMap contributors, ODbL; ski area data: OpenSkiMap.org
- Land cover: © ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021) processed by ESA
  WorldCover consortium (CC BY 4.0)
- Canopy height: Lang, Jetz, Schindler, Wegner, "A high-resolution canopy height model of the Earth", Nature Ecology &
  Evolution 7, 1778-1789 (2023), ETH Global Sentinel-2 10 m Canopy Height 2020 (CC BY 4.0)

Each pack's own list is in its `meta.json` (`attribution`). Resort names are used as facts; no resort trademarks or
trail map artwork are included.

## Terms

The apps here are free to download and play. See [TERMS.md](TERMS.md) for what you may do with them.
