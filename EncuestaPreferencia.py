contadorSI = 0
contadorNo = 0

while True:
    try:
        respuesta = int(input("ingresa tu edad (ingresa un numero negativo o cero para terminar):"))
        if respuesta <= 0:
            raise ValueError
        if respuesta > 0:
            question = input("te gusta programar? si/no : ").lower()
        
        if question == "si":
            contadorSI += 1
            continue

        elif question == "no":
            contadorNo += 1
            continue
    except ValueError:
        print("los resultados son")
        break
     

print("total de personas que les gusta programar:", contadorSI)
print("total de personas que no les gusta programar:", contadorNo)
print("encuestados en total :", contadorSI + contadorNo)