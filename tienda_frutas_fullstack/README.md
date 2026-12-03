# App Full-Stack: Venta de Frutas (Angular + Python FastAPI + MongoDB)

## Arquitectura del Proyecto
Angular no se conecta directamente a MongoDB por seguridad (expondría credenciales en el navegador). La arquitectura sigue el flujo estándar:
`Angular (Frontend :4200)` <---> `Python FastAPI (API REST :8000)` <---> `MongoDB (:27017)`

---

## Paso 1: Base de Datos (MongoDB)
1. Asegúrate de tener **MongoDB Community Server** corriendo en `mongodb://localhost:27017/` (puedes verificarlo abriendo **MongoDB Compass** y conectándote a `localhost:27017`).
2. La base de datos se llamará `tienda_frutas_db` y la colección `frutas` (MongoDB las crea automáticamente al insertar el primer documento).

---

## Paso 2: Levantar el Backend en Python (FastAPI)
1. Abre una terminal en la carpeta `backend/`:
   ```bash
   cd backend
   python -m venv venv
   # En Windows:
   venv\Scripts\activate
   # En Linux/Mac:
   source venv/bin/activate
   ```
2. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```
3. (Opcional) Carga datos de prueba en MongoDB:
   ```bash
   python seed_db.py
   ```
4. Inicia el servidor FastAPI con Uvicorn:
   ```bash
   uvicorn main:app --reload
   ```
   - API disponible en: `http://localhost:8000`
   - Documentación interactiva (Swagger): `http://localhost:8000/docs`

---

## Paso 3: Levantar el Frontend en Angular
1. Asegúrate de tener Node.js y Angular CLI instalados (`npm install -g @angular/cli`).
2. Crea un proyecto nuevo de Angular:
   ```bash
   ng new tienda-frutas-ui --standalone --routing=false --style=css
   cd tienda-frutas-ui
   ```
3. Reemplaza los archivos dentro de `src/app/` con los incluidos en la carpeta `frontend/src/app/` de este ZIP:
   - `fruta.model.ts`
   - `fruta.service.ts`
   - `app.component.ts`
   - `app.component.html`
   - `app.component.css`
   - `app.config.ts`
4. Ejecuta la aplicación Angular:
   ```bash
   ng serve -o
   ```
   La aplicación se abrirá en `http://localhost:4200`.
