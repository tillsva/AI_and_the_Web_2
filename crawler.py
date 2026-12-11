"""
crawler.py - standalone web crawler for out search engine.
"""
import os
import time
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup
from whoosh.index import create_in
from whoosh.fields import *
from whoosh.analysis import StemmingAnalyzer, StandardAnalyzer

START_URL = "http://info.cern.ch/hypertext/WWW/TheProject.html"
MAX_PAGES = 200
DELAY = 0

def crawl(start_url, writer):
    server = urlparse(start_url).netloc
    to_visit = [start_url]
    visited = set()

    while to_visit and len(visited) < MAX_PAGES:
        url = to_visit.pop(0)
        if url in visited:
            continue
        visited.add(url)

        # page download
        try:
            response = requests.get(url, timeout=10)
        except requests.RequestException as error:
            print(f" COuld not reachout {url}: {error}")
            continue

        content_type = response.headers.get("Content-Type", "")
        if response.status_code != 200 or "text/html" not in content_type:
            continue

        #extracting title and  text
        soup = BeautifulSoup(response.text, "html.parser")
        title = soup.title.string.strip() if soup.title and soup.title.string else url
        text = soup.get_text(separator=" ", strip=True)
        print(f"[{len(visited)}] {title} - {url}")

        # Add the page to the index + Extra spell field for the spellchecker 
        writer.add_document(url=url, title=title, content=text, spell=text)


        for link in soup.find_all("a", href=True):
            new_url = urljoin(url, link["href"]).split("#")[0]  # Remove fragment
            if urlparse(new_url).netloc == server and new_url not in visited:
                to_visit.append(new_url)
        time.sleep(DELAY)

    print(f"\nDone: visited {len(visited)} pages.")


if __name__ == "__main__":
    #Schema with a Stemminganalyzer to get more results and the "spell" field with the StandardAnalyzer to enable suggestions without the stemmed version  
    schema = Schema(url=ID(stored=True), 
                    title=TEXT(stored=True, analyzer=StemmingAnalyzer()), 
                    content=TEXT(stored=True, analyzer=StemmingAnalyzer()),
                    spell=TEXT(analyzer=StandardAnalyzer()))
    os.makedirs("indexdir", exist_ok=True)
    ix = create_in("indexdir", schema)
    writer = ix.writer()
    crawl(START_URL, writer)
    writer.commit()
