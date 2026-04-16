from deep_translator import GoogleTranslator
from config import TARGET_LANG

def translate(text):
    return GoogleTranslator(source='auto', target=TARGET_LANG).translate(text)