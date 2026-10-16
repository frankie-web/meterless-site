"""The site footer (ruling 581 item 4): the SAME links, in this order, with these labels, on every
published page (index, waitlist, joined and the six legal pages). Relative links only. Ruling 734
item 2c adds FastSpring's standard notice, verbatim, to the same footers (FOOTER_NOTICE below).

`mdpage.render_page` writes FOOTER_NAV_HTML on every legal page; index.html, waitlist/index.html
and joined/index.html carry the same six anchors by hand. `check_site.py` (check `footer`) proves
every published HTML page carries FOOTER_LINKS as one unbroken run of anchors, label for label and
href for href, and that no footer href is absolute.
"""
import html

# (label, href), in the ruled order
FOOTER_LINKS = (
    ("Terms", "/terms"),
    ("Refund Policy", "/refunds"),
    ("Acceptable Use", "/acceptable-use"),
    ("Make-Good", "/make-good"),
    ("Privacy Notice", "/privacy"),
    ("Cookies", "/cookies"),
)

FOOTER_NAV_HTML = ('<nav class="footer-links" aria-label="Legal">'
                   + "".join(f'<a href="{html.escape(h, quote=True)}">{html.escape(t, quote=False)}</a>'
                             for t, h in FOOTER_LINKS)
                   + "</nav>")

# Ruling 734 item 2c: FastSpring's standard notice, VERBATIM, in every footer. `mdpage.render_page`
# writes FOOTER_NOTICE_HTML on the six legal pages; index.html, waitlist/index.html and
# joined/index.html carry the same text by hand in an element of class "footer-notice".
# `check_site.py` (check `footer`) proves every published HTML page carries exactly one such element
# whose text is FOOTER_NOTICE, byte for byte.
FOOTER_NOTICE = ("Our order process is conducted by our online reseller FastSpring. FastSpring is the "
                 "Merchant of Record for all our orders. FastSpring handles all customer service "
                 "inquiries and returns.")

FOOTER_NOTICE_HTML = f'<p class="footer-notice">{html.escape(FOOTER_NOTICE, quote=False)}</p>'

FOOTER_HTML = FOOTER_NAV_HTML + FOOTER_NOTICE_HTML
