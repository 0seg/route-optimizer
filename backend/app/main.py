from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .api.routes import router

app = FastAPI(
    title="Route Optimizer API",
    description="API de optimización de rutas usando algoritmo TSP (Traveling Salesman Problem) con Nearest Neighbor y 2-opt",
    version="1.0.0",
    contact={
        "name": "Route Optimizer",
        "url": "https://github.com/yourusername/route-optimizer",
    },
    license_info={
        "name": "MIT",
        "url": "https://opensource.org/licenses/MIT",
    }
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Health check endpoint
@app.get("/")
def read_root():
    return {"status": "ok", "message": "Route Optimizer API is running"}

@app.get("/api/v1/health")
def health_check():
    return {"status": "ok", "version": "1.0.0"}

app.include_router(router)

