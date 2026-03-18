from textblob import TextBlob

def track_story(articles):
    timeline = []
    for i, a in enumerate(articles):
        sentiment = TextBlob(a["content"]).sentiment.polarity
        timeline.append({
            "step": i + 1,
            "title": a["title"],
            "sentiment": sentiment
        })
    return timeline