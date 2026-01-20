# VASP Calculation Workflow Template

## Overview
This template provides a step-by-step workflow for surface catalysis calculations.

---

## Phase 1: Bulk Optimization

### 1.1 Lattice Constant
```
Task: Optimize lattice constant for bulk metal
INCAR: ISIF=3, IBRION=2
Expected: a within 1-2% of experimental
```

### 1.2 Convergence Testing
- [ ] ENCUT convergence (< 1 meV/atom)
- [ ] K-point convergence (< 1 meV/atom)

### 1.3 Record Results
| Property | Value | Unit |
|----------|-------|------|
| Lattice constant | | Å |
| Bulk energy | | eV/atom |
| Bulk modulus | | GPa |

---

## Phase 2: Surface Slab Setup

### 2.1 Create Slab
```
Parameters:
- Facet: (111), (100), (110)
- Size: 3×3 minimum for adsorption
- Layers: 4-6 typical
- Vacuum: 12+ Å
- Fix: bottom 2 layers
```

### 2.2 Slab Convergence
- [ ] Layer thickness convergence
- [ ] Vacuum convergence
- [ ] K-point scaling (fewer needed for larger cells)

### 2.3 Calculate Surface Energy
```
γ = (E_slab - n·E_bulk) / (2·A)
```

---

## Phase 3: Adsorption Calculations

### 3.1 Gas Phase References
- [ ] H₂ (ISPIN=1)
- [ ] O₂ (ISPIN=2, triplet)
- [ ] H₂O
- [ ] CO

### 3.2 Adsorption Site Survey
Test all relevant sites:
- [ ] ontop
- [ ] bridge
- [ ] fcc hollow
- [ ] hcp hollow

### 3.3 Calculate Adsorption Energies
```
E_ads = E(slab+ads) - E(slab) - E(gas_ref)
```

### 3.4 Key Checks
- [ ] LDIPOL = .TRUE. for asymmetric slabs
- [ ] IVDW for weakly bound adsorbates
- [ ] Verify geometry is reasonable

---

## Phase 4: Reaction Pathway (if needed)

### 4.1 NEB Setup
- [ ] Optimize initial state
- [ ] Optimize final state
- [ ] Create interpolated images
- [ ] Run regular NEB
- [ ] Enable climbing image

### 4.2 Verify Transition State
- [ ] Run frequency calculation
- [ ] Confirm exactly ONE imaginary frequency

### 4.3 Extract Barriers
```
E_a(forward) = E_TS - E_IS
E_a(reverse) = E_TS - E_FS
```

---

## Phase 5: Analysis & Reporting

### 5.1 Generate Figures
- [ ] Structure images (VESTA, ASE)
- [ ] Energy diagrams
- [ ] DOS plots (if relevant)
- [ ] Volcano plots (for screening)

### 5.2 Validation
- [ ] Compare with literature values
- [ ] Check physical reasonableness
- [ ] Error analysis

### 5.3 Documentation
- [ ] Record all parameters
- [ ] Save input/output files
- [ ] Write summary report

---

## Common Issues Checklist

| Issue | Check |
|-------|-------|
| Calculation won't converge | Reduce POTIM, try ALGO=All |
| Negative frequencies (not TS) | Re-optimize geometry |
| Energy discontinuity | K-point/ENCUT change? |
| Unreasonable geometry | Check initial structure |
| Memory error | Reduce NCORE, KPAR |

---

## File Organization
```
project/
├── 01_bulk/
│   ├── convergence/
│   └── optimized/
├── 02_slab/
│   ├── clean/
│   └── convergence/
├── 03_adsorption/
│   ├── gas_phase/
│   └── site_survey/
├── 04_neb/
│   ├── IS/
│   ├── FS/
│   └── neb_calculation/
└── 05_analysis/
    ├── figures/
    └── data/
```
