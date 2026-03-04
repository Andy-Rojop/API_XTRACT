# Extract API - S4

API de extracción de información y análisis de texto basada en FastAPI. Este proyecto es parte de la tarea S4 del módulo de Inteligencia Artificial.

## 📋 Descripción

Extract API es una aplicación que procesa texto en lenguaje natural para:
- **Extraer entidades nombradas** (personas, organizaciones, fechas, ubicaciones)
- **Detectar ambigüedad** en la información proporcionada
- **Generar resúmenes** de la información clave
- **Sugerir acciones** basadas en el contenido
- **Proporcionar preguntas de clarificación** cuando sea necesario

La API utiliza análisis de texto y lógica de detección de palabras clave para evaluar la claridad y completitud de la información.

## 🚀 Inicio Rápido

### Requisitos Previos

- Python 3.8 o superior
- pip (gestor de paquetes de Python)
- Git (para clonar el repositorio)

### Clonar el Repositorio

```bash
# Clonar el repositorio
git clone <https://github.com/DanyCabrera/Extract-API>

# Navegar al directorio del proyecto
cd Extract-API
```

### Instalación

1. **Crear un entorno virtual (recomendado)**

```bash
# En Windows
python -m venv venv
venv\Scripts\activate

# En macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

2. **Instalar las dependencias**

```bash
pip install -r requirements.txt
```

Este comando instalará todas las librerías necesarias, incluyendo:
- **FastAPI**: Framework moderno para construir APIs
- **Uvicorn**: Servidor ASGI para ejecutar la aplicación
- **Pydantic**: Validación de datos y serialización
- Y otras dependencias adicionales

## 📦 Estructura del Proyecto

```
S4/
├── app/
│   ├── __pycache__/          # Archivos compilados de Python (generado automáticamente)
│   ├── main.py               # Archivo principal con los endpoints de la API
│   └── models.py             # Modelos de datos con Pydantic
├── requirements.txt          # Dependencias del proyecto
└── README.md                 # Este archivo
```

### Descripción de Archivos

- **`main.py`**: Contiene la aplicación FastAPI con el endpoint principal `/extract` que realiza el procesamiento del texto
- **`models.py`**: Define los modelos de datos:
  - `ExtractRequest`: Modelo para solicitudes
  - `Entity`: Modelo para entidades extraídas
  - `ExtractResponse`: Modelo para respuestas

## 🏃 Ejecución / Despliegue

### Ejecución
```bash
uvicorn app.main:app --reload
```
La API estará disponible en: **http://localhost:8000/docs**

## 📡 API Endpoints

### POST `/extract`

Extrae información y entidades de un texto proporcionado.

**Request:**
```json
{
  "text": "Se realizará una reunión universitaria el próximo mes",
  "domain": "academic"
}
```

**Response (Exitosa - Información Ambigua):**
```json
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
```

**Response (Información Clara):**
```json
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
```

## 🧪 Pruebas de la API

### Usar Swagger UI (interfaz interactiva)

Una vez que el servidor esté ejecutándose, accede a:
- **http://localhost:8000/docs**

### Usar cURL

```bash
curl -X POST "http://localhost:8000/extract" \
  -H "Content-Type: application/json" \
  -d '{"text": "Reunión el próximo mes", "domain": "academic"}'
```

### Usar Python

```python
import requests

url = "http://localhost:8000/extract"
payload = {
    "text": "Se realizará una reunión el 10 de abril en el auditorio principal",
    "domain": "academic"
}

response = requests.post(url, json=payload)
print(response.json())
```