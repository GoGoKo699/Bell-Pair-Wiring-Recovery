# Reading Recovering the wiring of Bell pairs

Start with [John Watrous, *The Theory of Quantum Information* (Cambridge, 2018)](https://cs.uwaterloo.ca/~watrous/TQI/). Read sections 3.1.2, 6.1 and 7.1 on ensemble decisions, local measurements and permutations. Two qubit pairs have symmetric and antisymmetric sector weights 3/4 and 1/4. Alice may vary them among messages, but cannot make every message balanced. This is the [finite constraint](../science/results.md) that survives in the [critical law](../science/analysis.md).

Each row builds on the previous one. The first 12 steps connect the source to the experiment. The remaining 18 follow the proof from its key observation to the scope of the result.

## Background and preliminaries

| ID | Question | Understanding target |
| --- | --- | --- |
| M01 | What is hidden? | Turn the wiring into a group element. |
| M02 | What does Alice see? | Trace out the permuted register. |
| M03 | How is success scored? | Require the entire ordering. |
| M04 | What is a local effect? | Decompose it into positive products. |
| M05 | How are slots permuted? | Write the tensor representation. |
| M06 | Which sectors repeat? | Separate carriers from multiplicities. |
| M07 | What determines a sector weight? | Count the dimensions of its basis. |
| M08 | How does twirling act? | Average out the irreducible carrier. |
| M09 | Which probability law is h? | Normalize the regular representation. |
| M10 | What does an orbit span? | Relate its support to the average state. |
| M11 | Why take a square root? | Normalize orbit measurement vectors. |
| M12 | What certifies optimality? | Pair the measurement with a dominating operator. |

## Narrative and innovation

| ID | Question | Understanding target |
| --- | --- | --- |
| M13 | Where is the reference? | Enlarge multiplicities for joint readout. |
| M14 | Why are carriers flat? | Use the maximally mixed marginal. |
| M15 | Which ensemble can Alice send? | Construct conjugated rank-one effects. |
| M16 | How large is a trace factor? | Bound it by Schmidt rank. |
| M17 | Why average weights matter? | Apply concavity of geometric means. |
| M18 | How is equality attained? | Randomize a flat-sector template. |
| M19 | Why cannot interaction always rescue wiring? | Sum the product overlap bound. |
| M20 | What scales the rank cap? | Divide multiplicity by irrep dimension. |
| M21 | Where does content enter? | Form the likelihood by cancelling hooks. |
| M22 | Who supplies the variance? | Count inverse transposition pairs. |
| M23 | Why is the drift nonzero? | Isolate 3-cycles from squared contents. |
| M24 | What controls large boxes? | Compare extreme content to its row. |
| M25 | How is the log expanded? | Bound cubic terms by the maximum. |
| M26 | Why transfer expectations? | Use bounded second moments of amplitudes. |
| M27 | What is the global limit? | Evaluate a normal exponential moment. |
| M28 | Which scale separates laboratories? | Apply Stirling to the local dimension. |
| M29 | Why retain a second parameter? | Track the boundary multiplicity cap. |
| M30 | Which success was recovered? | Separate label recovery from distillation. |

[Theorem](../science/results.md) · [The critical scale](../science/analysis.md) · [Reproduction](../README.md)
