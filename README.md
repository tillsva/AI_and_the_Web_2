# Artificial Intelligence and the Web Task 2

## Description 
This is a simple search engine for a website, consisting of a web crawler, a Whoosh search index, and a Flask based web interface. 

## Features 
- Crawls internal links and indexes HTML pages
- Searches page titles and content using stemming
- Gives suggestions for search queries 
- Display search results with title, URL and text previews 

## Setup
```
pip install -r requirements.txt
```

## Run
1. `python crawler.py` - crawls the site and builds the index in `indexdir/`
2. `python app.py` - starts the website on http://127.0.0.1:5000

`demos/` has the demo scripts from the course.
