import requests
from bs4 import BeautifulSoup
import time
visited_urls = set()
def crawl(url, depth=1):
    if depth == 0 or url in visited_urls:
        return
    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code == 200:
            visited_urls.add(url)
            soup = BeautifulSoup(response.text, "html.parser")
            title = soup.title.string if soup.title else "No title"
            paragraph = soup.find("p")
            text = paragraph.get_text() if paragraph else "No paragraph found"
            print("Indexing:", url)
            print("Title:", title)
            print("First Paragraph:", text)
            print("-" * 30)
            # Crawl only a few links
            links = soup.find_all("a", href=True)[:5]
            for link in links:
                new_url = link["href"]
                if new_url.startswith("http"):
                    time.sleep(1)
                    crawl(new_url, depth - 1)
    except Exception as e:
        print("Error crawling:", url)
        print(e)
crawl("https://www.example.com")