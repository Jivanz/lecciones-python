# Lecciones de Python

Mis lecciones de Python en baby steps: de cero a crear agentes de IA.

## Lección 6 — Mi primer programa

- Qué hace: imprime un saludo y la vida del personaje (`hola.py`).
- Errores depurados:
  - El archivo estaba en el Escritorio y la terminal no lo encontraba: faltaba `cd Desktop`.
  - Usé una diéresis (¨) en vez de comillas: lo resolví con comillas simples.
- Resultado: `Hola, Soy Jivanz` / `Mi vida es de 100 puntos`.

## Lección 7 — Variables

- Qué hace: crea un jugador con nombre, vida y monedas, y simula daño (`jugador.py`).
- Errores depurados (yo solo, leyendo el traceback):
  - `nombre = Jivanz` sin comillas → NameError.
  - `moneda` vs `monedas` dos veces: el nombre de la variable tiene que ser exactamente igual en todos lados.
- Resultado: vida 100 → 75 y monedas 3 → 2.

## Lección 8 — Operaciones e input()

- Qué hace: pide el daño con `input()`, lo convierte con `int()` y resta la vida (`entrada.py`).
- Errores depurados (yo solo):
  - Escribí la letra `l` en vez del dígito `1` → `ValueError: invalid literal for int()`. `int()` solo acepta dígitos, no palabras como "Diez".
- Resultado: con daño 45, `Te queda 55 de vida`.

## Lección 9 — Condiciones con if

- Qué hace: el programa decide con `if/else` si usar poción o seguir peleando (`decision.py`).
- Errores depurados (yo solo):
  - Escribí dos comandos `cd` en una sola línea y la terminal no encontró la ruta: hay que escribirlos por separado.
  - Probé las dos ramas: daño 85 → "¡Usa pocion ya!" (vida 15) y daño 25 → "Sigues peleando. Vida: 75".
- Nota para después: con dos `if` separados, vida 20 imprime "¡Cuidado!" y "Todo bien" a la vez. Con `elif` solo correría una rama.
- Resultado: el programa decide solo según la vida que queda.

## Lección 10 — Bucles en Python

- Qué hace: repite cosas sin escribirlas mil veces: un `for` con `range` para las oleadas de enemigos y un `while` que baja la vida hasta 0 (`bucles.py`).
- El reto: con un `for` de la oleada 1 a la 10, en la oleada 5 aparece "El Subjefe aparecio" y en la 10 "!Jefe Final¡".
- Errores depurados (yo solo, leyendo el traceback):
  - Usé `=` en vez de `==` en los `if` → `SyntaxError: invalid syntax`. En un `if` se pregunta con `==`; `=` solo guarda un valor.
  - Los `print` dentro de los `if` estaban sin sangría → `IndentationError: expected an indented block`. Después de los dos puntos, el bloque va 4 espacios más adentro.
  - La línea 14 (`print('!Jefe Final¡')`) seguía fallando aunque se veía bien: había un carácter invisible en las comillas. Se arregló borrando la línea y escribiéndola de nuevo a mano.
- Resultado: `Oleada 1` a `Oleada 5`; `Vida 75`, `Vida 50`, `Vida 25`, `Vida 0` y `Game over`; `Oleada 1` a `Oleada 10` con `El Subjefe aparecio` en la 5 y `Jefe Final¡` en la 10.

## Lección 11 — Listas en Python

- Qué hace: guarda varias cosas juntas en una sola variable entre corchetes, accede por posición empezando en 0, agrega con `append` y recorre con `for` (`inventario.py`).
- Mi mochila: en vez de la del ejemplo, hice la mía con `computadora`, `cargador` y `monitor`, y le agregué `mouse` con `append`.
- Errores depurados (yo solo, leyendo el traceback):
  - Tecleé `python inventari.py` sin la `o` → Python respondió que no existe el archivo (`[Errno 2] No such file or directory`). El nombre del archivo tiene que ser exacto.
  - Probé la pregunta del reto, `print(inventario[10])` → `IndexError: list index out of range`. La lista solo tiene 5 elementos (posiciones 0-4), así que la posición 10 no existe y el programa se detiene en esa línea, sin borrar lo que ya imprimió.
- Resultado: `espada`; `espada`, `pocion`, `escudo`, `mapa`; `espada`; `computadora`, `cargador`, `monitor`; y luego el `IndexError` en la línea 14.

## Lección 12 — Funciones en Python

- Qué hace: define funciones con `def`, parámetros y `return` sobre el inventario: `saludar`, `contar_objetos`, `mostrar_inventario` y `agregar_objeto` (`funciones.py`).
- Errores depurados el 14-dic-2026:
  - Faltaba una coma en `print('Hola,' nombre)` → `SyntaxError: invalid syntax`. Debe ser `print('Hola,', nombre)`.
  - En `mostrar_inventario` puse `return len(inventario)` y el `for` quedó fuera de la función: el `for` va dentro, indentado, imprimiendo cada objeto.
  - Llamé `agregar_objeto.append(...)` sobre la función en vez de la lista → `AttributeError: 'function' object has no attribute 'append'`. El `append` va sobre el inventario, dentro de la función.
- Resultado: saluda a Jivanz y a Sofia, cuenta 3 objetos, y el inventario crece con `brujula` y `mapa`, conservando la `Llave`.
