from flask import Flask, render_template, request, jsonify
from logic import process_review
from stats import add_record, get_stats

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")


@app.post("/analyze")
def analyze():
    data = request.json
    txt = data["review"]
    rating = int(data["rating"])

    sentiment, psychotype, topics, answer = process_review(txt, rating)

    add_record(sentiment, psychotype, topics)

    return jsonify({
        "sentiment": sentiment,
        "psychotype": psychotype,
        "topics": topics,
        "answer": answer
    })


@app.get("/stats")
def stats():
    st = get_stats()
    return render_template("stats.html", stats=st)


#app.run(port=5000, debug=True)

app.run(host='0.0.0.0', port=5000, debug=True)
