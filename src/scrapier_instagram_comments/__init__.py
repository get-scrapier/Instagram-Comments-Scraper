"""Official Python client for the Scrapier ``instagram-comments`` endpoint.

Scrape the comments on any Instagram post or reel.

Walks the comments on an Instagram post or reel, with the commenter, the
like count and the reply count.

Reply *threads* are gated behind a login, so ``replies`` comes back
empty -- see the quirks.

::

    from scrapier_instagram_comments import InstagramComments

    client = InstagramComments(api_key="sk_live_...")   # or $SCRAPIER_API_KEY

    comments = client.comments(post_url, max_items=100)
    for c in comments:
        # replies_count is real; replies is empty when logged out
        print(c["owner_username"], c["likes_count"],
              c["replies_count"], c["text"][:50])

    print(client.warning(post_url))   # why replies are empty

For many inputs at once there is ``client.bulk(...)``, which submits a
background job instead of paging.

:class:`AsyncInstagramComments` is the same surface, awaited.

One package per endpoint: this one wraps ``instagram-comments`` and
nothing else. See the README for the other Scrapier endpoint packages.

Create a key at https://app.scrapier.io/dashboard/api-keys.
"""
from ._endpoints import ENDPOINT, ITEMS_KEY, SLUG, BULK_INPUT_KEY
from ._http import DEFAULT_BASE_URL, ENV_API_KEY, ENV_BASE_URL
from ._version import __version__
from .async_client import AsyncInstagramComments
from .client import InstagramComments
from .errors import (
    APIError,
    AuthenticationError,
    BadRequestError,
    ConfigurationError,
    InsufficientCreditsError,
    JobFailedError,
    NotFoundError,
    RateLimitError,
    ScrapeTimeoutError,
    ScrapierError,
    ServerError,
    ServiceUnavailableError,
    TransportError,
)
from .jobs import AsyncJob, Job
from .models import Page

__all__ = [
    "__version__",
    "InstagramComments",
    "AsyncInstagramComments",
    "Page",
    "Job",
    "AsyncJob",
    "ScrapierError",
    "ConfigurationError",
    "TransportError",
    "APIError",
    "BadRequestError",
    "AuthenticationError",
    "InsufficientCreditsError",
    "NotFoundError",
    "RateLimitError",
    "ServiceUnavailableError",
    "ScrapeTimeoutError",
    "ServerError",
    "JobFailedError",
    "DEFAULT_BASE_URL",
    "ENV_API_KEY",
    "ENV_BASE_URL",
    "ENDPOINT",
    "SLUG",
    "ITEMS_KEY",
    "BULK_INPUT_KEY",
]
