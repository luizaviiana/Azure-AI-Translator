import os
import requests
from dotenv import load_dotenv

load_dotenv()

SUBSCRIPTION_KEY = os.getenv("AZURE_TRANSLATOR_KEY")
REGION = os.getenv("AZURE_TRANSLATOR_REGION", "eastus2")

ENDPOINT = "https://api.cognitive.microsofttranslator.com/translate"

def translate_text(text: str, from_lang: str, to_lang: str) -> str:
    headers = {
        "Ocp-Apim-Subscription-Key": SUBSCRIPTION_KEY,
        "Ocp-Apim-Subscription-Region": REGION,
        "Content-Type": "application/json"
    }

    params = {
        "api-version": "3.0",
        "from": from_lang,
        "to": to_lang
    }

    body = [{"text": text}]

    response = requests.post(ENDPOINT, params=params, headers=headers, json=body, timeout=30)
    response.raise_for_status()

    data = response.json()
    return data[0]["translations"][0]["text"]

if __name__ == "__main__":
    translated_text = translate_text("j'ai un problème avec ma commande.", "fr", "en")
    print(translated_text)
