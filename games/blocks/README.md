# Plainroot Blocks

A circuit-themed falling-block puzzle from Plainroot Games.

Each theme contains editable SVGs and 32 px and 64 px PNGs. Launcher PNGs also come in 24, 128, and 256 px. Each piece pairs its `cells` and `tiles` arrays by index in `assets.json`. Draw each tile at the matching cell. Coordinates start at the upper left. Rotate each tile texture with the piece so its traces stay aligned. The square forms a closed loop, the junction has three terminals, and the other shapes have two terminal pads.

Draw the landing outline at each predicted landing cell. When a row fills, play the six pulse frames from left to right before removing it. Stretch each pulse frame across the width of the completed row and draw it one cell high. The eight-cell-wide pulse artwork scales to the board width. The manifest gives suggested timings in milliseconds. Circuit patterns are decorative. A completed row clears when all its cells are filled.

The preview shows the finished tile patterns at board size and in close-up. Fine secondary branches connect to the main trace. Each tile has one miniature surface-mounted resistor, capacitor, or diode with copper solder pads. Only the main trace crosses cell boundaries.
