# Convergence Testing Protocol for DFT Catalysis Calculations

**Tutorial 04 - Module 8: Best Practices & Workflows**

*Dr. Nabil Khossossi*

---

## Overview

Before trusting any DFT result, you must verify that your calculations are converged with respect to key numerical parameters. This checklist provides a systematic approach for surface catalysis calculations.

---

## Pre-Calculation Checklist

### Structure Setup

- [ ] Correct lattice constant (optimized or experimental)
- [ ] Appropriate slab thickness (test convergence)
- [ ] Sufficient vacuum region (>12 Å)
- [ ] Bottom layers fixed (typically 2 for 4-layer slab)
- [ ] Adsorbate positioned at correct site

### INCAR Verification

- [ ] ENCUT ≥ 1.3 × max(ENMAX from POTCAR)
- [ ] EDIFF appropriate for calculation type (1E-6 for forces)
- [ ] ISMEAR correct for system (1 for metals, 0 for semiconductors)
- [ ] LDIPOL/IDIPOL for asymmetric slabs
- [ ] ISPIN = 2 for magnetic systems

### KPOINTS Check

- [ ] K-point mesh appropriate for cell size
- [ ] Gamma-centered for hexagonal surfaces
- [ ] kz = 1 for slab calculations
- [ ] Test convergence before production runs

### POTCAR Selection

- [ ] Correct pseudopotentials for each element
- [ ] Order matches POSCAR species order
- [ ] Appropriate choice (_pv, _sv, etc.)

---

## Convergence Testing Protocol

### 1. Plane-Wave Cutoff (ENCUT)

**Target:** Energy change < 1 meV/atom between successive tests

| ENCUT (eV) | Total Energy (eV) | Δ Energy (meV/atom) | Converged? |
|------------|-------------------|---------------------|------------|
| 300        | -XXX.XXX          | -                   | No         |
| 350        | -XXX.XXX          | XX.X                | No         |
| 400        | -XXX.XXX          | X.X                 | ?          |
| 450        | -XXX.XXX          | 0.X                 | Yes        |
| 500        | -XXX.XXX          | 0.X                 | Yes        |

**Typical values for catalysis:**
- Light elements (H, C, N, O): 400-450 eV
- Transition metals: 400-500 eV
- Always check POTCAR ENMAX values

### 2. K-Point Mesh

**Target:** Energy change < 5 meV between successive meshes

| K-mesh   | Total Energy (eV) | Δ Energy (meV) | Converged? |
|----------|-------------------|----------------|------------|
| 2×2×1    | -XXX.XXX          | -              | No         |
| 3×3×1    | -XXX.XXX          | XX.X           | No         |
| 4×4×1    | -XXX.XXX          | X.X            | ?          |
| 5×5×1    | -XXX.XXX          | X.X            | Yes        |
| 6×6×1    | -XXX.XXX          | X.X            | Yes        |

**Rule of thumb:** k × a ≈ 25-50 (a = lattice parameter in Å)

### 3. Slab Thickness

**Target:** Surface energy change < 1 meV/Å²

| Layers | Surface Energy (meV/Å²) | Δ (meV/Å²) | Converged? |
|--------|-------------------------|------------|------------|
| 3      | XXX.X                   | -          | No         |
| 4      | XXX.X                   | X.X        | ?          |
| 5      | XXX.X                   | X.X        | Yes        |
| 6      | XXX.X                   | X.X        | Yes        |

**Note:** For accurate adsorption energies, use at least 4 layers.

### 4. Vacuum Thickness

**Target:** Workfunction change < 10 meV

| Vacuum (Å) | Workfunction (eV) | Δ (meV) | Converged? |
|------------|-------------------|---------|------------|
| 10         | X.XXX             | -       | No         |
| 12         | X.XXX             | XX      | ?          |
| 15         | X.XXX             | X       | Yes        |
| 18         | X.XXX             | X       | Yes        |

**Recommendation:** Use 15 Å for most surface calculations.

### 5. Supercell Size (for adsorption)

**Target:** Adsorption energy change < 20 meV

| Supercell | Coverage (ML) | E_ads (eV) | Δ (meV) | Converged? |
|-----------|---------------|------------|---------|------------|
| 2×2       | 0.25          | -X.XXX     | -       | No         |
| 3×3       | 0.11          | -X.XXX     | XX      | ?          |
| 4×4       | 0.0625        | -X.XXX     | X       | Yes        |

**Note:** Small supercells can have significant lateral interactions.

---

## Quick Convergence Test Script

