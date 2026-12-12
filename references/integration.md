# Living Icons 1.5.0 API

Use the dependency-free SVG Web Component at `assets/living-icon.js`. Copy it verbatim alongside the app importing it. The studio and its exported single-file HTML embed this same runtime. No remote scripts or fonts are required.

## Web and Electron

```html
<script src="./living-icon.js" defer></script>
<living-icon id="sync-icon" icon="cloud" state="success" size="84" theme="auto"></living-icon>
```

| Input | Values | Default |
|---|---|---|
| `icon` | `cloud`, `bulb`, `paper`, `mail`, `heart`, `drop`, `bell`, `lock`, `update` | `cloud` |
| `state` | `idle`, `waiting`, `active`, `success`, `error`, `disabled` | `idle` |
| `size` | Width in CSS px, clamped 12–320. Cloud height is ¾ of its width | 84 for cloud, 24 otherwise |
| `theme` | `auto` follows OS. Use `light`/`dark` when the app manages theme | `auto` |
| `label` | Host-provided tooltip and accessible name, preferably describing the action if interactive | Preset state label |
| `action` | Boolean presence attribute, or JS boolean property. Enables a real native button and emits `living-activate` | Off |
| `reduced` | Forces static visuals in addition to respecting system settings | Off |
| `decorative` | For artwork next to equivalent text or inside a host control. Removes inner interaction, tooltip, and accessibility exposure | Off |
| `motion` | JS property. Override map keyed by state. Missing values use defaults, invalid numeric values are discarded, finite values are clamped | Preset |

Hover and focus produce feedback without changing `state`. Passive status icons expose a focusable, non-actionable graphic with an accessible name. Use decorative mode beside equivalent text. Localize or replace supported labels through `label`. Do not announce repeated motion as a live region. Hosts can announce meaningful results with their own live region when appropriate.

`living-activate` is a bubbling composed event with `detail = {icon, state, source}`. Listen with `element.addEventListener('living-activate', handler)`. The component never executes an operation, starts a fake timer, advances state, or claims success. Set `action` only when the host makes an actual action available. If a job starts, guard against repeated clicks and update `state` from the real result. When `state` is `disabled`, the button keeps focus if it already has it but dispatches nothing.

### Use a studio export

The exported JSON captures the size, theme, state and the profiles in the selected scenario, including their defaults. `version` is informational. Apply it explicitly.

```js
const icon = document.querySelector('#sync-icon');
const {icon: name, state, size, theme, reduced, motion} = preset;
Object.assign(icon, {icon: name, state, size, theme, reduced, motion});
// Example of a partial override without a studio export:
icon.motion = {success: {x: 3, y: 5, stretch: 3, tilt: 0, period: 6}};
```

| Motion field | Units and range |
|---|---|
| `x`, `y` | Amplitude in px at the preset's reference width, 0–16 and 0–18 respectively. Positive values give a signed oscillation around center |
| `stretch`, `tilt` | Amplitude ± percent, 0–8, and ± degrees, 0–22 |
| `period` | Seconds per body cycle, 0.6–12 |
| `hoverLift`, `hoverScale` | Reference px, 0–8 (actual lift capped at 4 px), and added percent, 0–8 |
| `transitionMs` | Approximate settling time for state/parameter blends and hover transition duration, 100–1000 ms |

Disabled remains static regardless of overrides. To change only one field on a running component, preserve other overrides with a new object (e.g. `icon.motion = {...icon.motion, success: {...icon.motion.success, y: 5}}`).

## React

Copy `LivingIcon.jsx` and `living-icon.js` into the same directory. The adapter reuses the Web Component rather than recreating SVG markup in React. It passes tunable options through `motion`, and its optional `onActivate(detail, event)` enables the action. Use a new motion object when changing React state. Non-component props go to the host element.

```jsx
import {LivingIcon} from './LivingIcon.jsx';

<LivingIcon icon="mail" state={deliveryState} size={24}
  label={deliveryState === 'error' ? '投递失败，重试' : undefined}
  onActivate={deliveryState === 'error' ? retryDelivery : undefined} />
```

For native apps and WeChat Mini Programs, use the skill for design and export parameters as a reference. The bundled browser runtime requires Web Components, DOM and SVG, and is not a drop-in native library.

