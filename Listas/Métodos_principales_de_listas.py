frutas = ["manzana", "banana", "mandarina", "pomelo"] 

# append() → Añadir un elemento al final
# lista.append(elemento)
print("append")
frutas.append("naranja") #Dato insertado en la posición final
print(frutas)  # ["manzana", "banana", "naranja", "mandarina", "pomelo", "naranja"]

# insert() → Insertar en una posición específica
# lista.insert(indice, elemento)
print("insert")
frutas.insert(2,"Sandilla") # Dato insertado en la posición deseada, en este caso la 2
print (frutas)

# remove() → Eliminar el primer elemento que coincida
# lista.remove(elemento)
print("remove")
frutas.remove("banana") # Elimina el primer dato similar
print (frutas)

# pop() → Eliminar y retornar el elemento en una posición
# lista.pop(indice)
print("pop")
frutas.pop(0) # Elimina usando el indice
print (frutas)


numeros = [9,7,1,3,2,1,5,6,1]

# sort() → Ordenar la lista (de menor a mayor o alfabéticamente)
# lista.sort()
print("sort")
numeros.sort()
print(numeros)

# reverse() → Invertir el orden de los elementos
# lista.reverse()
print("reverse")
numeros.reverse()
print(numeros)

# count() → Contar cuántas veces aparece un elemento
# lista.count(elemento)
print("count")
contador = numeros.count(1)
print(contador)

# index() → Obtener la posición de la primera aparición
# lista.index(elemento)
posicion = frutas.index("pomelo")
print(f"index: {posicion}")

# extend() → Añadir múltiples elementos desde otra lista
# lista.extend(otra_lista)
frutas.extend([1,2,"Frutilla"])
print(frutas)

# clear() → Vaciar toda la lista
# lista.clear()
numeros.clear()
print(numeros)  # []