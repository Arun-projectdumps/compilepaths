#!/usr/bin/env python3
"""Generate every roadmap-spec.md, each shelf's shared-id-matrix.md and catalog/id-registry.json.

Roadmap data lives in scripts/shelves/sNN_*.py (one module per shelf, each exposing SHELF).

IDs are permanent and depend only on an item's key, never on how many branches use it:

    parent block  block-<key>        checkpoint  checkpoint-<key>
    concept       concept-<key>      tool        tool-<key>

The same key means the same item everywhere, so a tick in one roadmap counts in all of them.
A parent block key may appear in several branches only with identical sub-blocks; a branch
that needs a different version of a block gives it its own key (e.g. "fe-testing").
"Shared" is worked out here for the matrices; it is not part of the ID.

catalog/id-registry.json lists every published ID. A run that would drop an ID from it fails,
because saved progress points at those IDs. Pass --allow-removals only for an ID that was
never released.

Usage:  python3 scripts/generate-shelf-specs.py [--allow-removals]
"""
import glob
import importlib
import json
import os
import sys
from collections import defaultdict

sys.dont_write_bytecode = True  # keep __pycache__ out of scripts/
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
CATALOG = os.path.join(os.path.dirname(HERE), "catalog")
REGISTRY = os.path.join(CATALOG, "id-registry.json")

SHELVES = [importlib.import_module(f"shelves.{os.path.basename(p)[:-3]}").SHELF
           for p in sorted(glob.glob(os.path.join(HERE, "shelves", "s[0-9]*.py")))]
BRANCHES = []
for shelf in SHELVES:
    for br in shelf["branches"]:
        br["shelf"] = shelf
        BRANCHES.append(br)
ORDER = [br["prefix"] for br in BRANCHES]
assert len(set(ORDER)) == len(ORDER), "branch prefixes must be unique"
SHELF_OF = {br["prefix"]: br["shelf"]["number"] for br in BRANCHES}


def fail(msg):
    sys.exit(f"error: {msg}")


# ---------- collect and validate every use of every key ----------
sub_def = {}                         # sub key -> (kind, label)
sub_users = defaultdict(set)         # sub ID -> branches
block_def = {}                       # block key -> (first branch, signature, name)
block_users = defaultdict(set)       # block ID -> branches with the whole block
block_linkers = defaultdict(set)     # block ID -> branches that link to it from a sub-block
block_family = {}                    # block ID -> key without its branch prefix, for the matrices
block_subs = {}                      # block ID -> its sub-block IDs, for the matrices
names = {}                           # ID -> display name
types = {}                           # ID -> block | checkpoint | concept | tool
pending_links = []
for br in BRANCHES:
    p, seen = br["prefix"], set()
    for stage_name, blocks in br["stages"]:
        for b in blocks:
            if not isinstance(b, dict):
                fail(f"{br['slug']}: stage {stage_name!r} contains {b!r}, which is not a block")
            key = b["key"]
            if key in seen:
                fail(f"{br['slug']} uses block {key!r} twice")
            seen.add(key)
            is_cp = b["type"] == "Checkpoint"
            sig = (b["type"], b["desc"]) if is_cp else (b["type"], tuple((s[0], s[1], s[3]) for s in b["subs"]))
            if key in block_def and block_def[key][1:] != (sig, b["name"]):
                fail(f"block {key!r} differs between {block_def[key][0]} and {p}. "
                     f"Give the {p} version its own key, e.g. {p + '-' + key!r}.")
            block_def.setdefault(key, (p, sig, b["name"]))
            bid = f"{'checkpoint' if is_cp else 'block'}-{key}"
            b["id"] = bid
            block_users[bid].add(p)
            names[bid], types[bid] = b["name"], ("checkpoint" if is_cp else "block")
            block_family[bid] = key[len(p) + 1:] if key.startswith(p + "-") else key
            block_subs[bid] = {f"block-{s[1]}" if s[0] == "link" else f"{s[0]}-{s[1]}" for s in b["subs"]}
            for kind, skey, label, _ in b["subs"]:
                if kind == "link":
                    pending_links.append((p, skey)); continue
                if skey in sub_def and sub_def[skey] != (kind, label):
                    fail(f"sub-block {skey!r} is defined twice: {sub_def[skey]} vs {(kind, label)}")
                sub_def[skey] = (kind, label)
                sid = f"{kind}-{skey}"
                sub_users[sid].add(p)
                names[sid], types[sid] = label, kind
for p, key in pending_links:
    if key not in block_def or block_def[key][1][0] == "Checkpoint":
        fail(f"{p} links to {key!r}, which is not a parent block in any branch")
    block_linkers[f"block-{key}"].add(p)


def sub_id(kind, key):
    return f"block-{key}" if kind == "link" else f"{kind}-{key}"


def users(id_):
    return block_users.get(id_, set()) | block_linkers.get(id_, set()) | sub_users.get(id_, set())


