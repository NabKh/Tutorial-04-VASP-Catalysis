# KPOINTS Templates

## Bulk Calculations (FCC metals)

### High accuracy (DOS, band structure)
```
Automatic mesh
0
Gamma
15 15 15
0  0  0
```

### Standard (relaxation, energy)
```
Automatic mesh
0
Gamma
11 11 11
0  0  0
```

### Quick test
```
Automatic mesh
0
Gamma
5 5 5
0  0  0
```

---

## Surface Slabs

### Rule of thumb:
- Bulk k-mesh scaled by supercell size
- z-direction: 1 (for slabs with vacuum)

### 1×1 surface cell
```
Automatic mesh
0
Gamma
11 11 1
0  0  0
```

### 2×2 surface cell
```
Automatic mesh
0
Gamma
5 5 1
0  0  0
```

### 3×3 surface cell
```
Automatic mesh
0
Gamma
3 3 1
0  0  0
```

### 4×4 surface cell
```
Automatic mesh
0
Gamma
3 3 1
0  0  0
```

---

## Molecules in Box

### Large box (isolated molecule)
```
Gamma-point only
0
Gamma
1 1 1
0  0  0
```

---

## NEB Calculations

### Same as surface, typically fewer k-points acceptable
```
Automatic mesh
0
Gamma
3 3 1
0  0  0
```

---

## Band Structure

### FCC (111) path: Γ-M-K-Γ
```
Line-mode
40
Line
0.0   0.0   0.0   ! Gamma
0.5   0.0   0.0   ! M

0.5   0.0   0.0   ! M
0.333 0.333 0.0   ! K

0.333 0.333 0.0   ! K
0.0   0.0   0.0   ! Gamma
```

---

## K-point Density Estimation

For consistent accuracy across different cell sizes:

```python
# Target: ~0.03 Å⁻¹ spacing
def estimate_kpoints(cell_length_angstrom):
    """Estimate k-points for given cell length."""
    spacing = 0.03  # Å⁻¹
    recip_length = 2 * 3.14159 / cell_length_angstrom
    n_kpts = max(1, int(round(recip_length / spacing)))
    return n_kpts

# Example:
# a = 4 Å → k = 13
# a = 8 Å → k = 7
# a = 12 Å → k = 4
```
