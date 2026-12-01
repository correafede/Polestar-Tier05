#!/usr/bin/env python3
"""Fill Forge-generated locale templates; preserve every runtime name token.

Run after forge i18n guides sync esMX esES --pack <pack>.
Missing or ambiguous keys stay empty (English fallback) and are reported.
Never invent a compiled key or put executable Lua in the pack.
"""
import argparse
import collections
import json
import pathlib
import re
import sys

TOKEN = re.compile(r"\{[a-zA-Z]+:\d+\}")
ENTRY = re.compile(r'^(\s*)\[("(?:\\.|[^"\\])*")\]\s*=\s*("(?:\\.|[^"\\])*"),\s*$')
NAME = re.compile(r"^(\{[a-zA-Z]+:\d+\}) (.+?)(?: \(no name in this language: may be words\))?$")
ALIASES = {
    "Winterspring": "Cuna del Invierno",
    "Eastern Plaguelands": "Tierras de la Peste del Este",
    "Burning Steppes": "Estepas Ardientes",
    "Ironforge": "Forjaz", "Orgrimmar": "Orgrimmar",
    "Gadgetzan": "Gadgetzan", "Silithus": "Silithus",
    "Dire Maul": "La Masacre", "Blackrock Spire": "Cumbre de Roca Negra",
    "Blackrock Depths": "Profundidades de Roca Negra",
    "Blackrock Mountain": "Montaña Roca Negra", "Scholomance": "Scholomance",
    "Stratholme": "Stratholme", "Dustwallow Marsh": "Marjal Revolcafango",
    "Hillsbrad Foothills": "Laderas de Trabalomas",
    "Alliance": "Alianza", "Horde": "Horda",
    "Hunter": "Cazador", "Mage": "Mago", "Rogue": "Pícaro", "Warlock": "Brujo",
    "Restoration": "Restauración", "Balance": "Equilibrio",
    "Holy": "Sagrado", "Retribution": "Reprensión", "Protection": "Protección",
    "Elemental": "Elemental", "Enhancement": "Mejora", "Shadow": "Sombras",
    "Honored": "Honorable", "Dark Runes": "runas oscuras",
    "Alcaz Island": "isla de Alcaz",
}

def decode(s):
    # Forge escapes control characters as decimal Lua escapes, not JSON escapes.
    s = re.sub(r"\\([0-9]{3})", lambda m: "\\u%04x" % int(m[1]), s)
    return json.loads(s)

def encode(s):
    return json.dumps(s, ensure_ascii=False)

def norm(s):
    return " ".join(s.split())

def replace_once(text, needle, replacement):
    if not needle:
        return text, False
    pattern = re.compile(r"(?<!\w)" + re.escape(needle) + r"(?!\w)", re.IGNORECASE)
    new, count = pattern.subn(lambda _: replacement, text, count=1)
    return new, count == 1

def translate(key, names, catalog, normalized):
    english = TOKEN.sub(lambda m: names.get(m[0], m[0]), key)
    draft = catalog.get(key) or catalog.get(english) or normalized.get(norm(english))
    if draft is None:
        # The expanded notes consist of a previously translated base and an authored
        # suffix. Resolve both from their English text, retaining native tokens below.
        for suffix, translated in sorted(catalog.items(), key=lambda pair: -len(pair[0])):
            if not suffix or not english.endswith(" " + suffix):
                continue
            raw_base = english[:-(len(suffix) + 1)]
            base_key = key[:-(len(suffix) + 1)] if key.endswith(" " + suffix) else ""
            base = catalog.get(base_key) or catalog.get(raw_base) or normalized.get(norm(raw_base))
            if base:
                draft = base + " " + translated
                break
    if draft is None:
        return None, "unmatched compiler key"
    required = collections.Counter(TOKEN.findall(key))
    found = collections.Counter(TOKEN.findall(draft))
    # Prefer longer names so a quest or an item containing an NPC name is handled first.
    for token, n in sorted(required.items(), key=lambda p: -len(names.get(p[0], ""))):
        name = names.get(token)
        if not name and found[token] != n:
            return None, "token name missing from Forge comment"
        for _ in range(n - found[token]):
            candidates = [name, catalog.get(name), ALIASES.get(name)]
            for candidate in dict.fromkeys(candidates):
                draft, ok = replace_once(draft, candidate, token)
                if ok:
                    break
            else:
                return None, "could not retain " + token + " (" + str(name) + ")"
    if collections.Counter(TOKEN.findall(draft)) != required:
        return None, "token multiplicity differs"
    if key.count("\n") != draft.count("\n"):
        return None, "line break count differs"
    # Translate common un-tokenized game terms while keeping custom item names searchable.
    for english_name, spanish_name in sorted(ALIASES.items(), key=lambda p: -len(p[0])):
        if english_name == spanish_name:
            continue
        pattern = re.compile(r'(?<!\w)' + re.escape(english_name) + r'(?!\w)', re.IGNORECASE)
        draft = pattern.sub(lambda _: spanish_name, draft)
    return draft, None

def fill(path, catalog, normalized):
    missing = []
    total = done = 0
    names = {}
    result = []
    for line in path.read_text(encoding="utf-8").splitlines():
        comment = line.strip()
        if comment.startswith("-- {"):
            for part in comment[3:].split(" · "):
                m = NAME.fullmatch(part)
                if m:
                    names[m[1]] = m[2]
        m = ENTRY.match(line)
        if not m:
            result.append(line)
            continue
        total += 1
        key, existing = decode(m[2]), decode(m[3])
        if existing:
            done += 1
            result.append(line)
        else:
            draft, error = translate(key, names, catalog, normalized)
            if error:
                missing.append({"file": str(path), "key": key, "names": names.copy(), "reason": error})
                result.append(line)
            else:
                result.append(m[1] + "[" + encode(key) + "] = " + encode(draft) + ",")
                done += 1
        names = {}
    path.write_text("\n".join(result) + "\n", encoding="utf-8")
    return total, done, missing

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pack", type=pathlib.Path, default=pathlib.Path(__file__).resolve().parents[1])
    ap.add_argument("--report", type=pathlib.Path, required=True)
    ap.add_argument("--allow-incomplete", action="store_true")
    args = ap.parse_args()
    catalog = json.loads((args.pack / "translations/es.json").read_text(encoding="utf-8"))
    normalized = {norm(k): v for k, v in catalog.items()}
    counts, gaps = {}, []
    for locale in ("esMX", "esES"):
        files = sorted((args.pack / "locales" / locale).rglob("*.lua"))
        if len(files) != 2:
            raise SystemExit(f"{locale}: expected _pack.lua and the route file, found {files}")
        total = done = 0
        for path in files:
            n, d, missing = fill(path, catalog, normalized)
            total += n
            done += d
            gaps.extend(missing)
        counts[locale] = {"translated": done, "total": total, "missing": total - done}
        if total == 0:
            raise SystemExit(f"{locale}: no entries in Forge-generated template")
    report = {"counts": counts, "unresolved": gaps}
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(counts, indent=2))
    for gap in gaps:
        print(f"UNRESOLVED: {gap['reason']}: {gap['key']}")
    return 1 if gaps and not args.allow_incomplete else 0

if __name__ == "__main__":
    sys.exit(main())
