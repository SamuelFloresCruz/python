while True:
    palabra = input("Escribe una palabra (o 'salir' para terminar): ")
    if palabra.lower() == "salir":
        break  # Si el usuario escribe 'salir', se rompe el bucle
    elif palabra.lower() == "skip":
        continue  # Si escribe 'skip', salta la impresión
    print(f"Has escrito: {palabra}")
