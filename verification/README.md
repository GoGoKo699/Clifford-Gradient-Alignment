# Finite verification

Run from the repository root with Python 3.10 or newer. No third-party dependencies are required.

```bash
python3 verification/verify_alignment.py
```

The script uses exact integer bit masks for binary vectors, graph edge sets, permutations, and binary invertible matrices. Floating-point tests are used for signed/complex phase-energy differentiations, the displayed approximation ratio, and the Slater statevector and Wick identities.

## What is checked

| Check | Coverage in the recorded run |
| --- | ---: |
| Enumerate all invertible binary matrices, for one to four qubits | 1, 6, 168, 20,160 matrices |
| Construct a rounding permutation preserving every possible good edge, on each distinct layout | 81,157 GL/layout pairs |
| Compare exact GL and permutation rewards for every simple graph and distinct layout on at most four vertices | 285 graph/layout optima |
| Independently enumerate admissible linear forests, including component packing into disconnected path blocks | 285 graph/layout optima |
| Compare pair blocks with a recursive maximum matching and triple blocks with independent triple partitions, on every labeled subcubic six-vertex graph | 12,068 graphs, including 7,220 with a spanning three-vertex path partition |
| Check randomized weighted rounding with incident-square domination | 800 instances, four to seven vertices |
| Verify cycle deletion from a maximum degree-two edge set and the reward approximation, on every graph between two labeled three-vertex parts | 512 bipartite graphs |
| Compare central-difference energy derivatives with the signed coefficient formula, including reference-preserving Clifford phases, phase-free realization and Hamiltonian sign reversal | 1,129 tangent instances |
| Verify signed fermionic double excitations on the reference and particle-number/span preservation under excitation and adjoint actions | 19 excitation signs and 440 operator actions |
| Compare explicit Slater-determinant Fock-basis expectations with Wick's identity and the Hartree–Fock energy bound | 90 random Slaters and 570 excitation expectations |

The exact enumeration uses the heavy amplitude of 2 and light amplitude of 1 in magnitude. Weighted tests choose integer light amplitudes (possibly zero) and heavy amplitudes large enough that their squares dominate the sum of incident light squares. The phase tests use independently drawn invertible linear maps, input-diagonal powers of the phase gate and controlled-Z gates, and path-block layouts. The reference-state energy is evaluated in the original computational basis after the inverse Clifford, rather than obtained by differentiating the coefficient formula itself.

The fermionic tests use six, eight and ten spin orbitals. A direct occupation-basis implementation tracks anticommutation signs, and checks that the entire binary signature span, shifted to the reference, carries exactly one electron per occupied–virtual pair and is invariant under the excitation operators. Random complex Slater determinants are constructed from orthonormal columns, evaluated by determinants in the explicit fixed-particle-number sector, and compared against the independent one-particle projector formula. The largest observed Wick discrepancy was 9.05e-17, and the smallest observed slack in the stated Slater energy bound was approximately 0.0155.

The run reported a largest absolute derivative discrepancy of 3.33e-13, largest phase-free reward discrepancy of 4.67e-12, and 134 random instances with suppressed reward due to complex phases. The smallest observed bipartite approximation ratio was approximately 0.964285714; the proved uniform lower bound is 0.95, not this sampled minimum.

## Scope

These finite checks corroborate the signature, phase, rounding, graph-packing and fermionic identities at small sizes. They are not independent proofs of asymptotic optimality, NP-completeness, approximation hardness, or physical realizability. They do not simulate a variational optimization run or a fault-tolerant Clifford synthesis. The theorem and scope are established by the written arguments, and the complexity claims inherit their stated graph-theoretic sources.
