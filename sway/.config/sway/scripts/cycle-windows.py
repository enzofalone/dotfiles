#!/usr/bin/env python3
"""Cycle focus through windows on the current workspace (tiled + floating).
Usage: cycle-windows.py [next|prev]
"""
import json
import os
import subprocess
import sys

direction = sys.argv[1] if len(sys.argv) > 1 else "next"
tree = json.loads(subprocess.run(["swaymsg", "-t", "get_tree"],
                                 capture_output=True, text=True).stdout)


def children(node):
    return node.get("nodes", []) + node.get("floating_nodes", [])


def walk(node):
    yield node
    for child in children(node):
        yield from walk(child)


def views(node):
    return [n for n in walk(node) if n["type"] != "workspace" and not children(n)]


workspace = next((n for n in walk(tree)
                  if n["type"] == "workspace" and any(v.get("focused") for v in views(n))), None)
if workspace is None:
    sys.exit(0)  # empty workspace or nothing focused

wins = views(workspace)
i = next(k for k, v in enumerate(wins) if v.get("focused"))
step = -1 if direction == "prev" else 1
target = wins[(i + step) % len(wins)]["id"]

if os.environ.get("DRYRUN"):
    print("windows:", [(w["id"], w.get("app_id") or w.get("window_properties", {}).get("class")) for w in wins])
    print(f"focused: {wins[i]['id']}  ->  {direction}: {target}")
else:
    subprocess.run(["swaymsg", f"[con_id={target}] focus"], capture_output=True)
