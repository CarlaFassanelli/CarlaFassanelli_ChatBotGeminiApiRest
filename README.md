# ChatBot Gemini API

Servicio REST en Python que utiliza la API de Gemini para crear un chatbot con sesiones, roles y memoria de conversación.

## Requisitos

- Python 3.10+
- Dependencias de `requirements.txt`
- Clave de API: `GEMINI_API_KEY`

## Variables de entorno

| Variable | Uso | Default |
| --- | --- | --- |
| `GEMINI_API_KEY` | Clave privada de Gemini | obligatorio |
| `MODEL` | Modelo de Gemini | `gemini-1.5-flash` |
| `MAX_RETRIES` | Reintentos a la API | `3` |
| `TIMEOUT_SECONDS` | Tiempo máximo de espera | `30` |
| `MAX_HISTORY` | Mensajes guardados por sesión | `12` |
| `PORT` | Puerto del servidor | `8000` |
| `RELOAD` | Recarga automática | `false` |

Podés colocarlos en un archivo `.env` en la raíz.

## Instalación

```bash
git clone https://github.com/tuusuario/ChatBotGemini.git
cd ChatBotGemini
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

## Ejecución

Arranca el servidor FastAPI (recarga automática opcional):

```bash
uvicorn main:app --reload
# o
python main.py  # usa PORT y RELOAD definidos en el entorno
```

El servicio estará disponible bajo `http://localhost:8000`.

## Endpoints principales

- `GET /health`: Verifica que el servicio esté vivo.
- `GET /roles`: Devuelve los roles disponibles del asistente.
- `POST /chat`: Envía un mensaje al bot.

### Ejemplo `POST /chat`

```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{
        "message": "Hola, ¿podés explicarme recursión?",
        "role": "profesor"
      }'
```

Respuesta:

```json
{
  "session_id": "c9b41f8f7b154879a68ca0df5525cbba",
  "role": "profesor",
  "reply": "..."
}
```

Guarda el `session_id` y reutilízalo en la siguiente llamada para mantener el contexto. Puedes añadir `reset: true` para limpiar el historial de esa sesión o cambiar el rol enviando otro valor en `role`.

## Contribución

Las contribuciones son bienvenidas. Abre un issue o envía un pull request.
