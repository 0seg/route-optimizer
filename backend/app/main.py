from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .api.routes import router

app = FastAPI(
    title="Route Optimizer API",
    description="API de optimización de rutas usando algoritmo TSP (Traveling Salesman Problem) con Nearest Neighbor y 2-opt",
    version="1.0.0",
)


@app.get("/")
def read_root():
    return {"message": "Bienvenido a la API de optimización de rutas. Visita /docs para ver la documentación."}

@app.get("/api/v1/health")
def health_check():
    return {"status": "ok", "message": "API de optimización de rutas está funcionando correctamente."}

app.include_router(router)

