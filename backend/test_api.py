from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

print("\n" + "="*60)
print("🧪 Pruebas de Route Optimizer API")
print("="*60 + "\n")

# Test optimize endpoint con IDs numéricos
print("📝 Test 1: Optimización con IDs numéricos")
payload = {
    'locations': [
        {'id': 1, 'lat': 40.7128, 'lon': -74.0060},
        {'id': 2, 'lat': 34.0522, 'lon': -118.2437},
        {'id': 3, 'lat': 41.8781, 'lon': -87.6298}
    ]
}

resp = client.post('/api/v1/optimize', json=payload)
if resp.status_code == 200:
    data = resp.json()
    print(f'✅ ¡Funciona correctamente!')
    print(f'   Paradas: {data["stops"]}')
    print(f'   Distancia: {data["total_distance"]:.2f} km')
    print(f'   Tiempo: {data["execution_time"]:.2f} ms')
    print(f'   Algoritmo: {data["algorithm"]}')
else:
    print(f'❌ Error {resp.status_code}: {resp.text}')

# Test optimize endpoint con IDs alfanuméricos
print("\n📝 Test 2: Optimización con IDs alfanuméricos")
payload2 = {
    'locations': [
        {'id': 'Almacén Central', 'lat': 25.2048, 'lon': -77.2975},
        {'id': 'Cliente A', 'lat': 25.2260, 'lon': -77.2904},
        {'id': 'Cliente B', 'lat': 25.1939, 'lon': -77.2695},
        {'id': 'Cliente C', 'lat': 25.2089, 'lon': -77.3012}
    ]
}

resp2 = client.post('/api/v1/optimize', json=payload2)
if resp2.status_code == 200:
    data2 = resp2.json()
    print(f'✅ ¡Funciona correctamente!')
    print(f'   Paradas: {data2["stops"]}')
    print(f'   Distancia: {data2["total_distance"]:.2f} km')
    print(f'   Tiempo: {data2["execution_time"]:.2f} ms')
    print(f'   Ruta optimizada:')
    for i, loc in enumerate(data2['route'], 1):
        print(f'     {i}. {loc["id"]}: ({loc["lat"]:.4f}, {loc["lon"]:.4f})')
else:
    print(f'❌ Error {resp2.status_code}: {resp2.text}')

print("\n" + "="*60)
print("✨ Pruebas completadas")
print("="*60 + "\n")
