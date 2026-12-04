# Plainroot Relay implementation guide

## Architecture

Use one deterministic simulation and one board editor across all three modes. Follow Plainroot Games: keep the simulation in a standalone C++ library behind a game-specific GDExtension. Godot owns the window, input, rendering, menus, and Linux export. Scenes render snapshots and send commands. Keep puzzle tests runnable without the UI.

| Layer | Responsibility |
| --- | --- |
| Board model | Grid positions, rotations, port IDs and roles, wires, parameters, lock flags, parts inventory |
| Circuit model | Build connectivity, evaluate power and control signals, advance time-dependent components, report conflicts |
| Machine model | Convert actuator commands into motion and feed sensor readings back into the circuit |
| Test runner | Apply timestamped events to a fresh simulation and evaluate assertions |
| Editor and player | Edit the board, undo changes, operate inputs, inspect signals, run tests and play levels |
| Persistence | Store versioned projects, challenge definitions, and player progress locally |

## Plainroot UI integration

Use Godot Controls for the title screen, scenario picker, parts tray, inspector, and custom-challenge editor. The circuit grid and machine view render their own board state inside the Godot scene. Use the native widget library's semantic themes through `plainroot-godot`. The direct Plainroot widget-tree bridge is an experimental Snake pause-menu path.

| Reference | Pattern for Relay |
| --- | --- |
| Blocks and Breaker game scenes | Instantiate `PlainrootTheme`, call `follow_system_theme()` on the game thread, and use `get_system_tokens(fallback_dark)` for styles and spacing. Call `dispatch_system_theme()` on that same thread and reapply on change. Use `tokens.dark` to pick the matching board and machine textures. |
| Localized games | Set chrome to the locale's layout direction. Keep circuit coordinates and machine motion left-to-right and physically stable when menu layout changes to RTL. Stack the machine view below the board in narrow windows. |
| Shared game preferences | Use `PlainrootGamePreferences` with game ID `relay` for options such as language and motion. Store authored projects and challenge files through the project's own versioned save format. |
| Workspace tooling | Use the Games workspace's pinned Godot and godot-cpp, sibling Plainroot API build, and CMake/Ninja extension workflow. Model proposed `run-relay`, `test-relay`, and `stage-relay` recipes on Blocks and Breaker. |

For UI verification, exercise keyboard focus, the inspector at narrow widths, live theme changes, RTL chrome, and the staged Wayland export. Verify that flipping theme or locale keeps the current edits, machine state, and selection.

References: [Plainroot Games integration](https://github.com/LineageWorks/plainroot-games/blob/main/docs/godot-integration.md) · [Plainroot UI](https://github.com/LineageWorks/plainroot-ui) · [Plainroot Godot API](https://github.com/LineageWorks/plainroot-godot) · [Blocks scene](https://github.com/LineageWorks/plainroot-blocks/blob/main/godot/game.gd) · [Breaker scene](https://github.com/LineageWorks/plainroot-breaker/blob/main/godot/game.gd)

## Circuit and machine rules

- Use distinct power, control, and sensor ports. Rotate port positions with the artwork without changing their identities. Build passive nets from matching ports and wires. Model directional parts and component behavior separately.
- A load such as a motor needs a complete powered path with a return. An open switch breaks that path. Simple load and source behavior belongs in the model. Animated lines only display the result.
- Use boolean control values and bounded scalar sensor values. Model the comparator as a threshold, the transistor or relay as a control-operated path, the motor driver as a direction command, and the RC stage as a simplified response with a time constant that changes with R and C. Expose these as teaching abstractions in the inspector.
- Detect a direct supply-to-return connection and conflicting control outputs. Show a board fault and identify the relevant net. Use synchronous updates for feedback paths so results are reproducible.
- Fan state derives from commanded drive. Gate position evolves between end stops and feeds back limit switch state. Sorter parcels occupy belt coordinates, and each exiting parcel records its chute. Keep those states separate from rendering.

## Simulation step and tests

Start with a fixed **20 ms** simulation tick. Use the same step for play and automated tests. Apply scheduled inputs, sample machine sensors, evaluate circuit outputs, and advance the machine in that order. Mechanical changes feed back into the circuit on the next tick. Reset machine state, retained component values, and inputs between cases. Keep the wall clock out of test evaluation.

Support these assertions first:

| Assertion | Use |
| --- | --- |
| State at time | Check the fan is off at a specified time. |
| Reaches state by deadline | Check the gate reaches fully open by the deadline. |
| Never in state during window | Check the gate never commands close while blocked. |
| Event sequence | Check parcels exit in the specified order and chutes. |

Make interval checks inclusive. Sample after the step at each tick and evaluate timestamp-zero assertions against initial state. Require timestamps to align to the tick in the first schema. When a test fails, return the timestamp, expected and actual value, and recent signal transitions. Put an explicit timeout on every test.

See `docs/gate-reopen.example.json` in the Relay starter pack for an example test definition. It supplies the inputs and expectations for an existing gate scenario. The starting circuit and reference solution are separate level data to author when the simulator is built.

## Projects and custom challenges

Use versioned JSON with stable part and port IDs. Store the starter board, inventory, edit locks, machine template, test cases, and optional hints. Keep the editable reference solution in the author's project. Export the playable starter and test definitions when sharing a challenge. Accept declarative fields rather than executable scripts. Reject unknown component IDs, out-of-bounds positions, malformed conditions, and test cases outside the supported size and duration limits.

The goal editor writes the same case data that the campaign uses. Populate its inputs and outputs from the current machine template so authors can construct rules in plain language. Save simulations and authored projects separately so resetting a machine never erases an edit.

## Art integration

Read native dimensions and state names from the root asset manifest. Each theme includes editable SVGs and transparent 1× and 2× PNGs. Board tiles use a 64 px grid. Straight, elbow, and junction traces declare their zero-rotation ports in the manifest. Component tiles are glyphs. The editor draws their connection ports from the circuit model so the same part can have different port layouts in different exercises.

The machine images are visual state snapshots. The fan exports off/on, the gate exports closed/mid/open, and the sorter exports left/center/right diverter states. Use these for initial mockups. Render motion from live position in the game as the simulation becomes available. Parcel A and B include letter marks for color-independent recognition. The launcher is available in 64 and 128 px.

## Build order

1. Implement the grid editor, passive connectivity, source and switch behavior, and a fan preview. Verify undo, fault display, and start/stop tests.
2. Add sensors, drivers, the gate, and the sorter. Author the nine campaign boards and each reference solution. Run their tests headlessly.
3. Expose Free Assembly with local save and load. Reopen several saved projects and verify they produce identical test runs.
4. Add the custom test builder, part limits, and locks. Export a challenge and test it in a clean project without the reference solution.
