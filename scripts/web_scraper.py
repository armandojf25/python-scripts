"""Simple web scraper that extracts links and titles from a webpage."""
import requests
from bs4 import BeautifulSoup
import argparse
import json

def scrape_links(url):
    response = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'})
    soup = BeautifulSoup(response.text, 'html.parser')
    links = []
    for a in soup.find_all('a', href=True):
        title = a.get_text(strip=True)
        href = a['href']
        if title and href.startswith('http'):
            links.append({'title': title, 'url': href})
    return links

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('url')
    parser.add_argument('--json', action='store_true')
    args = parser.parse_args()
    links = scrape_links(args.url)
    if args.json:
        print(json.dumps(links, indent=2))
    else:
        for l in links:
            print(f"{l['title']}: {l['url']}")