def fmt_branches(ps):
    return ", ".join(sorted(ps, key=ORDER.index))


# ---------- registry: IDs may be added, never silently removed ----------
registry = {id_: {"type": types[id_], "name": names[id_], "branches": sorted(users(id_), key=ORDER.index)}
            for id_ in sorted(names)}
if os.path.exists(REGISTRY):
    with open(REGISTRY) as f:
        old = json.load(f)["ids"]
    removed = sorted(set(old) - set(registry))
    if removed and "--allow-removals" not in sys.argv:
        fail("these published IDs would disappear, which would orphan saved progress:\n  "
             + "\n  ".join(f"{i} ({old[i]['name']})" for i in removed)
             + "\nKeep the item's key, or rerun with --allow-removals if the ID was never released.")
    for i in sorted(set(old) & set(registry)):
        if old[i]["name"] != registry[i]["name"]:
            print(f"note: {i} renamed from {old[i]['name']!r} to {registry[i]['name']!r} (ID unchanged)")

# ---------- branch files ----------
STATUS_NOTE = ("**Status key:** Required = on the main path, counts toward progress · Recommended = suggested pick among options · "
               "Alternative = a valid other pick · Optional = extra, not counted toward progress.")
for br in BRANCHES:
    p, shelf = br["prefix"], br["shelf"]
    out = [f"# {br['name']} Roadmap", "",
           f"*Shelf {shelf['number']}: {shelf['name']} · branch `{br['slug']}` · prefix `{p}`*", "",
           "Every ID is permanent and means the same item in every roadmap: ticking it here ticks it everywhere. "
           "**Shared with** lists the other branches (on any shelf) that use the same ID. "
           "A sub-block marked **Linked block** reuses the ID of a whole parent block.", "",
           STATUS_NOTE, "", "## Why this order", ""]
    out += [f"- {n}" for n in br["notes"]]
    for i, (stage, blocks) in enumerate(br["stages"], 1):
        out += ["", "---", "", f"## Stage {i}: {stage}"]
        for b in blocks:
            others = users(b["id"]) - {p}
            out += ["", f"### Parent Block: {b['name']}",
                    f"- **Block ID:** `{b['id']}`",
                    f"- **Type:** {b['type']}",
                    f"- **Description:** {b['desc']}"]
            if others:
                out.append(f"- **Shared with:** {fmt_branches(others)}")
            if b["subs"]:
                out.append("- **Sub-blocks:**")
                for kind, key, label, status in b["subs"]:
                    sid = sub_id(kind, key)
                    line = f"  - `{label}` | **Sub-block ID:** `{sid}` | **Status:** {status}"
                    if kind == "link":
                        line += " | **Linked block**"
                    n_other = len(users(sid) - {p})
                    if n_other:
                        line += f" | **Shared with:** {n_other} other branch{'es' if n_other > 1 else ''}"
                    out.append(line)
    with open(os.path.join(CATALOG, shelf["dir"], br["slug"], "roadmap-spec.md"), "w") as f:
        f.write("\n".join(out) + "\n")

# ---------- shelf matrices ----------
NAMES = {br["prefix"]: br["name"] for br in BRANCHES}


def elsewhere(ps, here):
    """Branches on other shelves, formatted 'S1: be, desktop'."""
    by_shelf = defaultdict(list)
    for p in sorted(set(ps) - set(here), key=ORDER.index):
        by_shelf[SHELF_OF[p]].append(p)
    return "; ".join(f"S{n}: {', '.join(x)}" for n, x in sorted(by_shelf.items()))


