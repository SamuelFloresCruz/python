# Creación de variables, sintaxis básica

# nombre_variable = valor


#  Entrada y salida en Python

# 🔹 Mostrar texto en pantalla con print()
print("¡Bienvenido a Python!")

# 🔹 Solicitar datos al usuario con input()
nombre = input("¿Cómo te llamas? ")  # input() almacena datos como cadena de texto (str)
edad = input("¿Cuántos años tienes? ")  # Recibe texto, aunque sea un número

# 🔹 Conversión de tipos: Convertimos la edad de texto (str) a número (int)
edad = int(edad)  # Ahora la edad es un número entero y podemos hacer cálculos

# 🔹 Uso de f-strings para formateo de texto (Método moderno y recomendado)
print(f"Hola, {nombre}. Tienes {edad} años.")

# 🔹 Uso de .format() para formateo de texto (Otra alternativa)
print("Hola, {}. En 5 años tendrás {} años.".format(nombre, edad + 5))

# 🔹 Manejo de errores con try-except (Evita que el programa falle si el usuario ingresa texto en lugar de números)
try:
    numero = int(input("Ingresa un número entero: "))  # Intentamos convertir la entrada a número
    print(f"El doble de {numero} es {numero * 2}.")
except ValueError:  # Se activa si la conversión falla (por ejemplo, si el usuario ingresa letras)
    print("⚠ Error: Ingresa solo números válidos.")

# ✅ ¡Código completo con entrada, salida, conversión y formateo de texto!
