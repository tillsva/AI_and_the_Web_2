from whoosh import index
from whoosh.qparser import QueryParser
from whoosh.qparser import MultifieldParser, AndGroup


def search(words):
    # returns all pages that contain all the words either in the text or the title
    ix = index.open_dir("indexdir")
    with ix.searcher() as searcher:
        query = MultifieldParser(["title", "content"], ix.schema, group=AndGroup).parse(" ".join(words))
        results = searcher.search(query, limit=None)
        found = [{"url": r["url"], "title": r["title"], "demo": r["content"][:200]} for r in results]

        #if nothing is found, we check if similar word is in the "spell" idx
        suggestion = None
        if not found and words:
            corrector = searcher.corrector("spell")
            known_words = set(searcher.lexicon("spell"))

            corrected_words = []
            changed = False

            #For every word, we check its known and if not we check if there are smiliar words with we later suggest 
            for word in words:
                if word.lower() in known_words:
                    corrected_words.append(word)
                    continue

                alternatives = corrector.suggest(word.lower(), limit=1)

                if alternatives:
                    corrected_words.append(alternatives[0])
                    changed = True
                else: 
                    corrected_words.append(word)
            if changed:
                suggestion = " ".join(corrected_words)

        return { "results": found, "suggestion": suggestion}    
