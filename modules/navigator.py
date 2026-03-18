def answer_question(article, question):
    context = article.get("desc", "")
    return f"Answer based on context: {context[:150]}"