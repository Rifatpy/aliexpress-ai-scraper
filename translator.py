from deep_translator import GoogleTranslator
import asyncio

async def translate_keywords(keyword, target_lang='en'):
    try:
        translated_kw = GoogleTranslator(source='auto', target=target_lang).translate(keyword)
    except Exception:
        translated_kw = keyword  # Fallback to original if translation fails
    return translated_kw

#Example usage:
# keywords = ["g�rtel leder damen", "g�rtel kaufen damen"]
# translated_keywords = asyncio.run(translate_keywords(keywords))   
# print(translated_keywords)
