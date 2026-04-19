# randompro

Libreria Python de generadores de numeros pseudoaleatorios implementados desde cero.

## Metodos incluidos

| Metodo             | Clase               | Descripcion                                                       |
|--------------------|---------------------|-------------------------------------------------------------------|
| Cuadrado Medio     | `CuadradoMedio`     | Von Neumann (1946) - eleva al cuadrado y extrae digitos centrales |
| Congruencia Lineal | `CongruenciaLineal` | Formula: Xn+1 = (a*Xn + c) mod m                                  |

Para mas detalles sobre cada metodo, ver la documentacion:
- [Cuadrado Medio](docs/cuadrado_medio.md)
- [Congruencia Lineal](docs/congruencia_lineal.md)

**Seed por defecto**: reloj del procesador (`time.time_ns()`), diferente en cada ejecucion.

-----

## Estructura del proyecto

```
numranlib/
├── pyproject.toml        # Configuracion del paquete
├── randompro/            # Paquete principal
│   ├── __init__.py       # Exporta las clases
│   └── generators.py     # Implementacion de los generadores
├── docs/                 # Documentacion de los metodos
│   ├── cuadrado_medio.md
│   └── congruencia_lineal.md
├── test.py               # Tests con pytest
├── readme.md             # Este archivo
└── venv/                 # Entorno virtual (no incluir en git)
```

-----

## Instalacion

### 1. Clonar el repositorio

```bash
git clone https://github.com/TU_USUARIO/randompro.git
cd randompro
```

### 2. Crear entorno virtual

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar el paquete

```bash
pip install -e .
```

### 4. Instalar dependencias de desarrollo (opcional)

```bash
pip install pytest
```

-----

## Comandos basicos

| Comando                      | Descripcion                        |
|------------------------------|------------------------------------|
| `source venv/bin/activate`   | Activar entorno virtual            |
| `deactivate`                 | Desactivar entorno virtual         |
| `pip install -e .`           | Instalar paquete en modo editable  |
| `pytest test.py -v`          | Ejecutar tests                     |
| `python -c "..."`            | Ejecutar codigo Python             |

-----

## Uso

### Cuadrado Medio

```python
from randompro import CuadradoMedio

# Seed automatico (reloj del procesador)
cm = CuadradoMedio()

# Seed manual (reproducible)
cm = CuadradoMedio(seed=675248, digits=6)

print(cm.random())          # float en [0.0, 1.0)
print(cm.randint(1, 10))    # entero en [1, 10]
print(cm.sample(5))         # lista de 5 floats
print(cm.state)             # estado interno actual
cm.reset()                  # nuevo seed del reloj
cm.reset(seed=123456)       # seed manual
```

**Parametros del constructor:**

| Parametro | Tipo | Default          | Descripcion           |
|-----------|------|------------------|-----------------------|
| `seed`    | int  | `time.time_ns()` | Semilla inicial       |
| `digits`  | int  | `6`              | Digitos a usar (2-10) |

-----

### Congruencia Lineal

```python
from randompro import CongruenciaLineal

# Seed automatico
lcg = CongruenciaLineal()

# Seed manual con parametros personalizados
lcg = CongruenciaLineal(seed=12345, m=2**32, a=1664525, c=1013904223)

print(lcg.random())         # float en [0.0, 1.0)
print(lcg.randint(1, 6))    # simular un dado
print(lcg.sample(10))       # lista de 10 floats
print(lcg.state)            # Xn actual
lcg.reset()                 # nuevo seed del reloj
```

**Parametros del constructor:**

| Parametro | Tipo | Default            | Descripcion      |
|-----------|------|--------------------|------------------|
| `seed`    | int  | `time.time_ns()`   | Semilla inicial  |
| `m`       | int  | `2^32 = 4294967296`| Modulo           |
| `a`       | int  | `1664525`          | Multiplicador    |
| `c`       | int  | `1013904223`       | Incremento       |

-----

## Metodos comunes

| Metodo              | Descripcion                          |
|---------------------|--------------------------------------|
| `.random()`         | Retorna un float en `[0.0, 1.0)`     |
| `.randint(a, b)`    | Retorna un entero en `[a, b]`        |
| `.sample(n)`        | Retorna una lista de `n` floats      |
| `.reset(seed=None)` | Reinicia con seed manual o del reloj |
| `.state`            | Propiedad: estado interno actual     |

-----

## Tests

Ejecutar todos los tests:

```bash
source venv/bin/activate
pytest test.py -v
```

Resultado esperado:

```
test.py::TestCuadradoMedio::test_random_range PASSED
test.py::TestCuadradoMedio::test_randint_range PASSED
test.py::TestCuadradoMedio::test_sample_length PASSED
...
============================== 15 passed ==============================
```

-----

## Formulas

### Cuadrado Medio

```
X0 = semilla (d digitos)
Xn+1 = digitos_centrales(Xn^2)   [extraer d digitos del centro]
Un = Xn / 10^d
```

### Congruencia Lineal

```
Xn+1 = (a * Xn + c) mod m
Un = Xn / m
```

-----

## Licencia

FUNLAM - libre para uso academico y comercial.
