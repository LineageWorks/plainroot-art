# Plainroot Art — v4.0 staging.5

Unified artwork workspace for LineageWorks/plainroot-art. Desktop v3 baseline, Snake v6, Blocks v5, Breaker approved v2 and draft v3, Relay artwork v1.0.0 (starter archived). Weather v1.0.0 visual release included; DasCapital Identity 1.0.0 is included as a production candidate pending visual approval; gameplay artwork is not supplied. See ASSET-MANIFEST.json and IDENTITY.md.

## Install

Requires Meson >= 0.60 and Ninja.

```sh
meson setup build --prefix=/usr/local
meson install -C build
```

For a staged package: `DESTDIR="$PWD/stage" meson install -C build`. Enable optional collections with `-Dgames=true`, `-Ddevelopment_assets=true`, or `-Dsource_artwork=true` at setup. Default installs themes, raster wallpapers, branding and metadata. Refresh icon caches after installation if required by the desktop. Game paths are proposed and not yet integrated with game executables. Meson configuration has not been executed in the authoring environment.

Master SVG content must remain unchanged. Drafts are excluded from default installation. No artwork license has been selected here.

Enable Weather asset installation with `-Dplugins=true`. Assets install under `share/plainroot-art/plugins/weather/`; reference boards and the desktop entry are not installed. Weather executable and global hicolor icon integration are outside this asset-only installation.

DasCapital identity candidate installs with `-Ddevelopment_assets=true` under `share/plainroot-art/games/dascapital/`.

Relay v1.0.0 installs with `-Dgames=true`; historical starter artwork and guides install only with `-Ddevelopment_assets=true`.

## OBS Studio

Plainroot OBS v1.3 is in `streaming/obs-studio/`. Enable optional installation with `-Dstreaming=true`. Copy the installed collection from `share/plainroot-art/streaming/obs-studio/` to a permanent writable user directory before running `python3 prepare.py`, then import the generated JSON in OBS. See its README.txt for capture and chat setup.
