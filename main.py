import feedparser
import requests
import time

API_KEY = "1054562727442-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"
BLOG_ID = "868362597429"

RSS_FEEDS = [
    "https://cointelegraph.com/rss",
    "https://www.coindesk.com/arc/outboundfeeds/rss/",
    "https://wazirx.com/blog/feed/",
    "https://gizmodo.com/rss"
]

POST_INTERVAL = 1800
POSTED_LINKS_FILE = "posted_links.txt"

def load_posted_links():
    try:
        with open(POSTED_LINKS_FILE, "r") as f:
            return set(f.read().splitlines())
    except:
        return set()

def save_posted_link(link):
    with open(POSTED_LINKS_FILE, "a") as f:
        f.write(link + "\n")

def create_blogger_post(title, content):
    url = f"https://www.googleapis.com/blogger/v3/blogs/{BLOG_ID}/posts/"
    data = {"kind": "blogger#post", "title": title, "content": content}
    params = {"key": API_KEY}
    res = requests.post(url, json=data, params=params)
    print(res.text)

def start_bot():
    posted_links = load_posted_links()
    while True:
        for feed in RSS_FEEDS:
            news = feedparser.parse(feed)
            for entry in news.entries:
                link = entry.link
                if link not in posted_links:
                    title = entry.title
                    content = entry.summary if "summary" in entry else entry.description
                    create_blogger_post(title, content)
                    save_posted_link(link)
                    posted_links.add(link)
        time.sleep(POST_INTERVAL)

start_bot()
