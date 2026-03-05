import requests
from bs4 import BeautifulSoup
class WebCrawler:
    def __init__(self):
        self.visited_uris = set()
    def crawl(self, url, depth=3):
        if depth == 0:
            return
        if url in self.visited_uris:
            return
        try:
            response = requests.get(url)
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, 'html.parser')
                self.index_page(url, soup)
                self.visited_uris.add(url)
                for link in soup.find_all('a'):
                    new_url = link.get('href')
                    print(f"crawling {new_url}")
                    if new_url and new_url.startswith('http'):
                        self.crawl(new_url, depth - 1)
        except Exception as e:
            print(f"Error crawling {url}: {e}")
    def index_page(self, url, soup):
        # Here you can implement your indexing logic
        # For demonstration, let's just print the title and first paragraph
        title = soup.title.string if soup.title else "No title"
        paragraph = soup.find('p').get_text() if soup.find('p') else "No paragraph found"
        print(f"Indexing: {url}")
        print(f"Title: {title}")
        print(f"First Paragraph: {paragraph}")
        print("--------------------")
# Example usage
if __name__ == "__main__":
    crawler = WebCrawler()
    crawler.crawl("https://www.example.com")