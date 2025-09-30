import os
import requests
from dotenv import load_dotenv

load_dotenv()

SUBSCRIPTION_KEY = os.getenv("AZURE_TRANSLATOR_KEY")
REGION = os.getenv("AZURE_TRANSLATOR_REGION", "eastus2")

ENDPOINT = "https://api.cognitive.microsofttranslator.com/translate"

def translate_text(text, from_lang, to_lang, model_deployment, translation_tone="formal") -> str:
    headers = {
        "Ocp-Apim-Subscription-Key": SUBSCRIPTION_KEY,
        "Ocp-Apim-Subscription-Region": REGION,
        "Content-Type": "application/json"
    }

    params = {
        "api-version": "2025-05-01-preview"
    }

    body = [{
        "text": text,
        "language": from_lang,
        "targets": [{
            "language": to_lang,
            "deploymentName": model_deployment,
            "tone": translation_tone  
        }]
    }]

    response = requests.post(ENDPOINT, params=params, headers=headers, json=body, timeout=30)
    response.raise_for_status()

    data = response.json()
    return data[0]["translations"][0]["text"]

if __name__ == "__main__":
    text_to_translate = "can you send me the details"
    translated_text = translate_text(text_to_translate, "en", "fr", "gpt-4o", translation_tone="formal")
    print(translated_text)
