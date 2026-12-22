# Reconstruir la Régua do Humanoide

Vas a convertir un registro de fuentes en una página comparativa que puedes abrir en tu equipo.

```text
Documentos de los fabricantes → dados/humanoides.csv → gerar.py → guia/regua.html
                                      └─────────────────────→ test_gerar.py
```

## Antes de empezar

Necesitas Python 3.10+ y un navegador. Sin dependencias externas ni costes de ejecución. Probado localmente en Linux con Python 3.12 el 22/12/2026.

## Archivos

- `dados/humanoides.csv` contiene la muestra y los enlaces.
- `gerar.py` valida los campos y las URL, cuenta los casos por aplicación y genera el HTML.
- `test_gerar.py` comprueba la muestra y distintos casos de entrada.
- `guia/regua.html` es la página generada en portugués que puedes abrir en el navegador.

## De la carpeta vacía a la página

1. 🧠 Crea una carpeta con `mkdir -p minha-regua/dados`. Desde una copia de este repositorio, copia `dados/humanoides.csv` en `minha-regua/dados/` y los archivos `gerar.py` y `test_gerar.py` en `minha-regua/`. Entra en esa carpeta con `cd minha-regua`.
2. ⚙️ Ejecuta `python3 -m unittest -v`. La salida de la muestra original termina con `Ran 3 tests` y `OK`.
3. ⚙️ Ejecuta `python3 gerar.py`. La salida empieza con `8 casos` e indica `guia/regua.html`.
4. 🧠 Abre la página. Comprueba que haya cuatro barras, ocho filas y ocho preguntas. Consulta el enlace a la fuente de cada caso cuando necesites confirmar el contexto.

Para modificar la estructura con un asistente, pídele «Lee gerar.py y dados/humanoides.csv. Conserva la biblioteca estándar y las fuentes de cada fila. Muestra cómo generar el mismo resultado en otra carpeta. Comprueba que el precio se trate como texto y conserva la moneda y la versión del producto».

## Actualización y verificación

La actualización es manual. Usa el encabezado existente y conserva un solo caso por nombre de modelo en la muestra. Si cambias la muestra, actualiza los recuentos esperados en las pruebas y actualiza la fecha en la plantilla de `gerar.py` y el valor esperado de la prueba antes de volver a generarla.

Si aparece un error en el encabezado o en el número de columnas, compara el archivo con el original. Los campos que contienen comas deben ir entre comillas en el CSV. Usa fuentes con HTTPS y deja vacía la columna `oferta` cuando no haya una página complementaria.