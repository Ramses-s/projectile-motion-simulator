"""Projectile motion with linear drag. Angles in degrees, SI units."""
import math
from dataclasses import dataclass

import matplotlib.pyplot as plt

G = 9.8


@dataclass
class Flight:
    t: list
    x: list
    y: list
    vy: list


def simulate(angle, speed, drag, step=0.01):
    """Forward Euler with an interpolated return to ground level."""
    if not all(math.isfinite(v) for v in (angle, speed, drag, step)):
        raise ValueError("Usa valores finitos.")
    if not 0 < angle <= 90 or speed <= 0 or drag < 0 or step <= 0:
        raise ValueError("Ángulo en (0, 90], rapidez positiva y resistencia no negativa.")
    theta = math.radians(angle)
    vx = speed * math.cos(theta) if angle < 90 else 0.0
    vy = speed * math.sin(theta)
    if vy == 0:
        raise ValueError("La componente vertical es demasiado pequeña.")
    scale = max(G / vy, drag)
    dt = min(step, 0.01 / scale)
    if dt == 0 or 2 * vy / G / dt > 500_000:
        raise ValueError("La simulación requiere demasiados pasos. Revisa las unidades.")
    f = Flight([0.0], [0.0], [0.0], [vy])
    for _ in range(500_005):
        landing = vy < 0 and f.y[-1] + vy * dt <= 0
        h = -f.y[-1] / vy if landing else dt
        f.t.append(f.t[-1] + h)
        f.x.append(f.x[-1] + vx * h)
        f.y.append(0.0 if landing else f.y[-1] + vy * h)
        vx -= drag * vx * h
        vy -= (G + drag * vy) * h
        f.vy.append(vy)
        if landing:
            return f
    raise ValueError("No se alcanzó el suelo dentro del límite de pasos.")


def plot(f):
    for x, y, title, xlabel, ylabel in [
        (f.x, f.y, 'Trayectoria del Proyectil', 'Distancia (m)', 'Altura (m)'),
        (f.t, f.vy, 'Velocidad en función del Tiempo', 'Tiempo (s)', 'Velocidad en y (m/s)')]:
        plt.figure(figsize=(8, 4))
        plt.plot(x, y)
        plt.title(title)
        plt.xlabel(xlabel)
        plt.ylabel(ylabel)
        plt.show()


def main():
    while True:
        try:
            angle = float(input("Ángulo de lanzamiento (grados): "))
            speed = float(input("Rapidez inicial (m/s): "))
            drag = float(input("Resistencia lineal (1/s, 0 para ignorarla): "))
            flight = simulate(angle, speed, drag)
        except ValueError as error:
            print("Revisa los datos.", error)
            continue
        print(f"Tiempo: {flight.t[-1]:.3f} s | Alcance: {flight.x[-1]:.3f} m | "
              f"Altura máxima: {max(flight.y):.3f} m")
        plot(flight)
        if input("¿Deseas realizar otro cálculo? (s/n): ").strip().lower() not in ('s','sí','si'):
            break


if __name__ == '__main__':
    main()
