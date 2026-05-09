import requests
from bs4 import BeautifulSoup


def scrape_pricing_page(url):
    response = requests.get(
        url,
        headers={"User-Agent": "Mozilla/5.0"},
        timeout=10
    )

    if response.status_code != 200:
        return f"Failed to fetch page. Status code: {response.status_code}"

    soup = BeautifulSoup(response.text, "html.parser")

    title = soup.title.string if soup.title else "No title found"

    paragraphs = soup.find_all("p")
    content = " ".join([p.get_text(strip=True) for p in paragraphs[:5]])

    return {
        "title": title,
        "content_preview": content
    }


if __name__ == "__main__":
    url = "https://slack.com/pricing"

    result = scrape_pricing_page(url)

    print("\nPricing Scraper Result:\n")
    print(result)