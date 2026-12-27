# photon-energy

Convert a vacuum wavelength to a photon’s energy in joules and electronvolts.

## Python API

```python
from photon_energy import solve
energy_j, energy_ev = solve(wavelength_m)
```

Pass wavelength in metres. The function uses the exact SI values of Planck’s constant, the speed of light, and the electronvolt conversion.

```python
from photon_energy import solve
energy_j, energy_ev = solve(500e-9)
print(f"{energy_j:.3e} J, {energy_ev:.2f} eV")  # about 3.97e-19 J, 2.48 eV
```

Wavelength must be positive. This relation is for a single photon in vacuum.

## Tests

```powershell
$env:PYTHONPATH = "src"
py -m unittest discover -s tests -v
```
