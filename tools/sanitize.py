#!/usr/bin/env python3
"""Clean an exported n8n workflow before publishing it.

Usage:  python tools/sanitize.py my_export.json workflows/01-invoice-autopilot/workflow.json

Removes credential references, instance/webhook IDs, pinned test data and
anything that looks like a URL on your own server, an email address, a token
or an API key. Prints what it changed and refuses to save if something
suspicious is still left.
"""
import json, re, sys

SECRET_PATTERNS = [
    (re.compile(r"sk-[A-Za-z0-9_\-]{16,}"), "<YOUR_API_KEY>"),               # OpenAI style
    (re.compile(r"xox[abpr]-[A-Za-z0-9\-]{10,}"), "<YOUR_SLACK_TOKEN>"),
    (re.compile(r"\b\d{8,10}:[A-Za-z0-9_\-]{30,}\b"), "<YOUR_TELEGRAM_BOT_TOKEN>"),
    (re.compile(r"AIza[0-9A-Za-z_\-]{30,}"), "<YOUR_GOOGLE_API_KEY>"),
    (re.compile(r"(?i)bearer\s+[A-Za-z0-9._\-]{20,}"), "Bearer <YOUR_TOKEN>"),
    (re.compile(r"https?://[^\s\"']*/webhook(-test|-waiting)?/[^\s\"']*"), "<YOUR_WEBHOOK_URL>"),
    (re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}"), "you@example.com"),
]
DROP_TOP = ["pinData", "id", "versionId", "triggerCount", "shared", "tags", "meta"]
DROP_NODE = ["credentials", "webhookId", "id"]

changes = []

def scrub(value, path):
    if isinstance(value, str):
        new = value
        for rx, repl in SECRET_PATTERNS:
            new = rx.sub(repl, new)
        if new != value:
            changes.append(f"{path}: replaced a secret-looking value")
        return new
    if isinstance(value, list):
        return [scrub(v, f"{path}[{i}]") for i, v in enumerate(value)]
    if isinstance(value, dict):
        return {k: scrub(v, f"{path}.{k}") for k, v in value.items()}
    return value

def main(src, dst):
    wf = json.load(open(src, encoding="utf-8"))
    for k in DROP_TOP:
        if k in wf:
            wf.pop(k); changes.append(f"removed top-level '{k}'")
    for node in wf.get("nodes", []):
        for k in DROP_NODE:
            if k in node:
                node.pop(k); changes.append(f"{node.get('name')}: removed '{k}'")
    wf = scrub(wf, "workflow")
    wf.setdefault("settings", {}).pop("errorWorkflow", None)

    text = json.dumps(wf, indent=2, ensure_ascii=False)
    leftovers = re.findall(r"(?i)(password|secret|apikey|api_key|token)\"\s*:\s*\"(?!<YOUR)[^\"]{6,}", text)
    print("\n".join(changes) or "nothing to clean")
    if leftovers:
        print(f"\nSTOP: {len(leftovers)} field(s) still look like secrets: {sorted(set(l[0] for l in leftovers))}")
        print("Check them by hand, nothing was saved.")
        sys.exit(1)
    open(dst, "w", encoding="utf-8").write(text + "\n")
    print(f"\nsaved clean workflow -> {dst}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
