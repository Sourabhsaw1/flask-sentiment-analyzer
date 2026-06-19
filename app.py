# ============================================================
# QSkill Internship - Task 3: Sentiment Analysis Web App
# Author  : Sourabh Saw
# GitHub  : https://github.com/Sourabhsaw1
# Stack   : Flask + TextBlob
# ============================================================

from flask import Flask, render_template, request, jsonify
from textblob import TextBlob

app = Flask(__name__)

def analyze_sentiment(text):
    blob = TextBlob(text)
    polarity    = round(blob.sentiment.polarity, 4)
    subjectivity = round(blob.sentiment.subjectivity, 4)

    if polarity > 0.1:
        sentiment = "POSITIVE"
        emoji     = "⚡"
        color     = "#CCFF00"
    elif polarity < -0.1:
        sentiment = "NEGATIVE"
        emoji     = "💀"
        color     = "#FF00FF"
    else:
        sentiment = "NEUTRAL"
        emoji     = "🔮"
        color     = "#00F0FF"

    return {
        "sentiment"    : sentiment,
        "emoji"        : emoji,
        "color"        : color,
        "polarity"     : polarity,
        "subjectivity" : subjectivity,
        "text"         : text,
        "word_count"   : len(text.split()),
        "char_count"   : len(text)
    }

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json()
    text = data.get("text", "").strip()
    if not text:
        return jsonify({"error": "No text provided"}), 400
    result = analyze_sentiment(text)
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)
