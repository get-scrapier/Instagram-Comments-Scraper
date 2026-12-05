"""Instagram Comments Scraper: quickstart.

    export SCRAPIER_API_KEY=sk_live_...
    python examples/quickstart.py [POST_URL]
"""
import sys

from scrapier_instagram_comments import InstagramComments

# Pass your own post URL, or run as-is to try a public National Geographic post.
post_url = sys.argv[1] if len(sys.argv) > 1 else "https://www.instagram.com/p/Df147tCiAyB/"

client = InstagramComments()  # reads SCRAPIER_API_KEY

comments = client.comments(post_url, max_items=100)
for c in comments:
    # replies_count is real; replies is empty when logged out
    print(c["owner_username"], c["likes_count"],
          c["replies_count"], c["text"][:50])

print(client.warning(post_url))   # why replies are empty
