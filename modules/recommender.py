def filter_news(articles, interest):
    return [a for a in articles if interest.lower() in a["title"].lower()]