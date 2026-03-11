# 🧠 Extract API - S4

API de **extracción de información y análisis de texto** desarrollada con **FastAPI**.  
Este proyecto forma parte de la **tarea S4 del módulo de Inteligencia Artificial**.

---

## 📖 Descripción

**Extract API** es una aplicación que procesa texto en **lenguaje natural** para:

✨ **Extraer entidades nombradas**
- Personas
- Organizaciones
- Fechas
- Ubicaciones

🔍 **Detectar ambigüedad** en la información proporcionada  

📝 **Generar resúmenes** con la información más relevante  

⚙️ **Sugerir acciones** basadas en el contenido del texto  

❓ **Generar preguntas de clarificación** cuando la información no es suficiente  

La API utiliza **análisis de texto y detección de palabras clave** para evaluar la claridad y completitud de la información.

---

## 🚀 Inicio Rápido

### 📌 Requisitos Previos

Antes de comenzar asegúrate de tener instalado:

- 🐍 Python 3.8 o superior
- 📦 pip (gestor de paquetes de Python)
- 🌐 Git

---

## 📥 Clonar el Repositorio

```bash
git clone https://github.com/Andy-Rojop/API_XTRACT
cd API_EXTRACCION
⚙️ Instalación
1️⃣ Crear entorno virtual (recomendado)
En Windows
python -m venv venv
venv\Scripts\activate
En macOS / Linux
python3 -m venv venv
source venv/bin/activate
2️⃣ Instalar dependencias
pip install -r requirements.txt

Este comando instalará las librerías necesarias:

FastAPI – Framework moderno para APIs

Uvicorn – Servidor para ejecutar la aplicación

Pydantic – Validación de datos

Otras dependencias adicionales

🗂️ Estructura del Proyecto
S4/
│
├── app/
│   ├── __pycache__/      # Archivos compilados automáticamente
│   ├── main.py           # Endpoints de la API
│   └── models.py         # Modelos de datos (Pydantic)
│
├── requirements.txt      # Dependencias
└── README.md             # Documentación del proyecto
📄 Descripción de Archivos
📌 main.py

Contiene la aplicación FastAPI con el endpoint principal:

POST /extract

Encargado de procesar el texto y devolver el análisis.

📌 models.py

Define los modelos de datos usando Pydantic:

ExtractRequest → modelo de solicitud

Entity → modelo de entidad detectada

ExtractResponse → modelo de respuesta

▶️ Ejecución de la API

Ejecuta el servidor con:

uvicorn app.main:app --reload

La API estará disponible en:

http://localhost:8000/docs

La documentación interactiva se genera automáticamente con Swagger UI.

📡 Endpoints de la API
🔹 POST /extract

Extrae información relevante desde un texto.

📤 Request
{
  "text": "Se realizará una reunión universitaria el próximo mes",
  "domain": "academic"
}
📥 Response
⚠️ Información Ambigua
{
  "summary": "Se menciona una reunión pero faltan detalles clave como fecha exacta, lugar o responsables.",
  "entities": [
    {
      "name": "la próxima semana",
      "type": "DATE"
    }
  ],
  "actions": [],
  "confidence": 0.45,
  "needs_clarification": true,
  "clarifying_questions": [
    "¿Cuál es la fecha y hora exacta?",
    "¿Dónde se realizará la reunión?",
    "¿Quién será responsable de presentar?"
  ]
}
✅ Información Clara
{
  "summary": "Se programó una reunión universitaria con fecha, lugar y responsable definidos.",
  "entities": [
    {
      "name": "Universidad",
      "type": "ORG"
    },
    {
      "name": "10 de abril de 2026",
      "type": "DATE"
    },
    {
      "name": "auditorio principal",
      "type": "LOCATION"
    },
    {
      "name": "María López",
      "type": "PERSON"
    }
  ],
  "actions": [
    "Confirmar asistencia",
    "Coordinar logística del evento"
  ],
  "confidence": 0.88,
  "needs_clarification": false,
  "clarifying_questions": []
}
🧪 Pruebas de la API
🔎 Usar Swagger

Una vez ejecutado el servidor abre:

http://localhost:8000/docs
💻 Usar cURL
curl -X POST "http://localhost:8000/extract" \
  -H "Content-Type: application/json" \
  -d '{"text": "Reunión el próximo mes", "domain": "academic"}'
🐍 Usar Python
import requests

url = "http://localhost:8000/extract"

payload = {
    "text": "Se realizará una reunión el 10 de abril en el auditorio principal",
    "domain": "academic"
}

response = requests.post(url, json=payload)

print(response.json())

---
