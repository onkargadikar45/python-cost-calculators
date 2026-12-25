# Python Cost Calculators

Five menu-driven calculators for EV charging, water supply, mobile data,
3D printing, and cloud storage. All prices are in Indian rupees (₹).

## Run

Requires Python 3. No third-party packages are needed.

From this folder, run:

```bash
python calculators.py
```

Choose a calculator and enter the requested values. Type names are
case-insensitive in the menu. Mobile data usage must be a whole number.

## Tests

```bash
python -m unittest -v
```

The tests cover normal calculations, threshold boundaries, and invalid inputs.
