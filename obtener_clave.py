# Script para ver tus claves disponibles
claves = {
    "INTEGRACION_WEB": "WEB-CLIENT-2026",
    "USO_PERSONAL": "OSCAR-MASTER-99"
}

print("------------------------------------------")
print("   GESTOR DE CLAVES API - IA OSCAR")
print("------------------------------------------")
print(f"Tu clave para la página web es: {claves['INTEGRACION_WEB']}")
print(f"Tu clave maestra es: {claves['USO_PERSONAL']}")
print("------------------------------------------")
print("Endpoint para la web: http://localhost:8000/v1/chat")