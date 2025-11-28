num = int(input("Ingrese un numero entero: "))
print(f"Tabla de multiplicar del: {num}")
for i in range(1, 10 +1): # i por defecto tiene el valor de 0 y por eso en rango le puse 1, para que empieze de 1
    tabla = num * i
    print(f"{num} x {i} = {tabla}")