# Régua do Humanoide

[![Régua do Humanoide](guia/assets/banner-es.jpg)](https://inematds.github.io/humanoide-em-casa/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Quieres saber cuándo podrá un robot doblar la ropa en tu casa. La Régua do Humanoide reúne ocho casos y muestra cómo se demostró cada tarea, qué ayuda humana se declaró y si hay un precio público. Abre la tabla y usa las ocho preguntas cuando veas tu próximo video. Solo necesitas un navegador.

## Guía de uso

- [Recorrido](https://inematds.github.io/humanoide-em-casa/guia/es/)
- 🎬 Video: https://www.youtube.com/watch?v=_wnRA-iteHk (Short, 47 s, en portugués)
- 🎬 Video: https://www.youtube.com/watch?v=0gyZfq7FDUQ (Short, 44 s, en portugués)
- 🎬 Video: https://www.youtube.com/watch?v=KLzKQ0qbGa4 (explicativo, 2 min 50 s, en portugués)
- [Tabla, gráfico y ocho preguntas en portugués](https://inematds.github.io/humanoide-em-casa/guia/regua.html)
- [Playbook](PLAYBOOK.es.md)
- Kit local en este repositorio.

## Base de datos de la Régua do Humanoide

Cada fila de [dados/humanoides.csv](dados/humanoides.csv) incluye una fuente e indica la aplicación, la tarea, la demostración presencial, lo que se sabe sobre la edición, el modo de control, la oferta y el precio encontrado. El gráfico muestra el recuento de casos de esta selección. Las fuentes se verificaron el 22/12/2026. Los precios corresponden a distintas versiones y modalidades. “Não encontrado” describe lo que se pudo determinar a partir de las fuentes consultadas en esa fecha.

## Instalación técnica

Python 3.10 o superior, solo con la biblioteca estándar. Se verificó en este equipo con Python 3.12.3 en Linux el 22/12/2026. La generación es local y gratuita.

```sh
python3 -m unittest -v
python3 gerar.py
```

Las tres pruebas cubren la base de datos, los recuentos y el gráfico, las ocho preguntas, el texto con etiquetas HTML, las URLs no válidas y las filas duplicadas. Abre `guia/regua.html` en el navegador. El kit genera la página en portugués. Para usar otras rutas, ejecuta `python3 gerar.py --help`.

## El proceso, de principio a fin

1. 🧠 Consulta las fuentes en las columnas `evidencia` y `oferta` y registra la información en `dados/humanoides.csv`.
2. ⚙️ Valida los datos y genera la página con `python3 gerar.py`. La salida indica el recuento y la ruta.
3. ⚙️ Ejecuta `python3 -m unittest -v` para comprobar la lectura de los datos y la generación de la página.
4. 🧠 Abre `guia/regua.html` y revisa el gráfico y la tabla. Usa las ocho preguntas cuando veas un video.

## Autoaprendizaje

Para cada caso nuevo, registra la versión y el entorno en el que se realizó la tarea. Si la fuente omite los cortes o las intervenciones, deja esa información pendiente.

## Lecciones

Distingue entre el modo de control, el formato de la demostración y la etapa comercial. Estos aspectos pueden cambiar de un ensayo a otro con el mismo robot.