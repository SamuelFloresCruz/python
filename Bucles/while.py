contador = 0

while contador < 5:
    print(f"Contador en: {contador}")
    contador += 1 # Incrementamos el contador
       
# while contador < 5 verifica si la condición es True.
# Si lo es, ejecuta las instrucciones dentro del bucle.
# El incremento contador += 1 evita un bucle infinito.



# Ejemplo con entrada de usuario:

contraseña = ""

while contraseña != "python123":
    contraseña = input("Introduce la contraseña: ")

print("¡Acceso permitido!")
