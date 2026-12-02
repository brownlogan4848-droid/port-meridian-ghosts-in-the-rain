#!/usr/bin/env python3
"""Port Meridian map network tools.

    python3 10_TOOLS/map_tools.py derive   # recompute scale, lengths, connections in the JSON
    python3 10_TOOLS/map_tools.py check    # structural checks (also run by validate.py)
    python3 10_TOOLS/map_tools.py render [out.png]   # draw the network over the base atlas (needs Pillow)
    python3 10_TOOLS/map_tools.py build    # derive + regenerate the gazetteer .md and the HTML viewer

The JSON (02_WORLD/map/PORT_MERIDIAN_MAP_NETWORK_2189.json) is the source of truth.
Edit names and geometry there, then run `build` and `check`. The gazetteer and viewer are generated:
do not hand-edit them (validate.py fails if they drift from the JSON).
"""
from __future__ import annotations
import json, math, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NET = ROOT / "02_WORLD/map/PORT_MERIDIAN_MAP_NETWORK_2189.json"
DOC = ROOT / "02_WORLD/map/ROADS_BRIDGES_AND_STREETS_2189.md"
VIEWER = ROOT / "02_WORLD/map/PORT_MERIDIAN_INTERACTIVE_MAP.html"
VIEWER_TEMPLATE = ROOT / "10_TOOLS/map_viewer_template.html"
CITY_AREA_KM2 = 142.8  # base atlas: area of the eight districts
SNAP_PX = 14           # endpoints within this distance of another route count as connected

ROUTE_GROUPS = ("highways", "bridges", "streets", "alleys", "ferry_lanes", "transit_lines")


def load():
    return json.loads(NET.read_text(encoding="utf-8"))


def save(data):
    NET.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def poly_area(pts):
    return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]))) / 2


def length(pl):
    return sum(math.dist(a, b) for a, b in zip(pl, pl[1:]))


def pt_seg(p, a, b):
    (px, py), (ax, ay), (bx, by) = p, a, b
    dx, dy = bx - ax, by - ay
    if dx == dy == 0:
        return math.dist(p, a)
    t = max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)))
    return math.dist(p, (ax + t * dx, ay + t * dy))


def pt_line(p, pl):
    return min(pt_seg(p, a, b) for a, b in zip(pl, pl[1:]))


