# Recommended U Values for Common Transition Metal Oxides

## Overview
These U values (Dudarev approach, U_eff = U - J) are calibrated for PBE functional.
Different values may be needed for LDA or other functionals.

## Reference U Values

| Element | Oxidation | U_eff (eV) | Target Property | Source |
|---------|-----------|------------|-----------------|--------|
| **Fe** | 2+ | 4.0-4.3 | Band gap, mag. moment | Wang et al. 2006 |
| **Fe** | 3+ | 4.0-5.3 | Band gap of Fe₂O₃ | Rollmann et al. 2004 |
| **Co** | 2+ | 3.3 | Band gap of CoO | Wang et al. 2006 |
| **Co** | 3+ | 3.5 | Oxidation energies | Jain et al. 2011 |
| **Ni** | 2+ | 6.0-6.4 | Band gap of NiO | Dudarev et al. 1998 |
| **Mn** | 2+ | 3.9 | Formation energies | Wang et al. 2006 |
| **Mn** | 3+/4+ | 3.5-4.0 | MnO₂ properties | Jain et al. 2011 |
| **Ti** | 4+ | 3.0-4.0 | Band gap of TiO₂ | Morgan & Watson 2007 |
| **V** | 4+/5+ | 3.0-4.0 | Band gap of VO₂ | Eyert 2002 |
| **Cu** | 2+ | 5.0-7.0 | Band gap of CuO | Anisimov et al. 1991 |
| **Ce** | 3+/4+ | 4.5-5.0 | Localization in CeO₂ | Andersson et al. 2007 |
| **Cr** | 3+ | 3.5 | Band gap of Cr₂O₃ | Rohrbach et al. 2004 |

## Experimental Band Gaps for Validation

| Oxide | Exp. Gap (eV) | DFT Gap | DFT+U Gap | Optimal U |
|-------|---------------|---------|-----------|-----------|
| NiO | 4.3 | 0 (metal) | 4.3 | 6.4 |
| CoO | 2.6 | 0 (metal) | 2.6 | 3.3 |
| FeO | 2.4 | 0 (metal) | 2.4 | 4.3 |
| MnO | 3.8 | ~1.0 | 3.8 | 3.9 |
| Fe₂O₃ | 2.2 | ~0.5 | 2.2 | 4.3 |
| TiO₂ (rutile) | 3.0 | ~2.0 | 3.0 | 3.5 |

## Important Notes

1. **Functional dependence**: These values are for PBE. LDA typically needs smaller U.

2. **Property dependence**: U values fitted to band gaps may not be optimal for
   reaction energies or magnetic properties.

3. **Consistency**: Within a study, use consistent U values for fair comparison.

4. **Validation**: Always validate U by comparing with experimental properties.

5. **Mixing GGA+U with GGA**: When comparing materials with and without U correction,
   use correction schemes (see Jain et al. 2011).

## INCAR Settings

```
LDAU     = .TRUE.      # Enable DFT+U
LDAUTYPE = 2           # Dudarev approach
LDAUL    = 2 -1        # 2 for d-orbitals, -1 for no U
LDAUU    = X.X 0.0     # U values
LDAUJ    = 0.0 0.0     # J values (0 for Dudarev)
LDAUPRINT = 2          # Print occupation matrices
LMAXMIX  = 4           # Mixing for d-electrons
```

## References

1. Dudarev et al., Phys. Rev. B 57, 1505 (1998)
2. Wang et al., Phys. Rev. B 73, 195107 (2006)
3. Jain et al., Phys. Rev. B 84, 045115 (2011)
4. Anisimov et al., Phys. Rev. B 44, 943 (1991)
