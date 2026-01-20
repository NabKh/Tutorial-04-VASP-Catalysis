#!/usr/bin/env python3
"""
Surface Slab Generation Script
Tutorial 04: VASP for Catalysis

This script creates surface slabs for common metal facets.
"""

import numpy as np
from ase.build import fcc111, fcc100, fcc110, bcc110, bcc100, hcp0001
from ase.constraints import FixAtoms
from ase.io import write
import argparse


# Experimental lattice constants (Angstrom)
LATTICE_CONSTANTS = {
    'Pt': 3.92,
    'Pd': 3.89,
    'Au': 4.08,
    'Ag': 4.09,
    'Cu': 3.61,
    'Ni': 3.52,
    'Al': 4.05,
    'Fe': 2.87,  # BCC
    'W': 3.16,   # BCC
    'Mo': 3.15,  # BCC
    'Co': 2.51,  # HCP (a parameter)
    'Ti': 2.95,  # HCP
    'Zn': 2.66,  # HCP
}

# c/a ratios for HCP metals
HCP_CA_RATIOS = {
    'Co': 1.62,
    'Ti': 1.59,
    'Zn': 1.86,
}


def create_fcc_slab(element, facet, size=(3, 3, 4), vacuum=10.0,
                    fix_layers=2, a=None):
    """
    Create FCC surface slab.

    Parameters
    ----------
    element : str
        Chemical symbol
    facet : str
        Surface facet: '111', '100', or '110'
    size : tuple
        (x, y, layers)
    vacuum : float
        Vacuum thickness (Angstrom)
    fix_layers : int
        Number of bottom layers to fix
    a : float, optional
        Lattice constant (uses database if not provided)

    Returns
    -------
    Atoms
        Surface slab with constraints
    """
    if a is None:
        a = LATTICE_CONSTANTS.get(element, 4.0)

    slab_builders = {
        '111': fcc111,
        '100': fcc100,
        '110': fcc110,
    }

    if facet not in slab_builders:
        raise ValueError(f"Unknown FCC facet: {facet}")

    slab = slab_builders[facet](element, size=size, vacuum=vacuum, a=a)

    # Apply constraints
    slab = apply_constraints(slab, fix_layers)

    return slab


def create_bcc_slab(element, facet, size=(3, 3, 4), vacuum=10.0,
                    fix_layers=2, a=None):
    """
    Create BCC surface slab.

    Parameters
    ----------
    element : str
        Chemical symbol (Fe, W, Mo, etc.)
    facet : str
        Surface facet: '110' or '100'
    """
    if a is None:
        a = LATTICE_CONSTANTS.get(element, 3.0)

    slab_builders = {
        '110': bcc110,
        '100': bcc100,
    }

    if facet not in slab_builders:
        raise ValueError(f"Unknown BCC facet: {facet}")

    slab = slab_builders[facet](element, size=size, vacuum=vacuum, a=a)
    slab = apply_constraints(slab, fix_layers)

    return slab


def create_hcp_slab(element, size=(3, 3, 4), vacuum=10.0,
                    fix_layers=2, a=None, c=None):
    """
    Create HCP(0001) surface slab.

    Parameters
    ----------
    element : str
        Chemical symbol (Co, Ti, Zn, etc.)
    """
    if a is None:
        a = LATTICE_CONSTANTS.get(element, 2.5)
    if c is None:
        c = a * HCP_CA_RATIOS.get(element, 1.63)

    slab = hcp0001(element, size=size, vacuum=vacuum, a=a, c=c)
    slab = apply_constraints(slab, fix_layers)

    return slab


def apply_constraints(slab, fix_layers):
    """
    Fix bottom layers of slab.

    Parameters
    ----------
    slab : Atoms
        Surface slab
    fix_layers : int
        Number of layers to fix

    Returns
    -------
    Atoms
        Slab with FixAtoms constraint
    """
    positions = slab.get_positions()
    z_coords = positions[:, 2]

    # Find unique z-levels (layers)
    z_unique = np.unique(np.round(z_coords, decimals=2))
    z_sorted = np.sort(z_unique)

    if fix_layers > 0 and fix_layers <= len(z_sorted):
        z_cutoff = z_sorted[fix_layers - 1] + 0.1
        fixed_indices = np.where(z_coords <= z_cutoff)[0]

        constraint = FixAtoms(indices=fixed_indices)
        slab.set_constraint(constraint)

        print(f"Fixed {len(fixed_indices)} atoms in bottom {fix_layers} layers")

    return slab


def main():
    parser = argparse.ArgumentParser(description='Create surface slabs for VASP')
    parser.add_argument('element', type=str, help='Element symbol (e.g., Pt)')
    parser.add_argument('facet', type=str, help='Surface facet (e.g., 111)')
    parser.add_argument('--structure', type=str, default='fcc',
                       choices=['fcc', 'bcc', 'hcp'],
                       help='Crystal structure')
    parser.add_argument('--size', type=int, nargs=3, default=[3, 3, 4],
                       help='Supercell size (x y layers)')
    parser.add_argument('--vacuum', type=float, default=10.0,
                       help='Vacuum thickness (Angstrom)')
    parser.add_argument('--fix', type=int, default=2,
                       help='Number of bottom layers to fix')
    parser.add_argument('--lattice', type=float, default=None,
                       help='Lattice constant (Angstrom)')
    parser.add_argument('-o', '--output', type=str, default='POSCAR',
                       help='Output filename')

    args = parser.parse_args()

    print(f"Creating {args.element}({args.facet}) slab...")
    print(f"  Structure: {args.structure.upper()}")
    print(f"  Size: {args.size[0]}×{args.size[1]}×{args.size[2]}")
    print(f"  Vacuum: {args.vacuum} Å")

    # Create slab
    if args.structure == 'fcc':
        slab = create_fcc_slab(args.element, args.facet,
                               size=tuple(args.size),
                               vacuum=args.vacuum,
                               fix_layers=args.fix,
                               a=args.lattice)
    elif args.structure == 'bcc':
        slab = create_bcc_slab(args.element, args.facet,
                               size=tuple(args.size),
                               vacuum=args.vacuum,
                               fix_layers=args.fix,
                               a=args.lattice)
    else:  # hcp
        slab = create_hcp_slab(args.element,
                               size=tuple(args.size),
                               vacuum=args.vacuum,
                               fix_layers=args.fix,
                               a=args.lattice)

    # Write output
    write(args.output, slab, format='vasp')
    print(f"\nSlab written to {args.output}")
    print(f"Total atoms: {len(slab)}")
    print(f"Formula: {slab.get_chemical_formula()}")


if __name__ == '__main__':
    main()
