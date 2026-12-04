# Plainroot Snake assets

The snake is a routed circuit trace with side traces, plated nodes, twin optical sensors, and a tapered tail. The two themes use the Plainroot circuit motif and a sage, copper, and teal palette.

## Files

Each theme contains 14 base snake sprites, 16 extra gripper frames, nine pickups, ten icons, and a grid cell. Editable SVGs share a 64 × 64 viewBox. Game art has individual 32 and 64 px PNG exports. UI icons have 24, 32, and 64 px exports. The launcher icon has 32, 64, 128, and 256 px exports.

Each theme also includes a 64 px sprite atlas with matching JSON frame rectangles in pixels, measured from the top left. The two atlases have identical frame names and coordinates. Base frames use the same coordinates as v2. The atlas is 512 × 320. Existing v4 frame coordinates are preserved. Read its dimensions from the image when normalizing UVs.

## Pickup animation

The digital tongue is a two-finger gripper. Each heading has idle, deploy, open, grab, and retract poses. The frame names use the `tongue` prefix for compatibility. The deploy, open, and grab poses use the existing `peek`, `reach`, and `flick` frame suffixes.

The `animations` object in `atlas.json` gives the frame names and suggested durations in milliseconds. Trigger the sequence when the snake collects a pickup. On the `grab` event, draw a miniature of the collected pickup at the frame's `pickupAnchor` and follow the anchor on retract. The anchor is measured in pixels from the top left of the 64 × 64 head tile. For other tile sizes, scale the anchor by tile size divided by 64. The preview uses a miniature chip. Any pickup can use the same anchor.

## Direction conventions

- `head-east` faces right and joins the sprite to its west.
- `tail-connect-east` meets the next sprite at its east edge.
- `body-north-west` joins up and left. `body-north-east` joins up and right.
- `body-east-south` joins right and down. `body-south-west` joins down and left.
- Draw a snake piece into the full cell rectangle to align its edge connections. Sample exact frame rectangles when using the atlas. For filtered resizing, load the individual sprites to avoid sampling neighboring frames.

## Pickup score table

Add the pickup's score to the running game score and its growth to the snake's length. Each growth unit adds one body tile. Pick a pickup using the relative `spawnWeight` values in `pickups.json`. The spawn percentages below are per pickup spawn.

| Pickup | Rarity | Growth | Score | Spawn chance |
| --- | --- | ---: | ---: | ---: |
| Resistor | Standard | +1 | +1 | 25% |
| Capacitor | Standard | +1 | +2 | 22% |
| Diode | Standard | +1 | +4 | 18% |
| LED | Standard | +1 | +5 | 14% |
| Quartz crystal | Standard | +1 | +7 | 9% |
| Chip | Standard | +1 | +10 | 7% |
| CPU | Rare | +1 | +25 | 3% |
| GPU | Very Rare | +2 | +60 | 1.5% |
| Motherboard | Ultra Rare | +3 | +100 | 0.5% |
