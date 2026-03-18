from textblob import TextBlob

def analyze_sentiment(text):
    if not text:
        return "No input provided"

    analysis = TextBlob(text)
    polarity = analysis.sentiment.polarity

    if polarity > 0:
        return "😊 Positive Sentiment"
    elif polarity < 0:
        return "😡 Negative Sentiment"
    else:
        return "😐 Neutral Sentiment"