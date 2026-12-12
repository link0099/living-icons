"""Build a reviewable Living Icons state plan with Python 3's standard library."""
import argparse
import json
import re

# Keep order and captions in sync with the gallery. A preset is a preview example.
PRESETS = {
    "cloud": [("success", "已同步", "Synced"), ("waiting", "等待同步", "Queued"),
              ("active", "同步中", "Syncing"), ("error", "同步失败", "Sync failed")],
    "bulb": [("idle", "未点亮", "Unlit"), ("success", "已点亮", "Lit")],
    "paper": [("idle", "草稿", "Draft"), ("active", "编辑中", "Editing"), ("success", "已定稿", "Final")],
    "mail": [("idle", "待投递", "Ready"), ("waiting", "排队中", "Queued"),
             ("active", "投递中", "Sending"), ("success", "已投递", "Sent"), ("error", "投递失败", "Failed")],
    "heart": [("idle", "未收藏", "Not saved"), ("success", "已收藏", "Saved")],
    "drop": [("active", "保存中", "Saving"), ("success", "已保存", "Saved"), ("error", "保存失败", "Save failed")],
    "bell": [("idle", "静候", "Quiet"), ("active", "响铃", "Ringing"), ("success", "已处理", "Dismissed")],
    "lock": [("idle", "已锁定", "Locked"), ("success", "已解锁", "Unlocked")],
    "update": [("idle", "可更新", "Available"), ("active", "更新中", "Updating"),
               ("success", "已更新", "Updated"), ("error", "更新失败", "Failed")],
}
ALIASES = {
    "heart": r"爱心|心形|收藏|\b(?:heart|favou?rit(?:e[sd]?|ing)|bookmarks?)\b",
    "cloud": r"云同步|云朵|同步|\b(?:cloud|sync|syncing)\b",
    "bulb": r"灯泡|灵感灯|点亮|\b(?:bulb|lamp)\b",
    "mail": r"纸飞机|邮件|投递|投稿|\b(?:paper plane|mail|email|delivery)\b",
    "paper": r"稿件|稿纸|文稿|定稿|\b(?:paper|manuscript|draft)\b",
    "drop": r"水滴|液滴|保存|\b(?:drop|save|saving)\b",
    "bell": r"铃铛|提醒|响铃|\b(?:bell|reminder)\b",
    "lock": r"锁扣|解锁|锁定|\b(?:lock|unlock)\b",
    "update": r"更新|升级|\b(?:update|upgrade)\b",
}
GENERIC = {
    "idle": ("常态", "Rest"), "waiting": ("等待中", "Waiting"),
    "active": ("处理中", "In progress"), "success": ("已完成", "Done"),
    "error": ("失败", "Failed"), "disabled": ("不可用", "Unavailable"),
}
# Match positive behavior evidence only. Hover/focus are interaction feedback.
SIGNALS = {
    "waiting": r"排队|等待|队列|\b(?:queue[d]?|waiting)\b",
    "active": (r"异步|进行中|处理中|请求中|提交中|收藏中|加载|上传|下载|发送中|同步中|保存中|更新中|正在(?:同步|保存|投递|更新|提交)|"
               r"\b(?:async(?:hronous)?|in progress|submitting|pending submission|loading|uploading|"
               r"downloading|sending|saving|syncing|updating)\b"),
    "success": r"成功|完成|已保存|已同步|已更新|\b(?:done|success|completed|synced|updated)\b",
    "error": r"失败|重试|异常|错误|\b(?:fail(?:ure|ed|s)?|retry|error)\b",
    "disabled": r"禁用|不可用|\b(?:disabled|unavailable)\b",
}
STATIC = r"仅展示|只展示|静态|纯展示|装饰|无交互|\b(?:static|decorative|display.only)\b"
TOGGLE = r"开关|切换|二态|选中|\b(?:toggle|switch|binary)\b"
NEGATED = r"(?:无需|不含|不要|没有|不需要|不支持|不显示|不提供|不允许|无|不|\bno |\bwithout |\bnever )\s*$"


def detect_icon(text):
    return next((key for key, pattern in ALIASES.items() if re.search(pattern, text, re.I)), None)


def evidence(text, pattern):
    matches = list(re.finditer(pattern, text, re.I))
    if not matches:
        return None
    return any(not re.search(NEGATED, text[:m.start()], re.I) for m in matches)


