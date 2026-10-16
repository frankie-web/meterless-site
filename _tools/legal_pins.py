"""The six legal documents the apex serves, and the FULL sha256 each must carry (ruling 581;
earlier pins: rulings 553 and 554).

Served UNEDITED: the page is built from the file, and the file is refused unless its sha256 EQUALS
the full digest below (never a prefix). Nothing may change these digests except a new ruling
(ruling 588, 7 Oct 2026: acceptable-use moves to v1.4, the Paddle content rules; ruling 734,
16 Oct 2026: all six move to the FastSpring versions dated 2026-10-16);
a file that does not match is not served, it fails the build (fail closed).

Directory `_legal/` is excluded from publishing by GitHub Pages (Jekyll skips paths starting with
an underscore), so the sources live in the repository without becoming routes of their own. The
superseded sources (privacy v1.3, cookies v1.2, acceptable-use v1.3, and, by ruling 734, terms v1.3,
refunds v1.0, acceptable-use v1.4, make-good v1.3, privacy v1.4 and cookies v1.3) stay there as
history and are not pinned.
"""

# route  ->  (source file in _legal/, required full sha256)
PINS = {
    "terms": ("terms-v1.4-2026-10-16.md",
              "1957bc60edec5ee1c9503edce50d8e3e2e2d74d01dd39cafc688a3c6e30386dc"),
    "refunds": ("refunds-v1.1-2026-10-16.md",
                "65af39f39711b305b4f669d03d156b96784e8d62f42b07f8ce10a7f8a1f3d461"),
    "acceptable-use": ("acceptable-use-v1.5-2026-10-16.md",
                       "d0bd1d067bcea8d539b105e4f76b70adb7ce15c907327ee9a8caeb559d563ec5"),
    "make-good": ("make-good-v1.4-2026-10-16.md",
                  "2697cadf628d4f69e11c7401aba8b411a4266c81636af332f73694f73d30ab03"),
    "privacy": ("privacy-v1.5-2026-10-16.md",
                "4f3b906ddb36087045c1e223051792ae0f2768262999aa651e17078809406e2e"),
    "cookies": ("cookies-v1.4-2026-10-16.md",
                "fea3fb33dc74ca1988576153efbcee3047cbc7b3d373e9706e0ab6a3db98d41a"),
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
