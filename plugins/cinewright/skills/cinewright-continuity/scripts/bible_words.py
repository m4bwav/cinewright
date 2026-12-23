#!/usr/bin/env python3
# harvestwright: nvlabs-longlive https://github.com/NVlabs/LongLive tier - 2026-12-22
"""Find clothes in the identity strings of a project's bibles/characters.json.

  python scripts/bible_words.py <project folder or characters.json>

The identity string goes into every prompt word for word, so a garment in it stays after a costume change and
fights the wardrobe string. One line per character that names one; exit 1 when there are any, 2 when the file
cannot be read. Limits: English only, and a word list, so it reads words and not sense. It holds garments only. Left out on their
own because animals have them or the word means more than clothing: coat, socks, cap, hood, collar, tie, polo, scrubs.
Found: "raincoat", "flat cap", "necktie", "suit and tie", "polo shirt", "in scrubs", "blue scrubs". Glasses, jewelry
and beards are left out because one may be the character's mark. An animal "with" boots or a vest is read as its
markings, so a dog drawn with real boots is missed.
"""
import json
import pathlib
import re
import sys

# worn, but not clothes: "wearing a full beard", "wears her hair in braids"
NOT_CLOTHES = r"(?:glasses|spectacles|beards?|moustaches?|mustaches?|goatee|stubble|sideburns|hair|braids?|collar)\b"
GARMENT = re.compile(
    r"\b(?:wear(?:s|ing)(?!(?: (?!(?:and|with|over|under)\b)[\w'-]+){0,6}? " + NOT_CLOTHES + r")|dressed in|"
    r"(?:rain|over|pea|waist|trench ?)coats?|jackets?|blazers?|parkas?|cardigans?|sweaters?|sweatshirts?|jumpers?|"
    r"hoodies?|ponchos?|(?:t-)?shirts?|blouses?|tunics?|(?:jump|boiler |space|track)suits?|tuxedos?|"
    r"sundress(?:es)?|kimonos?|saris?|vests?|neckties?|bow ?ties?|suit and tie|(?:flat|baseball|newsboy) caps?|"
    r"(?:in|medical|surgical|hospital|blue|green|teal|navy) scrubs|"
    r"uniforms?(?! (?:tan|skin|colou?r|complexion|height|build|fur|coat|gr[ae]y|black|white|brown)\b)|"
    r"overalls|aprons?|skirts?|gowns?|robes?|jeans|trousers|pants|shorts|leggings|boots?|shoes?|sneakers?|sandals?|clogs?|"
    r"loafers?|hats?|beanies?|helmets?|scar(?:f|ves)|gloves?)(?![\w-])", re.I)
MARKINGS = re.compile(r"\b(?:horse|pony|mare|stallion|foal|donkey|dog|puppy|cat|kitten|fox|wolf|cow|goat|sheep) with "
                      r"(?:[\w-]+ ){0,6}$", re.I)


def garments(text):
    """The garment words in one identity string, in order, each once."""
    if not isinstance(text, str):
        raise TypeError("identity is not text")
    found = [m.group(0).lower() for m in GARMENT.finditer(text)
             if not (m.group(0).lower() in ("boots", "vest") and MARKINGS.search(text[:m.start()]))]
    return list(dict.fromkeys(found))


def main(argv):
    for stream in (sys.stdout, sys.stderr):  # a piped Windows console cannot print every id
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    if len(argv) != 1 or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if argv and argv[0] in ("-h", "--help") else 2
    path = pathlib.Path(argv[0])
    if path.is_dir():
        path = path / "bibles" / "characters.json"
    try:
        people = json.loads(path.read_text(encoding="utf-8-sig"))["characters"]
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
