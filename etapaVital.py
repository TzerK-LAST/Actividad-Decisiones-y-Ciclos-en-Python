edad =int(input("Ingrese su edad: "))

if edad >= 0 and edad < 6:
    print("Infante")

elif edad >= 6 and edad <= 16:
    print("Estudiante escolar")

elif edad >= 17 and edad <= 27:
    print("Estudiante universitario")
    informacion = input("¿Trabajas? (si/no): ").lower()
    
    if edad < 28 and informacion == "si":
        print("Adulto activo")
    elif edad < 28 and informacion == "no":
        print("Adulto no activo")
    else:
        print("Información no válida")

elif edad > 27 and edad < 60:
    print("Adulto laboral")

elif edad >= 60:
    print("Jubilado")

else:
    print("Edad no válida")
