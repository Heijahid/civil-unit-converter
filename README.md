# Civil Unit Converter

Small command-line tool and Python module to convert common **civil engineering units**: force, pressure/stress, length, area, volume (including kip, ksi, psf, kgf/cm², katha).

## Usage
```bash
python units.py 25 MPa psi      # 25 MPa = 3625.94 psi
python units.py 100 kN kip
python units.py                 # list all units
```
In Python:
```python
from units import convert
convert(10, "ft", "m")   # 3.048
```
Run tests: `pip install pytest && pytest`

## Note
`katha` is approximate (about 720 ft²) and differs by region. Verify before using it for land documents.

## Roadmap
- [ ] Add more units (moment, density)
- [ ] Simple web version

## License
MIT
