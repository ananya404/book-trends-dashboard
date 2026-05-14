import requests
from bs4 import BeautifulSoup
import pandas as pd

data = []

for page in range(1, 6):

    url = f"https://books.toscrape.com/catalogue/page-{page}.html"

    response = requests.get(url)

    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    for book in books:

        title = book.h3.a["title"]

        price = book.find("p", class_="price_color").text.replace('Â', '')

        availability = book.find(
            "p",
            class_="instock availability"
        ).text.strip()

        data.append({
            "Title": title,
            "Price": price,
            "Availability": availability
        })

df = pd.DataFrame(data)

df.to_csv("books.csv", index=False)

print(df.head())

print("\n✅ Multi-page scraping completed")
