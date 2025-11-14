
continuar = True

while continuar: 
    usuario = input("Ingrese el nombre del cliente: ")
    
    try:
        valorDeCompra = int(input("Ingrese el valor de compra del cliente: "))
        if valorDeCompra < 0:
            print("El valor de compra no puede ser negativo. Intente de nuevo.")
            continue
    except ValueError:
            print("Entrada inválida. Por favor, ingrese un número entero para el valor de compra.")
            continue


    while True:
        membresia = input("que tipo de membresia tienes? premium/frecuente/regular :")
        if membresia in ["premium", "frecuente", "regular"]:
            break
        else:
            print("Tipo de membresía no válido. Por favor, ingrese 'premium', 'frecuente' o 'regular'.")
            break

    print(f"Cliente: {usuario}",valorDeCompra,membresia)

