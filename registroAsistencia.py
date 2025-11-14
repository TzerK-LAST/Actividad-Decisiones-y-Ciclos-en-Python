nombres = []
repetido = False
contador = 0

while True:
    nombre = input("Ingrese un nombre (o 'FIN' para terminar): ")
    
    if nombre == "FIN":
        break
    if nombre == "":
        continue

    for n in nombres:
        if n == nombre:
            repetido = True
    

    nombres = nombres + [nombre]

    contador = contador + 1

print("Total de nombres ingresados:", contador)
print("Nombres ingresados:", nombres)

if repetido:
    print("Hay nombres repetidos.")
else:
    print("No hay nombres repetidos.")
