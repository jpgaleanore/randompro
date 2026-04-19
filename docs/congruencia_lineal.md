# Metodo de Congruencia Lineal (LCG)

## Origen

Introducido por **D.H. Lehmer** en 1949. Es el generador de numeros pseudoaleatorios mas utilizado en la historia de la computacion.

## Como funciona

Aplica una formula matematica simple de forma iterativa:

```
X(n+1) = (a * Xn + c) mod m
```

Donde:
- `Xn` = valor actual (semilla)
- `a` = multiplicador (un numero fijo que elegimos)
- `c` = incremento (otro numero fijo)
- `m` = modulo (el limite maximo)
- `X(n+1)` = siguiente valor

## Algoritmo paso a paso (explicacion simple)

Imagina que tienes estos valores:
- Semilla = 7
- Multiplicador (a) = 5
- Incremento (c) = 3  
- Modulo (m) = 16

```
PASO 1: Multiplicar la semilla por 'a'
        7 x 5 = 35

PASO 2: Sumar el incremento 'c'
        35 + 3 = 38

PASO 3: Calcular el residuo de dividir entre 'm'
        38 / 16 = 2 con residuo 6
        (porque 16 x 2 = 32, y 38 - 32 = 6)
        
        Resultado = 6
        Esta es tu nueva semilla!

PASO 4: Convertir a numero entre 0 y 1
        6 / 16 = 0.375
        Este es tu numero aleatorio!

PASO 5: Repetir
        Ahora usa 6 como semilla
        Vuelve al PASO 1
```

**Que es el modulo (mod)?**
```
Es el residuo de una division.

38 mod 16 = ?

38 / 16 = 2.375
Parte entera = 2
16 x 2 = 32
38 - 32 = 6  <-- Este es el residuo (mod)

Otra forma de verlo:
38 = 16 + 16 + 6
              ^
         residuo = 6
```

## Ejemplo completo

Parametros: `a=5`, `c=3`, `m=16`, semilla inicial = 7

| Paso | Semilla | x5   | +3   | mod 16 | Aleatorio |
|------|---------|------|------|--------|-----------|
| 1    | 7       | 35   | 38   | 6      | 0.375     |
| 2    | 6       | 30   | 33   | 1      | 0.0625    |
| 3    | 1       | 5    | 8    | 8      | 0.500     |
| 4    | 8       | 40   | 43   | 11     | 0.6875    |
| 5    | 11      | 55   | 58   | 10     | 0.625     |

**Resumen de la formula:**
```
nuevo_valor = (semilla x multiplicador + incremento) mod modulo
aleatorio = nuevo_valor / modulo
```

## Parametros comunes

Los parametros afectan la calidad del generador. Valores clasicos:

| Nombre       | m      | a         | c           |
|--------------|--------|-----------|-------------|
| ANSI C       | 2^32   | 1664525   | 1013904223  |
| Numerical R. | 2^32   | 1664525   | 1013904223  |
| MINSTD       | 2^31-1 | 48271     | 0           |

## Periodo

El **periodo** es cuantos numeros genera antes de repetirse.

Para periodo maximo (m), se requiere:
1. `c` y `m` son coprimos
2. `a - 1` es divisible por todos los factores primos de `m`
3. Si `m` es divisible por 4, entonces `a - 1` tambien

## Ventajas

- Muy rapido (solo multiplicacion, suma y modulo)
- Periodo largo y predecible
- Ampliamente estudiado y documentado

## Desventajas

- No es criptograficamente seguro
- Patrones detectables en dimensiones altas
- Bits menos significativos tienen periodos cortos

## Uso en la libreria

```python
from randompro import CongruenciaLineal

# Parametros por defecto (ANSI C)
lcg = CongruenciaLineal(seed=12345)
print(lcg.random())

# Parametros personalizados
lcg = CongruenciaLineal(seed=7, m=16, a=5, c=3)
print(lcg.random())  # 0.375
```
