# A-level Maths in Python

A small, extensible collection of pure-Python modules for exploring and solving representative problems from common UK A-level Mathematics courses. It uses only the Python standard library and is not tied to a particular exam board.

## Requirements and running

Python 3.9 or later. From the project directory, install the package, then run the worked examples and tests:

```bash
python3 -m pip install .
python examples.py
python -m unittest discover -s tests -v
```

Import individual functions in your own scripts:

```python
from a_level_maths.sequences import arithmetic_sum

print(arithmetic_sum(first=3, difference=2, n=5))  # 35.0
```

## Topic modules

| Module | Examples of coverage |
| --- | --- |
| `algebra` | Equations, indices, surds, polynomial division and inequalities |
| `coordinate_geometry` | Lines, circles, chords and tangents |
| `transformations` | Point transformations and standard/transformed graphs |
| `sequences` | Arithmetic and geometric nth terms and sums |
| `trigonometry` | Sine rule and cosine rule (angles in degrees) |
| `exponentials_logs` | Compound growth and logarithms |
| `calculus` | Polynomial differentiation and definite integration |
| `numerical_methods` | Bisection and Newton-Raphson root finding |
| `vectors` | Vector addition, magnitude, scalar product and angle |
| `statistics_probability` | Descriptive statistics, sampling and diagram coordinates |
| `mechanics` | Constant-acceleration equations and travel-graph calculations |

Run `python examples.py` for one printed example from every topic area. Functions include brief docstrings; inspect them with Python's `help()` function.

## Scope

This is a representative first release intended for learning and extension, not a complete question bank or a substitute for a course textbook. Common specifications overlap, but content, notation, and required depth vary between UK exam boards and qualifications. The modules do not claim exact alignment to any one board.

Further work could add broader syllabus coverage such as partial fractions, transformations and composite functions, circle geometry, radians and identities, integration techniques and differential equations, hypothesis testing and correlation/regression, and forces, moments, projectiles, and connected particles. Verify answers and assumptions against the specification and conventions used in your course.

## Mathematical conventions

- Polynomial coefficient tuples are in descending powers: `(3, 0, -2)` represents `3x^2 - 2`.
- Sequence terms use one-based indexing.
- Triangle-rule angles are in degrees.
- Graph transformation scales multiply point coordinates; graph translations
  add to them. The corresponding transformed function convention is documented
  by `transform_graph_point`.
- Inequality solvers return tuples of `Interval` objects, with `None` denoting
  an unbounded endpoint and flags indicating whether finite endpoints are included.
- Statistical quartiles use medians of the two halves, excluding the overall
  median from both halves for odd-sized samples.
- Domain errors raise `ValueError`; numerical root-finding raises `RuntimeError` if the iteration limit is reached.
