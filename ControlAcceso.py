
restringidos = ["juan", "maria", "pedro"]

usuario = input("Ingrese su nombre de usuario: ").lower()
codigo = int(input("Ingrese su código numérico: "))

if usuario in restringidos:
    print("Acceso denegado: usuario restringido.")
elif (codigo % 2 == 0) or (codigo % 10 == 7):
    print("Acceso permitido. ¡Bienvenido!")
else:
    print("Acceso denegado: el código no cumple las condiciones.")
