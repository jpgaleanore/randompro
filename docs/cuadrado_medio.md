# Metodo del Cuadrado Medio

## Origen

Propuesto por **John von Neumann** en 1946, es uno de los primeros algoritmos para generar numeros pseudoaleatorios.

## Como funciona

1. Se toma una semilla inicial de **d digitos**
2. Se eleva al cuadrado
3. Se extraen los **d digitos centrales** del resultado
4. Ese valor se convierte en la nueva semilla
5. Se repite el proceso

## Algoritmo paso a paso (explicacion simple)

Imagina que tienes el numero `6758` y quieres generar numeros aleatorios:

```
PASO 1: Tomar la semilla
        Semilla = 6758 (tiene 4 digitos)

PASO 2: Elevar al cuadrado
        6758 x 6758 = 45670564

PASO 3: Rellenar con ceros si es necesario
        El resultado debe tener el doble de digitos (8 digitos)
        45670564 -> ya tiene 8 digitos, OK

PASO 4: Extraer los digitos del centro
        45670564
          ^^^^
        Los 4 digitos del medio son: 6705

PASO 5: Convertir a numero entre 0 y 1
        6705 / 10000 = 0.6705
        Este es tu numero aleatorio!

PASO 6: Repetir
        Ahora 6705 es tu nueva semilla
        Vuelve al PASO 2 con este numero
```

**Truco para encontrar el centro:**
```
Numero al cuadrado: 45670564
                    --------
                    12345678  (8 posiciones)

Para extraer 4 digitos del centro:
- Saltar los primeros 2
- Tomar los siguientes 4
- Ignorar los ultimos 2

45670564 -> 45 | 6705 | 64 -> Centro = 6705
```

## Ejemplo completo

Semilla inicial: `6758` (4 digitos)

| Paso | Semilla | Al cuadrado | Centro | Aleatorio |
|------|---------|-------------|--------|-----------|
| 1    | 6758    | 45670564    | 6705   | 0.6705    |
| 2    | 6705    | 44956025    | 9560   | 0.9560    |
| 3    | 9560    | 91393600    | 3936   | 0.3936    |
| 4    | 3936    | 15492096    | 4920   | 0.4920    |

## Formula

```
X(n+1) = digitos_centrales(Xn^2)
U(n) = Xn / 10^d
```

Donde:
- `Xn` = valor actual
- `d` = cantidad de digitos
- `U` = numero aleatorio en [0, 1)

## Ventajas

- Muy simple de implementar
- Facil de entender

## Desventajas

- **Periodo corto**: puede entrar en ciclos repetitivos rapidamente
- **Degeneracion**: si aparece un cero, todos los siguientes seran cero
- **No recomendado** para aplicaciones serias (criptografia, simulaciones criticas)

## Uso en la libreria

```python
from randompro import CuadradoMedio

cm = CuadradoMedio(seed=6758, digits=4)
print(cm.random())  # 0.6705
print(cm.random())  # 0.9560
```
