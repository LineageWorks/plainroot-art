# Plainroot Weather — implementation guide v1.0

Widget first; use available logical size, not device type. Minimal 96x96, compact 240x120, standard 320x240, wide 480x200, extended 480x360. Use Plainroot UI native controls where available; no API compatibility is assumed.

## Scenes
Use scene-manifest.json to select a static full-resolution WebP or complete SVG scene. Select orientation by aspect ratio; use cover only for minor differences. Keep text separate, with contrast scrim as needed. Replace the static scene when weather or local time changes. Dynamic atmospheric layers, transitions and animation are outside v1.0 scope.

## Weather data
Map provider codes to semantic conditions; use local sunrise/sunset and time zone, not system clock alone. Unknown conditions use cloudy; missing values use an em dash. Cache last successful forecast and show stale/offline status. Refresh every 30 minutes by default, respecting provider limits. Never present mockup data as live.

## Theme and accessibility
Use tokens.json; follow system theme, allow override. Minimum 4.5:1 normal text contrast, keyboard navigation, accessible condition labels, no color-only meaning, locale-aware units and time. Use symbolic icons for panels. Install icon assets under the hicolor theme directories; integration must be tested in the target DE.

## Asset provenance and limitations
Reference boards are generated concept artwork. Production scenes are independently composed procedural vector interpretations, not exact reproductions of the painterly reference. Some extra condition icons are aliases; symbolic variants are automated monochrome conversions and require visual review. No application code, provider integration or DE testing is included.
