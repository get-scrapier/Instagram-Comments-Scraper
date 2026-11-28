# Changelog

All notable changes to `scrapier-instagram-comments` are recorded here.
This project follows [Semantic
Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-10-28

First release. Wraps the `instagram-comments` endpoint.

### Added

- `InstagramComments` and `AsyncInstagramComments`, with identical surfaces.
- `comments`, `iter_comments` and `comments_page`, bounded by `max_items` and `max_pages`, with a repeated-cursor guard so a server that re-serves a cursor cannot bill an endless loop.
- `bulk()` and `job()` for the v1 background job form, with `Job`/`AsyncJob` handles that poll, wait and reattach by id.
- A typed error hierarchy under `ScrapierError`, including `InsufficientCreditsError` carrying `.balance` and `.required`, and `RateLimitError` carrying `.retry_after`. 429/503/5xx and transport failures retry with jittered backoff; 400/401/404 and a 402 about the balance do not.
- `scrapier-instagram-comments` command-line tool, JSON-only on stdout.
- `fetch()` as an escape hatch for parameters not yet wrapped.
- `py.typed`, so type checkers see the annotations.

### Renamed parameters

The wire name is kept in `_params.py` and nowhere else:

- `url` for the wire's `urls`.

### Notes on the API

Measured against the live endpoint and documented in the README rather
than smoothed over:

- **``replies`` is always empty, but ``replies_count`` is not.**
Instagram serves reply threads only to logged-in sessions, so a
logged-out scrape returns the parent comments with an accurate
``replies_count`` and an empty ``replies`` list. The response says so in
its ``warning``, which :meth:`warning` reads. ``include_replies`` and
``max_replies_per_comment`` therefore have no effect here. Scrapier does
have an endpoint that fetches reply threads, but it requires your own
Instagram session cookie, so it is not packaged.

- The envelope also carries ``partial`` and ``elapsed_sec``, which tell
you whether the page was cut short and how long it took.

[0.1.0]: https://github.com/devscraper-007/scrapier-instagram-comments/releases/tag/v0.1.0
