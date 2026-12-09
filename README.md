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
