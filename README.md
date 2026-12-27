# Interactive projectile motion simulator

**English** · [Español](README.es.md) · Class project, December 7, 2023

I built this simulator to compare launches without editing the code. Each run asks for the angle in degrees, initial speed in m/s and linear drag coefficient in s⁻¹. It plots the trajectory and vertical velocity, then offers another run.

![Original class trajectory with drag](trajectory.png)

[Explore the equations and class version](projectile_motion.ipynb) · [Python simulator](projectile.py)

## Why is the range so short?

The saved example launches at 25 m/s and 45°. With a drag coefficient of 9 s⁻¹, horizontal speed falls to about 37% of its initial value in just 0.11 s. This example illustrates strong drag in an idealized model.

| Drag (s⁻¹) | Flight time (s) | Range (m) | Peak height (m) |
|---:|---:|---:|---:|
| 0 | 3.618 | 63.952 | 16.032 |
| 9 | 1.915 | 1.964 | 1.621 |

The portfolio edition retains forward Euler and adds input validation, landing interpolation and elapsed seconds on the velocity plot. The exact vacuum range is 63.776 m. The discrete time step accounts for the small difference in the table.

## Run locally

Run the commands below in the project directory. The prompts are in Spanish. Enter **s** to repeat or **n** to exit. Run the tests with `python -m unittest -v`.

```bash
python -m pip install -r requirements.txt
python projectile.py
```
