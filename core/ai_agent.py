import os
from dotenv import load_dotenv
from typing import Optional
import logging
import re
import requests

load_dotenv()

OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://127.0.0.1:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3")

def _generate_with_llama3(prompt: str) -> Optional[str]:
    try:
        resp = requests.post(
            f"{OLLAMA_HOST}/api/generate",
            json={
                "model": OLLAMA_MODEL,
                "prompt": prompt,
                "stream": False,
                "options": {"temperature": 0.2, "num_predict": 256},
            },
            timeout=30,
        )
        resp.raise_for_status()
        data = resp.json()
        text = data.get("response")
        if isinstance(text, str) and text.strip():
            return text
        return None
    except Exception as exc:
        logging.exception("Ollama generation failed: %s", exc)
        return None

def get_medicine_suggestion(symptoms: str) -> str:
    disclaimer = (
        "Note: This is not medical advice. Consult a licensed clinician for diagnosis and treatment."
    )
    # Always use Ollama (llama3) to generate the full answer
    prompt = (
        "You are a careful medical assistant. Provide relevant, safe guidance for the symptoms below. "
        "Do NOT make a diagnosis. Prefer non-prescription options and include cautions. Keep it specific to the user's symptoms.\n\n"
        f"Symptoms: {symptoms}\n\n"
        "Return exactly four sections titled: 'Possible causes (non-diagnostic)', 'Self-care tips', "
        "'OTC options (check labels/contraindications)', 'When to seek care'."
    )

    response = _generate_with_llama3(prompt)
    if isinstance(response, str) and response.strip():
        final_text = response.strip()
    else:
        final_text = (
            "We could not reach the AI service right now. General guidance: rest, hydrate, consider OTC analgesics per label, "
            "and seek urgent care for chest pain, trouble breathing, confusion, severe dehydration, or high persistent fever."
        )
    return f"Symptoms: {symptoms}\n\n{final_text}\n\n{disclaimer}"
