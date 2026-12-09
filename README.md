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
