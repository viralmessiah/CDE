from flask import Flask, render_template, jsonify
import requests
import json

app = Flask(__name__)


def get_meme():
    # Try multiple endpoints in order; some older hosts return 404 now.
    endpoints = [
        "https://meme-api.com/gimme",  # current working endpoint
        "https://meme-api.herokuapp.com/gimme",  # legacy (often 404)
    ]

    last_error = None
    for url in endpoints:
        try:
            resp = requests.get(url, timeout=5)
            resp.raise_for_status()
            data = resp.json()

            previews = data.get("preview") or []
            if previews:
                meme_large = previews[-2] if len(previews) > 1 else previews[-1]
            else:
                meme_large = data.get("url")

            subreddit = data.get("subreddit", "unknown")

            if not meme_large:
                raise ValueError("No meme URL found in API response")

            return meme_large, subreddit
        except (requests.RequestException, ValueError, json.JSONDecodeError, KeyError) as exc:
            last_error = exc
            continue

    fallback_url = "https://placehold.co/600x400?text=Meme+temporarily+unavailable"
    return fallback_url, f"error fetching meme: {last_error}"


@app.route("/")
def index():
    meme_pic, subreddit = get_meme()
    return render_template("meme_index.html", meme_pic=meme_pic, subreddit=subreddit)


@app.route("/api/meme")
def api_meme():
    meme_pic, subreddit = get_meme()
    return jsonify({"meme_pic": meme_pic, "subreddit": subreddit})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)