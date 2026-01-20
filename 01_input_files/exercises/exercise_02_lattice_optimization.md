# Exercise 2: Lattice Parameter Optimization

## Objective
Optimize lattice constants for bulk metals and compare with experimental values.

## Tasks

### Part A: Optimize Pt Lattice Constant

1. Create bulk Pt starting with a = 3.92 Å

2. Use ISIF = 3 to relax cell shape and volume

3. Extract optimized lattice constant from CONTCAR

4. Compare with experimental value (3.9242 Å)

### Part B: Compare Different Metals

Repeat for:
- Ni (exp: 3.524 Å)
- Cu (exp: 3.615 Å)
- Au (exp: 4.078 Å)
- Pd (exp: 3.891 Å)

### Part C: Equation of State

1. For Pt, calculate energy at volumes: 0.95V₀, 0.97V₀, 0.99V₀, V₀, 1.01V₀, 1.03V₀, 1.05V₀

2. Fit to Birch-Murnaghan equation of state

3. Extract: equilibrium volume, bulk modulus, pressure derivative

```python
from ase.eos import EquationOfState
eos = EquationOfState(volumes, energies)
v0, e0, B = eos.fit()
```

## Expected Results
| Metal | DFT (PBE) | Exp | Error |
|-------|-----------|-----|-------|
| Pt | ~3.97 Å | 3.92 Å | +1.3% |
| Ni | ~3.52 Å | 3.52 Å | ~0% |

Note: PBE typically overestimates lattice constants by 1-2%

## Files to Submit
- Optimized CONTCAR files for each metal
- `eos_fit.png`: E-V curve with fit
- `lattice_comparison.csv`: DFT vs experimental values
