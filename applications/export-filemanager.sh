#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
for theme in light dark; do
 case "$theme" in light) target=Plainroot-Light;; dark) target=Plainroot-Dark;; esac
 for size in 16 24 32 48 64 96 128 256; do
 case "$size" in 16|24) variant=micro;; 32|48) variant=compact;; *) variant=original;; esac
 out="applications/png/$theme/$size/plainroot-filemanager.png"
 mkdir -p "$(dirname "$out")" "icons/$target/${size}x${size}/apps"
 inkscape "applications/svg/$variant/$theme/plainroot-filemanager.svg" --export-filename="$out" --export-width="$size" --export-height="$size"
 cp "$out" "icons/$target/${size}x${size}/apps/plainroot-filemanager.png"
 done
done
