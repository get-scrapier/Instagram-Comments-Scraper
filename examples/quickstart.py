"""Instagram Comments Scraper: quickstart.

    export SCRAPIER_API_KEY=sk_live_...
    python examples/quickstart.py
"""
from scrapier_instagram_comments import InstagramComments

post_url = "https://www.instagram.com/p/REPLACE_ME/"

client = InstagramComments()  # reads SCRAPIER_API_KEY

comments = client.comments(post_url, max_items=100)
for c in comments:
    # replies_count is real; replies is empty when logged out
    print(c["owner_username"], c["likes_count"],
          c["replies_count"], c["text"][:50])

print(client.warning(post_url))   # why replies are empty
