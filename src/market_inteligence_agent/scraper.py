# scraper.py
import requests
from bs4 import BeautifulSoup

def scrape_news(topic: str, max_articles: int = 20):
    """
    Scrape news articles related to a topic using Bing News search.
    Returns a list of dicts: {title, url, summary, date}.
    """
    base_url = "https://www.bing.com/news/search"
    params = {"q": topic, "qft": "sortbydate='1'"}  # sort by latest
    headers = {"User-Agent": "Mozilla/5.0"}

    response = requests.get(base_url, params=params, headers=headers)
    if response.status_code != 200:
        return [{"error": f"Failed to fetch news (status {response.status_code})"}]

    soup = BeautifulSoup(response.text, "html.parser")
    articles = []
    results = soup.select("div.news-card") or soup.select("div.t_s") or []

    for result in results[:max_articles]:
        title_tag = result.find("a")
        summary_tag = result.find("div", class_="snippet") or result.find("div", class_="snippetText")
        date_tag = result.find("span", class_="source")

        title = title_tag.get_text(strip=True) if title_tag else "No title"
        url = title_tag["href"] if title_tag and title_tag.has_attr("href") else "#"
        summary = summary_tag.get_text(strip=True) if summary_tag else "No summary"
        date = date_tag.get_text(strip=True) if date_tag else "Unknown"

        articles.append({
            "title": title,
            "url": url,
            "summary": summary,
            "date": date
        })

    return articles
