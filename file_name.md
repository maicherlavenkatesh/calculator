# All-in-One Smart Calculator

A Python desktop application that combines seven calculator modules in a single dark-themed Tkinter interface.

## Features

| Module | Functions |
| --- | --- |
| Scientific | Arithmetic, powers, roots, logarithms, trigonometry, inverse functions, factorial, memory, DEG/RAD modes |
| Health | BMI, BMR, daily calorie and body fat estimates |
| Currency | Online exchange-rate conversion using the Frankfurter API |
| Units | Length, weight, volume, temperature and area conversions |
| Finance | Percentage, GST, discount, EMI, simple and compound interest |
| Date & Age | Age and date difference calculations |
| Graph & Statistics | 2D function plotting and descriptive statistics |

## Technologies and imports

- `tkinter`, `ttk`, `messagebox`: graphical interface, tabs and error dialogs.
- `math`: scientific mathematical functions.
- `ast`, `operator`: restricted arithmetic expression parsing and evaluation.
- `random`: random number generation.
- `urllib.request`, `urllib.parse`, `json`: currency API requests and response parsing.
- `datetime`: age and date calculations.
- `statistics`: mean, median, mode, variance, standard deviation and quartiles.

## Requirements

- Python 3.8 or later with Tkinter installed.
- A desktop graphical environment.
- Internet connection for currency conversion only; currency availability depends on the API.
- No third-party Python packages are required.

## How to run

Save `Smart_Calculator_Final.py` in the project folder, open a terminal in that folder and run:

```bash
python Smart_Calculator_Final.py
```

On systems where Python 3 is invoked using `python3`, use that command instead. To check Tkinter installation, run `python -m tkinter`.

## Scientific keypad layout

```text
(    )    e    ×
7    8    9    −
4    5    6    +
1    2    3    =
0    .    π    ÷

AC       DEL       %       ±
```

Operators and equals use the amber accent; the constant e uses the normal dark key colour. The four bottom action buttons have equal column widths.

## Example expected outputs

- Scientific: 25 + 15 = 40.
- Health: 70 kg and 175 cm gives BMI 22.86 (Normal weight).
- Units: 1 km = 1000 m.
- Finance: Adding 18% GST to INR 1000 gives INR 1180.
- Date difference: 2026-01-01 to 2026-01-11 gives 10 days.
- Graph: x**2 produces a parabola.
- Statistics: 10, 20, 30 gives mean 20 and median 20.
- Currency: output depends on the latest available API reference rate.

## Limitations

Health outputs are estimates, date difference in years and months is approximate, and exchange rates depend on internet access and API support. The examples above are expected results, not a record of GUI testing.
