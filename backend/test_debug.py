#!/usr/bin/env python
"""Script de debug para testear el API sin necesidad de TestClient"""

import sys
import json

# Agregar el directorio actual al path
sys.path.insert(0, '.')

try:
    from app.domain.models.location import Location
    from app.domain.services.route_service import optimize_route
    
    print("\n🔧 Debug de Route Optimizer API\n")
    print("=" * 60)
    
    # Test 1: Con strings como ID
    print("\n📝 Test 1: IDs como strings")
    try:
        locations = [
            Location(id="Almacén", lat=25.2048, lon=-77.2975),
            Location(id="Cliente 1", lat=25.226, lon=-77.2904),
            Location(id="Cliente 2", lat=25.1939, lon=-77.2695),
            Location(id="Cliente 3", lat=25.2089, lon=-77.3012),
            Location(id="Cliente 4", lat=25.2015, lon=-77.29),
        ]
        
        print(f"✅ Locations creadas: {len(locations)}")
        for loc in locations:
            print(f"   - {loc.id}: ({loc.lat}, {loc.lon})")
        
        print("\n🔄 Optimizando ruta...")
        optimized_locations, total_distance = optimize_route(locations)
        
        print(f"✅ ¡Ruta optimizada!")
        print(f"   Distancia total: {total_distance:.2f} km")
        print(f"   Orden optimizado:")
        for i, loc in enumerate(optimized_locations, 1):
            print(f"     {i}. {loc.id}")
            
    except Exception as e:
        print(f"❌ Error: {type(e).__name__}: {e}")
        import traceback
        traceback.print_exc()
    
    # Test 2: Con integers como ID
    print("\n\n📝 Test 2: IDs como integers")
    try:
        locations2 = [
            Location(id=1, lat=40.7128, lon=-74.0060),
            Location(id=2, lat=34.0522, lon=-118.2437),
            Location(id=3, lat=41.8781, lon=-87.6298),
        ]
        
        print(f"✅ Locations creadas: {len(locations2)}")
        for loc in locations2:
            print(f"   - ID {loc.id}: ({loc.lat}, {loc.lon})")
        
        print("\n🔄 Optimizando ruta...")
        optimized_locations2, total_distance2 = optimize_route(locations2)
        
        print(f"✅ ¡Ruta optimizada!")
        print(f"   Distancia total: {total_distance2:.2f} km")
        print(f"   Orden optimizado:")
        for i, loc in enumerate(optimized_locations2, 1):
            print(f"     {i}. ID {loc.id}")
            
    except Exception as e:
        print(f"❌ Error: {type(e).__name__}: {e}")
        import traceback
        traceback.print_exc()
        
    print("\n" + "=" * 60)
    print("✨ Pruebas completadas\n")
    
except Exception as e:
    print(f"❌ Error fatal: {e}")
    import traceback
    traceback.print_exc()
