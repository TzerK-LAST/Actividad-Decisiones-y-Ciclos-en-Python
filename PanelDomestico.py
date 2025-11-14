# Estados iniciales del sistema
luces_encendidas = False
calefaccion_encendida = False
es_noche = True         # Puedes cambiar esto a False para probar
temperatura = 16         # Cambia la temperatura para probar reglas

while True:
    print("\n=== SISTEMA DE CONTROL DE VIVIENDA ===")
    print("1. Encender luces")
    print("2. Activar calefacción")
    print("3. Ver estado")
    print("4. Salir")

    opcion = input("Selecciona una opción: ")

    if opcion == "1":
        if es_noche:
            if not luces_encendidas:
                luces_encendidas = True
                print(" Las luces han sido encendidas.")
            else:
                print(" Las luces ya están encendidas.")
        else:
            print(" No puedes encender las luces. No es de noche.")

    elif opcion == "2":
        if temperatura < 18:
            if luces_encendidas:
                if not calefaccion_encendida:
                    calefaccion_encendida = True
                    print(" La calefacción ha sido activada.")
                else:
                    print(" La calefacción ya está encendida.")
            else:
                print(" No puedes activar la calefacción. Las luces deben estar encendidas.")
        else:
            print(" No puedes activar la calefacción. La temperatura es mayor o igual a 18 °C.")

    elif opcion == "3":
        print("\n--- ESTADO ACTUAL ---")
        print(f"¿Es de noche?: {'Sí' if es_noche else 'No'}")
        print(f"Temperatura: {temperatura} °C")
        print(f"Luces encendidas: {'Sí' if luces_encendidas else 'No'}")
        print(f"Calefacción encendida: {'Sí' if calefaccion_encendida else 'No'}")
        print("----------------------")

    elif opcion == "4":
        print("Saliendo del sistema...")
        break

    else:
        print(" Opción no válida. Intenta nuevamente.")
