# lista[inicio : fin : paso]

# inicio: Índice donde empieza (incluido). Si no se especifica, es 0.
# fin: Índice donde termina (no incluido). Si no se especifica, es hasta el final.
# paso: Cada cuántos elementos tomar (por defecto 1).

numeros = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

print ("Desde el índice 2 hasta el 5 (no incluido)")
print(numeros[2:5])   # [2, 3, 4]
print()

print ("Desde el inicio hasta el índice 4 (no incluido)")
print(numeros[:4])    # [0, 1, 2, 3]
print()

print ("Desde el índice 5 hasta el final")
print(numeros[5:])    # [5, 6, 7, 8, 9]
print()

print ("Toda la lista, (Paso) pero saltando de 2 en 2")
print(numeros[::2])   # [0, 2, 4, 6, 8]
print()

print ("Imprimir todos los datos")
print(numeros[:])
print()

print ("Invertir la lista")
numeros.reverse()
print(numeros) 