# Crear uno
datos = {"ciudad": "Cochabamba", "pais": "Bolivia"}

# Acceder a un valor
print(datos["ciudad"])  # Cochabamba

# Agregar o modificar
# [clave] = [valor]
datos["continente"] = "América"
datos["pais"] = "Bolivia 🇧🇴"

# Eliminar una clave
del datos["ciudad"]

# Verificar si existe una clave
print("ciudad" in datos)  # True

print(datos)