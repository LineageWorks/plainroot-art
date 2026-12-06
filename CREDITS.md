# Attribution and provenance

## License scope

Lineage Works offers original Plainroot Art material that it has the right to
license under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
This does not license third-party material or grant trademark rights. Preserve
asset-specific notices; those notices control when they differ from the
repository default. On 2026-12-05, the project owner confirmed that they
generated the original Plainroot artwork. They designated it for this license
with attribution to Lineage Works.

Suggested attribution for an unmodified original asset:

> Lineage Works, Plainroot Art, *[collection or asset name]*, CC BY-SA 4.0.

Link to the license and describe modifications when redistributing an adapted
asset. Share adapted material under CC BY-SA 4.0 as its terms require.

## Recorded sources

- Oreo cursor artwork by Alexey Varfolomeev is distributed with its own
  [GNU GPL version 2 license](cursors/oreo/LICENSE) and [original credits](cursors/oreo/AUTHORS).
  The import revision and changes are documented with the
  [cursor source collection](cursors/oreo/README.md).
- The 24 raster files in `wallpaper-originals/` contain embedded C2PA metadata
  that reports creation and conversion by OpenAI Media Service API using
  ChatGPT `gpt-image` on 2026-11-21. This records the generation tool, not the
  prompt author or a complete chain of custody. The C2PA signatures have not
  been independently validated.
- Three optional Weather reference boards contain embedded C2PA metadata
  reporting ChatGPT `gpt-image` generation on 2026-12-04. These are references,
  not the procedural Weather product scenes.
- Imported collection archives and their SHA-256 digests are listed in
  `ASSET-MANIFEST.json`. The extracted collection documentation does not name
  individual creators for every archive. The original archive files are not
  present in this checkout, so their full contents and any archive-only notices
  could not be rechecked here. Record additional creator or source details if
  they become available; do not infer them from filenames.

The editable SVG wallpaper wrappers in `wallpapers/` embed the raster wallpaper
assets and are source material. The PNGs in `wallpaper-originals/` are the
product wallpapers installed by Meson.

## Release gate

Version `4.0-staging.5` remains a staging revision. Before promoting it to a
release, integrate the approved assets into the actual consumer UI, inspect
them in the running applications, and complete any outstanding source or
rights records. DasCapital UI-kit approval and implementation are separate
work and are not included in this gate.
