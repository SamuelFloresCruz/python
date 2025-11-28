# Programa que guarda nombre y edad en un diccionario

# Pedimos datos al usuario
nombre = input("¿Cuál es tu nombre? ")
edad = input("¿Cuántos años tienes? ")

# Creamos el diccionario
usuario = {
    "nombre": nombre,
    "edad": edad
}

# Mostramos el mensaje usando el diccionario
print(f"Hola {usuario['nombre']}, tienes {usuario['edad']} años. ¡Bienvenido!")
