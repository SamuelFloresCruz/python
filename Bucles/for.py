for i in range(5):
    print(f"Iteración {i}")
# Explicación: rango(5) genera los números 0, 1, 2, 3 y 4.
# En cada iteración, i toma un valor de ese rango.

numeros = [10, 20, 30, 40, 50]
for num in numeros:
    print(f"El número es {num}")




# Control de bucles: break.
for i in range(10):
    if i == 5:
        break  # Se detiene cuando i es 5
    print(i)

# Cuando i == 5, el break detiene el bucle.




# Control de bucles: Continue.
for i in range(5):
    if i == 2:
        continue  # Se salta la impresión cuando i es 2
    print(i)
