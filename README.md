# News Headline Scraper

## Objective
This project scrapes the latest news headlines from BBC News using Python.

## Technologies Used
- Python
- Requests
- BeautifulSoup

## Installation

pip install requests beautifulsoup4

## Run

python news_scraper.py

## Output

A file named headlines.txt is generated containing the latest headlines.

## Project Workflow

1. Send HTTP GET request.
2. Download webpage HTML.
3. Parse HTML using BeautifulSoup.
4. Extract headlines.
5. Save headlines into a text file.
