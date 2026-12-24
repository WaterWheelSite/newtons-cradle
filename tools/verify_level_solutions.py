#!/usr/bin/env python3
"""Verify Newton's Cradle level definitions: canonical replay, BFS minimum, Echo reachability and rules."""
from __future__ import annotations
import sys
from pathlib import Path
from collections import deque

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import spec_levels as SL  # noqa: E402


def reachable_echoes(level):
    """BFS over non-backlash actions to find which optional echo nodes can ever become active."""
    start = SL.initial_state(level)
    q = deque([start])
    seen = {SL.state_key(start)}
    echoes = {n["id"]: n.get("echoId") for n in level["nodes"] if n.get("optional")}
    found = {n.get("echoId") for n in level["nodes"] if n.get("optional") and n["id"] in start["active"]}
    goal_states = []
    while q:
        st = q.popleft()
        if SL.goals_met(level, st):
            goal_states.append(st)
        for a in SL.available_actions(level, st):
            try:
                ns, _, bl = SL.resolve_action(level, st, a)
            except Exception:
                continue
            if bl:
                continue
            for nid, eid in echoes.items():
                if nid in ns["active"]:
                    found.add(eid)
            k = SL.state_key(ns)
            if k not in seen:
                seen.add(k)
                q.append(ns)
    return found, len(seen), len(goal_states)


