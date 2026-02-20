#Punto de entrada de la aplicación FastAPI

from fastapi import FastAPI
from api.libros import router as libros_router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="API Biblioteca personal",
    description="API para gestionar una biblioteca personal",
    version="1.0.0",
)

# Configuración de CORS para permitir solicitudes desde el frontend
origins = [
    "http://localhost:4200",  # URL del frontend 
    "http://localhost:5173",  # URL del fromtend Vite
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Bienvenido a la API de la biblioteca personal"}

app.include_router(libros_router)