from flask import Flask, render_template, jsonify, request
import requests

app = Flask(__name__)

TWEETFEED_BASE = "https://api.tweetfeed.live/v1"


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/iocs")
def get_iocs():
    time_range = request.args.get("time", "today")
    tag = request.args.get("tag", "").strip()
    ioc_type = request.args.get("type", "").strip()

    # Build URL: /v1/{time}[/{tag}][/{type}]
    url = f"{TWEETFEED_BASE}/{time_range}"
    if tag:
        url += f"/{tag}"
    if ioc_type:
        url += f"/{ioc_type}"

    try:
        response = requests.get(url, timeout=15)
        response.raise_for_status()
        data = response.json()
        return jsonify({"success": True, "data": data, "count": len(data), "url": url})
    except requests.exceptions.RequestException as e:
        return jsonify({"success": False, "data": [], "count": 0, "error": str(e)})
    except Exception as e:
        return jsonify({"success": False, "data": [], "count": 0, "error": str(e)})


if __name__ == "__main__":
    app.run(debug=True, port=5000)
