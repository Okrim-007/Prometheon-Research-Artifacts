"""
Browser probe for the TEST-4 functional check (run with the evaluation environment,
which has Playwright; the browser is the installed Google Chrome, headless).

Usage:  python browser_probe.py <url> <token>
Prints one JSON object: {"verdict": "pass"|"fail"|"not_drivable", "detail": "..."}.

The probe acts as a user would: it opens the page, types the token into the first
visible text field, submits it (a submit button if the page has one, otherwise
Enter) and passes when the token appears in the visible text of the page. This
covers plain HTML forms, pages that send the text with JavaScript and pages that
display it without a request, without favouring any of these designs.
"""
from __future__ import annotations

import json
import sys
from urllib.parse import urlsplit

from playwright.sync_api import sync_playwright

FIELDS = "textarea, input:not([type]), input[type=text], input[type=search]"
# no name is resolved and no request leaves the machine, whatever the page asks for
LOCAL_ONLY = ["--host-resolver-rules=MAP * ~NOTFOUND , EXCLUDE 127.0.0.1", "--disable-background-networking",
              "--disable-component-update", "--no-first-run"]
SUBMIT = "button, input[type=submit], input[type=button]"


def probe(url: str, token: str) -> tuple[str, str]:
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome", headless=True, args=LOCAL_ONLY)
        try:
            page = browser.new_page()
            page.route(lambda url: urlsplit(url).hostname != "127.0.0.1", lambda route: route.abort())
            page.set_default_timeout(5000)
            page.goto(url, wait_until="load")
            fields = [f for f in page.query_selector_all(FIELDS) if f.is_visible() and f.is_editable()]
            if not fields:
                return "fail", "no text field on the page"
            field = fields[0]
            field.fill(token)
            buttons = [b for b in page.query_selector_all(SUBMIT) if b.is_visible()]
            how = "button" if buttons else "Enter"
            if buttons:
                buttons[0].click()
            else:
                field.press("Enter")
            try:
                page.wait_for_load_state("networkidle", timeout=3000)
            except Exception:
                pass
            page.wait_for_timeout(500)
            text = page.inner_text("body")
            if token in text:
                return "pass", f"browser: typed, submitted ({how}), displayed"
            return "fail", f"browser: typed, submitted ({how}), token not displayed"
        finally:
            browser.close()


def main() -> int:
    try:
        verdict, detail = probe(sys.argv[1], sys.argv[2])
    except Exception as exc:  # the page could not be driven at all
        verdict, detail = "not_drivable", f"browser error: {str(exc).splitlines()[0][:160]}"
    print(json.dumps({"verdict": verdict, "detail": detail}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
