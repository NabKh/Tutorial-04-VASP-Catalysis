# Exercise 1: Convergence Testing for Bulk Pt

## Objective
Learn to systematically test ENCUT and k-point convergence for accurate DFT calculations.

## Background
Before running production calculations, you must ensure your parameters are converged:
- **ENCUT**: Plane-wave cutoff energy
- **k-points**: Brillouin zone sampling

## Tasks

### Part A: ENCUT Convergence

1. Create bulk Pt (FCC, a = 3.92 Å) using ASE:
```python
from ase.build import bulk
pt = bulk('Pt', 'fcc', a=3.92)
```

2. Run single-point calculations with ENCUT = 300, 350, 400, 450, 500, 550 eV

3. Keep k-points fixed at 11×11×11

4. Plot total energy vs ENCUT

5. Determine converged ENCUT (energy changes < 1 meV/atom)

### Part B: K-point Convergence

1. Use converged ENCUT from Part A

2. Test k-meshes: 5×5×5, 7×7×7, 9×9×9, 11×11×11, 13×13×13, 15×15×15

3. Plot energy vs k-points

4. Determine minimum converged k-mesh

### Part C: Combined Analysis

1. Create a 2D convergence table (ENCUT vs k-points)

2. Identify the optimal balance of accuracy and computational cost

## Expected Results
- ENCUT typically converges around 400-450 eV for Pt
- K-points typically converge around 11×11×11 for bulk Pt

## Files to Submit
- `convergence_encut.png`: ENCUT convergence plot
- `convergence_kpoints.png`: k-point convergence plot
- `convergence_table.csv`: 2D convergence data
- `exercise_01_answers.md`: Written analysis

## Hints
- Use the INCAR_static_calculation template
- Parse energies from OSZICAR or OUTCAR
- Remember: smaller cells need more k-points!
