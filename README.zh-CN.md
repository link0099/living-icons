# Living Icons

[English](README.md) · [交互演示](https://link0099.github.io/projects/living-icons/) · [打开调参台](https://link0099.github.io/projects/living-icons/studio.html)

**形态极简，运动有生命。**

Living Icons 是 Link 原创的「生命化极简主义」图标设计语言。状态由使用场景决定。在内置示例中，本地收藏有两种状态，云同步有四种。可按产品需要[映射自定义状态](references/integration.md#scenario-specific-states)。

一套设计、调试和接入状态动效图标的 Agent Skill，附带无额外依赖的 Web Component。云朵漂浮，铃铛摆动，纸飞机滑翔。让每种动作传达真实状态，界面布局保持不变。

## 先试一下

打开[调参台](https://link0099.github.io/projects/living-icons/studio.html)，选中云朵，切换已同步、等待同步、同步中和同步失败。对照原尺寸和放大效果，调整位移、伸缩、倾斜、周期和悬停反馈，可导出 JSON、独立 HTML 或 Web Component 源码。离线可以直接用浏览器打开 [`studio.html`](studio.html)。

## 交给 Agent

把包含 [`SKILL.md`](SKILL.md) 的整个 `living-icons` 文件夹复制到工具的 Skill 目录。若工具读取 `~/.agents/skills`，可直接执行[安装命令](README.md#use-it-with-an-agent)。已有版本先备份，再更新。新开会话后，可以这样说：

> 用 Living Icons 设计一个同步状态图标。保留现有布局，先给我看实际尺寸的交互预览，不改正式代码。

## 自定义图标状态

1.5.0 支持在控制台手动编辑状态，也可以让 Skill 根据使用场景推断。比如本地收藏只需「未收藏、已收藏」。如果还要显示提交进度和失败重试，就增加「提交中、提交失败」。

在 Skill 目录执行以下命令，即可生成离线预览。

```sh
python3 scripts/plan_states.py --icon heart --scene "收藏需要同步服务器，提交中，提交失败可重试" > plan.json
python3 scripts/build_studio.py preview.html --plan plan.json
```

用 `--states 未收藏 已收藏` 指定名称和顺序，或用 `--count 3` 只指定数量。名称不足时会补充建议和待命名项，并用 `needsReview` 标明。接入已有产品时加 `--mode product`，按实际业务核对建议。详见[状态规划](references/integration.md#plan-a-scene)。

## 接入产品

浏览器或 Electron 直接用 [`living-icon.js`](assets/living-icon.js)；React 则把它与 [`LivingIcon.jsx`](assets/LivingIcon.jsx) 放在同一目录。用 `label` 提供中文或英文提示。同步结果、进度和重试仍由产品处理，图标只负责展示和反馈。原生应用及微信小程序可参考预览参数，需用原生组件实现。

[接入文档](references/integration.md) · [视觉风格](references/style.md) · [动效语言](references/motion.md)
