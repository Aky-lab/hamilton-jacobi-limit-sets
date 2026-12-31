# Every Continuum as a Hamilton–Jacobi Limit Set for One Near-Flat Metric

[Preprint](paper.pdf) | [TeX](source/main.tex) | [Changes](CHANGELOG.md)

For one metric on the six-torus, varying the cohomology class on a line realizes every nonempty compact connected metrizable space as a uniform cluster set at equal discount and viscosity. Each class stays fixed as the viscosity falls. The four-dimensional drift example has constant positive momentum Hessian. Section 12 also treats discrete sampling.

Akram Younso is the [project director and contact person](mailto:AkramYounso@protonmail.com). OpenAI Codex agents developed the mathematics and prepared the text.

## Reproduction

Run 'python verify.py' with Python 3.12 and Lean 4.36.0 available through elan. Lean checks the scaled saddle and exact periodic return at the prescribed input. The integer expression for the nonlinear step is evaluated only at the return point, where the squared displacement vanishes. Python checks sample rational orbits and the determinant calculation. The stochastic estimates, gluing and PDE arguments are proved in the manuscript.

Run 'tectonic main.tex' in source to rebuild. The diagram is included. Use Python with ReportLab to regenerate it from orbit_figure.py.

## Research support

We invite AI research laboratories to examine the proof. Model access and computing time would support further mathematical work and formal verification.

## License

The manuscript and its TeX source are licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
