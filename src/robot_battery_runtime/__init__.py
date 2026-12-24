from __future__ import annotations

def solve(capacity_mah, usable_fraction, current_ma):
    if capacity_mah<=0 or current_ma<=0 or not 0<usable_fraction<=1: raise ValueError("invalid battery values")
    return capacity_mah*usable_fraction/current_ma
