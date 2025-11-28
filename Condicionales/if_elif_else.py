ingreso_mensual= 8000
gasto_mensual = 8500

if ingreso_mensual > 7000:
    if ingreso_mensual - gasto_mensual < 0:
        if ingreso_mensual - gasto_mensual >= -500:
            print ("te puedes recuperar")
        elif ingreso_mensual - gasto_mensual >= -1000:
            print ("Andas algo jodido")
        else:
            print ("Estas muy jodido")
    elif ingreso_mensual - gasto_mensual > 3000:
        print ("Estas bien")
    else:
        print ("Aver si te alcanza")

elif ingreso_mensual > 4000:
    print("Estas bien en argentina")
    
elif ingreso_mensual > 3500:
    print ("Estas bien en Bolivia")
else:
    print("sos pobre")
    
