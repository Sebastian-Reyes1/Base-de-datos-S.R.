

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from pymongo import MongoClient
from bson import ObjectId
from typing import List, Optional
import os

app = FastAPI(title="API Venta de Frutas - MongoDB", version="1.0.0")

# Configurar CORS para permitir peticiones desde Angular (puerto 4200)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200", "*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Conexión a MongoDB (Local por defecto)
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
client = MongoClient(MONGO_URI)
db = client["tienda_frutas_db"]
coleccion_frutas = db["frutas"]

# Modelos Pydantic
class FrutaCreate(BaseModel):
    nombre: str = Field(..., example="Manzana Roja")
    categoria: str = Field(..., example="Pomáceas")
    precio_kg: float = Field(..., gt=0, example=2.50)
    stock_kg: int = Field(..., ge=0, example=100)
    origen: Optional[str] = Field(default="Nacional", example="Ambato")

class FrutaUpdate(BaseModel):
    nombre: Optional[str] = None
    categoria: Optional[str] = None
    precio_kg: Optional[float] = None
    stock_kg: Optional[int] = None
    origen: Optional[str] = None

# Helper para serializar ObjectId de MongoDB a JSON
def serializar_fruta(fruta) -> dict:
    return {
        "id": str(fruta["_id"]),
        "nombre": fruta["nombre"],
        "categoria": fruta["categoria"],
        "precio_kg": fruta["precio_kg"],
        "stock_kg": fruta["stock_kg"],
        "origen": fruta.get("origen", "Nacional")
    }

@app.get("/")
def raiz():
    return {"mensaje": "API de Venta de Frutas conectada a MongoDB correctamente"}

# CREATE: Crear una nueva fruta
@app.post("/api/frutas", status_code=201)
def crear_fruta(fruta: FrutaCreate):
    nueva_fruta = fruta.model_dump()
    resultado = coleccion_frutas.insert_one(nueva_fruta)
    fruta_creada = coleccion_frutas.find_one({"_id": resultado.inserted_id})
    return serializar_fruta(fruta_creada)

# READ: Obtener todas las frutas
@app.get("/api/frutas")
def listar_frutas():
    frutas = coleccion_frutas.find()
    return [serializar_fruta(f) for f in frutas]

# READ: Obtener una fruta por ID
@app.get("/api/frutas/{id}")
def obtener_fruta(id: str):
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=400, detail="ID inválido")
    fruta = coleccion_frutas.find_one({"_id": ObjectId(id)})
    if not fruta:
        raise HTTPException(status_code=404, detail="Fruta no encontrada")
    return serializar_fruta(fruta)

# UPDATE: Actualizar una fruta
@app.put("/api/frutas/{id}")
def actualizar_fruta(id: str, datos: FrutaUpdate):
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=400, detail="ID inválido")
    datos_filtrados = {k: v for k, v in datos.model_dump().items() if v is not None}
    if not datos_filtrados:
        raise HTTPException(status_code=400, detail="No se enviaron datos para actualizar")
    resultado = coleccion_frutas.update_one(
        {"_id": ObjectId(id)},
        {"$set": datos_filtrados}
    )
    if resultado.matched_count == 0:
        raise HTTPException(status_code=404, detail="Fruta no encontrada")
    fruta_actualizada = coleccion_frutas.find_one({"_id": ObjectId(id)})
    return serializar_fruta(fruta_actualizada)

# DELETE: Eliminar una fruta
@app.delete("/api/frutas/{id}")
def eliminar_fruta(id: str):
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=400, detail="ID inválido")
    resultado = coleccion_frutas.delete_one({"_id": ObjectId(id)})
    if resultado.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Fruta no encontrada")
    return {"mensaje": "Fruta eliminada correctamente"}
