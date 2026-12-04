# Plainroot Breaker

**Game profile v2 · Approved**

A circuit-board brick breaker from Plainroot Games. Use a sliding paddle to bounce a signal orb into rows of electronic modules. The campaign moves from open boards that teach return angles to dense circuits with side lanes, protected cores, and deliberate shot choices.

## Game direction

The paddle is the player's main tool. Near-center hits return the orb steeply. Edge hits send it farther sideways. Give the orb a visible launch direction while it's resting on the paddle so players can plan the first shot. Keep its vertical movement above a minimum after paddle rebounds to prevent long, nearly horizontal exchanges.

Build difficulty through **board geometry first**. A new board asks the player to solve one problem, such as reaching around an anchor or getting the orb behind a screen of relays. Later boards combine familiar problems. Raise the orb speed modestly between sections so precision keeps mattering at the end of the campaign. Treat speed targets as tuning values until playtesting.

A run starts with three shared lives. A life is lost when the last active orb drains, unless Buffer catches it. Keep brick damage and score between serves. A board ends when its final breakable brick is destroyed, even if an orb or pickup is still in motion. Unbreakable anchors never count toward completion. Finish the campaign with a result showing the final score and stages cleared.

The HUD shows score, lives, and level. Give remaining hit points a visible mark on every brick, keep the orb distinct against both themes, and keep the discharge effect local to the brick that broke.

## Bricks and scoring

| Brick | Hits to clear | Points on destruction | Role |
| --- | ---: | ---: | --- |
| Signal | 1 | 100 | Opens space and sets up early returns |
| Relay | 2 | 225 | Makes a lane take repeated shots to open |
| Core | 3 | 400 | Gives the player a durable target to aim for |
| Anchor | Unbreakable | 0 | Redirects shots and shapes entry lanes |

Track the original brick tier separately from current durability. A damaged Core still awards 400 points. Change the sprite after each hit to show the remaining durability. Award points once on destruction, even when two orbs strike the same brick in quick succession.

## First-release campaign

Use a nine-column board. Start with a generous distance between the lowest brick and the paddle. Reserve the best pickup drops for bricks that are reachable while there is still enough board left for the effect to matter.

| Stage | Board layout | What the player learns | Featured pickup |
| --- | --- | --- | --- |
| 1. Signal Check | Three shallow rows of Signals with an open center | Aim steep returns and learn the serve | Spread |
| 2. Relay Bank | Two short Relay bands behind a row of Signals | Keep hitting one lane to open a path | Spread |
| 3. Core Socket | Three Cores in a pocket with access from both sides | Use an edge return to get behind the front row | Split |
| 4. Bypass | Two staggered Anchors guard the center, with a clear lane on each side | Read anchor rebounds and switch lanes | Buffer |
| 5. Split Bus | Two offset stacks share a middle opening | Open space, then use multiple orbs to clear both stacks | Split |
| 6. Filter Bank | Relay strips protect isolated Signals and two Cores | Aim for small targets once the front rows are gone | Spread |
| 7. Backplane | An interrupted Anchor shelf shelters four Cores | Use the side lanes and the center gap to reach different targets | Buffer |
| 8. Mainboard | An open lower field leads to an offset Relay screen and a Core bank | Combine lane choice, controlled rebounds, and pickup timing | Split and Buffer from separate bricks |

Make the featured drops deterministic and tie them to specific bricks in each level. The first featured drop should come from an accessible brick. In anchor-heavy boards, test that every breakable brick has a reachable path from the paddle. Watch for the final brick taking much longer than the rest of the board and for orbs getting trapped in nearly repeating paths.

Target eight hand-authored stages for the first release. Add a stage-select practice mode and new layouts after the campaign is playable and tuned.

## Pickup roster

Power-ups fall from designated bricks and activate when caught. A missed pickup falls off the board. Show remaining duration, remaining charges, or active orb count near the paddle or HUD as appropriate.

| Pickup | Rule | When it helps |
| --- | --- | --- |
| Spread | Widens the paddle for 10 seconds. Another catch refreshes the timer. | Recovering fast or wide returns |
| Split | Adds one orb, up to three active orbs. Spawn it from an active orb at a different angle. | Clearing open clusters and exploiting a newly opened lane |
| Buffer | Saves the last orb on its next drain and returns it to the paddle for a serve. Holds one charge. | Learning anchor layouts or protecting a late run |

Clear active pickups and falling drops at a stage transition. On a lost life, clear active effects and serve one orb at normal speed, keeping the remaining brick state. Pause timers while the game is paused. If Buffer saves a drain, keep the life and keep the current board damage.

## New pickups to prototype

| Pickup | Proposed effect | Limit or trade-off |
| --- | --- | --- |
| **Dampener** | Slows active and newly split orbs to 75% of the stage speed for 8 seconds. | Refresh on repeat. Ease back to normal speed when it expires. |
| **Latch** | The paddle catches the next returning orb. Press Space to relaunch it. | One charge and one held orb. Other active orbs continue moving. |
| **Surge** | The next two breakable-brick impacts deal two damage each. The orb still rebounds. | Two charges shared across active orbs. Anchors stay solid and spend no charge. |
| **Bridge** | The next brick you destroy deals one damage to each orthogonally adjacent breakable brick. | One charge. Breaks caused by the effect award normal points and can release authored drops. They cannot trigger another Bridge. |
| **Ground Rail** | A short rail below the paddle saves the first orb that reaches it. | One charge. Trigger the rail before Buffer if both are active so a single drain consumes only one effect. |

Prototype **Dampener** and **Surge** first. They solve different problems and require few rule changes. Try Latch if players want more control over the final brick. Test Bridge on tightly packed stages before adding it to the campaign. Ground Rail gives visible protection while Buffer gives a fresh serve, so test whether players can tell them apart before including both on the same board.

## Build and playtest order

1. Get a single-orb board running with reliable brick and paddle collisions, controlled rebounds, and restart.
2. Build stages 1–4 and verify serves, score totals, lost lives, multiball, Buffer, and clean stage transitions.
3. Build stages 5–8. Track clear time, lives lost, pickup catches, and time spent on the final brick. Rework lane placement before raising speed.
4. Compare Dampener and Surge on existing layouts. Give new pickups their own sprites and HUD states once their rules are settled.

## Controls and asset integration

Left/right arrows or A/D move the paddle. Space serves. Escape pauses. The existing light and dark asset pack contains editable SVGs and transparent 1× and 2× PNGs. Use `assets.json` for sprite dimensions, existing pickup parameters, brick values, and the four-frame brick-break effect. The five proposed pickup designs have matching light and dark prototype sprites. Their suggested parameters are under `prototypePowerUps` in the asset manifest. The eight-stage campaign and the prototype roster are approved as design direction. Prototype pickup balance and campaign placement remain subject to playtesting.
