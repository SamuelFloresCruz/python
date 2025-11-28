# Solicitar una frase al usuario
frase = input("Escribe una frase: ")

# Inicializar contador de vocales
contador_vocales = 0

# Definir las vocales que se van a contar
vocales = "aeiouAEIOU"

# Recorrer cada carácter en la frase
for caracter in frase:
    if caracter in vocales:
        contador_vocales += 1

# Mostrar el resultado
print("La cantidad total de vocales es:", contador_vocales)
