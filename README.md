# Living Icons

[简体中文](README.zh-CN.md) · [Interactive demo](https://link0099.github.io/projects/living-icons/) · [Open Studio](https://link0099.github.io/projects/living-icons/studio.html)

**Minimal in form. Alive in motion.**

Living Icons expresses Living Minimalism, an original design language by Link.

An Agent Skill and a dependency-free Web Component for UI status icons. A sync cloud drifts, a notification bell swings, and a paper plane glides. Each moves like the object it depicts, and the motion changes with the app’s real state.

**Try it first:** open [Studio](https://link0099.github.io/projects/living-icons/studio.html), select the cloud, then switch between **Queued**, **Syncing**, **Synced**, and **Sync failed**. Compare the actual-size and enlarged views, tune the motion, and export a preset as JSON, standalone HTML, or Web Component source.

## Use it with an agent

Copy the entire `living-icons` folder, including [`SKILL.md`](SKILL.md), into your tool’s skills directory. For tools that read `~/.agents/skills`, run this if you don’t already have Living Icons installed:

```bash
target="$HOME/.agents/skills/living-icons"
mkdir -p "$(dirname "$target")"
if [ -e "$target" ]; then
  printf '%s\n' "Living Icons already exists at $target. Back it up before updating."
else
  git clone --depth 1 https://github.com/link0099/living-icons.git "$target"
fi
```

Start a new agent session and try:

> Use Living Icons to design a sync status icon for this interface. Keep the layout and show an interactive preview at the real display size before changing production code.

English and Simplified Chinese prompts are supported. To run Studio offline, open the bundled [`studio.html`](studio.html) in a browser.

## Plan your own states

In 1.5.0, choose the labels or the number of states, or describe the action and review a suggested set. Studio supports manual edits. To generate a standalone preview with Python 3, run the following in the skill directory.

```sh
python3 scripts/plan_states.py --icon heart --states "Not saved" "Saved" --lang en > plan.json
python3 scripts/build_studio.py preview.html --plan plan.json
```

Use `--count 3` to request three slots or `--scene "Favorites sync with the server. Show submitting and retry on failure."` to infer states. See [state planning](references/integration.md#plan-a-scene) for review flags and existing-product guidance.

## Use it in an app

Copy [`assets/living-icon.js`](assets/living-icon.js) next to your page. The same SVG component works in browsers and Electron without additional libraries.

```html
<script src="./living-icon.js" defer></script>
<living-icon icon="cloud" state="success" size="84" theme="auto"
  label="All notes are synced"></living-icon>
```

Choose states for the task. A heart toggles between two poses. Cloud sync has four. The [scene API](references/integration.md#scenario-specific-states) maps your own status names to motions. Set `state` from the actual result, and pass localized tooltip and screen-reader text through `label`. Hover and focus don’t change the business state. If a retry is available, enable `action` and handle `living-activate` in your app. The icon never starts or completes the operation itself.

- **React:** copy [`LivingIcon.jsx`](assets/LivingIcon.jsx) and the runtime into the same directory.
- **Native UI and WeChat Mini Programs:** use Studio as a visual reference; implement the behavior with native components.
- **API, actions, motion values, and reduced-motion behavior:** see the [integration guide](references/integration.md).

## Design references

[Visual style](references/style.md) · [Motion vocabulary](references/motion.md) · [Agent instructions](SKILL.md)
