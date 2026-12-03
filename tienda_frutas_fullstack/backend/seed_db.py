from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["tienda_frutas_db"]
coleccion = db["frutas"]

frutas_iniciales = [
    {"nombre": "Manzana Gala", "categoria": "Pomáceas", "precio_kg": 2.40, "stock_kg": 80, "origen": "Ambato"},
    {"nombre": "Banano Cavendish", "categoria": "Tropical", "precio_kg": 1.10, "stock_kg": 150, "origen": "Machala"},
    {"nombre": "Fresa", "categoria": "Frutos Rojos", "precio_kg": 3.50, "stock_kg": 45, "origen": "Cayambe"},
    {"nombre": "Naranjilla", "categoria": "Cítricos / Andina", "precio_kg": 2.00, "stock_kg": 60, "origen": "Baeza"},
    {"nombre": "Mango Tommy", "categoria": "Tropical", "precio_kg": 1.80, "stock_kg": 95, "origen": "Guayas"}
]

if coleccion.count_documents({}) == 0:
    coleccion.insert_many(frutas_iniciales)
    print("Base de datos 'tienda_frutas_db' poblada con éxito.")
else:
    print("La colección ya contiene datos.")
