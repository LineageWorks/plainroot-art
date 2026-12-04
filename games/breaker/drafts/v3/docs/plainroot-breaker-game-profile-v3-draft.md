# Plainroot Breaker

**Game profile v3 · Draft for playtesting**

A circuit-board brick breaker from Plainroot Games. Use a sliding paddle to bounce a signal orb into rows of electronic modules. The campaign moves from open boards that teach return angles to dense circuits with side lanes, protected cores, and deliberate shot choices.

## Game direction

The paddle is the player's main tool. Near-center hits return the orb steeply. Edge hits send it farther sideways. Give the orb a visible launch direction while it's resting on the paddle so players can plan the first shot. Keep its vertical movement above a minimum after paddle rebounds to prevent long, nearly horizontal exchanges.

Build difficulty through **board geometry first**. A new board asks the player to solve one problem, such as reaching around an anchor or getting the orb behind a screen of relays. Later boards combine familiar problems. Raise the orb speed modestly between sections so precision keeps mattering at the end of the campaign. Treat speed targets as tuning values until playtesting.

A run starts with three shared lives. A life is lost when the last active orb drains, unless a save effect catches it. Keep brick damage and score between serves. A board ends when its final breakable brick is destroyed, even if an orb or pickup is still in motion. Unbreakable anchors never count toward completion. Finish the campaign with a result showing the final score and stages cleared.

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

## Pickup ranks

Rank measures the strength of a benefit or the severity of a hazard. Each eligible Rank 1 pickup has weight **6**, Rank 2 has weight **3**, and Rank 3 has weight **1**. Rank affects selection within the chosen polarity and does not affect score. For example, a Rank 1 pickup is six times as likely to be selected as a Rank 3 pickup when both are in the same eligible pool.

All unlocks are cumulative within a run. Stage advancement still requires clearing every breakable brick. Higher ranks make more powerful effects available as the boards become harder.

### Power-ups

| Pickup | Rank | Unlock stage | Effect |
| --- | ---: | ---: | --- |
| Spread | 1 | 1 | Widens the paddle for 10 seconds. Repeated catches refresh the timer. |
| Power Shortage | 1 | 2 | Slows all orbs to 75% stage speed for 8 seconds. Repeated catches refresh the timer. |
| Split | 2 | 3 | Adds one orb at a different angle, up to three active orbs. |
| Buffer | 2 | 4 | Saves the next last-orb drain and returns one orb to the paddle. Holds one charge. |
| Surge | 2 | 5 | The next two breakable-brick impacts deal two damage each and still rebound. Anchors spend no charge. |
| Latch | 1 | 5 | Catches the next returning orb for an aimed serve. Holds one orb and one charge. |
| Flux Magnet | 1 | 5 | Draws beneficial falling pickups toward the paddle for 8 seconds. Power-downs fall straight. |
| Score Fuse | 2 | 6 | Adds 50% to the next five brick destruction scores, rounded down. |
| Bridge | 3 | 6 | The next directly destroyed brick deals one damage to each orthogonally adjacent breakable brick. Collateral breaks score and release drops but cannot trigger another Bridge. |
| Ground Rail | 2 | 7 | A rail across the lower playfield reflects the first orb that reaches it. Holds one charge and resolves before Buffer. |
| Pierce | 3 | 7 | The next three breakable-brick impacts pass through and deal one damage. Anchors still reflect the orb and spend no charge. When paired with Surge, a hit spends one charge from each and deals two damage. |
| Repair Kit | 3 | 8 | Restores one life up to the starting cap of three. Can appear at most once per run and is eligible only when a life is missing. |

### Power-downs

| Pickup | Rank | Unlock stage | Effect |
| --- | ---: | ---: | --- |
| Pinch | 1 | 4 | Narrows the paddle to 75% of its normal width for 6 seconds and ends Spread if active. |
| Drag | 1 | 5 | Reduces paddle movement speed to 75% for 6 seconds. |
| Power Boost | 2 | 6 | Raises orb speed to 120% of stage speed for 6 seconds and ends Power Shortage if active. |
| Signal Loss | 2 | 7 | Halves points from the next three brick destructions, rounded down, and ends Score Fuse if active. |
| Brownout | 3 | 8 | Ends active timed power-ups. The next beneficial catch still works normally. |

