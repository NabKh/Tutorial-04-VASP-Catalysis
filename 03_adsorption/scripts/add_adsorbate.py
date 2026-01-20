#!/usr/bin/env python3
"""
Add Adsorbate to Surface Script
Tutorial 04: VASP for Catalysis

Add common adsorbates to surface slabs at specified sites.
"""

import numpy as np
from ase import Atoms
from ase.build import add_adsorbate, molecule
from ase.io import read, write
import argparse


# Default adsorption heights (Angstrom)
ADSORPTION_HEIGHTS = {
    'H': {'ontop': 1.5, 'bridge': 1.1, 'fcc': 0.9, 'hcp': 0.9, 'hollow': 0.9},
    'O': {'ontop': 1.8, 'bridge': 1.4, 'fcc': 1.2, 'hcp': 1.2, 'hollow': 1.2},
    'C': {'ontop': 1.8, 'fcc': 1.0, 'hcp': 1.0},
    'N': {'ontop': 1.7, 'fcc': 1.0, 'hcp': 1.0},
    'CO': {'ontop': 1.85, 'bridge': 1.5, 'fcc': 1.4},
    'OH': {'ontop': 1.9, 'bridge': 1.5, 'fcc': 1.4},
    'H2O': {'ontop': 2.3},
    'CH3': {'ontop': 2.0, 'fcc': 1.5},
    'NH3': {'ontop': 2.1},
}


def add_single_adsorbate(slab, adsorbate, site='fcc', height=None,
                         position=None, offset=(0, 0)):
    """
    Add single adsorbate to slab.

    Parameters
    ----------
    slab : Atoms
        Surface slab
    adsorbate : str or Atoms
        Adsorbate species
    site : str
        Adsorption site
    height : float
        Height above surface
    position : tuple
        (x, y) position in Angstrom
    offset : tuple
        Offset from position

    Returns
    -------
    Atoms
        Slab with adsorbate
    """
    system = slab.copy()

    # Get adsorbate
    if isinstance(adsorbate, str):
        if len(adsorbate) <= 2 and adsorbate.isalpha():
            # Single atom
            ads = Atoms(adsorbate)
        else:
            # Molecule
            try:
                ads = molecule(adsorbate)
            except:
                raise ValueError(f"Unknown adsorbate: {adsorbate}")
    else:
        ads = adsorbate

    # Get height
    if height is None:
        ads_symbol = adsorbate if isinstance(adsorbate, str) else adsorbate.get_chemical_formula()
        site_heights = ADSORPTION_HEIGHTS.get(ads_symbol, {})
        height = site_heights.get(site, 1.5)

    # Add to slab
    if position is None:
        add_adsorbate(system, ads, height=height, position=site, offset=offset)
    else:
        add_adsorbate(system, ads, height=height, position=position)

    return system


def add_multiple_adsorbates(slab, adsorbate, coverage=0.25, site='fcc',
                            height=None):
    """
    Add multiple adsorbates for specified coverage.

    Parameters
    ----------
    slab : Atoms
        Surface slab
    adsorbate : str
        Adsorbate species
    coverage : float
        Coverage in ML (monolayers)
    site : str
        Preferred site

    Returns
    -------
    Atoms
        Slab with adsorbates
    """
    system = slab.copy()

    # Count surface atoms
    positions = system.get_positions()
    z_max = positions[:, 2].max()
    n_surface = np.sum(positions[:, 2] > z_max - 1.0)

    # Number of adsorbates
    n_ads = int(round(coverage * n_surface))

    print(f"Adding {n_ads} {adsorbate} for {coverage:.2f} ML coverage")

    # Find surface atom positions
    surface_mask = positions[:, 2] > z_max - 1.0
    surface_pos = positions[surface_mask]

    # Get height
    if height is None:
        height = ADSORPTION_HEIGHTS.get(adsorbate, {}).get(site, 1.5)

    # Simple approach: add to evenly spaced surface atoms
    step = max(1, len(surface_pos) // n_ads)

    for i in range(0, min(n_ads * step, len(surface_pos)), step):
        pos = surface_pos[i]
        if isinstance(adsorbate, str) and len(adsorbate) <= 2:
            ads = Atoms(adsorbate)
        else:
            ads = molecule(adsorbate)

        add_adsorbate(system, ads, height=height, position=(pos[0], pos[1]))

    return system


def main():
    parser = argparse.ArgumentParser(description='Add adsorbate to surface')
    parser.add_argument('input', type=str, help='Input POSCAR/CONTCAR')
    parser.add_argument('adsorbate', type=str, help='Adsorbate (H, O, CO, OH, H2O, etc.)')
    parser.add_argument('--site', type=str, default='fcc',
                       choices=['ontop', 'bridge', 'fcc', 'hcp', 'hollow'],
                       help='Adsorption site')
    parser.add_argument('--height', type=float, default=None,
                       help='Height above surface (Angstrom)')
    parser.add_argument('--coverage', type=float, default=None,
                       help='Coverage in ML (for multiple adsorbates)')
    parser.add_argument('--position', type=float, nargs=2, default=None,
                       help='(x, y) position in Angstrom')
    parser.add_argument('-o', '--output', type=str, default='POSCAR',
                       help='Output filename')

    args = parser.parse_args()

    # Read slab
    slab = read(args.input, format='vasp')
    print(f"Read slab: {len(slab)} atoms")

    # Add adsorbate(s)
    if args.coverage is not None:
        system = add_multiple_adsorbates(slab, args.adsorbate,
                                         coverage=args.coverage,
                                         site=args.site,
                                         height=args.height)
    else:
        system = add_single_adsorbate(slab, args.adsorbate,
                                      site=args.site,
                                      height=args.height,
                                      position=tuple(args.position) if args.position else None)

    # Write output
    write(args.output, system, format='vasp')
    print(f"\nWrote {args.output}: {len(system)} atoms")
    print(f"Formula: {system.get_chemical_formula()}")


if __name__ == '__main__':
    main()
