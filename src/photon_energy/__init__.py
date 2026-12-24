from __future__ import annotations

def solve(wavelength_m):
    if wavelength_m<=0: raise ValueError("wavelength must be positive")
    e=6.62607015e-34*299792458/wavelength_m
    return e,e/1.602176634e-19