def infer(icon, scene, mode):
    preset = {pose: (zh, en) for pose, zh, en in PRESETS.get(icon, [])}
    if evidence(scene, STATIC):
        return {"idle": GENERIC["idle"]}, "inferred"
    toggle = evidence(scene, TOGGLE) or (icon == "heart" and evidence(
        scene, r"本地收藏|取消收藏|\blocal favo[u]?rites?\b"))
    signals = {key: evidence(scene, pattern) for key, pattern in SIGNALS.items()}
    if icon == "heart":
        if evidence(scene, r"提交中|\bsubmitting\b"):
            preset["active"] = ("提交中", "Submitting")
        if evidence(scene, r"提交失败|\bsubmission fail"):
            preset["error"] = ("提交失败", "Submission failed")
    # Reuse the example only in preview mode. Behavior-specific cues take priority.
    example = mode == "preview" and preset and not toggle and not any(signals.values())
    if example:
        options = {k: v for k, v in preset.items() if signals.get(k) is not False}
        return (options, "preset") if options else ({"idle": GENERIC["idle"]}, "inferred")
    if toggle and icon not in ("heart", "lock", "bulb"):
        preset = {"idle": ("关", "Off"), "success": ("开", "On")}
    if not toggle and not any(signals.values()):
        return {"idle": GENERIC["idle"]}, "inferred"
    # Sync and autosave have no extra ready state. Do not double-count synced as idle.
    keys = [] if preset and "idle" not in preset else ["idle"]
    if signals["waiting"]:
        keys.append("waiting")
    if signals["active"]:
        keys.append("active")
    completes_toggle = icon in ("heart", "lock", "bulb") and signals["active"]
    if signals["success"] is not False and (toggle or signals["success"] or completes_toggle):
        keys.append("success")
    for key in ("error", "disabled"):
        if signals[key]:
            keys.append(key)
    return {k: preset.get(k, GENERIC[k]) for k in (keys or ["idle"])}, "inferred"


def suggest_pose(name, icon):
    for key, zh, en in PRESETS.get(icon, []):
        if name.casefold() in (zh, en.casefold()):
            return key
    if icon == "heart" and name in ("已喜欢", "已点赞", "已选中"):
        return "success"
    for key in ("error", "disabled", "success", "waiting", "active"):
        if name.casefold() == key or evidence(name, SIGNALS[key]):
            return key
    return "idle"


def plan_states(icon=None, scene="", states=None, count=None, lang="zh-CN", mode="preview"):
    """Preserve caller labels first, then fill only requested slots with reviewable suggestions."""
    if not icon:
        icon = detect_icon(scene)
    elif icon not in PRESETS:
        icon = detect_icon(icon) or icon
    labels = [s.strip() for s in (states or [])]
    if any(not s for s in labels):
        raise ValueError("Provide non-empty state names.")
    if count is not None and count < 1:
        raise ValueError("Count must be a positive integer.")
    zh = lang == "zh-CN"
    proposals, source = infer(icon, scene, mode)
    notes, rows = [], []

    def add(label, pose, origin):
        rows.append(dict(id="s" + str(len(rows) + 1), label=label, pose=pose,
                         source=origin, needsReview=origin != "provided"))

    for label in labels:
        add(label, suggest_pose(label, icon), "provided")
    if count is not None and len(labels) > count:
        notes.append("名称多于指定数量，已保留全部名称和顺序。" if zh else
                     "More names than requested. Preserved all names in order.")
    target = max(count or len(labels) or len(proposals), len(labels))
    used = {s.casefold() for s in labels}
    for pose, captions in proposals.items():
        if len(rows) == target:
            break
        if not any(c.casefold() in used for c in captions):
            add(captions[0 if zh else 1], pose, source)
    while len(rows) < target:
        i = len(rows) + 1
        add(f"待命名 {i}" if zh else f"To name {i}", "idle", "placeholder")
    if any(s["needsReview"] for s in rows):
        notes.append("建议状态待确认。请核对产品实际提供的状态和动作。" if zh else
                     "Review proposed states against the product's actual behavior.")
    return dict(version="1.5.0", icon=icon, scene=scene, mode=mode, lang=lang,
                count=len(rows), states=rows, notes=notes)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--icon", help="Preset id or object name")
    parser.add_argument("--scene", default="", help="Describe the action and observable behavior")
    parser.add_argument("--states", nargs="+", help="Ordered names. Quote names containing spaces.")
    parser.add_argument("--count", type=int, help="How many states to show")
    parser.add_argument("--lang", choices=("zh-CN", "en"), default="zh-CN")
    parser.add_argument("--mode", choices=("preview", "product"), default="preview")
    args = parser.parse_args()
    if args.states:
        args.states = [s for group in args.states for s in re.split("[,，、]", group)]
    try:
        plan = plan_states(**vars(args))
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(plan, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
