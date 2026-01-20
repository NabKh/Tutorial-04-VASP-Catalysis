# NEB Example: H Diffusion on Pt(111)

## Reaction
H* (fcc) → H* (hcp) on Pt(111)

## Expected Results
- Forward barrier: ~0.15-0.20 eV
- Reverse barrier: ~0.10-0.15 eV
- Reaction energy: ~0.05 eV (fcc slightly more stable)

## Directory Structure
```
H_diffusion_NEB/
├── INCAR          # NEB settings
├── KPOINTS        # k-mesh
├── POTCAR         # Pt, H pseudopotentials
├── 00/POSCAR      # Initial state (H at fcc)
├── 01/POSCAR      # Image 1
├── 02/POSCAR      # Image 2
├── 03/POSCAR      # Image 3
├── 04/POSCAR      # Image 4 (highest energy)
├── 05/POSCAR      # Image 5
└── 06/POSCAR      # Final state (H at hcp)
```

## Workflow

### Step 1: Optimize endpoints
First, relax IS and FS separately:
```bash
cd IS_relaxation && mpirun -np 16 vasp_std
cd FS_relaxation && mpirun -np 16 vasp_std
```

### Step 2: Create interpolated images
```python
from ase.io import read
from ase.neb import NEB

initial = read('IS_relaxation/CONTCAR')
final = read('FS_relaxation/CONTCAR')

images = [initial]
for i in range(5):
    images.append(initial.copy())
images.append(final)

neb = NEB(images)
neb.interpolate()

for i, img in enumerate(images):
    write(f'{i:02d}/POSCAR', img, format='vasp')
```

### Step 3: Run regular NEB
```bash
mpirun -np 80 vasp_std  # Use IMAGES * cores_per_image
```

### Step 4: Enable climbing image
Edit INCAR: `LCLIMB = .TRUE.`
Restart from CONTCAR files.

### Step 5: Verify transition state
Run frequency calculation on highest-energy image.
Should have exactly ONE imaginary frequency.

## Key INCAR Settings
```
IMAGES  = 5           # 5 intermediate images
SPRING  = -5.0        # Variable spring constant
LCLIMB  = .FALSE.     # Start without climbing
IBRION  = 3           # Required for NEB
POTIM   = 0.0         # Use VTST optimizer
EDIFFG  = -0.05       # Force convergence
```