for shelf in SHELVES:
    here = [br["prefix"] for br in shelf["branches"]]
    hs = set(here)

    def row(id_):
        full, linked = block_users.get(id_, set()) | sub_users.get(id_, set()), block_linkers.get(id_, set())
        cell = lambda x: "✓" if x in full else ("↗" if x in linked else "")
        return (f"| `{id_}` | {names[id_]} | " + " | ".join(cell(x) for x in here)
                + f" | {len(users(id_) & hs)} | {elsewhere(users(id_), here)} |")

    head = "| ID | Name | " + " | ".join(here) + " | # here | Other shelves |"
    sep = "|---|---|" + "---|" * len(here) + "---|---|"
    none_row = "| none | | " + " | " * len(here) + " | |"
    by_count = lambda ids: sorted(ids, key=lambda i: (-len(users(i) & hs), i))

    shelf_blocks = {i for i in set(block_users) | set(block_linkers) if users(i) & hs}
    shelf_subs = {i for i in sub_users if sub_users[i] & hs}
    shared_blocks = by_count(i for i in shelf_blocks if len(users(i) & hs) > 1)
    shared_subs = by_count(i for i in shelf_subs if len(users(i) & hs) > 1)
    families = defaultdict(set)
    for i in shelf_blocks:
        if block_users.get(i, set()) & hs and types[i] == "block":
            families[block_family[i]].add(i)
    variants = {}
    for f, ids in families.items():
        # versions of one topic: same key apart from the branch prefix, and some sub-blocks in common
        ids = sorted(i for i in ids if any(block_subs[i] & block_subs[j] for j in ids if j != i))
        if len(ids) > 1 and len(set().union(*(block_users[i] & hs for i in ids))) > 1:
            variants[f] = ids
    bridge = sorted(i for i in shelf_blocks | shelf_subs if users(i) - hs)

    M = [f"# Shelf {shelf['number']} Shared ID Matrix", "",
         f"*{shelf['name']}. Generated by `scripts/generate-shelf-specs.py`; do not edit by hand.*", "",
         "Branch prefixes: " + " · ".join(f"`{p}` = {NAMES[p]}" for p in here), "",
         "## ID rules", "",
         "- IDs are permanent and depend only on the item: `block-<key>`, `checkpoint-<key>`, `concept-<key>`, `tool-<key>`. "
         "Adding a branch that reuses an item never renames it.",
         "- **Shared** means the same ID is used by 2+ branches. One tick counts everywhere.",
         "- A parent block is shared only when its sub-blocks are identical. A branch that needs a different version gets its own key, "
         "usually prefixed with the branch (`block-fe-testing`), and the overlapping sub-blocks still share IDs.",
         "- **Linked block (↗)**: an item inside one block that reuses the ID of a whole parent block taught elsewhere. Ticking either one ticks both.",
         "- **Other shelves** lists branches outside this shelf using the same ID (S1 = Shelf 1, and so on).",
         "- Every ID ever published is kept in `catalog/id-registry.json`; the generator refuses to drop one.", "",
         f"## Shared parent blocks within this shelf ({len(shared_blocks)})", "",
         "✓ = the whole block is in that branch · ↗ = linked from a sub-block in that branch", "", head, sep]
    M += [row(i) for i in shared_blocks] or [none_row]
    M += ["", f"## Branch versions of the same block ({len(variants)})", "",
          "Blocks that cover the same topic in several branches of this shelf with different contents. Each version has its own ID; "
          "the sub-blocks they have in common share IDs.", "",
          "| Topic | Block IDs | Branches |", "|---|---|---|"]
    M += [f"| {f} | " + ", ".join(f"`{i}`" for i in ids) + " | "
          + fmt_branches(set().union(*(block_users[i] & hs for i in ids))) + " |"
          for f, ids in sorted(variants.items())] or ["| none | | |"]
    M += ["", f"## Shared sub-blocks within this shelf ({len(shared_subs)})", "", head, sep]
    M += [row(i) for i in shared_subs] or [none_row]
    M += ["", f"## Bridges to other shelves ({len(bridge)})", "",
          "IDs used in this shelf that are also used on another shelf. Progress on these carries across shelves.", "",
          "| ID | Name | Used here by | Also used by |", "|---|---|---|---|"]
    M += [f"| `{i}` | {names[i]} | {fmt_branches(users(i) & hs)} | {elsewhere(users(i), here)} |" for i in bridge] or ["| none | | | |"]
    M += ["", "## Totals", "", "| Branch | Stages | Parent blocks | Sub-blocks |", "|---|---|---|---|"]
    for br in shelf["branches"]:
        nb = sum(len(b) for _, b in br["stages"])
        ns = sum(len(x["subs"]) for _, b in br["stages"] for x in b)
        M.append(f"| {br['name']} | {len(br['stages'])} | {nb} | {ns} |")
    single = [i for i in shelf_subs if len(users(i)) == 1]
    bridged_blocks = [i for i in bridge if i in shelf_blocks]
    M += ["",
          f"- Distinct parent-block IDs: {len(shelf_blocks)} ({len(shared_blocks)} shared within the shelf, {len(bridged_blocks)} bridged to other shelves)",
          f"- Distinct sub-block IDs: {len(shelf_subs)} ({len(shared_subs)} shared within the shelf, {len(bridge) - len(bridged_blocks)} bridged to other shelves, {len(single)} used by one branch only)",
          f"- Distinct IDs in total: {len(shelf_blocks) + len(shelf_subs)}"]
    with open(os.path.join(CATALOG, shelf["dir"], "shared-id-matrix.md"), "w") as f:
        f.write("\n".join(M) + "\n")
    print(f"Shelf {shelf['number']}: {len(shelf['branches'])} branches, {len(shelf_blocks)} block IDs, "
          f"{len(shelf_subs)} sub-block IDs, {len(bridge)} bridged")

with open(REGISTRY, "w") as f:
    json.dump({"note": "Every published roadmap ID. Generated by scripts/generate-shelf-specs.py; IDs here must never be removed.",
               "ids": registry}, f, indent=1, ensure_ascii=False)
    f.write("\n")
print(f"Registry: {len(registry)} IDs")