def main():
    levels = SL.LEVELS
    errors = []
    if len(levels) != 24:
        errors.append(f"expected 24 levels, got {len(levels)}")
    ids = [lv["id"] for lv in levels]
    expected = [f"LVL-{c:02d}-{i:02d}" for c in range(1, 5) for i in range(1, 7)]
    if ids != expected:
        errors.append(f"level IDs/order mismatch: {ids}")
    total_echoes = 0
    echo_ids = []
    for lv in levels:
        lid = lv["id"]
        if len(lv["spheres"]) > 7 or len(lv["nodes"]) > 12 or len(lv["spheres"]) + len(lv["nodes"]) > 18:
            errors.append(f"{lid}: too many entities ({len(lv['spheres'])} spheres, {len(lv['nodes'])} nodes)")
        node_ids = {n["id"] for n in lv["nodes"]}
        sphere_ids = {s["id"] for s in lv["spheres"]}
        if len(node_ids) != len(lv["nodes"]) or len(sphere_ids) != len(lv["spheres"]):
            errors.append(f"{lid}: duplicate entity ids")
        if node_ids & sphere_ids:
            errors.append(f"{lid}: sphere and node id overlap")
        all_ids = node_ids | sphere_ids
        for s in lv["spheres"]:
            for key in ("outLeft", "outRight"):
                if s[key] is not None and s[key] not in all_ids:
                    errors.append(f"{lid}: sphere {s['id']} {key} unknown target {s[key]}")
            if s["mass"] not in (1, 2, 3):
                errors.append(f"{lid}: sphere {s['id']} mass {s['mass']} invalid")
            for d in s["strikeDirections"]:
                if d not in ("L", "R"):
                    errors.append(f"{lid}: sphere {s['id']} invalid strike direction {d}")
        for n in lv["nodes"]:
            if n["kind"] not in ("gate", "living", "resonance"):
                errors.append(f"{lid}: node {n['id']} unknown kind")
            if n["acceptDirection"] not in ("L", "R", "Any"):
                errors.append(f"{lid}: node {n['id']} invalid acceptDirection")
            for out in n.get("outputs", []):
                if out["to"] not in all_ids:
                    errors.append(f"{lid}: node {n['id']} output to unknown {out['to']}")
                if out["momentum"] < 1 or out["momentum"] > 12:
                    errors.append(f"{lid}: node {n['id']} output momentum out of range")
                if out["direction"] not in ("L", "R"):
                    errors.append(f"{lid}: node {n['id']} output direction invalid")
            if n["kind"] == "resonance":
                if n["outTarget"] not in all_ids:
                    errors.append(f"{lid}: resonance {n['id']} outTarget unknown")
                if n["outDirection"] not in ("L", "R"):
                    errors.append(f"{lid}: resonance {n['id']} outDirection invalid")
                if not (1 <= n["capacity"] <= 12):
                    errors.append(f"{lid}: resonance {n['id']} capacity invalid")
            if n.get("fragileLimit") is not None:
                if lv["type"] in ("Tutorial", "Relax"):
                    errors.append(f"{lid}: tutorial/relax level has fragile limit")
                if n["fragileLimit"] < 1 or n["fragileLimit"] > 12:
                    errors.append(f"{lid}: node {n['id']} fragile limit out of range")
            if n.get("optional"):
                total_echoes += 1
                echo_ids.append(n.get("echoId"))
                if not n.get("echoId", "").startswith("ECHO-"):
                    errors.append(f"{lid}: optional node missing ECHO id")
        g = lv["goals"]
        for nid in g["required"]:
            if nid not in node_ids:
                errors.append(f"{lid}: required goal unknown {nid}")
        if g.get("anyOf"):
            for nid in g["anyOf"]["nodes"]:
                if nid not in node_ids:
                    errors.append(f"{lid}: anyOf goal unknown {nid}")
            if g["anyOf"]["count"] > len(g["anyOf"]["nodes"]) or g["anyOf"]["count"] < 1:
                errors.append(f"{lid}: invalid anyOf count")
        if not g["required"] and not g.get("anyOf"):
            errors.append(f"{lid}: no goals")
        actual_opt = sum(1 for n in lv["nodes"] if n.get("optional"))
        if actual_opt != lv["optionalEchoCount"]:
            errors.append(f"{lid}: optionalEchoCount {lv['optionalEchoCount']} != nodes {actual_opt}")
        if lv["type"] in ("Tutorial", "Relax") and lv["backlashEnabled"]:
            errors.append(f"{lid}: tutorial/relax must disable backlash")
        if lv["type"] not in ("Tutorial", "Relax") and not lv["backlashEnabled"]:
            errors.append(f"{lid}: standard/story/bonus must enable backlash")
        st, evs, bl, err = SL.replay(lv, fail_on_error=False)
        if err:
            errors.append(f"{lid}: canonical action error: {err}")
            continue
        if bl:
            errors.append(f"{lid}: canonical solution triggers Backlash; events={[e for e in evs if e['event']=='backlash']}")
            continue
        if not SL.goals_met(lv, st):
            errors.append(f"{lid}: canonical solution does not meet goals; active={sorted(st['active'])}")
        if len(lv["hintSolution"]) != lv["minSolutionActions"]:
            errors.append(f"{lid}: minSolutionActions mismatch")
        if lv["minSolutionActions"] > lv["actionBudget"]:
            errors.append(f"{lid}: canonical solution exceeds actionBudget")
        min_len, sol, visited, sols = SL.solve_bfs(lv)
        if min_len is None:
            errors.append(f"{lid}: BFS found no solution")
        elif min_len != lv["minSolutionActions"]:
            errors.append(f"{lid}: BFS minimum {min_len} != declared minSolutionActions {lv['minSolutionActions']} (solution {sol})")
        found, reach_states, goal_states = reachable_echoes(lv)
        need_echoes = {n["echoId"] for n in lv["nodes"] if n.get("optional")}
        missing_echoes = need_echoes - found
        if missing_echoes:
            errors.append(f"{lid}: optional echoes unreachable: {sorted(missing_echoes)}")
        print(f"{lid} {lv['title']:<28} min={min_len} canon={len(lv['hintSolution'])} budget={lv['actionBudget']} states={visited} echoes={sorted(need_echoes)}")
    if total_echoes != 12:
        errors.append(f"expected 12 optional Echo nodes across levels, got {total_echoes}")
    if len(set(echo_ids)) != 12 or echo_ids != [f"ECHO-{i:03d}" for i in range(1, 13)]:
        errors.append(f"optional Echo IDs mismatch: {echo_ids}")
    if errors:
        print(f"\nFAILED with {len(errors)} error(s):")
        for e in errors:
            print("  ERROR:", e)
        sys.exit(1)
    print(f"\nALL {len(levels)} CANONICAL SOLUTIONS VALID; BFS MINIMA MATCH; {total_echoes} OPTIONAL ECHOES REACHABLE")


if __name__ == "__main__":
    main()
