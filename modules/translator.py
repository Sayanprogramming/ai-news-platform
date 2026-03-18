from deep_translator import GoogleTranslator

#Translate News Function
def translate_news(text, target_lang):
    try:
        translated = GoogleTranslator(
            source='auto',
            target=target_lang
        ).translate(text)

        return translated

    except Exception as e:
        print("Translation error:", e)
        return text