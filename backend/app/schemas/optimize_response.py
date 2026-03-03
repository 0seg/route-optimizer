from pydantic import BaseModel, Field
from typing import List, Union
from datetime import datetime


class LocationSchema(BaseModel):
    id: Union[int, str] = Field(description="Identificador único de la ubicación")
    lat: float = Field(ge=-90, le=90, description="Latitud (grados)") 
    lon: float = Field(ge=-180, le=180, description="Longitud (grados)")


class OptimizeResponse(BaseModel):
    success: bool = Field(default=True, description="Indica si la optimización fue exitosa")
    timestamp: datetime = Field(default_factory=datetime.utcnow, description="Marca de tiempo de la respuesta")
    version: str = Field(default="1.0", description="Versión del API")
    route: List[LocationSchema] = Field(description="Ruta optimizada ordenada")
    total_distance: float = Field(description="Distancia total de la ruta en kilómetros")
    stops: int = Field(description="Número de paradas en la ruta")
    algorithm: str = Field(description="Algoritmo utilizado para la optimización")
    execution_time: float = Field(default=0, description="Tiempo de ejecución en milisegundos")
