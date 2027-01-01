# Recovering the wiring of Bell pairs

**Can two separated laboratories identify all the partners in a shuffled batch?** With n pairs of local dimension d and d/n tending to a positive constant c, the best joint success approaches exp(−1/(8c²)). One classical message matches this limit above c = 1/e. Below it even interactive local success vanishes.

The laboratories receive one batch of ideal Bell pairs in a known basis. A uniform permutation scrambles one laboratory's slots. The required answer is the complete permutation. Local readout uses a joint measurement of the first laboratory's bank, a classical message and a conditional measurement of the second bank.

The finite answer depends on the multiplicity of each permutation representation. At n = 4 and d = 2, global success is about 0.51513 and optimal one-way success about 0.45623. At the boundary the dimension ratio alone does not specify the one-way limit.

## Can interaction improve wiring recovery?

One message is optimal for every finite wiring problem even against arbitrary separable measurements, settling the interactive crossover at d/n near 1/e.

[Read the argument](science/interactive-limit.md) · [Check the example](verification/check_interactive_limit.py)

Run `python3 verification/check_interactive_limit.py` from the repository root.

## Follow the argument

[Model and theorem](science/results.md) · [The critical scale](science/analysis.md) · [Prior work](references/README.md) · [Source bridge and 30 milestones](learning/README.md) · [Reading map](llms.txt)

## Reproduce the example

Python 3.10+ with NumPy compares the 24-vector Gram matrix against the global formula and checks the one-way expression. Expected probabilities are 0.515130 and 0.456233.

```sh
python3 verification/check.py
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
