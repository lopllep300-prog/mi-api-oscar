import os
from fastapi import FastAPI, HTTPException, Header
from pydantic import BaseModel
from groq import Groq
from duckduckgo_search import DDGS
from fastapi.middleware.cors import CORSMiddleware

# --- CONFIGURACIÓN ---
CLAVE_MOTOR_GROQ = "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"
MI_API_KEY_PROPIA = "OSCAR-MASTER-99"

app = FastAPI()

# IMPORTANTE: Esto permite que tu HTML hable con el Servidor
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

client = Groq(api_key=CLAVE_MOTOR_GROQ)

class Peticion(BaseModel):
    pregunta: str
    usar_internet: bool = True

def buscar_web(query):
    try:
        with DDGS() as ddgs:
            res = list(ddgs.text(query, max_results=2))
            return "\n".join([f"- {r['body']}" for r in res])
    except: return ""

@app.post("/v1/chat")
async def chat_oscar(datos: Peticion, x_api_key: str = Header(None)):
    # Verificación de tu clave
    if x_api_key != MI_API_KEY_PROPIA:
        raise HTTPException(status_code=401, detail="Key incorrecta")

    contexto = ""
    if datos.usar_internet:
        info = buscar_web(datos.pregunta)
        if info: contexto = f"\nINFO WEB:\n{info}"

    try:
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "Eres una IA creada por Oscar. Responde en español."},
                {"role": "user", "content": datos.pregunta + contexto}
            ]
        )
        # Enviamos la respuesta limpia
        return {"respuesta": completion.choices[0].message.content}
    except Exception as e:
        return {"respuesta": f"Error del motor: {str(e)}"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)