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

## Cuánto cuesta

Nada: la guía, la tabla y el kit son gratuitos y se abren en el navegador, sin cobro por uso. La IA es opcional: si quieres ayuda para comparar los casos, pegas la solicitud lista en el asistente que ya usas, y aplica el límite de tu plan. El kit no incluye robot.

- **🧠 IA:** Opcional. Lee el repositorio, compara los casos y arma una lista para que la completes. También puede ayudarte a cambiar el kit. Consume el límite de tu plan.
- **⚙️ Programa, sin IA:** El navegador abre la tabla, el gráfico y las ocho preguntas. Python revisa la base, genera la página y ejecuta las pruebas en tu computadora, sin gastar IA.

## Qué incluye el kit

Este kit te ayuda a evaluar cuánto falta para que un humanoide pueda doblar la ropa en tu casa. Además de mirar el video, puedes revisar la tarea, el modo de control, el entorno, si el robot repite la tarea y qué se ofrece. Para eso, recibes lo siguiente:

**Los componentes principales**

- **[Base de datos con ocho casos de robots](dados/humanoides.csv)**: reúne la tarea, el modo de control, el precio encontrado y la disponibilidad de cada robot, con un enlace a la fuente. Los datos se revisaron el 22/12/2026.
- **[Ocho preguntas para revisar un video](gerar.py)**: te indica en qué fijarte durante la demostración, desde los cortes y el tiempo real hasta quién controla el robot, cómo se preparó el entorno, cuántos intentos hubo y si el robot puede repetir la tarea.
- **[Generador de la página de la Régua do Humanoide](gerar.py)**: usa la base de datos para generar una página en portugués con la tabla, las preguntas y un gráfico que muestra cuántos casos hay en cada contexto.
- **[Validación de la base de datos](gerar.py)**: rechaza los campos obligatorios vacíos, los robots duplicados y los enlaces que no usan HTTPS (una conexión segura), e indica cuál es el error.

**Qué más incluye**

- **[Playbook para montar el kit desde cero](PLAYBOOK.es.md)**: te explica cómo volver a montar la Régua do Humanoide en otra carpeta y actualizar los casos, con una instrucción lista para copiar en tu herramienta de IA.
- **[Tres pruebas automáticas](test_gerar.py)**: verifican que la página se genere con ocho casos y ocho preguntas y que se rechacen los enlaces inválidos y los robots duplicados.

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