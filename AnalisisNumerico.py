nu1 = int(input("Ingrese el primer número: "))
nu2 = int(input("Ingrese el segundo número: "))
nu3 = int(input("Ingrese el tercer número: ")) 

if nu1 > 0 and nu2 > 0 and nu3 > 0:
    print("Los tres números son positivos.")
elif nu1 < 0 and nu2 < 0 and nu3 < 0:
    print("Los tres números son negativos.")
elif nu1 == 0 and nu2 == 0 and nu3 == 0:
    print("Los tres números son cero.")
else:
    print("hay dos o mas ceros")

