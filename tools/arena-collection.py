#!/usr/bin/env python3
"""Arena collection → arena-collection.toml, one row per card name.

Input is `rhystic-memread collection` output (grpId → count, read from the live
client; https://github.com/Balthazzahr/Rhystic-Tracker/pull/22). Names come from
Arena's own Raw_CardDatabase, not Scryfall, so every grpId resolves.

Counts are summed across printings, because Arena's 4-of limit is per name and
any owned printing can fill a deck slot.

usage: arena-collection.py <collection.json> <Raw_CardDatabase.mtga> > arena-collection.toml
"""
import json, re, sqlite3, sys
from collections import defaultdict

RARITY = {0: "token", 1: "basic", 2: "common", 3: "uncommon", 4: "rare", 5: "mythic"}

def main(coll_path, db_path):
    dump = json.load(open(coll_path))
    if not dump.get("ok"):
        sys.exit(f"memread failed: {dump.get('error')}: {dump.get('detail')}")
    owned = {int(k): v for k, v in dump["cards"].items()}

    db = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    rows = db.execute(
        "select c.GrpId, l.Loc, c.ExpansionCode, c.Rarity, c.IsToken "
        "from Cards c join Localizations_enUS l on l.LocId = c.TitleId and l.Formatted = 1"
    ).fetchall()
    if not rows:  # older DBs keep a single unformatted row per LocId
        rows = db.execute(
            "select c.GrpId, l.Loc, c.ExpansionCode, c.Rarity, c.IsToken "
            "from Cards c join Localizations_enUS l on l.LocId = c.TitleId"
        ).fetchall()
    meta = {g: (re.sub(r"<[^>]+>", "", name), s, r, t) for g, name, s, r, t in rows}

    by_name = defaultdict(lambda: {"qty": 0, "rarity": 0, "sets": set()})
    missing = 0
    for grp, n in owned.items():
        if grp not in meta:
            missing += 1
            continue
        name, s, r, token = meta[grp]
        if token:
            continue
        e = by_name[name]
        e["qty"] += n
        e["rarity"] = max(e["rarity"], r)
        if s:
            e["sets"].add(s)
    if missing:
        print(f"warning: {missing} grpIds not in the card database", file=sys.stderr)

    out = ["# Arena collection, read from client memory by tools/arena-collection.py. Do not edit by hand.",
           "# qty sums every printing (styles and reprints included), so it can exceed 4; a deck can use min(qty, 4).",
           "cards = ["]
    for name in sorted(by_name, key=str.lower):
        e = by_name[name]
        sets = ", ".join(json.dumps(s) for s in sorted(e["sets"]))
        out.append(f'  {{ name = {json.dumps(name)}, qty = {e["qty"]}, rarity = "{RARITY.get(e["rarity"], e["rarity"])}", sets = [{sets}] }},')
    out.append("]")
    print("\n".join(out))

if __name__ == "__main__":
    main(*sys.argv[1:3])

# Refresh (Arena running, sitting in the menus; during a match the collection reads as in_match):
#   rhystic-memread collection > /tmp/collection.json
#   python3 -I tools/arena-collection.py /tmp/collection.json \
#     ~/.local/share/Steam/steamapps/common/MTGA/MTGA_Data/Downloads/Raw/Raw_CardDatabase_*.mtga > arena-collection.toml
# rhystic-memread builds std-only from the PR branch: rustc --edition 2021 -O src-tauri/src/bin/rhystic-memread/main.rs
