# Public Page Scraping with Scrapling

## What is installed

- Scrapling 0.5.4 (BSD-3-Clause) in a dedicated virtual environment:
  `~/workspace/tools/scrapling/.venv/bin/python`
- Installed 2026-12-15 and verified: `Selector` parsing with CSS
  selectors works (extracted titles and like counts from sample HTML).
- Only the parser is installed. The fetcher/browser extras and the
  `scrapling install` browser download were deliberately not installed:
  they are heavy and push toward stealth crawling, which this user does
  not need. Revisit only if a concrete public-page task requires HTTP
  fetching, and tell the user before adding them.

## When to use it

- The nightly 23:00 competitor / selection / hotspot research, when a
  public page (hot list, product page, article index) needs to become a
  clean table instead of eyeballing screenshots.
- Any one-off job of turning saved public HTML into rows: title, price,
  likes, date, link.

## Boundaries

- Public pages only, low frequency, respect the site's robots rules and
  terms. No login-wall bypass, no stealth/anti-bot evasion.
- Douyin and Xiaohongshu account data comes from the logged-in browser,
  never from scraping those platforms. Scraping them risks the accounts
  this user earns money with.
- Web reading still goes through the browser tools; Scrapling here is
  the parser for HTML already legitimately obtained, not a replacement
  browser.

## How to use it

```python
from scrapling.parser import Selector

page = Selector(html)
rows = [
    (node.css("h2::text").get(), node.css(".likes::text").get())
    for node in page.css("article.note")
]
```

Run scripts with the venv python above, keep one-off scripts in the
task's workspace folder, and deliver the table (CSV/Markdown) plus the
source URL and fetch date so numbers can be re-checked.
