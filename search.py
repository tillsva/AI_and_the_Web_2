from whoosh import index
from whoosh.qparser import QueryParser


def search(words):
    # returns all pages that contain all the words
    ix = index.open_dir("indexdir")
    with ix.searcher() as searcher:
        query = QueryParser("content", ix.schema).parse(" ".join(words))
        results = searcher.search(query, limit=None)
        return [{"url": r["url"], "title": r["title"]} for r in results]
