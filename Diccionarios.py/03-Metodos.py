# Crear uno
datos = {"ciudad": "Cochabamba", "pais": "Bolivia"}

# Obtener todas las claves
print(datos.keys())

# Obtener todos los valores
print(datos.values())

# Obtener pares clave-valor
print(datos.items())

# Obtener valor con seguridad
print(datos.get("ciudad"))       # Cochabamba
print(datos.get("continente"))   # None (no da error)
