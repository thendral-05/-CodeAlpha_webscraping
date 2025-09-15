web scraping

import requests
from bs4 import BeautifulSoup

# Example website to scrape
url = "https://quotes.toscrape.com/"

# Send request
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

# Extract all quotes and authors
quotes = []
for quote in soup.find_all("div", class_="quote"):
    text = quote.find("span", class_="text").get_text()
    author = quote.find("small", class_="author").get_text()
    quotes.append({"quote": text, "author": author})

# Print results
for q in quotes:
    print(f"{q['quote']} — {q['author']}")
