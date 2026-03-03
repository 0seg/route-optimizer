# 🗺️ Route Optimizer API

API REST (proyecto personal) para optimización de rutas TSP mediante Nearest Neighbor + 2‑opt y distancia Haversine. Complejidad aproximada: O(n^2).

Implementa optimización de rutas basada en:

- Nearest Neighbor — O(n²)
- 2-opt refinement — O(n²)
- Distancia geodésica mediante fórmula de Haversine (WGS84)

Diseñada para sistemas de logística, delivery y planificación de rutas.

---

## 🚀 Tecnologías

- Python 3.10+
- FastAPI
- Uvicorn
- Pytest

---

## 📁 Estructura del Proyecto

```
route-optimizer/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── api/
│   │   │   └── routes.py
│   │   ├── core/
│   │   │   └── config.py
│   │   ├── domain/
│   │   │   ├── logic/
│   │   │   │   ├── distance.py
│   │   │   │   ├── tsp.py
│   │   │   │   └── two_opt.py
│   │   │   ├── models/
│   │   │   │   ├── location.py
│   │   │   │   └── route.py
│   │   │   └── services/
│   │   │       └── route_service.py
│   │   ├── infrastructure/
│   │   │   └── matrix/
│   │   │       └── distance_matrix.py
│   │   └── schemas/
│   │       ├── optimize_request.py
│   │       └── optimize_response.py
│   ├── requirements.txt
│   └── tests/
└── README.md
```

Arquitectura organizada por dominio, separando lógica algorítmica, modelos y capa de infraestructura.

---

## ⚙️ Ejecución Local

```bash
git clone https://github.com/tuusuario/route-optimizer.git
cd route-optimizer/backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Documentación automática disponible en:

```
http://localhost:8000/docs
```

---

## 📡 Endpoint

### POST `/api/v1/optimize`

Optimiza la ruta para un conjunto de ubicaciones.

### Request

```json
{
  "locations": [
    { "id": "A", "lat": 40.7128, "lon": -74.006 },
    { "id": "B", "lat": 40.758, "lon": -73.9855 }
  ]
}
```

- `id`: identificador único
- `lat`: latitud (-90 a 90)
- `lon`: longitud (-180 a 180)

Mínimo 2 ubicaciones.

---

### Response

```json
{
  "success": true,
  "route": [
    { "id": "A", "lat": 40.7128, "lon": -74.006 },
    { "id": "B", "lat": 40.758, "lon": -73.9855 }
  ],
  "total_distance": 12.45,
  "stops": 2,
  "algorithm": "TSP (Nearest Neighbor + 2-opt)",
  "execution_time": 2.3
}
```

- `total_distance`: distancia total en kilómetros
- `execution_time`: tiempo de ejecución en milisegundos

---

## 🧠 Enfoque Algorítmico

1. Generación de solución inicial mediante heurística Nearest Neighbor.
2. Mejora iterativa usando intercambios de bordes con 2-opt.
3. Cálculo de distancia usando la fórmula de Haversine sobre coordenadas WGS84.

Este enfoque produce soluciones cercanas al óptimo en tiempo cuadrático con excelente rendimiento práctico.

---

## 📊 Rendimiento Aproximado

| Nodos | Tiempo Promedio |
| ----- | --------------- |
| 10    | ~3 ms           |
| 100   | ~50 ms          |
| 500   | ~300 ms         |

Los tiempos dependen del hardware y la distribución espacial de los puntos.

---

## 🧪 Tests

```bash
cd backend
pytest
```

Incluye pruebas unitarias para el algoritmo TSP, optimización 2-opt y servicio de rutas.

---

## ⚠️ Limitaciones

- No garantiza solución óptima global (el TSP es un problema NP-hard).
- El rendimiento decrece en instancias muy grandes (>1000 nodos).
- Asume grafo completo y distancias simétricas.

---

## 📄 Licencia

MIT License.
