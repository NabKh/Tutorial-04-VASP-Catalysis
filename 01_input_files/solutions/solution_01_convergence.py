#!/usr/bin/env python3
"""
Solution: Exercise 1 - Convergence Testing
Tutorial 04: VASP for Catalysis
"""

import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Simulated convergence data for Pt bulk
# In practice, these would come from actual VASP calculations

# ENCUT convergence (11x11x11 k-points)
encut_values = [300, 350, 400, 450, 500, 550]
energies_encut = [-5.832, -5.891, -5.912, -5.918, -5.920, -5.921]  # eV/atom

# K-point convergence (ENCUT = 450 eV)
kpoints = [5, 7, 9, 11, 13, 15]
energies_kpt = [-5.845, -5.902, -5.915, -5.918, -5.919, -5.919]  # eV/atom


def plot_encut_convergence():
    """Plot ENCUT convergence."""
    fig, ax = plt.subplots(figsize=(8, 6))

    ax.plot(encut_values, energies_encut, 'o-', markersize=10, linewidth=2,
           color='navy', markerfacecolor='gold')

    # Mark converged region
    ax.axhline(y=energies_encut[-1], color='red', linestyle='--',
               label=f'Converged: {energies_encut[-1]:.3f} eV')
    ax.axhline(y=energies_encut[-1] + 0.001, color='green', linestyle=':',
               alpha=0.7, label='±1 meV threshold')
    ax.axhline(y=energies_encut[-1] - 0.001, color='green', linestyle=':',
               alpha=0.7)

    ax.set_xlabel('ENCUT (eV)', fontsize=12)
    ax.set_ylabel('Energy (eV/atom)', fontsize=12)
    ax.set_title('ENCUT Convergence for Bulk Pt', fontsize=14)
    ax.legend()
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig('convergence_encut.png', dpi=150)
    plt.show()

    # Find converged ENCUT
    for i, (e, en) in enumerate(zip(encut_values, energies_encut)):
        if abs(en - energies_encut[-1]) < 0.001:
            print(f"ENCUT converged at {e} eV (within 1 meV)")
            return e
    return encut_values[-1]


def plot_kpoint_convergence():
    """Plot k-point convergence."""
    fig, ax = plt.subplots(figsize=(8, 6))

    kpt_labels = [f'{k}×{k}×{k}' for k in kpoints]

    ax.plot(range(len(kpoints)), energies_kpt, 'o-', markersize=10, linewidth=2,
           color='darkgreen', markerfacecolor='orange')

    ax.axhline(y=energies_kpt[-1], color='red', linestyle='--',
               label=f'Converged: {energies_kpt[-1]:.3f} eV')
    ax.axhline(y=energies_kpt[-1] + 0.001, color='green', linestyle=':',
               alpha=0.7)
    ax.axhline(y=energies_kpt[-1] - 0.001, color='green', linestyle=':',
               alpha=0.7)

    ax.set_xticks(range(len(kpoints)))
    ax.set_xticklabels(kpt_labels)
    ax.set_xlabel('K-point Mesh', fontsize=12)
    ax.set_ylabel('Energy (eV/atom)', fontsize=12)
    ax.set_title('K-point Convergence for Bulk Pt', fontsize=14)
    ax.legend()
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig('convergence_kpoints.png', dpi=150)
    plt.show()


def create_convergence_table():
    """Create 2D convergence table."""
    # 2D grid: ENCUT x k-points
    encut_grid = [350, 400, 450, 500]
    kpt_grid = [7, 9, 11, 13]

    # Simulated 2D data
    data = np.array([
        [-5.878, -5.891, -5.893, -5.894],  # ENCUT=350
        [-5.899, -5.912, -5.914, -5.915],  # ENCUT=400
        [-5.905, -5.918, -5.920, -5.921],  # ENCUT=450
        [-5.907, -5.920, -5.922, -5.923],  # ENCUT=500
    ])

    # Save to CSV
    header = "ENCUT," + ",".join([f"{k}x{k}x{k}" for k in kpt_grid])
    rows = []
    for i, e in enumerate(encut_grid):
        row = f"{e}," + ",".join([f"{data[i,j]:.4f}" for j in range(len(kpt_grid))])
        rows.append(row)

    with open('convergence_table.csv', 'w') as f:
        f.write(header + '\n')
        for row in rows:
            f.write(row + '\n')

    print("Convergence table saved to convergence_table.csv")

    # Plot heatmap
    fig, ax = plt.subplots(figsize=(8, 6))

    # Relative to converged value
    ref = data[-1, -1]
    data_rel = (data - ref) * 1000  # Convert to meV

    im = ax.imshow(data_rel, cmap='RdYlGn_r', aspect='auto')

    ax.set_xticks(range(len(kpt_grid)))
    ax.set_xticklabels([f'{k}×{k}×{k}' for k in kpt_grid])
    ax.set_yticks(range(len(encut_grid)))
    ax.set_yticklabels(encut_grid)

    ax.set_xlabel('K-point Mesh')
    ax.set_ylabel('ENCUT (eV)')
    ax.set_title('Convergence: Energy Difference from Reference (meV)')

    # Add text annotations
    for i in range(len(encut_grid)):
        for j in range(len(kpt_grid)):
            color = 'white' if abs(data_rel[i, j]) > 5 else 'black'
            ax.text(j, i, f'{data_rel[i,j]:.1f}', ha='center', va='center', color=color)

    plt.colorbar(im, label='ΔE (meV)')
    plt.tight_layout()
    plt.savefig('convergence_2d.png', dpi=150)
    plt.show()


if __name__ == '__main__':
    print("=" * 50)
    print("Solution: Convergence Testing for Bulk Pt")
    print("=" * 50)

    print("\n1. ENCUT Convergence:")
    converged_encut = plot_encut_convergence()

    print("\n2. K-point Convergence:")
    plot_kpoint_convergence()

    print("\n3. 2D Convergence Analysis:")
    create_convergence_table()

    print("\n" + "=" * 50)
    print("Summary:")
    print(f"  Recommended ENCUT: {converged_encut} eV")
    print(f"  Recommended k-mesh: 11×11×11")
    print("=" * 50)
