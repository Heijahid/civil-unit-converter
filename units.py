"""Civil engineering unit converter (force, pressure/stress, length, area, volume).

Usage from the command line:
    python units.py 25 MPa psi
    python units.py 100 kN lbf
"""

import sys

# Each category maps unit -> factor to the base unit of that category.
UNITS = {
    "force": {  # base: N
        "N": 1.0,
        "kN": 1e3,
        "MN": 1e6,
        "kgf": 9.80665,
        "tf": 9806.65,  # tonne-force
        "lbf": 4.4482216152605,
        "kip": 4448.2216152605,
    },
    "pressure": {  # base: Pa
        "Pa": 1.0,
        "kPa": 1e3,
        "MPa": 1e6,
        "GPa": 1e9,
        "psi": 6894.757293168,
        "ksi": 6894757.293168,
        "psf": 47.88025898,
        "kgf/cm2": 98066.5,
        "bar": 1e5,
        "atm": 101325.0,
    },
    "length": {  # base: m
        "mm": 1e-3,
        "cm": 1e-2,
        "m": 1.0,
        "km": 1e3,
        "in": 0.0254,
        "ft": 0.3048,
        "yd": 0.9144,
    },
    "area": {  # base: m2
        "mm2": 1e-6,
        "cm2": 1e-4,
        "m2": 1.0,
        "in2": 0.00064516,
        "ft2": 0.09290304,
        "acre": 4046.8564224,
        "katha": 66.9,  # approx. Bangladesh katha (~720 ft2); varies by region
    },
    "volume": {  # base: m3
        "mm3": 1e-9,
        "cm3": 1e-6,
        "m3": 1.0,
        "L": 1e-3,
        "in3": 1.6387064e-5,
        "ft3": 0.028316846592,
    },
}


def category_of(unit):
    for cat, table in UNITS.items():
        if unit in table:
            return cat
    raise ValueError(f"Unknown unit: {unit!r}")


def convert(value, from_unit, to_unit):
    cat = category_of(from_unit)
    if to_unit not in UNITS[cat]:
        raise ValueError(
            f"Cannot convert {from_unit} ({cat}) to {to_unit}: different category."
        )
    return value * UNITS[cat][from_unit] / UNITS[cat][to_unit]


def main(argv):
    if len(argv) != 4:
        print(__doc__)
        print("Available units:")
        for cat, table in UNITS.items():
            print(f"  {cat}: {', '.join(table)}")
        return 1
    value, a, b = float(argv[1]), argv[2], argv[3]
    print(f"{value:g} {a} = {convert(value, a, b):.6g} {b}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
