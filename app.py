from flask import Flask, request, render_template

from search import search

app = Flask(__name__)


# Landing page: shows the search form
@app.route("/")
def home():
    return render_template("home.html", title="Search Engine")


# Results page: /search?q=some+words
@app.route("/search", methods=["GET"])
def search_page():
    q = request.args.get("q", "").strip()
    d = search(q.split()) if q else []
    results = d["results"]
    suggestion = d["suggestion"]
    return render_template("results.html", title="Results", query=q, results=results, suggestion=suggestion)


if __name__ == "__main__":
    app.run(debug=True)
