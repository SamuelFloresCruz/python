contraseña = "program"
print("Ingrese la contraseña")
contra_ingresada = input ()

if contra_ingresada == contraseña:
    print("La contraseña es correcta")
    
elif contra_ingresada == "programacion":
    print("La contrasela ingresada si es: programacion")
    
elif contra_ingresada == "PROGRAM":
    print("La contraseña ingresada si es: PROGRAM")
    
else:
    print(f"La contraseña que ingresaste es incorrecta, la contraseña era {contraseña}")
    