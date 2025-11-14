# Diferencias entre un bucle controlado por contador y un bucle controlado por condición

## Bucle controlado por contador
Un bucle controlado por contador ejecuta el código un número conocido de iteraciones. Se usa cuando sabes cuántas repeticiones necesitas.

```python
for i in range(5):
    print(f"Iteración {i}")
```

## Bucle controlado por condición
Un bucle controlado por condición ejecuta el código mientras se cumpla una condición; el número de iteraciones no se conoce de antemano.

```python
numero = int(input("Ingresa un número (0 para salir): "))
while numero != 0:
    print(f"Ingresaste: {numero}")
    numero = int(input("Ingresa un número (0 para salir): "))
```

# Ejemplos cotidianos que representen el uso de cada tipo de bucle

- Bucle controlado por contador: contar las páginas de un libro avanzando página por página hasta llegar al final (sabes cuántas páginas hay).
- Bucle controlado por condición: esperar a que un semáforo cambie a verde antes de cruzar la calle (no sabes cuánto tiempo tardará).

# Cuándo es más apropiado usar while en lugar de for

- for: apropiado cuando conoces el número de iteraciones o cuando iteras sobre una colección (lista, rango, cadena).
- while: apropiado cuando la repetición depende de una condición externa o variable que cambia durante la ejecución y no conoces el número exacto de iteraciones de antemano (p. ej.esperar una entrada válida).

# Qué es un bucle infinito, cómo prevenirlo y cómo detectarlo durante la ejecución

Un bucle infinito nunca termina porque la condición de salida nunca se cumple o no se modifica. Puede congelar el programa o consumir CPU.

Ejemplo de bucle infinito intencional:

```python
while True:
    print("Esto no se detendrá nunca")
```

Cómo prevenirlo:
- Asegúrate de modificar una variable que afecte la condición dentro del bucle.
- Usa condiciones claras y comprobaciones de salida.
- Añade límites break o contadores para evitar iteraciones excesivas.
- Usa sentencias como break para salir en casos excepcionales.

Ejemplo seguro con límite de iteraciones:

```python
contador = 0
max_iter = 1000
while condicion and contador < max_iter:
    hacer_algo()
    contador += 1
    if condición_de_parada:
        break
```

Cómo detectar un bucle infinito durante la ejecución:
- El programa deja de responder o tarda mucho.
- Uso de CPU alto y constante.
- Logs repetidos sin avance.

## Qué función cumplen las sentencias break y continue dentro de un ciclo

- break: sale inmediatamente del bucle.
- continue: salta a la siguiente iteración, omitiendo el resto del cuerpo del bucle.

Ejemplos:

```python
# break
for x in range(10):
    if x == 5:
        break  # sale del for al encontrar 5
    print(x)

# continue
for x in range(5):
    if x % 2 == 0:
        continue  # omite la impresión de números pares
    print(x)
```

# Explica el error lógico más común al usar while y cómo evitarlo

Error común: olvidar actualizar la condición dentro del bucle, lo que causa un bucle infinito.

Ejemplo incorrecto:

```python
contador = 0
while contador < 5:
    print("Iteración:", contador)
    # falta: contador += 1  --> bucle infinito
    #falta el break 
```

Corrección:

```python
contador = 0
while contador < 5:
    print("Iteración:", contador)
    contador += 1
```
    


