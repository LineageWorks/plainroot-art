# Plainroot Art — v4.0 staging.5

Unified artwork workspace for LineageWorks/plainroot-art. Desktop v3 baseline, Snake v6, Blocks v5, Breaker approved v2 and draft v3, Relay artwork v1.0.0 (starter archived), and Weather v1.0.0 visual release are included. DasCapital Identity 1.0.0 is a separate identity artwork release; it does not approve or implement the Plainroot UI kit in DasCapital. Gameplay artwork is not supplied. See ASSET-MANIFEST.json and IDENTITY.md.

`4.0 staging.5` is a staging revision, not a release. Release it only after the assets have been integrated into their actual consumer interfaces and reviewed in the running applications.

## Install

Requires Meson >= 0.60 and Ninja.

```sh
meson setup build --prefix=/usr/local
meson install -C build
```

For a staged package: `DESTDIR="$PWD/stage" meson install -C build`. Enable optional collections with `-Dgames=true`, `-Ddevelopment_assets=true`, or `-Dsource_artwork=true` at setup. Default installs themes, raster wallpapers, branding, Oreo cursor sources, and metadata. The license installs under `share/licenses/plainroot-art/`. Refresh icon caches after installation if required by the desktop. Game paths are proposed and not yet integrated with game executables. Meson setup and the install plan were verified with Meson 1.9.1.

With `-Dicon_themes=true`, Calculator, Editor, File Manager, RSS, and Terminal
also install their launch icons in the freedesktop `hicolor` fallback theme.
Plainroot Light and Plainroot Dark still take precedence when selected.

Appearance uses the SVG templates and hotspot manifest installed under
`share/plainroot-art/cursors/oreo/`. That collection includes its own
[license and source information](cursors/oreo/README.md). Use
`-Dcursor_sources=false` to omit the collection from the install.

Unless an asset has a separate notice, original artwork and other copyrightable material in this repository that Lineage Works has the rights to license are offered under CC BY-SA 4.0. Attribute it to Lineage Works and Plainroot Art, link to the license, and identify modifications when redistributing it. Share adapted material under CC BY-SA 4.0. The license does not grant third-party rights or trademark rights; preserve any asset-specific notices. Source records and their limits are listed in `CREDITS.md` and `ASSET-MANIFEST.json`.

The wallpaper products are the raster PNGs in `wallpaper-originals/`, installed under `share/backgrounds/plainroot/`. The matching SVGs in `wallpapers/` are source wrappers and are not installed as product wallpapers. C2PA metadata embedded in the wallpaper PNGs records generation with OpenAI Media Service / ChatGPT `gpt-image`; the metadata signatures have not been independently validated.

Enable Weather asset installation with `-Dplugins=true`. Assets install under `share/plainroot-art/plugins/weather/`; reference boards and the desktop entry are not installed. Weather executable and global hicolor icon integration are outside this asset-only installation.

DasCapital identity candidate installs with `-Ddevelopment_assets=true` under `share/plainroot-art/games/dascapital/`.

Relay v1.0.0 installs with `-Dgames=true`; historical starter artwork and guides install only with `-Ddevelopment_assets=true`.

The [Modeler Visual Profile 10](design-system/applications/modeler/v1.0/README.md)
SVGs are a static review candidate kept in the source tree. See the
[handoff](design-system/applications/modeler/v1.0/HANDOFF.md) for verification
and outstanding review gates.

## OBS Studio

The Plainroot OBS streaming collections are in `streaming/obs-studio/`. Enable optional installation with `-Dstreaming=true`. Copy the installed collection from `share/plainroot-art/streaming/obs-studio/` to a permanent writable user directory before running `python3 prepare.py`, then import the generated JSON in OBS. See its README.txt for capture and chat setup.

## Social media

The [Facebook Page kit](social/facebook/) includes the Plainroot DE avatar, cover, and Page copy.
