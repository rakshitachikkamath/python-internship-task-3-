import requests
from bs4 import BeautifulSoup

# BBC News URL
url = "https://www.bbc.com/news"

# Header to act like a browser
headers = {
    "User-Agent": "Mozilla/5.0"
}

try:
    # Send GET request
    response = requests.get(url, headers=headers)

    # Check request success
    response.raise_for_status()

    # Parse HTML
    soup = BeautifulSoup(response.text, "html.parser")

    # Find headline tags
    headlines = soup.find_all(["h2", "h3"])

    # Remove duplicates
    unique_headlines = []

    for headline in headlines:
        text = headline.get_text(strip=True)

        if text and text not in unique_headlines:
            unique_headlines.append(text)

    # Save headlines
    with open("headlines.txt", "w", encoding="utf-8") as file:
        file.write("Top BBC News Headlines\n")
        file.write("=" * 40 + "\n\n")

        for i, title in enumerate(unique_headlines, start=1):
            file.write(f"{i}. {title}\n")

    print("Headlines saved successfully!")

except requests.exceptions.RequestException as e:
    print("Error:", e)