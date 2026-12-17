# Mathematical Animations with Manim

Calculus and geometry concepts animated in Python with Manim.

**Live demo:** https://itzsomnath.github.io/Manim-Math-Animations/

## Overview

A set of Manim scenes that turn calculus ideas into short animations: a tangent line that traces a derivative, rectangles that converge to an integral, an arc-length proof and 3D surfaces of revolution. The rendered videos are in `renders/` and on the live gallery page.

## Features

- Derivatives with a moving secant/tangent line and live slope value
- Riemann sums shrinking from dx = 1 to dx = 0.01
- Arc-length derivation, dL = √(1 + (dy/dx)²) dx
- 3D surfaces of revolution, a prism net and an orbiting camera
- Animated vector fields with `ValueTracker` and `always_redraw`

## How it works

Each file holds one or more Manim `Scene` / `ThreeDScene` classes. Moving values are stored in `ValueTracker`s, and objects built with `always_redraw` rebuild themselves every frame, so tweening one number animates the whole picture.

## Built with

- Python 3
- [Manim Community](https://www.manim.community/)
- NumPy
- LaTeX (for `MathTex`)

## Run it locally

Install [Manim Community](https://docs.manim.community/en/stable/installation.html), then render any scene, for example:

```bash
manim -pqh "Mathematical Equation_1.py" Derivatives
manim -pqh Calculus_1.py CalculusArea
manim -pqh "Mathematical Equation_3.py" SurfaceAreaRevolution
```

`-p` opens the video when it is done, `-qh` renders in high quality (1080p).

## Project structure

```text
Manim-Math-Animations/
├── Calculus_1.py
├── Mathematical Equation_1.py
├── Mathematical Equation_2.py
├── Mathematical Equation_3.py
├── Mathematical Equation_4.py
├── renders/
├── index.html
└── README.md
```

## Credits

- Built while learning from the Manim tutorials by Theorem of Beethoven on YouTube.

## Author

**Somnath Low**

- Portfolio: https://somnathlow.vercel.app
- GitHub: [@itzSomnath](https://github.com/itzSomnath)
