# Lista de números
numeros = [1, 2, 3, 4, 5]

print(numeros) #Imprime todos los numeros

# Lista de strings
frutas = ["manzana", "banana", "naranja"]

# Lista mixta
mixta = [1, "hola", True, 3.14]

# Lista vacía
vacia = []


# Acceso a Elementos (Indexado)

# Reglas del indexado:
# El primer elemento tiene índice 0.
# El último elemento puede accederse con -1.
# Si intentamos acceder a un índice fuera de rango, Python lanza un error (IndexError).
frutas = ["manzana", "banana", "naranja", "uva"]

print(frutas[0])    # "manzana" (primer elemento)
print(frutas[2])    # "naranja" (tercer elemento)
print(frutas[-1])   # "uva" (último elemento)
print(frutas[-2])   # "naranja" (penúltimo elemento)

# Error (no existe el índice 4)
# print(frutas[4])    # IndexError: list index out of range-

