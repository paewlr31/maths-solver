"""
Klient Google Gemini API — ekstrakcja treści zadania matematycznego z obrazka.
Używany przez prepare.py (CLI) i server.py (endpoint uploadu).
"""

import os, mimetypes
from pathlib import Path

try:
    from dotenv import load_dotenv
    load_dotenv(Path(__file__).resolve().parent / ".env")
except ImportError:
    pass


class GeminiError(Exception):
    pass


SYSTEM_PROMPT = """Przeczytaj ten obrazek i przepisz DOKŁADNIE treść zadania matematycznego.

ZASADY:
- Przepisz zadanie dokładnie — nie zmieniaj treści, nie rozwiązuj
- Zachowaj oryginalne wartości liczbowe, jednostki, oznaczenia
- **Wszystkie** wyrażenia matematyczne w LaTeX: $...$ lub $$...$$
  - dotyczy to też liczb w odpowiedziach wielokrotnego wyboru (np. $6$, $36$)
  - dotyczy jednostek ($cm$, $m/s$, $kg$)
  - dotyczy symboli ($\sqrt{}$, $\frac{}$, $\cdot$, itp.)
  - każda liczba która jest częścią wyrażenia matematycznego ma być w $ $
- Jeśli obrazek zawiera geometrię — umieść szczegółowy opis między markerami #vis-start i #vis-end
  - #vis-start pojawia się TYLKO gdy jest geometria (inaczej brak go w ogóle)
  - Opisz dokładnie: figury, wierzchołki, środki, promienie, kąty, odcinki
  - Użyj LaTeX dla oznaczeń: $\triangle ABC$, $\odot O$, $\angle ABC$, $\overline{AB}$
  - #vis-start i #vis-end to osobne linie, zawartość to luźny tekst
  - Jeśli nie jesteś pewien — napisz "prawdopodobnie" zamiast zgadywać
- Jeśli tekst po polsku — zapisz po polsku (if Polish — write in Polish)
- Jeśli tekst po angielsku — zapisz po angielsku
- Nie dodawaj komentarzy, nie odpowiadaj na pytanie — tylko treść zadania

FORMAT WYJŚCIA — czysty Markdown:
# Tytuł (jeśli widoczny na obrazku)

Treść zadania...

- wypunktowania jeśli są w zadaniu
- $wzory_w_latex$"""


def _get_mime(path: Path) -> str:
    mime, _ = mimetypes.guess_type(path.name)
    return mime or "image/jpeg"


def call_gemini(image_path: Path, model: str = "gemini-3.1-flash-lite") -> str:
    """Wyślij obrazek do Gemini, zwróć treść zadania jako Markdown."""
    try:
        from google import genai
        from google.genai import types as genai_types
    except ImportError:
        raise GeminiError(
            "Brak pakietu google-genai. Zainstaluj: pip install google-genai"
        )

    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise GeminiError(
            "Brak GEMINI_API_KEY. Ustaw zmienną lub utwórz plik .env"
        )

    client = genai.Client(api_key=api_key)
    image_bytes = image_path.read_bytes()
    mime = _get_mime(image_path)

    response = client.models.generate_content(
        model=model,
        contents=[
            SYSTEM_PROMPT,
            genai_types.Part.from_bytes(data=image_bytes, mime_type=mime),
        ],
    )

    if not response.candidates:
        reason = ""
        if response.prompt_feedback:
            reason = f": {response.prompt_feedback.block_reason}"
        raise GeminiError(f"Gemini nie zwrócił odpowiedzi{reason}")

    return response.text.strip()
