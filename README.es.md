# Simulador interactivo de tiro parabólico

[English](README.md) · **Español** · Proyecto de clase del 7 de diciembre de 2023

Diseñé este simulador para comparar lanzamientos sin tener que editar el código. En cada intento, el programa pregunta por el ángulo en grados, la rapidez inicial en m/s y el coeficiente de resistencia lineal en s⁻¹. Después muestra la trayectoria y la velocidad vertical. Se puede repetir el cálculo cambiando una sola condición.

![Trayectoria de la versión de clase con arrastre](trajectory.png)

[Explorar las ecuaciones y la versión de clase](projectile_motion.ipynb) · [Simulador en Python](projectile.py)

## ¿Por qué el alcance es tan corto?

En el ejemplo original, el proyectil sale a 25 m/s con un ángulo de 45°. Al elegir una resistencia de 9 s⁻¹, la velocidad horizontal se reduce a cerca del 37 % de su valor inicial en apenas 0.11 s. Es un caso de arrastre intenso que ilustra el modelo idealizado.

| Resistencia (s⁻¹) | Vuelo (s) | Alcance (m) | Altura máxima (m) |
|---:|---:|---:|---:|
| 0 | 3.618 | 63.952 | 16.032 |
| 9 | 1.915 | 1.964 | 1.621 |

La edición para el portafolio conserva Euler explícito y añade validación de entradas, interpolación del aterrizaje y un eje temporal en segundos. Sin resistencia, la solución exacta da 63.776 m. El paso discreto explica la diferencia con la tabla.

## Ejecución

Desde la carpeta del proyecto, ejecuta los comandos de abajo. Escribe **s** para repetir o **n** para salir. Las pruebas se ejecutan con `python -m unittest -v`.

```bash
python -m pip install -r requirements.txt
python projectile.py
```
