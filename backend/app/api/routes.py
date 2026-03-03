from fastapi import APIRouter, HTTPException
from ..schemas.optimize_request import OptimizeRequest
from ..schemas.optimize_response import OptimizeResponse
from ..domain.services.route_service import optimize_route
from ..domain.models.location import Location
import time


router = APIRouter(
    prefix="/api/v1",
    tags=["optimization"],
    responses={404: {"description": "Not found"}},
)


@router.post(
    "/optimize",
    response_model=OptimizeResponse,
    summary="Optimizar ruta",
    description="Optimiza una ruta TSP usando algoritmo Nearest Neighbor + 2-opt para las ubicaciones proporcionadas",
    responses={
        200: {"description": "Ruta optimizada exitosamente"},
        400: {"description": "Error en los datos de entrada"}
    }
)
def optimize(request: OptimizeRequest):
    try:
        start_time = time.time()
        
        locations = [
            Location(id=loc.id, lat=loc.lat, lon=loc.lon)
            for loc in request.locations
        ]

        optimized_locations, total_distance = optimize_route(locations)

        route_list = []
        for loc in optimized_locations:
            route_list.append({
                "id": loc.id,
                "lat": loc.lat,
                "lon": loc.lon
            })

        execution_time = (time.time() - start_time) * 1000  # En milisegundos

        return OptimizeResponse(
            success=True,
            route=route_list,
            total_distance=round(total_distance, 2),
            stops=len(optimized_locations),
            algorithm="TSP (Nearest Neighbor + 2-opt)",
            execution_time=round(execution_time, 2)
        )

    except Exception as e:
        import traceback
        error_msg = f"{type(e).__name__}: {str(e)}\n{traceback.format_exc()}"
        print(f"❌ Error en optimización: {error_msg}")
        raise HTTPException(status_code=400, detail=error_msg)