```python
"""
Quick convergence testing script for VASP catalysis calculations.
Run this before production calculations!
"""

import numpy as np
from ase.build import fcc111
from ase.calculators.vasp import Vasp
from pathlib import Path

def test_encut_convergence(atoms, encut_range, base_kpts=(4,4,1)):
    """Test ENCUT convergence."""
    energies = []

    for encut in encut_range:
        calc = Vasp(
            encut=encut,
            kpts=base_kpts,
            xc='PBE',
            ismear=1,
            sigma=0.1,
            ediff=1e-6,
            ibrion=-1,
            nsw=0,
            directory=f'encut_{encut}'
        )
        atoms.calc = calc
        E = atoms.get_potential_energy()
        energies.append((encut, E))
        print(f"ENCUT = {encut}: E = {E:.6f} eV")

    return energies

def test_kpoints_convergence(atoms, kpts_range, base_encut=450):
    """Test k-points convergence."""
    energies = []

    for kpts in kpts_range:
        calc = Vasp(
            encut=base_encut,
            kpts=kpts,
            xc='PBE',
            ismear=1,
            sigma=0.1,
            ediff=1e-6,
            ibrion=-1,
            nsw=0,
            directory=f'kpts_{kpts[0]}x{kpts[1]}x{kpts[2]}'
        )
        atoms.calc = calc
        E = atoms.get_potential_energy()
        energies.append((kpts, E))
        print(f"KPTS = {kpts}: E = {E:.6f} eV")

    return energies

# Example usage
if __name__ == "__main__":
    # Create test slab
    slab = fcc111('Pt', size=(2,2,4), vacuum=15)

    # Test ENCUT
    print("=== ENCUT Convergence ===")
    encut_results = test_encut_convergence(
        slab.copy(),
        [300, 350, 400, 450, 500]
    )

    # Test k-points
    print("\n=== K-Points Convergence ===")
    kpts_results = test_kpoints_convergence(
        slab.copy(),
        [(2,2,1), (3,3,1), (4,4,1), (5,5,1), (6,6,1)]
    )
```

---

## Post-Calculation Checks

### Force Convergence

- [ ] Maximum force < EDIFFG (typically -0.02 eV/Å)
- [ ] No anomalously large forces on any atom
- [ ] Fixed atoms have zero forces

### Electronic Convergence

- [ ] NELM not reached (check OUTCAR for "reached required accuracy")
- [ ] Band gap reasonable for semiconductors
- [ ] Magnetic moments converged (for ISPIN=2)

### Structure Validation

- [ ] No unphysical distortions
- [ ] Bond lengths reasonable
- [ ] Adsorbate geometry makes chemical sense

### Energy Validation

- [ ] Total energy negative
- [ ] Energy differences in expected range
- [ ] No spurious local minima

---

## Common Pitfalls

### 1. Insufficient K-points
**Symptom:** Energies oscillate with k-mesh
**Solution:** Increase k-point density until convergence

### 2. ENCUT Too Low
**Symptom:** Large Pulay stress, poor forces
**Solution:** Use ENCUT ≥ 1.3 × max(ENMAX)

### 3. Wrong Reference State
**Symptom:** Adsorption energies don't match literature
**Solution:** Check gas-phase references (O₂/2 for O, H₂/2 for H)

### 4. Spin Not Converged
**Symptom:** Different magnetic moments for equivalent atoms
**Solution:** Check initial MAGMOM, increase NELM

### 5. Thin Slab Artifacts
**Symptom:** Surface energy depends strongly on thickness
**Solution:** Use at least 4 layers, test convergence

---

## Documentation Requirements

For reproducible research, record:

1. **Calculation parameters:** ENCUT, KPOINTS, ISMEAR, SIGMA
2. **Structure details:** Lattice constant source, slab thickness, vacuum
3. **Pseudopotentials:** POTCAR version and type
4. **Convergence tests:** Results showing convergence
5. **Software versions:** VASP version, compiler, libraries

---

## Quality Checklist Summary

Before submitting/publishing results:

- [ ] ENCUT converged (< 1 meV/atom)
- [ ] K-points converged (< 5 meV)
- [ ] Slab thickness converged (< 1 meV/Å²)
- [ ] Vacuum sufficient (> 12 Å)
- [ ] Forces converged (< 0.02 eV/Å)
- [ ] Reference states correct
- [ ] ZPE corrections included (for free energies)
- [ ] Dipole corrections applied (asymmetric slabs)
- [ ] Results physically reasonable

---

*Last updated: 2024 | Tutorial 04 - Dr. Nabil Khossossi*
