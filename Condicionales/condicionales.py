edad = 17
contraseña = "Pablo"
contra_ingresada = "Pablo"
if 17 > 20 :
    print ("Si es mayor, la condicion se ejecuta")
    print( "forma parte del if")
else:
    print("el numero no es mayor")
    print ("forma parte del else")
print()
if contraseña == contra_ingresada:
    print ("La contraseña si es Pablo")
else:
    print("Contraseña incorrecta")
    print()
print("ya no forma parte de ninguna condicion")


ingreso_mensual = 5000
if ingreso_mensual > 1000:
    print("Estas bien en cualquier parte del mundo")
    
elif ingreso_mensual > 2500:
    print("Esta bien en latinoamerica")
    
else:
    print("sos pobre")