edad = int(input("Ingrese su edad: "))

Licencia = input("¿Tiene licencia de conducir? (si/no): ").lower()

vehiculo = input("¿Tiene vehículo propio? (si/no/prestado):").lower()

if edad > 18 and Licencia == "si" and (vehiculo == "si"):
    print("Si puedes participar")
elif edad > 18 and Licencia == "si" and (vehiculo == "prestado"):
    print("Si puedes participar, pero recuerda devolver el vehículo")
elif edad < 18 or Licencia == "si" and vehiculo == "si":
    print("puedes participar pero con supervision")
elif edad < 18 or Licencia == "si" and vehiculo == "prestado":
    print("puedes participar pero con supervision y tambien debes devolver el vehiculo")
else:
    print("no puedes participar")