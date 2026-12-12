---
name: living-icons
description: Design, prototype, tune, and integrate organic animated UI icons and state indicators with restrained physical motion. Use for Living Icons, Living Minimalism, animated sync indicators, stateful SVG or Web Components, and interactive motion previews. Infer task-specific state counts or follow the user’s state names and order. 支持中文与英文提示、自定义状态数量和按场景推断。
---
# Living Icons · 1.5.0

Living Icons is an original icon system by Link. Minimal in form, alive in motion. Each object communicates its function and state through its own physical behavior. Keep the host UI intact.

## Living Minimalism

Use the reference order **minimal form → organic soft skeuomorphism → natural, state-aware motion → restrained expression**. Read [style fingerprints](references/style.md) when matching the original icon set or designing the surrounding UI. Keep the deliberate contrast: the interface provides order and the functional objects provide life.

## Choose states for the task

1. Use the user's names and order exactly. If only a count is given, deliver that many slots, including one or more than six. Preserve all names if they exceed the requested count and report the conflict.
2. Otherwise inspect the host and infer the smallest useful set from its actions and visible outcomes. A local favorite toggles on and off. A server-backed favorite may also expose submission and retry. A request for a preview says nothing about the product state. Treat hover and focus separately.
3. Draft the plan with `python3 scripts/plan_states.py --scene "Local favorite" --lang en`. Pass explicit labels with `--states` and a requested quantity with `--count`. See [state planning](references/integration.md#plan-a-scene). Use `--mode product` when inspecting an existing app. For an unknown action, start with a single neutral pose. Clearly mark suggested names, missing names and unverified behavior.
4. Use the selected states in the preview, demos and export. Match each to physical motion and a label. Keep accessible text clear if poses are shared. Add a specific gesture when a distinction needs its own visual cue. Apply only verified conditions in production.

## Express state through the object

Preserve the object's internal layout. When the document icon shows editing, hold the sheet, fold and earlier lines still. Extend and retract only the final line from its left edge with unchanged spacing, weight and end caps. Animate its silhouette, material and moving parts continuously from the current pose. Use secondary elements only if they belong physically to the object and share its lighting, weight and timing. Keep generic status badges, punctuation and overlaid checks out of the artwork. For the Update preset only, finish the rotation, let the arrows recede and draw a brief, centered check with the same stroke and material before restoring the arrows. Only preview hosts return to Available automatically. Preserve real update status in products. Preserve accessible names and host feedback. Inspect still frames in reduced motion and at actual size.

## Start with the real UI

1. Inspect the current screenshot, component or approved prototype, theme tokens, actual display size, real business states, and action availability. When required sources cannot be accessed, mark assumptions and make a concept preview without claiming visual parity.
2. Choose a physical metaphor that matches the task and palette. When the user prefers a specific reference, directly preserve its recognizable contours, major facets, palette, and highlight placement instead of restyling from adjectives. See [motion vocabulary](references/motion.md). Prefer restrained materials and distinct behaviors over shared decorative loops. For revision work, keep approved properties and paths and change only what was requested.
3. Map each actual state to a visible cue, message, motion, and available action. Avoid inventing states or faking progress. Keep pointer hover as a feedback layer, not a business state. For error and reduced motion, provide readable cues that do not rely on color alone.

## Choose the output

- **Preview or tuning.** Generate the standalone local studio with `python3 scripts/build_studio.py /absolute/path/Living-Icons-Studio.html`. Add `--plan /absolute/path/plan.json` to import a saved plan. The studio also supports manual state editing, nine presets, theme and size comparisons, demos and configuration export. For a specific design, remove unrelated presets or adapt the studio to the supplied UI rather than sharing an unchanged catalog as a bespoke result. Use actual-size and enlarged side-by-side or paired views. Compare against the current baseline when revising.
- **Component.** Copy `assets/living-icon.js` for plain HTML/Electron or a framework using custom elements. For React, copy both that runtime and `assets/LivingIcon.jsx`. Follow the [API contract and examples](references/integration.md). Reuse the exact art and motion values from the accepted preview. If adding artwork, add a named descriptor with themed material, small-size silhouette, and motion reflecting its metaphor. When the host cannot run custom elements (e.g. WeChat mini programs or native UI), use the studio for design review and implement the equivalent in host-native UI.
- **Existing product.** Scope changes to the task. Keep real asynchronous results, error/retry logic and stale response handling in the host. If asked only for preview, do not edit the production project.

## Review the behavior

Check on the actual intended footprint, in light and dark, at rest and during hover or keyboard focus. Test the normal path and, only when supported, failure and recovery, repeated fast switches, repeated instances, disabled clicks, system reduced motion, and fixed layout bounds across all transitions. Report the surfaces actually tested. Never equate preview behavior with deployment or real business operations.

## 中文快速指南

Living Icons 是 Link 原创的「生命化极简主义」图标设计语言。先确认使用场景，再逐项列出真实状态和转换条件。状态数量不限，不给每个图标套六态。用户指定名称时保留名称和顺序，只给数量时按数量规划，包含单态和超过六态。未指定时从真实行为推断，线索不足先用单一常态。建议和待命名项标为待确认。示例命令见[状态规划](references/integration.md#plan-a-scene)。预览、演示与导出只保留本场景的状态。文档图标进入编辑状态时，纸张、折角和前两行保持稳定，仅让末行沿原有排版伸缩。

状态由主体自身的形变、材质和部件运动表达。禁止外挂角标和叠加通用状态符号。更新图标完成时，双箭头转完让位，中央以同材质描出短暂的对勾，再淡出并恢复双箭头。只有演示页面自动回到「可更新」，产品以真实更新结果为准。辅助元素必须与主体同风格、有物理联系。同步失败时，云层转为冷灰色，落下细雨。提醒处理完毕，铃铛回摆收稳。保留文字提示和无障碍名称。

1. 先看现有界面、实际像素尺寸、深浅主题和真实业务状态。没有基线时标注假设，不把概念稿说成已验收。
2. 用一眼可认的轮廓和轻拟物材质。让云漂浮、铃铛摆动、纸飞机滑翔，避免套用同一段动效。
3. 用 [在线控制台](https://link0099.github.io/projects/living-icons/studio.html) 调参，比较原尺寸和放大效果，导出 JSON、离线 HTML 或 Web Component。
4. 接入时沿用定稿参数。悬停是反馈，不是业务状态；异常要有可辨提示，只有确实能重试时才允许点击。验收键盘操作、减少动态效果、快速切换及布局稳定。
5. 默认用用户提问的语言交流。通过 `label` 提供与宿主一致的中文或英文提示，不硬编码业务文案。
