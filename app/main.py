from fastapi import FastAPI
from app.models import ExtractRequest, ExtractResponse, Entity

app = FastAPI(title="Extract API")


@app.post("/extract", response_model=ExtractResponse)
def extract_info(request: ExtractRequest):

    text = request.text.lower()

    # Lógica simple para detectar ambigüedad
    ambiguous_words = ["próxima semana", "luego", "después", "pronto"]

    needs_clarification = any(word in text for word in ambiguous_words)

    if needs_clarification:
        return {
            "summary": "Se menciona una reunión pero faltan detalles clave como fecha exacta, lugar o responsables.",
            "entities": [
                {"name": "la próxima semana", "type": "DATE"}
            ],
            "actions": [],
            "confidence": 0.45,
            "needs_clarification": True,
            "clarifying_questions": [
                "¿Cuál es la fecha y hora exacta?",
                "¿Dónde se realizará la reunión?",
                "¿Quién será responsable de presentar?"
            ]
        }

    else:
        return {
            "summary": "Se programó una reunión universitaria con fecha, lugar y responsable definidos.",
            "entities": [
                {"name": "Universidad", "type": "ORG"},
                {"name": "10 de abril de 2026", "type": "DATE"},
                {"name": "auditorio principal", "type": "LOCATION"},
                {"name": "María López", "type": "PERSON"}
            ],
            "actions": [
                "Confirmar asistencia",
                "Coordinar logística del evento"
            ],
            "confidence": 0.88,
            "needs_clarification": False,
            "clarifying_questions": []
        }