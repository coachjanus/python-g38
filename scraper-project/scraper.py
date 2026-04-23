import csv
import json
import logging
import time
from typing import Optional, List, Dict

import pandas as pd
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

# ---------------------- Logging ----------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# ---------------------- Scraper ----------------------
class BookScraper:
    def __init__(self, base_url: str = "https://books.toscrape.com/"):
        self.base_url = base_url
        self.session = self._create_session()
        self.books: List[Dict] = []

    def _create_session(self) -> requests.Session:
        """Create a session with retry strategy."""
        session = requests.Session()

        retries = Retry(
            total=5,
            backoff_factor=0.5,
            status_forcelist=[429, 500, 502, 503, 504],
        )

        adapter = HTTPAdapter(max_retries=retries)
        session.mount("http://", adapter)
        session.mount("https://", adapter)
        
        # Set global headers for this session
        session.headers.update({
            "User-Agent": "Mozilla/5.0 (compatible; BookScraper/1.0)"
        })

        return session

    def fetch_page(self, url: str) -> Optional[BeautifulSoup]:
        """Fetch page with timeout + retries."""
        try:
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            return BeautifulSoup(response.text, "html.parser")
        except requests.RequestException as e:
            logger.error(f"Failed to fetch {url}: {e}")
            return None

    # def extract_books_from_page(self, soup: BeautifulSoup) -> List[Dict]:
    #     """Extract structured book data."""
    #     books = []

    #     for article in soup.select("article.product_pod"):
    #         title = "Unknown"
    #         price = None

    #         # Title
    #         link = article.select_one("h3 a")
    #         if link:
    #             title = link.get("title", link.text).strip()

    #         # Price
            
    #         price_tag = article.find('p', class_='price_color')
    #         price = price_tag.text.strip() if price_tag else "Unknown Price"
    #         # price_tag = article.select_one(".price_color")
    #         if price_tag:
    #             raw_price = price_tag.text.strip()
    #             try:
    #                 price = float(raw_price.replace("£", ""))
    #             except ValueError:
    #                 price = None

    #         books.append({
    #             "title": title,
    #             "price": price
    #         })

    #     return books
    
    def extract_books_from_page(self, soup: BeautifulSoup) -> list[dict]:
        """Extracts book data (title and price) from a BeautifulSoup object."""
        books = []
        for article in soup.find_all('article', class_='product_pod'):
            # The full title is usually stored in the 'title' attribute of the link inside the <h3> tag
            h3_tag = article.find('h3')
            link_tag = h3_tag.find('a') if h3_tag else None
            title = link_tag.get('title') if link_tag else "Unknown Title"

            # Extract price
            price_tag = article.find('p', class_='price_color')
            raw_price = price_tag.text.strip() if price_tag else "Unknown Price"
            
            raw_price = (raw_price.replace("Â£", ""))
            price = float(raw_price)

            books.append({'title': title, 'price': price})
            
        return books

    def get_next_page_url(self, soup: BeautifulSoup, current_url: str) -> Optional[str]:
        """Get next page URL safely."""
        next_link = soup.select_one("li.next a")
        if next_link and next_link.get("href"):
            return urljoin(current_url, next_link["href"])
        return None

    def get_categories(self) -> Dict[str, str]:
        """Fetch categories."""
        soup = self.fetch_page(self.base_url)
        categories = {}

        if not soup:
            return categories

        for a in soup.select(".side_categories ul ul li a"):
            name = a.text.strip()
            url = urljoin(self.base_url, a["href"])
            categories[name] = url

        return categories

    def scrape_url(self, start_url: str, delay: float = 0.5) -> List[Dict]:
        """Scrape all pages with polite rate limiting."""
        current_url = start_url
        books = []
        page = 1

        while current_url:
            logger.info(f"Scraping page {page}: {current_url}")

            soup = self.fetch_page(current_url)
            if not soup:
                break

            page_books = self.extract_books_from_page(soup)
            books.extend(page_books)

            logger.info(f"Found {len(page_books)} books")

            current_url = self.get_next_page_url(soup, current_url)
            page += 1

            time.sleep(delay)  # rate limiting

        return books

    def run(self):
        """Scrape entire catalog."""
        logger.info("Starting full scrape")
        self.books = self.scrape_url(self.base_url)
        logger.info(f"Done. Total books: {len(self.books)}")

    def scrape_categories(self, category_names: List[str]) -> Dict[str, pd.DataFrame]:
        """Scrape selected categories."""
        available = self.get_categories()
        results = {}

        for name in category_names:
            match = next(
                (k for k in available if k.lower() == name.lower()),
                None
            )

            if not match:
                logger.warning(f"Category not found: {name}")
                continue

            logger.info(f"Scraping category: {match}")
            books = self.scrape_url(available[match])

            df = pd.DataFrame(books)
            filename = f"{match.lower().replace(' ', '_')}.csv"

            self._save_csv(books, filename)
            results[match] = df

        return results

    def to_dataframe(self) -> pd.DataFrame:
        return pd.DataFrame(self.books)
    
    # ---------------------- Saving ----------------------
    def _save_csv(self, data: List[Dict], filename: str):
        if not data:
            logger.warning(f"No data for {filename}")
            return

        try:
            with open(filename, "w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=["title", "price"])
                writer.writeheader()
                writer.writerows(data)

            logger.info(f"Saved CSV: {filename}")

        except IOError as e:
            logger.error(f"CSV save failed: {e}")

    def save_to_csv(self, filename="books.csv"):
        self._save_csv(self.books, filename)

    def save_to_json(self, filename="books.json"):
        if not self.books:
            logger.warning("No data to save")
            return

        try:
            with open(filename, "w", encoding="utf-8") as f:
                json.dump(self.books, f, indent=2, ensure_ascii=False)

            logger.info(f"Saved JSON: {filename}")

        except IOError as e:
            logger.error(f"JSON save failed: {e}")
