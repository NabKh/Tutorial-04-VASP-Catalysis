#!/usr/bin/env python3
"""
Alloy Surface Slab Generation Script
Tutorial 04: VASP for Catalysis

This script creates binary alloy surface slabs (e.g., NiFe, PtRu).
"""

import numpy as np
from ase.build import fcc111
from ase.constraints import FixAtoms
from ase.io import write
import argparse


def create_random_alloy_slab(element1, element2, fraction2=0.25,
                             size=(3, 3, 4), vacuum=10.0, fix_layers=2,
                             a=None, seed=None):
    """
    Create random binary alloy slab.

    Parameters
    ----------
    element1 : str
        Host element (majority)
    element2 : str
        Dopant element (minority)
    fraction2 : float
        Fraction of element2 (0-1)
    size : tuple
        Supercell size
    vacuum : float
        Vacuum thickness
    fix_layers : int
        Layers to fix
    a : float
        Lattice constant
    seed : int
        Random seed for reproducibility

    Returns
    -------
    Atoms
        Alloy slab
    """
    if seed is not None:
        np.random.seed(seed)

    # Default lattice constants (Vegard's law)
    lattice_constants = {
        'Pt': 3.92, 'Pd': 3.89, 'Ni': 3.52, 'Cu': 3.61,
        'Au': 4.08, 'Ag': 4.09, 'Fe': 3.59, 'Co': 3.54,
        'Ru': 3.82, 'Rh': 3.80, 'Ir': 3.84,
    }

    if a is None:
        a1 = lattice_constants.get(element1, 3.8)
        a2 = lattice_constants.get(element2, 3.8)
        a = (1 - fraction2) * a1 + fraction2 * a2

    # Create base slab
    slab = fcc111(element1, size=size, vacuum=vacuum, a=a)

    # Randomly replace atoms
    n_atoms = len(slab)
    n_replace = int(round(fraction2 * n_atoms))

    symbols = list(slab.get_chemical_symbols())
    replace_indices = np.random.choice(n_atoms, n_replace, replace=False)

    for idx in replace_indices:
        symbols[idx] = element2

    slab.set_chemical_symbols(symbols)

    # Apply constraints
    positions = slab.get_positions()
    z_coords = positions[:, 2]
    z_unique = np.sort(np.unique(np.round(z_coords, 2)))

    if fix_layers > 0 and fix_layers <= len(z_unique):
        z_cutoff = z_unique[fix_layers - 1] + 0.1
        fixed_indices = np.where(z_coords <= z_cutoff)[0]
        slab.set_constraint(FixAtoms(indices=fixed_indices))

    return slab


def create_ordered_alloy_slab(element1, element2, pattern='L10',
                              size=(3, 3, 4), vacuum=10.0, fix_layers=2,
                              a=None):
    """
    Create ordered alloy slab with specific pattern.

    Parameters
    ----------
    pattern : str
        Ordering pattern: 'L10' (alternating layers),
        'L12' (3:1 ordering), 'B2' (CsCl-type)
    """
    # Create base slab
    if a is None:
        a = 3.8  # Default

    slab = fcc111(element1, size=size, vacuum=vacuum, a=a)

    symbols = list(slab.get_chemical_symbols())
    positions = slab.get_positions()
    z_coords = positions[:, 2]
    z_unique = np.sort(np.unique(np.round(z_coords, 2)))

    if pattern == 'L10':
        # Alternating layers
        for i, z in enumerate(z_coords):
            layer = np.argmin(np.abs(z_unique - z))
            if layer % 2 == 0:
                symbols[i] = element2

    elif pattern == 'L12':
        # Every 4th atom is element2
        for i in range(0, len(symbols), 4):
            symbols[i] = element2

    elif pattern == 'surface':
        # Only surface layer is element2
        top_z = z_unique[-1]
        for i, z in enumerate(z_coords):
            if abs(z - top_z) < 0.5:
                symbols[i] = element2

    slab.set_chemical_symbols(symbols)

    # Apply constraints
    if fix_layers > 0:
        z_cutoff = z_unique[fix_layers - 1] + 0.1
        fixed_indices = np.where(z_coords <= z_cutoff)[0]
        slab.set_constraint(FixAtoms(indices=fixed_indices))

    return slab


def main():
    parser = argparse.ArgumentParser(description='Create alloy surface slabs')
    parser.add_argument('element1', type=str, help='Host element')
    parser.add_argument('element2', type=str, help='Dopant element')
    parser.add_argument('--fraction', type=float, default=0.25,
                       help='Fraction of element2 (default: 0.25)')
    parser.add_argument('--pattern', type=str, default='random',
                       choices=['random', 'L10', 'L12', 'surface'],
                       help='Ordering pattern')
    parser.add_argument('--size', type=int, nargs=3, default=[3, 3, 4],
                       help='Supercell size')
    parser.add_argument('--vacuum', type=float, default=10.0,
                       help='Vacuum thickness')
    parser.add_argument('--fix', type=int, default=2,
                       help='Bottom layers to fix')
    parser.add_argument('--seed', type=int, default=None,
                       help='Random seed')
    parser.add_argument('-o', '--output', type=str, default='POSCAR',
                       help='Output filename')

    args = parser.parse_args()

    print(f"Creating {args.element1}{args.element2} alloy slab...")
    print(f"  Pattern: {args.pattern}")
    print(f"  Composition: {(1-args.fraction)*100:.0f}% {args.element1}, "
          f"{args.fraction*100:.0f}% {args.element2}")

    if args.pattern == 'random':
        slab = create_random_alloy_slab(
            args.element1, args.element2,
            fraction2=args.fraction,
            size=tuple(args.size),
            vacuum=args.vacuum,
            fix_layers=args.fix,
            seed=args.seed
        )
    else:
        slab = create_ordered_alloy_slab(
            args.element1, args.element2,
            pattern=args.pattern,
            size=tuple(args.size),
            vacuum=args.vacuum,
            fix_layers=args.fix
        )

    write(args.output, slab, format='vasp', sort=True)

    # Count composition
    symbols = slab.get_chemical_symbols()
    n1 = symbols.count(args.element1)
    n2 = symbols.count(args.element2)

    print(f"\nSlab written to {args.output}")
    print(f"Composition: {args.element1}{n1}{args.element2}{n2}")
    print(f"Total atoms: {len(slab)}")


if __name__ == '__main__':
    main()
