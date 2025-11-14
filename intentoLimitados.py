
intentos = 3
realizados = 0



while realizados < intentos:
        nombre =  input("Ingrese su nombre: ")
        contraseña = input("Ingrese su contraseña: ")
        if nombre == "admin" and contraseña == "1234":
            print("Acceso concedido. ¡Bienvenido!")
            break
        else:
            realizados += 1
            print(f"Acceso denegado. Intentos restantes: {intentos - realizados}")
if realizados == intentos:
    print("Has excedido el número máximo de intentos. Acceso bloqueado.")


