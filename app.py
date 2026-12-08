from flask import Flask
from flask import request
from flask import render_template

app = Flask(__name__)

#Landing page
@app.route("/")
def home():
    return render_template("home.html", title="Search Engine")

DOCUMENTS = [
    {"title": "Test 1", "snippet": "This is the first test"},
    {"title": "Second Test", "snippet": "I am the second test."},
    {"title": "BREAKING: TEST", "snippet": "Only a test."},
]

@app.route("/search", methods=["GET"])
def search():
    q = request.args.get("q")
    results = DOCUMENTS
    return render_template("results.html", title="Results", query=q, results=results)



app.run(debug=True)
