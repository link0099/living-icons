# Motion vocabulary

Start at the actual rendered size. Elevate motion only for meaningful feedback. For typical 24 px icons, ~0.5–1.5 px is enough at rest, ~1–3 px during activity, with deformation around ±2% when that suits the object. Treat these as starting values, not universal rules. The Living Icons cloud uses a wider range of motion at its 84 × 63 CSS px display size.

| Preset | Function | Physical metaphor | Behavior |
|---|---|---|---|
| Cloud | Sync | Buoyancy and soft aurora | Relaxed two-axis drift when synced, traveling light during sync, queue dots and rain |
| Bulb | Light switch | Light and energy | Warm rays brighten without rotating the bulb |
| Paper | Document editing | Flexible sheet | Hold the sheet and fold still. On the third baseline, extend the last stroke from its fixed left margin and ease back. Keep the first two lines and all stroke widths unchanged |
| Paper plane | Send | Directed flight | Glides diagonally with a restrained trace |
| Heart | Favorite | Soft elasticity | Brief double beat |
| Drop | Save | Surface tension | Stretch in flight, settle into a bead on save, flatten on impact after failure |
| Bell | Notification | Inertia | Pivots at the hanging point, with an opposing clapper. Settle upright on completion and catch at an angle on failure |
| Lock | Security | Mechanical latch | Lifts and opens the shackle, leaves it open on unlock |
| Circular arrows | Update | Circulation | On success, finish the turn and dissolve both arrows. Draw a matching check in their place, hold briefly, then fade back to the arrows. Only demos return to Available |

## Cloud sync preset

Keep the rounded cloud contour and layered gradients. At 84 px wide, the synced cloud moves ±3 px horizontally and ±5 px vertically, with ±3% deformation, 0° tilt and a 6 s period. Use a localized label such as “Synced” or “已同步”. Amplitudes are measured relative to the resting center and scale proportionally when magnified. Hover adds a separate gentle transform without resetting the orbit. The host supplies the actual sync status and decides whether retry is available.

On failure, keep the cloud silhouette and cool its material to 35% saturation and 85% brightness. Three fine drops descend 18 viewBox units over 1.8 seconds, staggered by 0.33 cycles. Freeze the rain at full visibility for reduced motion.

Existing integrations that use `living-cloud` can map their state names to `living-icon` with this table.

| Legacy | Unified | Host responsibility |
|---|---|---|
| `done` | `success` | Provide a genuine sync completion |
| `wait` | `waiting` | Match queue or pending conditions |
| `sync` | `active` | Hold while sync runs |
| `error` | `error` | Supply an accurate reason via `label`, enable `action` only if retry is available |

## State and continuity

Idle is legible and may be still. Hover/focus overlays responsive feedback on a fixed footprint. Active conveys ongoing work. Success gives a brief acknowledgment or the approved stable motion. Error remains distinguishable without color. Disabled never activates. Use only states that exist in the host.

Blend amplitudes and state layers from their current values. Integrate phase from elapsed time instead of restarting when the period changes. Separate body transforms and the hover wrapper. Keep static fallback shapes and visible text or an accessible label. Avoid layout changes, gratuitous glow, and per-frame layout reads. Where an animation carries business meaning, use a static shape cue in reduced motion.
