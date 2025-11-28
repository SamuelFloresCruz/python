# lista que se puede modificar
lista = ["Lucas Dalto", "Soy Dalto",True ,1.85]
lista[2]= "Nuevo dato"
print(lista) 
print(lista[2])

# lista que no se puede modificar
# tupla= ("Lucas Dalto","Soy Dalto", True, 1.85)
# tupla[2]= "Nuevo dato"
# print(tupla[2])

# creando un conjunto (set) no se puede tener elementos duplicado y no se puede acceder a un elemento por su indice
conjunto = {"Lucas Dalto", "Soy Dalto",True ,1.85}

# creamos un diccionario (key es clave y value es valor)
diccionario = {
    # key: value
    'nombre': "Lucas",
    'canal': "Dalto",
    'esta_emocionado': True,
    'altura' : 1.85,
    'dato_duplicado':"Dalto"
}
# print(diccionario[key])
print(diccionario['nombre'])
