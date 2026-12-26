# robot-battery-runtime

A first-order runtime estimate from battery capacity, a usable-capacity fraction, and average current.

## How it works

It returns capacity_mAh × usable_fraction / current_mA, so the result is hours when the input units match.

## Try it

From the repository root in PowerShell:

```powershell
$env:PYTHONPATH = "src"
py -m robot_battery_runtime '{"capacity_mah":2000,"usable_fraction":0.8,"current_ma":400}'
```

The example is a reference calculation, not a measurement. The public function can also be imported directly from the package shown in `src/`.

## Check the code

```powershell
py -m unittest discover -s tests -v
```

The tests cover reference values and input checks. They are useful regression checks, not evidence that every physical condition or input range has been validated.

## Scope and limitations

Current draw is treated as constant and the usable fraction is supplied by the caller. The estimate ignores voltage cutoff, battery aging, temperature, transient loads, and regulator losses; it is not a safety or endurance guarantee.

## Development note

AI assistance contributed to parts of the implementation, tests, and documentation. This is an experimental educational project; review the code and assumptions before relying on it. The repository license is in [LICENSE](LICENSE).
