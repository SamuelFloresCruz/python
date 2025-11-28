# Escribe un programa que solicite al usuario ingresar el precio original de un producto y el porcentaje de descuento. Luego, calcula el precio final aplicando el descuento y muestra el resultado con un mensaje formateado correctamente.
precio_real = float(input( "Ingrese el precio original: "))
cantidad_descuento = float(input("Ingrese el descuento que tendra el producto: "))

# Sacar el porcentaje
paso1 = cantidad_descuento / 100 # primer paso divir por 100 el descuento que queremos
paso2 = precio_real * paso1 # segundo paso multiplicar el precio original * el resultado del paso 1

#Precio final despues del descuento
precio_final = precio_real - paso2

print(f"El precio final después del descuento es: ${precio_final}")


 