## Stage drop plan

A featured drop is guaranteed when its designated brick is broken. Weighted slots are additional designated bricks that each roll one pickup when destroyed. All other bricks release no pickup. A pickup still has to be caught to take effect.

| Stage | Newly available | Featured drops | Weighted slots | Power-down chance per weighted slot | Power-down cap |
| --- | --- | --- | ---: | ---: | ---: |
| 1. Signal Check | Spread | Spread | 0 | 0% | 0 |
| 2. Relay Bank | Power Shortage | Spread | 1 | 0% | 0 |
| 3. Core Socket | Split | Split | 2 | 0% | 0 |
| 4. Bypass | Buffer, Pinch | Buffer | 3 | 15% | 1 |
| 5. Split Bus | Surge, Latch, Flux Magnet, Drag | Split | 4 | 20% | 1 |
| 6. Filter Bank | Score Fuse, Bridge, Power Boost | Spread | 5 | 25% | 1 |
| 7. Backplane | Ground Rail, Pierce, Signal Loss | Buffer | 5 | 30% | 2 |
| 8. Mainboard | Repair Kit, Brownout | Split, Buffer | 5 | 33% | 2 |

For each weighted slot, roll harmful versus beneficial first, then sample from the unlocked pickups of that polarity using the rank weights. Once a stage hits its power-down cap, route remaining rolls to power-ups. Count spawned power-downs toward the cap even if the player dodges them. Sample eligible items with replacement, except that Repair Kit enters the pool only below three lives and can spawn once per run. On a cap redirect the listed chance no longer applies. Featured drops are always beneficial and ignore the weighted-slot odds.

Keep optional drops away from the final exposed brick when authoring boards. Show the first power-down on a board with room to dodge. Use an amber hazard outline and a triangular warning mark, with a separate catch sound. Match the icon and cue across light and dark themes. A power-down activates only on contact with the paddle. Missing one simply lets it drain.

## Effect interactions

- A repeated catch refreshes a timer to its full duration or restores a charge to its listed limit. It adds no extra duration or charges past that limit.
- Spread and Pinch are mutually exclusive, as are Power Shortage and Power Boost, and Score Fuse and Signal Loss. The most recent catch replaces the opposing effect.
- Power Boost and Power Shortage scale each active orb’s speed relative to the current stage without changing direction. Newly split orbs inherit the active multiplier. Normal stage speed resumes on expiry.
- Brownout removes active timed benefits such as Spread, Power Shortage, and Flux Magnet. One-shot charges remain available.
- Score effects use the brick's original tier value. Award points once. Score Fuse and Signal Loss spend one charge per scored destruction, including collateral Bridge breaks.
- Ground Rail resolves at the bottom before Buffer. Buffer uses its charge only when the last orb drains. A held Latch orb counts as active. Keep earned score and remaining brick damage between serves. Clear effects and falling pickups on a lost life or stage transition. Pause freezes timers.
- Repair Kit uses the life count at the moment it is caught and never grants a fourth life. The once-per-run spawn limit remains spent if it is missed.

## Playtest order

1. Run stages 1–3 with the restricted pools and confirm that the small number of drops leaves room to learn paddle control.
2. Add Pinch on stage 4 and test whether players recognize the hazard in time to dodge while tracking the orb.
3. Exercise late-stage combinations including Pierce with Surge, Split with Ground Rail and Buffer, and Bridge against multiple authored drop bricks.
4. Track pickup catches, accidental hazard catches, lives lost, and time spent on the last brick. Tune weighted-slot counts and power-down chances before changing ball speed.

## Controls and asset integration

Left/right arrows or A/D move the paddle. Space serves. Escape pauses. The existing light and dark asset pack contains editable SVGs and transparent 1× and 2× PNGs. Use `assets.json` for sprite dimensions, existing pickup parameters, brick values, and the four-frame brick-break effect. The v2 asset pack covers Spread, Split, Buffer, Latch, Surge, Bridge, and Ground Rail. Reuse the existing Dampener sprite for Power Shortage. The other nine pickups need sprites once their effects are settled. The companion progression JSON records the starting unlock stages, weights, and drop budgets.
