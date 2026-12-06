# Oreo cursor sources

Alexey Varfolomeev created the Oreo cursor artwork. The original
[AUTHORS](AUTHORS) and [GNU GPL version 2 license](LICENSE) accompany
the cursor artwork in this directory.

The SVG templates come from `projects/oreo-cursors/generator/oreo_base_cursors/`
in the [Plainroot maintainer’s dotfiles](https://github.com/alexinasra/mydotfiles/tree/469b8c513405eff7abfa7a43d14a2d09a41fe8d9/projects/oreo-cursors).
The referenced templates retain the original contents under the `.svg` extension.
Appearance replaces their color and opacity tokens when generating a theme.

The manifest records each frame’s SVG basename, X and Y hotspots on the
32-pixel reference grid, and delay in milliseconds. Hotspots, frame order, and
delays come from the 32-pixel Oreo Xcursor configurations. The alias map
preserves the original Xcursor names and covers the Wayland cursor-shape
protocol, including its version 2 shapes.
