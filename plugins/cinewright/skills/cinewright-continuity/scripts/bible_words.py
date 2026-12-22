#!/usr/bin/env python3
# harvestwright: nvlabs-longlive https://github.com/NVlabs/LongLive tier - 2026-12-22
"""Find clothes in the identity strings of a project's bibles/characters.json.

  python scripts/bible_words.py <project folder or characters.json>

The identity string goes into every prompt word for word, so a garment in it stays after a costume change and
fights the wardrobe string. One line per character that names one; exit 1 when there are any, 2 when the file
cannot be read. The list holds garments only. Left out on purpose: coat, socks, cap and hood (animals have
them; "raincoat" and "wearing a cap" are found), glasses, jewelry and beards (one may be the character's mark).
"""
import json
import pathlib
import re
import sys

GARMENT = re.compile(
    r"\b(wear(?:s|ing)(?!(?: [\w-]+){0,3} (?:glasses|spectacles))|dressed in|(?:rain|over|trench ?)coats?|jackets?|"
    r"blazers?|parkas?|cardigans?|sweaters?|sweatshirts?|jumpers?|hoodies?|ponchos?|(?:t-)?shirts?|blouses?|tunics?|"
    r"(?:jump|boiler |space|track)suits?|uniforms?|overalls|aprons?|skirts?|gowns?|robes?|jeans|trousers|pants|shorts|"
    r"leggings|boots?|shoes?|sneakers?|sandals?|loafers?|hats?|beanies?|helmets?|scar(?:f|ves)|gloves?)\b", re.I)


def garments(text):
    """The garment words in one identity string, in order, each once."""
    return list(dict.fromkeys(m.group(0).lower() for m in GARMENT.finditer(text or "")))


def main(argv):
    if len(argv) != 1 or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if argv and argv[0] in ("-h", "--help") else 2
    path = pathlib.Path(argv[0])
    if path.is_dir():
        path = path / "bibles" / "characters.json"
    try:
        people = json.loads(path.read_text(encoding="utf-8"))["characters"]
        rows = [(c["id"], garments(c["identity"])) for c in people]
    except (OSError, ValueError, KeyError, TypeError) as e:
        print("cannot read %s: %s: %s" % (path, type(e).__name__, e))
        return 2
    bad = [(cid, words) for cid, words in rows if words]
    for cid, words in bad:
        print("%s: identity names %s; move the clothes to wardrobe" % (cid, ", ".join("'%s'" % w for w in words)))
    print("bible words: %d characters, %d with clothes in the identity string" % (len(rows), len(bad)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
