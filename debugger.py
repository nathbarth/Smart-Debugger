# debugger.py
import json
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("❌ La clé GROQ_API_KEY n'est pas définie dans le fichier .env.")

client = OpenAI(api_key=GROQ_API_KEY, base_url="https://api.groq.com/openai/v1")


def analyse_code(code_source: str, erreur: str) -> dict:
    """
    Envoie le code et l'erreur au modèle IA pour obtenir un diagnostic.
    Retourne un dictionnaire JSON.
    """

    system_prompt = """Tu es un agent expert en débogage Python.
Ton rôle :
1. Expliquer clairement la cause de l'erreur.
2. Proposer une correction.
3. Fournir une version corrigée du code.

Réponds STRICTEMENT au format JSON comme ceci :

{
    "cause": "...",
    "correction": "...",
    "code_corrige": "..."
}
"""

    user_prompt = f"""Voici le code source du script :