"""The six legal documents the apex serves, and the FULL sha256 each must carry (ruling 581;
earlier pins: rulings 553 and 554).

Served UNEDITED: the page is built from the file, and the file is refused unless its sha256 EQUALS
the full digest below (never a prefix). Nothing may change these digests except a new ruling
(ruling 588, 7 Oct 2026: acceptable-use moves to v1.4, the Paddle content rules; ruling 734,
16 Oct 2026: all six move to the FastSpring versions dated 2026-10-16; ORDER 404 item 2 / ORDER
685 (O404-2), 19 Dec 2026: all six move to the Stripe-direct versions dated 2026-12-19);
a file that does not match is not served, it fails the build (fail closed).

Directory `_legal/` is excluded from publishing by GitHub Pages (Jekyll skips paths starting with
an underscore), so the sources live in the repository without becoming routes of their own. The
superseded sources (privacy v1.3, cookies v1.2, acceptable-use v1.3, and, by ruling 734, terms v1.3,
refunds v1.0, acceptable-use v1.4, make-good v1.3, privacy v1.4 and cookies v1.3, and, by O404-2,
terms v1.4, refunds v1.1, acceptable-use v1.5, make-good v1.4, privacy v1.5 and cookies v1.4) stay
there as history and are not pinned.
"""

# route  ->  (source file in _legal/, required full sha256)
PINS = {
    "terms": ("terms-v1.5-2026-12-19.md",
              "0498435563734e423788f3e0ba41d0d99e641fc37849bf0d278155930336d100"),
    "refunds": ("refunds-v1.2-2026-12-19.md",
                "e914b5c463ba6cf1411bb74314bff3a85dddef2acdcf2e91284d7c481f8bd19d"),
    "acceptable-use": ("acceptable-use-v1.6-2026-12-19.md",
                       "ecba318d49abf67d707f41095f1c1715f01f73c01c5a78fc6ac9e5b5643c4c7b"),
    "make-good": ("make-good-v1.5-2026-12-19.md",
                  "5cbd2bbdefa3a6dd2c3bf7e90e56186cb5dc17bafc447cd0eaa4724d56b830ec"),
    "privacy": ("privacy-v1.6-2026-12-19.md",
                "964ab3b268a98b3084ac7e569907c33174c4702716c0b7e61f375975e44bb52a"),
    "cookies": ("cookies-v1.5-2026-12-19.md",
                "1c226835e64aae2f93dbaa1f0ef6c44feffefdaaf1a06e5682969d47f4a6ca65"),
}

# Placeholder sources, used ONLY by `build_legal_pages.py --placeholder` before the pack lands.
# Every page built from one carries PLACEHOLDER_MARKER, and `check_site.py` refuses any published
# page that carries it, so a placeholder build can never pass the gate.
PLACEHOLDER_SOURCES = {
    "privacy": "privacy-PLACEHOLDER.md",
    "cookies": "cookies-PLACEHOLDER.md",
}

PLACEHOLDER_MARKER = "PLACEHOLDER-NOT-FOR-PUBLISH"


# A pin is the full 64-hex digest. A prefix (or anything else) refuses at import, so a shortened
# pin can never quietly widen what the build accepts.
for _route, (_name, _digest) in PINS.items():
    if not (len(_digest) == 64 and all(c in "0123456789abcdef" for c in _digest)):
        raise SystemExit(f"legal_pins: {_route} pin is not a full lowercase sha256: {_digest!r}")