def sample(pl, step):
    out = [pl[0]]
    for a, b in zip(pl, pl[1:]):
        n = max(1, int(math.dist(a, b) // step))
        out += [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(1, n + 1)]
    return out


def point_in(p, poly):
    x, y = p
    inside = False
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            inside = not inside
    return inside


def routes(data):
    for g in ROUTE_GROUPS:
        for r in data.get(g, []):
            yield g, r


def derive(data):
    area_px = sum(poly_area(d["polygon"]) for d in data["districts"])
    scale = math.sqrt(CITY_AREA_KM2 * 1e6 / area_px)
    data["meta"]["scale_m_per_px"] = round(scale, 2)
    data["meta"]["scale_note"] = (f"Derived so the eight district outlines total {CITY_AREA_KM2} km². "
                                  "Use for rough travel times only; the atlas is schematic.")
    allr = list(routes(data))
    for g, r in allr:
        pl = r["polyline"]
        r["length_m_est"] = int(round(length(pl) * scale, -1))
        ends = [pl[0], pl[-1]]
        touch = set()
        for g2, r2 in allr:
            if r2 is r:
                continue
            pl2 = r2["polyline"]
            # my endpoint lands on them, or their endpoint lands on me
            if any(pt_line(e, pl2) <= SNAP_PX for e in ends) or any(pt_line(e, pl) <= SNAP_PX for e in (pl2[0], pl2[-1])):
                touch.add(r2["id"])
        for s in data["transit_stations"]:
            if pt_line(s["point"], pl) <= SNAP_PX:
                touch.add(s["id"])
        r["connects_to"] = sorted(touch)
        if g in ("highways", "transit_lines", "bridges"):
            # a route belongs to every district it runs through or along (within SNAP_PX of the edge)
            hits = []
            for p in sample(pl, 10):
                for d in data["districts"]:
                    ring = d["polygon"] + d["polygon"][:1]
                    if d["id"] not in hits and (point_in(p, d["polygon"]) or pt_line(p, ring) <= SNAP_PX):
                        hits.append(d["id"])
            r["districts"] = hits
    for s in data["transit_stations"]:
        s["routes"] = sorted(r["id"] for g, r in allr if g in ("highways", "transit_lines", "streets", "bridges")
                             and pt_line(s["point"], r["polyline"]) <= SNAP_PX)
    return data


def check(data, errors=None):
    errors = [] if errors is None else errors
    def bad(msg): errors.append(f"map network: {msg}")
    W, H = data["meta"]["image_size"]
    ids = []
    for key in ("districts", "margin_zones", "waterways", "transit_stations", "landmarks", "locations") + ROUTE_GROUPS:
        for item in data.get(key, []):
            ids.append(item["id"])
            if not item.get("name"):
                bad(f"{item['id']} has no name")
            for k in ("polyline", "polygon", "centerline"):
                for p in item.get(k) or []:
                    if not (0 <= p[0] <= W and 0 <= p[1] <= H):
                        bad(f"{item['id']} point {p} outside image")
            if key in ROUTE_GROUPS and len(item.get("polyline") or []) < 2:
                bad(f"{item['id']} needs a polyline of 2+ points")
    dup = {i for i in ids if ids.count(i) > 1}
    if dup:
        bad(f"duplicate ids {sorted(dup)}")
    idset = set(ids)
    dist = {d["id"] for d in data["districts"]}
    if len(dist) != 8:
        bad(f"expected 8 districts, got {len(dist)}")
    zones = dist | {m["id"] for m in data["margin_zones"]}
    for b in data["bridges"]:
        for z in b.get("connects", []):
            if z not in zones:
                bad(f"{b['id']} connects unknown zone {z}")
        if b.get("crosses") and b["crosses"] not in idset:
            bad(f"{b['id']} crosses unknown waterway {b['crosses']}")
    for r in data.get("streets", []) + data.get("alleys", []):
        if r["district"] not in dist:
            bad(f"{r['id']} unknown district {r['district']}")
    for _, r in routes(data):
        for c in r.get("connects_to", []):
            if c not in idset:
                bad(f"{r['id']} connects_to unknown {c}")
    # every indexed location is placed, inside its district, and on a real street
    core = json.loads((ROOT / "02_WORLD/locations.json").read_text(encoding="utf-8"))
    placed = {l["id"]: l for l in data["locations"]}
    for l in core:
        if l["id"] not in placed:
            bad(f"location {l['id']} not placed on the map")
        elif placed[l["id"]]["name"] != l["name"]:
            bad(f"location {l['id']} name differs from locations.json")
    poly = {d["id"]: d["polygon"] for d in data["districts"]}
    sts = {s["id"]: s for s in data["streets"]}
    for l in data["locations"]:
        if l["district"] in poly and not point_in(l["point"], poly[l["district"]]):
            bad(f"location {l['id']} point lies outside district {l['district']}")
        if l.get("street_id"):
            s = sts.get(l["street_id"])
            if not s:
                bad(f"location {l['id']} unknown street {l['street_id']}")
            elif l["id"] not in s["addresses"]:
                bad(f"location {l['id']} missing from {s['id']} addresses")
    for s in data["streets"]:
        for a in s["addresses"]:
            if a not in placed:
                bad(f"{s['id']} lists unknown address {a}")
    names = [r["name"] for g, r in routes(data) if g in ("highways", "bridges", "streets", "alleys")]
    dn = {n for n in names if names.count(n) > 1}
    if dn:
        bad(f"duplicate route names {sorted(dn)}")
    return errors


def render(data, out):
    from PIL import Image, ImageDraw
    im = Image.open(ROOT / data["meta"]["base_image"]).convert("RGB")
    im = Image.blend(im, Image.new("RGB", im.size, (0, 0, 0)), 0.45)
    d = ImageDraw.Draw(im)
    for z in data["districts"]:
        d.line(z["polygon"] + [z["polygon"][0]], fill=(255, 255, 255), width=2)
    for z in data["margin_zones"]:
        d.line(z["polygon"] + [z["polygon"][0]], fill=(120, 200, 120), width=1)
    for w in data["waterways"]:
        if w.get("centerline"):
            d.line([tuple(p) for p in w["centerline"]], fill=(0, 160, 255), width=2)
    col = {"yellow": (255, 210, 0), "pale": (230, 230, 180), "pink": (255, 60, 200)}
    for a in data["alleys"]:
        d.line([tuple(p) for p in a["polyline"]], fill=(170, 120, 255), width=2)
    for s in data["streets"]:
        d.line([tuple(p) for p in s["polyline"]], fill=(0, 255, 160) if s.get("arterial") else (140, 255, 255), width=3 if s.get("arterial") else 2)
    for t in data["transit_lines"]:
        d.line([tuple(p) for p in t["polyline"]], fill=(255, 140, 0), width=2)
    for f in data["ferry_lanes"]:
        d.line([tuple(p) for p in f["polyline"]], fill=(100, 180, 255), width=2)
    for h in data["highways"]:
        d.line([tuple(p) for p in h["polyline"]], fill=col.get(h.get("map_line"), (255, 210, 0)), width=6)
        mid = h["polyline"][len(h["polyline"]) // 2]
        d.text((mid[0] + 6, mid[1] - 6), f'{h["id"]} {h["name"]}', fill=(255, 255, 255))
    for b in data["bridges"]:
        c = {"ruined": (255, 0, 0), "movable": (255, 150, 0), "continuity_dependent": (255, 80, 80)}.get(b["status"], (255, 255, 255))
        d.line([tuple(p) for p in b["polyline"]], fill=c, width=7)
        for g in [b.get("gap")] if b.get("gap") else []:
            d.line([tuple(p) for p in g], fill=(0, 0, 0), width=9)
        p = b["polyline"][0]
        d.text((p[0] + 6, p[1] + 4), f'{b["id"]} {b["name"]}', fill=(255, 255, 0))
    for s in data["transit_stations"]:
        x, y = s["point"]; d.ellipse([x - 9, y - 9, x + 9, y + 9], outline=(0, 255, 255), width=3)
        d.text((x + 11, y - 4), s["name"], fill=(0, 255, 255))
    for l in data["locations"]:
        x, y = l["point"]; d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(255, 60, 60))
        d.text((x + 5, y + 2), l["id"], fill=(255, 200, 200))
    im.save(out)
    return out


def km(m):
    return f"{m / 1000:.1f} km" if m >= 1000 else f"{m} m"


def gazetteer(data):
    dn = {d["id"]: d["name"] for d in data["districts"]} | {m["id"]: m["name"] for m in data["margin_zones"]}
    wn = {w["id"]: w["name"] for w in data["waterways"]}
    meta = data["meta"]
    L = []
    w = L.append
    w("# Port Meridian: Roads, Bridges and Streets (2189)")
    w("")
    w("> **Generated file.** Source of truth: `02_WORLD/map/PORT_MERIDIAN_MAP_NETWORK_2189.json`. "
      "Edit the JSON, then run `python3 10_TOOLS/map_tools.py build`.")
    w("")
    w("**Status:** Keeper-authorized public atlas canon for the names of highways, bridges, streets, alleys, waterways and "
      "transit interchanges traced from the base city atlas image (`02_WORLD/map/PORT_MERIDIAN_CITY_ATLAS_V1.jpg`). "
      "It builds on `02_WORLD/MUNICIPAL_STREET_ATLAS_2189.md`: all 88 indexed addresses and the AS-M01 memorial keep their "
      "existing street names, and MR-25 Meridian Reach Bridge keeps its existing ID, length and table-dependent status. "
      "Geometry is schematic; a drawn line is not survey evidence, and no route is guaranteed safe, open or unwatched in play.")
    w("")
    w("## How to read the data")
    w(f"- Coordinates are pixels on the base image ({meta['image_size'][0]}×{meta['image_size'][1]}), origin top-left, north up.")
    w(f"- Rough scale: **{meta['scale_m_per_px']} m per pixel** (derived so the district outlines total 142.8 km²). "
      "Use it for travel-time estimates only.")
    w("- IDs: `MR-01`–`MR-19` highways; `MR-20`–`MR-39` bridges; `T-#` transit interchanges; `ST-<district>-##` streets; "
      "`AL-<district>-##` alleys; `WW-##` waterways; `FL-##` ferry lanes; `TL-##` rail/tram lines; `MZ-*` margin zones outside the eight districts.")
    w("- Every route lists `connects_to` in the JSON, so an app can build a routing graph directly. Ruined spans and raised bascule leaves are marked with `gap`.")
    w("- **Base atlas colors:** yellow = highway, pale = secondary parkway, pink = Lantern Mile neon route.")
    w("")
    w("## Highways")
    w("| ID | Name | Line | Runs | Districts | Length | Notes |")
    w("|---|---|---|---|---|---|---|")
    for h in data["highways"]:
        ds = ", ".join(dn[d] for d in h.get("districts", [])) or "outside districts"
        w(f"| `{h['id']}` | **{h['name']}** | {h['map_line']} | {h['from']} → {h['to']} | {ds} | {km(h['length_m_est'])} | {h['description']} |")
    w("")
    w("## Bridges")
    w("| ID | Name | Type | Status | Connects | Crosses | Notes |")
    w("|---|---|---|---|---|---|---|")
    for b in data["bridges"]:
        c = " ↔ ".join(dn[z] for z in b["connects"])
        w(f"| `{b['id']}` | **{b['name']}** | {b['type'].replace('_', ' ')} | {b['status'].replace('_', ' ')} | {c} | {wn.get(b.get('crosses'), '—')} | {b['description']} |")
    w("")
    w("## Transit interchanges (the T icons)")
    w("| ID | Name | Serves | Routes meeting here |")
    w("|---|---|---|---|")
    names = {r["id"]: r["name"] for g, r in routes(data)}
    for t in data["transit_stations"]:
        w(f"| `{t['id']}` | **{t['name']}** | {', '.join(dn[d] for d in t['districts'])} | {', '.join(names.get(x, x) for x in t['routes'])} |")
    w("")
    w("## Rail, tram and ferry")
    for t in data["transit_lines"] + data["ferry_lanes"]:
        w(f"- `{t['id']}` **{t['name']}** — {t['description']}")
    w("")
    w("## Waterways")
    for x in data["waterways"]:
        w(f"- `{x['id']}` **{x['name']}** ({x['kind'].replace('_', ' ')}) — {x['note']}")
    w("")
    w("## Landmarks labelled on the base atlas")
    for x in data["landmarks"]:
        w(f"- `{x['id']}` **{x['name']}** — {x.get('note') or 'See ' + x.get('ref', '')}")
    w("")
    w("## Margin zones outside the eight districts")
    for x in data["margin_zones"]:
        w(f"- `{x['id']}` **{x['name']}** — {x['note']}")
    w("")
    w("## Streets and alleys by district")
    w("Streets marked ★ are new names from this atlas; the rest come from existing municipal addresses. "
      "*Arterial* means a through-route that other streets feed.")
    locs = {l["id"]: l for l in data["locations"]}
    for d in data["districts"]:
        w("")
        w(f"### {d['name']} · {d['id']}")
        w("| ID | Street | Kind | Addresses on it | Notes |")
        w("|---|---|---|---|---|")
        for st in [x for x in data["streets"] if x["district"] == d["id"]]:
            star = " ★" if st.get("new_name") else ""
            kind = st["kind"] + (", arterial" if st.get("arterial") else "")
            ad = "; ".join(f"`{a}` {locs[a]['name']} ({locs[a].get('number_or_unit', '—')})" for a in st["addresses"]) or "—"
            w(f"| `{st['id']}` | {st['name']}{star} | {kind} | {ad} | {st.get('description', '')} |")
        al = [x for x in data["alleys"] if x["district"] == d["id"]]
        if al:
            w("")
            w("**Alleys:** " + " · ".join(f"`{a['id']}` **{a['name']}** ★ — {a['description']}" for a in al))
    facility = [l for l in data["locations"] if not l.get("street_id")]
    if facility:
        w("")
        w("**Sites addressed by facility rather than street:** " + "; ".join(f"`{l['id']}` {l['name']} ({l['address'].split(',')[0]})" for l in facility) + ".")
    w("")
    w("## Left open for the Keeper")
    for x in meta["keeper_open"]:
        w(f"- {x}")
    w("")
    return "\n".join(L)


def viewer(data):
    tpl = VIEWER_TEMPLATE.read_text(encoding="utf-8")
    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return tpl.replace("/*__MAP_DATA__*/null", blob)


def build(data):
    derive(data)
    save(data)
    DOC.write_text(gazetteer(data), encoding="utf-8")
    VIEWER.write_text(viewer(data), encoding="utf-8")


def drift(data):
    """Generated files must match the JSON."""
    out = []
    if not DOC.is_file() or DOC.read_text(encoding="utf-8") != gazetteer(data):
        out.append(f"map network: {DOC.relative_to(ROOT)} is out of date — run map_tools.py build")
    if not VIEWER.is_file() or VIEWER.read_text(encoding="utf-8") != viewer(data):
        out.append(f"map network: {VIEWER.relative_to(ROOT)} is out of date — run map_tools.py build")
    return out


def main(argv):
    cmd = argv[1] if len(argv) > 1 else "check"
    data = load()
    if cmd == "derive":
        save(derive(data)); print("derived:", NET.relative_to(ROOT), "scale", data["meta"]["scale_m_per_px"], "m/px")
    elif cmd == "build":
        build(data); print("built:", NET.name, DOC.name, VIEWER.name)
    elif cmd == "render":
        out = argv[2] if len(argv) > 2 else str(ROOT / "02_WORLD/map/network_overlay.png")
        print("rendered", render(data, out))
    elif cmd == "check":
        errs = check(data) + drift(data)
        if errs:
            print("FAILED"); [print(" -", e) for e in errs]; raise SystemExit(1)
        c = {k: len(data[k]) for k in ("highways", "bridges", "streets", "alleys", "transit_stations", "locations")}
        print("OK: map network", c)
    else:
        print(__doc__); raise SystemExit(2)


if __name__ == "__main__":
    main(sys.argv)
