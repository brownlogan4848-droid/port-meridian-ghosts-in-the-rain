#!/usr/bin/env python3
"""Keep Port Meridian organised as a rulebook.

    python 10_TOOLS/rulebook.py          # apply chapter titles, cards and section numbers; write RULEBOOK.md
    python 10_TOOLS/rulebook.py --check  # exit 1 if anything is out of date (used by validate.py)

The manifest below is the single source for the book's structure: parts,
chapter numbers, titles, what each chapter is for, and cross-references.
To add a chapter, add its file to the right part here and run the script.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# (chapter id, file, title, use it for, see also [chapter ids])
PARTS = [
    (1, "Rules of Play", "01_RULES", [
        ("1.1", "01_RULES/01_CORE_3D6.md", "Core 3d6 Rules",
         "checks and TNs, Push, natural 3 and 18, health, wounds, Stress and Strain", ["1.2", "1.6"]),
        ("1.2", "01_RULES/02_COMBAT.md", "Combat",
         "actions and reactions, attacks, armor, damage, wounds, going Down, and Logan's one-roll-per-turn rule", ["1.3", "1.4", "1.5"]),
        ("1.3", "01_RULES/03_COMBAT_FASTFLOW_V3.md", "Combat Fastflow v3",
         "named zones, the four range bands, movement, the Keeper's turn script and rules QA cases", ["1.4", "1.5", "8.4"]),
        ("1.4", "01_RULES/04_COMBAT_QUICK_CARD.md", "Combat Quick Card",
         "the first read for every fight: what Logan can see, turns, resolving one attack, ending a fight", ["1.3", "1.2"]),
        ("1.5", "01_RULES/05_TACTICAL_EDGE_CASES.md", "Tactical Edge Cases",
         "binding rulings for unusual combat situations", ["1.2", "1.3"]),
        ("1.6", "01_RULES/06_QUALITY_TIERS_AND_TECHNIQUES.md", "Quality Tiers and Techniques",
         "Lower Quality / Standard / Rare / Exquisite, technique slots, the original techniques and noncombat abilities", ["1.7", "4.1"]),
        ("1.7", "01_RULES/07_GUN_FU_AND_CLOSE_QUARTERS_TECHNIQUES.md", "Gun-Fu and Close-Quarters Techniques",
         "the 20 expansion techniques, including all four of Logan's", ["1.6", "9.2"]),
        ("1.8", "01_RULES/08_INVESTIGATION.md", "Investigation",
         "clues, evidence grades, the three-route rule and how failure still moves a case", ["1.10", "8.1"]),
        ("1.9", "01_RULES/09_SOCIAL_AND_CHASES.md", "Social Conflict, Chases and Recovery",
         "persuasion and pressure, the pursuit ladder, intrusion, rest and recovery", ["1.3", "4.4"]),
        ("1.10", "01_RULES/10_ANNA_REMOTE_CASEWORK.md", "Anna Remote Casework",
         "Anna's evidence requests: modes, timing table and limits (data: `01_RULES/ANNA_REMOTE_CASEWORK.json`)", ["1.8", "2.6"]),
    ]),
    (2, "The World", "02_WORLD", [
        ("2.1", "02_WORLD/01_CITY_BIBLE.md", "City Bible",
         "the overview: districts, power, money and mood of Port Meridian in 2189", ["2.4", "2.7"]),
        ("2.2", "02_WORLD/02_HISTORY_AND_POWER.md", "History and Power",
         "how the city got this way, told as contested history", ["2.1", "6.1"]),
        ("2.3", "02_WORLD/03_CULTURE_AND_EVERYDAY_LIFE.md", "Everyday Life",
         "texture for any scene: weather, travel times, technology, street economy, slang, law", ["2.4", "8.2"]),
        ("2.4", "02_WORLD/04_LIVING_CITY_OPERATIONS.md", "Living City Operations",
         "how the city actually runs: money, institutions, services and each district's pressure", ["2.1", "8.3"]),
        ("2.5", "02_WORLD/05_EMERGENT_PERSONHOOD.md", "Emergent Personhood",
         "the Rising and how synthetic inner lives emerge, without a magic switch", ["2.1", "8.7"]),
        ("2.6", "02_WORLD/06_SPECIALIST_CREDENTIAL.md", "The Specialist Credential",
         "the S-RED license: what Logan's badge can and cannot do", ["1.10", "9.2"]),
    ]),
    (3, "Player's Handbook", "03_PLAYER", [
        ("3.1", "03_PLAYER/01_PLAYER_GUIDE.md", "Player Guide",
         "the player-facing introduction to the game and its tone", ["3.2"]),
        ("3.2", "03_PLAYER/02_CHARACTER_CREATION.md", "Character Creation",
         "the nine creation stages for any new detective", ["3.3", "3.4"]),
        ("3.3", "03_PLAYER/03_QUICKSTART_BUILDS.md", "Quickstart Builds",
         "ready, legal builds for a new player character", ["3.2"]),
        ("3.4", "03_PLAYER/04_STARTING_DETECTIVE.md", "Blank Detective Sheet",
         "a blank sheet for additional player characters (not Logan)", ["3.2", "9.2"]),
    ]),
    (4, "Equipment", "04_EQUIPMENT", [
        ("4.1", "04_EQUIPMENT/01_WEAPONS_AND_MODS.md", "Firearms and Mods",
         "the 28 firearm frames, 47 attachments and how weapons are built (data: `weapons.json`, `attachments.json`)", ["1.6", "4.5"]),
        ("4.2", "04_EQUIPMENT/02_MELEE_AND_CAPTURE_MODS.md", "Close Weapons and Capture Gear",
         "12 close weapons and 18 capture attachments (data: `melee_weapons.json`, `melee_attachments.json`)", ["1.2", "4.1"]),
        ("4.3", "04_EQUIPMENT/03_CYBERWARE_AND_GEAR.md", "Cyberware and Field Gear",
         "24 cyberware versions, 32 field tools, implant slots and servicing (data: `cyberware.json`, `field_gear.json`)", ["1.1", "9.2"]),
        ("4.4", "04_EQUIPMENT/04_VEHICLES_AND_PURSUIT_KITS.md", "Vehicles and Pursuit Kits",
         "vehicle platforms, pursuit packages and their street consequences", ["1.9", "4.6"]),
        ("4.5", "04_EQUIPMENT/05_LOGAN_NOCTURNE_15_SIGNATURE_PISTOL.md", "NOCTURNE-15, Logan's Pistol",
         "the full profile of Logan's one-of-one Exquisite pistol", ["9.2", "1.7"]),
        ("4.6", "04_EQUIPMENT/06_LOGAN_NIGHTSHADE_9_SIGNATURE_VEHICLE.md", "NIGHTSHADE-9, Logan's Car",
         "Logan's armored road car: stats, armory, workshop and the summon routing roll", ["4.4", "9.2"]),
    ]),
    (5, "Cast", "05_CHARACTERS", [
        ("5.1", "05_CHARACTERS/01_RECURRING_CAST.md", "Recurring Cast",
         "biographies, habits and conflicts of recurring NPCs, including Johns and the escaped Replicant", ["6.1", "8.3"]),
        ("5.2", "05_CHARACTERS/02_NELL_COMPANION_CHARACTER.md", "Nell",
         "Nell's public character sheet and how to play her as an independent character", ["8.9", "8.10"]),
        ("5.3", "05_CHARACTERS/03_ADVERSARIES.md", "Adversaries",
         "stat blocks and tactics for opponents, all on the same action economy", ["1.2", "8.4"]),
    ]),
    (6, "Factions", "06_FACTIONS", [
        ("6.1", "06_FACTIONS/01_FACTION_BIBLE.md", "Faction Bible",
         "institutions and the factions inside them: goals, resources, clocks", ["2.2", "8.3"]),
    ]),
    (7, "Cases", "07_CASES", [
        ("7.1", "07_CASES/01_CASE_BOARD_PLAYER.md", "Public Case Board",
         "the player-safe list of open cases", ["7.2"]),
        ("7.2", "07_CASES/02_CASE_NETWORK.md", "Case Network",
         "how the 50 cases connect and how to navigate between them (Keeper)", ["7.1", "8.1"]),
    ]),
    (8, "Keeper's Guide", "08_KEEPER", [
        ("8.1", "08_KEEPER/01_LIVING_STORY_AND_ONE_FILE_PROTOCOL.md", "Living Story and Saving",
         "how the Keeper runs a living, branching story, and the one-file save contract", ["8.2", "8.5", "9.1"]),
        ("8.2", "08_KEEPER/02_RUNNING_THE_CITY.md", "Running the City",
         "open-world operation: distances, interlocking lives, what the city does between scenes", ["8.1", "2.4"]),
        ("8.3", "08_KEEPER/03_CONSEQUENCE_ENGINE.md", "Consequence Engine",
         "how the city fights back: heat, reputation, institutional response", ["8.2", "6.1"]),
        ("8.4", "08_KEEPER/04_COMBAT_STORY_PROCEDURE.md", "Combat as Story",
         "building fights that matter: five layers, objectives, fairness audit", ["1.4", "8.3"]),
        ("8.5", "08_KEEPER/05_OUTPUT_FORMAT.md", "Reply Format",
         "what a Keeper reply contains and in what order", ["8.6", "8.1"]),
        ("8.6", "08_KEEPER/06_LIVE_COMPANION_TRACKER.md", "The Logan Companion",
         "the interactive companion: HUD, dice entry, action slots (config: `LIVE_COMPANION_CONFIG.json`)", ["8.5", "1.2"]),
        ("8.7", "08_KEEPER/07_CAMPAIGN_SECRETS.md", "Campaign Secrets (Keeper only)",
         "the macro mysteries, their truths and possible endings", ["2.5", "8.8"]),
        ("8.8", "08_KEEPER/08_LOGAN_BROWN_ORIGIN_LOCK_D61.md", "Logan's Origin Lock (Keeper only)",
         "Logan's fixed hidden truths and what he does not know", ["9.2", "4.5"]),
        ("8.9", "08_KEEPER/09_NELL_COMPANION_SEALED_PROFILE.md", "Nell's Sealed Profile (Keeper only)",
         "Nell's private facts, established by the player out of character", ["5.2", "8.10"]),
        ("8.10", "08_KEEPER/10_PHENOMS_NELL_ASSET_RECOVERY.md", "The Phenoms (Keeper only)",
         "the Phenom squad hunting Nell: truths, tactics, evidence routes (case file: A01)", ["5.2", "8.9"]),
    ]),
]

QUICK_LOOKUP = [
    ("Where are we right now? Current HP, ammo, pending action", "9.1"),
    ("Logan's stats, techniques, gear and background", "9.2"),
    ("Running a fight turn", "1.4, then 1.3 for disputes"),
    ("Attacks, armor, reactions, movement, wounds", "1.2; odd cases 1.5"),
    ("A check, Push, natural 3 or 18", "1.1"),
    ("Logan's techniques and GHOST Twin-Strike", "1.7, 9.2"),
    ("Building a fight that matters", "8.4"),
    ("How to shape a reply", "8.5, 8.1"),
    ("The companion, dice entry and action slots", "8.6"),
    ("Summoning NIGHTSHADE-9", "4.6"),
    ("Anna's evidence requests", "1.10"),
    ("Clues and evidence", "1.8"),
    ("Persuasion, intimidation or a chase", "1.9"),
    ("Nell", "5.2; Keeper-only 8.9"),
    ("The Phenoms and the Nell retrieval", "8.10 and case A01"),
    ("Any case", "7.3 (case table below), then the dossier"),
    ("A district or site", "2.7 districts and `02_WORLD/locations.json`"),
    ("Texture for a scene", "2.3, 2.4"),
    ("An NPC or faction's motive", "5.1, 6.1, 8.3"),
    ("Weapons, cyberware, vehicles", "4.1–4.4 and their data files"),
    ("Something that happened earlier in Session 1", "9.3 archive"),
    ("Campaign-wide secrets", "8.7 (Keeper only)"),
]

CARD_PREFIX = "> **Part "
SEC_NUM = re.compile(r"^(\d+(?:\.\d+)*)\.\s+|^\d+\.\d+\.\d+\s+")
STAGE = re.compile(r"^(\d+) — ")


def chapters():
    for num, part_title, folder, items in PARTS:
        for cid, path, title, use, see in items:
            yield num, part_title, folder, cid, path, title, use, see


CHAP = {c[3]: c for c in chapters()}
# Listed in the contents but not renumbered (folders, live state, history).
OTHER = {
    "2.7": ("Districts", "02_WORLD/districts/"),
    "7.3": ("Case Dossiers", "07_CASES/keeper/"),
    "9.1": ("Current Campaign State", "09_STATE/CURRENT_CAMPAIGN_STATE.md"),
    "9.2": ("Logan Brown's Character Sheet", "09_STATE/LOGAN_BROWN_CHARACTER.md"),
    "9.3": ("Archive", "09_STATE/ARCHIVE/"),
}


def ref(cid: str) -> str:
    title, path = OTHER[cid] if cid in OTHER else (CHAP[cid][5], CHAP[cid][4])
    return f"{cid} {title} (`{path}`)"


def render_chapter(text: str, num, part_title, cid, path, title, use, see) -> str:
    lines = text.split("\n")
    i = next(k for k, l in enumerate(lines) if l.startswith("# "))
    body = lines[i + 1:]
    # drop an existing card (and the blank line after it)
    while body and body[0] == "":
        body.pop(0)
    if body and body[0].startswith(CARD_PREFIX):
        while body and body[0].startswith(">"):
            body.pop(0)
        while body and body[0] == "":
            body.pop(0)
    # number level-2 sections
    n = 0
    for k, l in enumerate(body):
        if l.startswith("## "):
            n += 1
            h = l[3:].strip()
            h = SEC_NUM.sub("", h, count=1)
            h = STAGE.sub(r"Stage \1 — ", h, count=1)
            body[k] = f"## {cid}.{n} {h}"
    card = [
        f"{CARD_PREFIX}{num} · {part_title}** · Chapter {cid} · `{path}` · Contents: `RULEBOOK.md`",
        ">",
        f"> **Use it for:** {use}.",
    ]
    if see:
        card += [">", "> **See also:** " + " · ".join(ref(s) for s in see)]
    return "\n".join(lines[:i] + [f"# {cid} {title}", ""] + card + [""] + body)


def sections(text: str) -> list[str]:
    return [re.sub(r"\*\*|`", "", l[3:].strip()) for l in text.split("\n") if l.startswith("## ")]


def h1(path: Path) -> str:
    for l in path.read_text(encoding="utf-8").split("\n"):
        if l.startswith("# "):
            return re.sub(r"\*\*", "", l[2:].strip())
    return path.stem


def build_rulebook(texts: dict[str, str]) -> str:
    out = [
        "# Port Meridian: Ghosts in the Rain — Rulebook",
        "",
        "The contents page for every source in this repository. It is generated by `python 10_TOOLS/rulebook.py`; edit the manifest there, not this file.",
        "",
        "**How to read it.** Start every session with **9.1 Current Campaign State**, then `AGENTS.md` for the play contract. Use the quick lookup to find the one or two chapters a reply needs, and cite rules by number (for example, 1.2.4). Each chapter opens with a card saying what it is for and what to read with it. Chapters marked *Keeper only* hold secrets: never narrate them to the player.",
        "",
        "## Quick lookup",
        "",
        "| Question | Chapter |",
        "| --- | --- |",
    ]
    out += [f"| {q} | {c} |" for q, c in QUICK_LOOKUP]
    out += ["", "## Contents", ""]
    for num, part_title, folder, items in PARTS:
        out += [f"### Part {num} · {part_title} (`{folder}/`)", ""]
        for cid, path, title, use, see in items:
            secs = sections(texts[path])
            out.append(f"**{cid} {title}** · `{path}`  ")
            out.append(f"{use[0].upper() + use[1:]}.  ")
            if secs:
                out.append("Sections: " + " · ".join(secs))
            out.append("")
        if num == 2:
            out += ["**2.7 Districts** · `02_WORLD/districts/`  ",
                    "One dossier per district, plus 88 keyed sites in `02_WORLD/locations.json`.  "]
            for p in sorted((ROOT / "02_WORLD/districts").glob("*.md")):
                out.append(f"- `{p.relative_to(ROOT).as_posix()}` — {h1(p)}")
            out.append("")
        if num == 7:
            cases = json.loads((ROOT / "07_CASES/case_index.json").read_text(encoding="utf-8"))
            files = {p.name.split("_")[1]: p for p in (ROOT / "07_CASES/keeper").glob("CASE_*.md")}
            out += ["**7.3 Case Dossiers (Keeper only)** · `07_CASES/keeper/`  ",
                    "Structured index: `07_CASES/case_index.json`. A01 is the emergent Phenom thread.", "",
                    "| Case | Title | District | Tier | Dossier |", "| --- | --- | --- | --- | --- |",
                    "| A01 | Glass Cradle / The Phenoms | Halo Stack | — | `07_CASES/keeper/A01_GLASS_CRADLE.md` |"]
            for c in cases:
                f = files.get(c["id"])
                out.append(f"| {c['id']} | {c['title']} | {c.get('primary_district', '')} | {c.get('threat_tier', '')} | `{f.relative_to(ROOT).as_posix() if f else ''}` |")
            out.append("")
    out += [
        "### Part 9 · Campaign Record (`09_STATE/`)", "",
        "**9.1 Current Campaign State** · `09_STATE/CURRENT_CAMPAIGN_STATE.md`  ",
        "The one live file: scene, resources, actors, cases, clocks and the pending decision. Read it first. Updated only at session end or a requested checkpoint.", "",
        "**9.2 Logan Brown's Character Sheet** · `09_STATE/LOGAN_BROWN_CHARACTER.md`  ",
        "Permanent stats, techniques, gear, people and background. Live values stay in 9.1.", "",
        "**9.3 Archive** · `09_STATE/ARCHIVE/`  ",
        "Session 1 history, for looking up past details only, never current values:",
    ]
    for p in sorted((ROOT / "09_STATE/ARCHIVE").glob("*")):
        out.append(f"- `{p.relative_to(ROOT).as_posix()}`")
    out += ["",
            "### Part 10 · Tools (`10_TOOLS/`)", "",
            "`validate.py` and `smoke_test.py` check the repository; `rulebook.py` maintains this book; `lookup.py` prints a case, site or item; `roll.py` rolls dice.", "",
            "### Part 11 · Keeper App (`11_APP/`)", "",
            "The Port Meridian Keeper web app. `python 11_APP/build.py` packs this rulebook into one page.", ""]
    return "\n".join(out)


def main() -> int:
    check = "--check" in sys.argv
    stale = []
    texts = {}
    for num, part_title, folder, cid, path, title, use, see in chapters():
        p = ROOT / path
        if not p.is_file():
            stale.append(f"missing chapter file {path}")
            continue
        old = p.read_text(encoding="utf-8")
        new = render_chapter(old, num, part_title, cid, path, title, use, see)
        texts[path] = new
        if new != old:
            stale.append(f"chapter {cid} header or section numbers out of date: {path}")
            if not check:
                p.write_text(new, encoding="utf-8")
    listed = {c[4] for c in chapters()}
    for folder in [f for _, _, f, _ in PARTS]:
        for p in sorted((ROOT / folder).glob("*.md")):
            rel = p.relative_to(ROOT).as_posix()
            if rel not in listed:
                stale.append(f"{rel} is not in the rulebook manifest")
    if any(s.startswith("missing") for s in stale):
        print("\n".join(stale))
        return 1
    book = build_rulebook(texts)
    target = ROOT / "RULEBOOK.md"
    if not target.is_file() or target.read_text(encoding="utf-8") != book:
        stale.append("RULEBOOK.md out of date")
        if not check:
            target.write_text(book, encoding="utf-8")
    if check:
        if stale:
            print("Rulebook out of date (run python 10_TOOLS/rulebook.py):\n- " + "\n- ".join(stale))
            return 1
        print("Rulebook up to date.")
        return 0
    unlisted = [s for s in stale if "not in the rulebook manifest" in s]
    if unlisted:
        print("\n".join(unlisted))
        return 1
    print(f"Rulebook written: {len(listed)} chapters, RULEBOOK.md updated.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