## Plan a scene

Run from the skill directory with Python 3. The planner uses local rules and requires no external packages.

```sh
python3 scripts/plan_states.py --scene "收藏需要同步服务器，提交中，提交失败可重试" > plan.json
python3 scripts/build_studio.py preview.html --plan plan.json
```

| Input | How to use it |
|---|---|
| `--states` | Ordered user labels, e.g. `--states "Not saved" "Saved"`. Quoted names can contain spaces. Commas also separate names. |
| `--count` | Any positive number of slots. Additional slots use suggestions, then clearly unnamed placeholders. If more names are given, all are retained with a note. |
| `--icon` | Specify artwork, e.g. `heart`. Otherwise the planner looks for a familiar object in `--scene`. If unknown, pass a template such as `--icon heart` to the **builder** for a concept preview. |
| `--scene` | Describe the task, visible stages and outcomes in English or Chinese. The same object can have different plans for different actions. |
| `--lang en` | Use English suggestions. Defaults to `zh-CN`. User labels stay unchanged. |
| `--mode product` | Derive a proposal from behavior cues, falling back to one neutral state. The default `preview` mode can also suggest gallery examples. |

Inspect the JSON before wiring it up. Each state has an `id`, `label`, and proposed `pose`. `source` distinguishes explicit labels (`provided`) from `inferred`, `preset`, and `placeholder` entries. The last three have `needsReview: true`. Check every pose against the host, even for an explicit label. The sequence sets the display order only. Do not infer transitions, retry permissions or product capabilities from it.

## Edit the plan in Studio

Choose **Edit** next to **State**, enter a count or add and remove individual entries, then set a label and base motion for each. Apply the changes and tune each selected state independently. The numeric field allows up to 1,000 rows at once, and **Add state** supports additional entries. **Use defaults** restores the example flow. **Reset preset** resets the current motion settings without removing names. Custom rows are stored per icon when browser storage is available. A standalone preview built with a plan always opens with its embedded rows.

Custom JSON keeps the current `state` as the pose for older integrations and includes `selectedId`, ordered IDs in `states`, and a `scene` array with each row's ID, label, pose and motion. Bind the exported `scene` array with `LivingIcons.bindScene(element, preset.scene)`. The standalone HTML also lets you select each custom state. The built-in update demo resets automatically. Custom sequences follow the order you specify.

## Scenario-specific states

Read `LivingIcons.catalog.find(i => i.id === 'cloud').states` for the example flow. Use `item.caption(key, 'zh-CN')` or `item.caption(key, 'en')` for the matching label. The low-level `LivingIcons.states` list remains available for older integrations. Do not enumerate it as the UI for every task.

For a reviewed plan, use its ordered array. Replace generated IDs with durable business identifiers when integrating.

```js
const display = LivingIcons.bindScene(element, plan.states);
display(plan.states[0].id);
```

The original object mapping also works for a local toggle.

```js
const heart = document.querySelector('living-icon[icon="heart"]');
const reflectFavorite = LivingIcons.bindScene(heart, {
  off: {pose: 'idle', label: '未收藏'},
  on: {pose: 'success', label: '已收藏'}
});
reflectFavorite(isFavorite ? 'on' : 'off');
```

The binding accepts any number of named conditions. Unsupported names throw before changing the displayed icon. A shared pose is suitable only when labels can convey the difference. Add a dedicated motion when the behavior must look different.

## Update completion

Entering `update` / `success` plays the confirmation once. The element emits `living-update-complete` when the gesture finishes. Reduced motion shows the check briefly without rotation or drawing. Disconnecting or leaving the viewport pauses the clock. A change of icon or state cancels the sequence. Call `replayUpdate()` only for an explicit repeat request while still in this state.

A self-contained demo can reset its own selection after the gesture:

```js
const preview = document.querySelector('living-icon[icon="update"]');
preview.addEventListener('living-update-complete', () => {
  if (preview.icon === 'update' && preview.state === 'success') {
    preview.state = 'idle';
    preview.label = '可更新';
  }
});
```

Use the host application's real update result in a product. The animation event only signals the end of visual feedback.
