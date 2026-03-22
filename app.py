from flask import Flask, render_template, jsonify, request
import data

app = Flask(__name__)

@app.route("/")
def index():
    info = data.get_conference_info()
    return render_template("index.html", info=info)

@app.route("/api/schedule")
def api_schedule():
    search_query = request.args.get("q", "")
    category = request.args.get("category", "")
    schedule = data.get_enriched_schedule(search_query, category)
    return jsonify({"schedule": schedule})

@app.route("/api/categories")
def api_categories():
    schedule = data.get_schedule()
    categories = list(set([item["category"] for item in schedule if item["type"] == "talk"]))
    categories.sort()
    return jsonify({"categories": categories})

if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
