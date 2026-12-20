
import requests
from bs4 import BeautifulSoup
import json

url = "https://quotes.toscrape.com/"

# Send HTTP request
response = requests.get(url)

if response.status_code == 200:
    soup = BeautifulSoup(response.text, "html.parser")

    quotes = []

    # Extract quotes and authors
    for item in soup.find_all("div", class_="quote"):
        quote = item.find("span", class_="text").text
        author = item.find("small", class_="author").text

        quotes.append({
            "quote": quote,
            "author": author
        })

    # Save data into JSON file
    with open("quotes.json", "w") as file:
        json.dump(quotes, file, indent=4)

    print("Quotes scraped successfully!")

    for item in quotes:
        print(item["quote"])
        print("Author:", item["author"])
        print()

else:
    print("Failed to fetch website.")
