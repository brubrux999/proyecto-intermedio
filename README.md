# :cat2: Symbolic Quantum Mechanics Problem solver

> **Authors**: Bruno Alarcón @brubrux999

This repository is part of the final project for the course _Selected Topics in Computational Physics I, Faculty of Sciences, UNAM_.

By using the Python library **SymPy**, the goal is to solve simple _one-dimensional_ quantum mechanical problems—such as infinite potential wells, potential barriers, and the quantum harmonic oscillator—as well as more complex, _higher-dimensional_ problems, like the hydrogen atom, with the aim of finding, manipulating, and visualizing the solutions.

Currently, the project supports the first quantum system: the **infinite potential well**.

## :pushpin: Approach

- **System:** One-dimensional infinite potential well

- **Objective:** To derive a solution for the system, manipulate these solutions, and visualize them in various ways.

- **Tools:** In addition to those covered in the course—such as `sp.Symbol()`, `sp.integrate()`, `sp.Eq()`, `sp.solve()`, `sp.lambdify()`, and `.subs()`—_new tools_ were explored, learned, and implemented, including `sp.conjugate()`, the `.free_symbols()` and `.name()` methods, and `ImageSet` instances.

- **Verification:** The results obtained will be verified against known solutions using `sp.simplify() == 0`, which returns `True` if the expressions are equivalent.

## :arrow_forward: How to Run It

```bash
pip install -r requirements.txt
jupyter lab
```

An example workflow is shown below, following the sequence of notebooks:

1. `01-planteamiento.ipynb`: creates a system based on a potential and defines the Schrödinger equation to be solved.

2. `02-solucion.ipynb`: executes the full process to find solutions for the system.

3. `03-graficas.ipynb`: generates various plots of the solutions obtained.

The _/model_ folder contains the files responsible for the project's core logic:

- `symbols_and_constants.py`: gathers the symbols and values ​​used by the various classes.

- `potentials.py`: manages different instances of potential functions.

- `math_tools.py`: contains mathematical tools used to solve the various systems defined.

- `quantum_system.py`: handles the creation of a system, solves it using the aforementioned tools, and retrieves the solutions.

- `wave_functions.py`: manages instances of wave functions and performs various calculations involving them.

- `plotter.py`: handles the visualization of the solutions.

## :bar_chart: Results

The solutions to the system were successfully obtained starting from the initial assumption of a potential, maintaining a sound structure and communication between the various classes and subclasses, and concluding with the visualization of the results.

These solutions were verified in `"02-solucion.ipynb"`, and plots such as the one below were generated.

!["Gráfica de ejemplo"](./tests/images/readme.png)

## :bulb: Conclusion

A program was developed that can find solutions for quantum systems—starting with the simplest case, the potential well—while possessing a sufficiently robust object-oriented structure to allow for the continued implementation of further tools, systems, and enhancements.

## :soon: Future Updates

Through continuous learning with SymPy, the aim is to apply the knowledge gained to add to or modify the project's features and structure. These include the following:

- Using `Piecewise()` to handle piecewise-defined functions via `(expression, condition)` pairs.

- Adding the *probability current density*.

- Adding support for a **potential barrier** system, from which transmission and reflection coefficients can be derived.

- Improving the handling of `Potential` subclasses to directly obtain values ​​such as *boundary conditions*, *equilibrium points*, etc., without needing to rely on external assumptions.

---

# :cat2: Solucionador de problemas de Mecánica Cuántica

> **Autores**: Bruno Alarcón @brubrux999

Este repositorio forma parte del _Proyecto final de Temas selectos de Física Computacional I, Facultad de Ciencias, UNAM_.

Mediante el uso de la librería **SymPy** de Python, se busca resolver problemas simples de la mecánica cuántica en _una dimensión_, como lo son pozos de potencial infinito, barreras de potencial y oscilador armónico cuántico o hasta más complejos en _más dimensiones_, como el átomo de hidrógeno, con el objetivo de encontrar la solución, manejarla y visualizarla.

De momento, el proyecto cuenta con el soporte para el primer sistema cuántico: **Pozo de potencial infinito**.

## :pushpin: Propuesta

- **Sistema:** Pozo de potencial infinito unidimensional

- **Pregunta:** Se busca implementar una solución propia al sistema, además de manejar estas soluciones y graficarlas de distintas maneras.

- **Herramientas:** Además de las aprendidas en el curso como `sp.Symbol()`, `sp.integrate()`, `sp.Eq()`, `sp.solve()`, `sp.lambdify()` o `.subs()` se investigó, aprendió e implementó el uso de _nuevas herramientas_ como `sp.conjugate()`, métodos `.free_symbols()`, `.name()` e instancias `ImageSet`

- **Verificación:** Se comprobarán los resultados obtenidos con los ya conocidos mediante `sp.simplify() == 0` el cuál regresará `true` si estos son iguales.

## :arrow_forward: Cómo Ejecutarlo

```bash
pip install -r requirements.txt
jupyter lab
```

Un ejemplo de flujo de trabajo es el mostrado a continuación a través de los notebooks en orden:

1. `01-planteamiento.ipynb`: crea un sistema mediante un potencial y devuelve la ecuación de Schrödinger a resolver.

2. `02-solucion.ipynb`: ejecuta todo un sistema para encontrar las soluciones al sistema.

3. `03-graficas.ipynb`: grafica de diferentes maneras las diferentes soluciones obtenidas.

La carpeta _/model_ contiene los siguientes archivos encargados de la lógica del proyecto:

- `symbols_and_constants.py` reúne los símbolos y valores que las diferentes clases usan.

- `potentials.py` maneja diferentes instancias de funciones potenciales .

- `math_tools.py` contiene diferetes herramientas matemáticas utilizadas para resolver los distintos sistemas planteados.

- `quantum_system.py` encargado de crear un sistema, resolverlo con ayuda de las herramientas mencionadas y obtener las soluciones.

- `wave_functions.py` maneja diferentes instancias de funciones de onda, además de realizar distintos cálculos con estas.

- `plotter.py` encargado de la parte de visualización de las soluciones.

## :bar_chart: Resultados

Se lograron obtener correctamente las soluciones al sistema iniciando desde solo suponer un potencial, mantener una buena estructura y comunicación entre las diferentes clases y subclases hasta la visualización de estas.

Dichas soluciones se verificaron en `"02-solucion.ipynb"` y se lograron obtener gráficas como la siguiente.

!["Gráfica de ejemplo"](./tests/images/readme.png)

## :bulb: Conclusión

Se construyó un programa que puede encontrar soluciones a sistemas cuánticos, comenzando con el más simple el pozo de potencial, pero que tiene la suficiente estructura sólida orientada a objetos para continuar implementando herramientas, sistemas y mejoras.

## :soon: Próximas Mejoras

A través del continuo aprendizaje de SymPy, se busca utilizar lo aprendido para añadir y/o modificar las características y estructura del proyecto. Algunas de ellas son las siguientes:

- Utilizar `Picewise()` para manejar funciones definidas a trozos mediante pares de `(expresión, condición)`.

- Añadir la _densidad de corriente de probabilidad_.

- Añadir soporte para el sistema **Barrera de potencial**, a través del cual se obtienen coeficientes de transmisión y reflexión.

- Mejorar el manejo de las subclases `Potential` para obtener directamente valores como _condiciones de frontera_, _puntos de equilibrio_, etc. sin tener que recurrir a suposiciones externas.

## :mortar_board: *Created by Bruno Alarcón as a SymPy learning project.*