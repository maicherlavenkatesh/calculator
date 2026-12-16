import tkinter as tk
from tkinter import ttk, messagebox
import math, ast, operator, random, urllib.request, urllib.parse, json
from datetime import date, datetime

# ============================================================
# ALL-IN-ONE SMART CALCULATOR | Python + Tkinter
# ============================================================

root = tk.Tk()
root.title("All-in-One Smart Calculator")
# Fit the application inside common laptop screens (including the taskbar).
# The window remains resizable, and its initial position is centered.
screen_w = root.winfo_screenwidth()
screen_h = root.winfo_screenheight()
window_w = min(1080, screen_w - 40)
window_h = min(660, screen_h - 90)
window_w = max(820, window_w)
window_h = max(560, window_h)
pos_x = max(0, (screen_w - window_w) // 2)
pos_y = max(0, (screen_h - window_h) // 2)
root.geometry(f"{window_w}x{window_h}+{pos_x}+{pos_y}")
root.minsize(760, 540)
root.resizable(True, True)
# Use the available screen area so lower controls are not hidden on laptop displays.
try:
    root.state("zoomed")
except tk.TclError:
    pass

# Professional dark theme
BG = "#0B1020"
PANEL = "#141B2D"
CARD = "#1B263B"
KEY = "#26344D"
KEY_HOVER = "#344663"
MUTED = "#9BAAC2"
WHITE = "#F4F7FB"
ACCENT = "#F59E0B"
BLUE = "#3B82F6"
GREEN = "#10B981"
RED = "#EF4444"
PURPLE = "#8B5CF6"

root.configure(bg=BG)
style = ttk.Style()
style.theme_use("clam")
style.configure("TNotebook", background=BG, borderwidth=0)
style.configure("TNotebook.Tab", background=CARD, foreground=MUTED,
                padding=(13, 8), font=("Segoe UI", 9, "bold"))
style.map("TNotebook.Tab", background=[("selected", ACCENT)],
          foreground=[("selected", "#111827")])
style.configure("TCombobox", fieldbackground=CARD, background=CARD,
                foreground=WHITE, arrowcolor=WHITE, padding=6)
style.map("TCombobox", fieldbackground=[("readonly", CARD)],
          foreground=[("readonly", WHITE)])


def heading(parent, text, size=19):
    tk.Label(parent, text=text, bg=BG, fg=WHITE,
             font=("Segoe UI", size, "bold")).pack(pady=(7, 5))


def make_entry(parent, label, default=""):
    wrap = tk.Frame(parent, bg=BG)
    wrap.pack(fill="x", padx=24, pady=3)
    tk.Label(wrap, text=label, bg=BG, fg=MUTED,
             font=("Segoe UI", 10, "bold")).pack(anchor="w", pady=(0, 4))
    entry = tk.Entry(wrap, font=("Segoe UI", 12), bg=CARD, fg=WHITE,
                     insertbackground=WHITE, relief="flat", bd=0)
    entry.pack(fill="x", ipady=6)
    if default != "":
        entry.insert(0, str(default))
    return entry


def make_button(parent, text, command, color=BLUE, fg=WHITE, font_size=10):
    return tk.Button(parent, text=text, command=command, bg=color, fg=fg,
                     activebackground=KEY_HOVER, activeforeground=WHITE,
                     font=("Segoe UI", font_size, "bold"), relief="flat",
                     bd=0, cursor="hand2", padx=8, pady=5)


def result_label(parent):
    label = tk.Label(parent, text="Your result will appear here", bg=PANEL,
                     fg=GREEN, font=("Segoe UI", 12, "bold"),
                     wraplength=760, justify="left", padx=15, pady=13)
    # Keep the result at the bottom; action buttons created afterwards remain visible above it.
    label.pack(side="bottom", fill="x", padx=24, pady=6)
    return label


def number(entry):
    value = float(entry.get())
    if not math.isfinite(value):
        raise ValueError("Please enter a valid finite number")
    return value


def show_error(error):
    messagebox.showerror("Calculation Error", str(error))


# ============================================================
# NOTEBOOK
# ============================================================
notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True, padx=12, pady=(12, 5))

tabs = {}
for key, title in [("scientific", "Scientific"), ("health", "Health"),
                   ("currency", "Currency"), ("units", "Units"),
                   ("finance", "Finance"), ("dates", "Date & Age"),
                   ("graphstats", "Graph & Statistics")]:
    tabs[key] = tk.Frame(notebook, bg=BG)
    notebook.add(tabs[key], text=title)

scientific_tab = tabs["scientific"]
health_tab = tabs["health"]
currency_tab = tabs["currency"]
units_tab = tabs["units"]
finance_tab = tabs["finance"]
date_tab = tabs["dates"]
graphstats_tab = tabs["graphstats"]

# ============================================================
# SCIENTIFIC CALCULATOR
# ============================================================
# Layout: display at top, scientific functions left, keypad right,
# and a dedicated action row at the bottom.

expression = ""
memory = 0.0
degree_mode = True
second_mode = False
memory_var = tk.StringVar(value="MEM: 0")
mode_var = tk.StringVar(value="DEG")
display_var = tk.StringVar(value="0")

sci_header = tk.Frame(scientific_tab, bg=BG)
sci_header.pack(fill="x", padx=14, pady=(7, 3))
tk.Label(sci_header, text="ADVANCED SCIENTIFIC CALCULATOR", bg=BG,
         fg=WHITE, font=("Segoe UI", 17, "bold")).pack(side="left")
status = tk.Frame(sci_header, bg=BG)
status.pack(side="right")
tk.Label(status, textvariable=mode_var, bg=CARD, fg=GREEN,
         font=("Segoe UI", 10, "bold"), padx=12, pady=6).pack(side="left", padx=4)
tk.Label(status, textvariable=memory_var, bg=CARD, fg=MUTED,
         font=("Segoe UI", 9, "bold"), padx=10, pady=6).pack(side="left", padx=4)

display_frame = tk.Frame(scientific_tab, bg=PANEL, highlightthickness=1,
                         highlightbackground="#26344D")
display_frame.pack(fill="x", padx=14, pady=(3, 7))
display = tk.Entry(display_frame, textvariable=display_var, font=("Segoe UI", 28, "bold"),
                   bg=PANEL, fg=WHITE, justify="right", relief="flat", bd=0,
                   insertbackground=WHITE)
display.pack(fill="x", padx=14, pady=8, ipady=3)
display.configure(state="normal", readonlybackground=PANEL, fg=WHITE,
                   disabledforeground=WHITE)

body = tk.Frame(scientific_tab, bg=BG)
body.pack(fill="both", expand=True, padx=14, pady=1)
body.columnconfigure(0, weight=5)
body.columnconfigure(1, weight=6)
body.rowconfigure(0, weight=1)

science_panel = tk.Frame(body, bg=PANEL, highlightthickness=1,
                         highlightbackground="#26344D")
science_panel.grid(row=0, column=0, sticky="nsew", padx=(0, 8))
keypad_panel = tk.Frame(body, bg=PANEL, highlightthickness=1,
                        highlightbackground="#26344D")
keypad_panel.grid(row=0, column=1, sticky="nsew", padx=(8, 0))

tk.Label(science_panel, text="SCIENTIFIC FUNCTIONS", bg=PANEL, fg=MUTED,
         font=("Segoe UI", 8, "bold")).pack(anchor="w", padx=10, pady=(6, 3))
science_grid = tk.Frame(science_panel, bg=PANEL)
science_grid.pack(fill="both", expand=True, padx=6, pady=(0, 5))

# Safe expression evaluator. Only arithmetic, approved constants and functions are allowed.
def scientific_functions():
    def rad(x): return math.radians(x) if degree_mode else x
    def angle(x): return math.degrees(x) if degree_mode else x
    return {
        "sin": lambda x: math.sin(rad(x)), "cos": lambda x: math.cos(rad(x)),
        "tan": lambda x: math.tan(rad(x)), "asin": lambda x: angle(math.asin(x)),
        "acos": lambda x: angle(math.acos(x)), "atan": lambda x: angle(math.atan(x)),
        "sqrt": math.sqrt, "cbrt": lambda x: math.copysign(abs(x)**(1/3), x),
        "log": math.log10, "log2": math.log2, "ln": math.log,
        "factorial": math.factorial, "sinh": math.sinh, "cosh": math.cosh,
        "tanh": math.tanh, "asinh": math.asinh, "acosh": math.acosh,
        "atanh": math.atanh, "reciprocal": lambda x: 1/x,
        "exp": math.exp, "pow10": lambda x: 10**x, "pow2": lambda x: 2**x,
        "abs": abs
    }


def calculate_value(source, x_value=None):
    functions = scientific_functions()
    constants = {"pi": math.pi, "e": math.e}
    if x_value is not None:
        constants["x"] = x_value
    binary = {ast.Add: operator.add, ast.Sub: operator.sub,
              ast.Mult: operator.mul, ast.Div: operator.truediv,
              ast.Pow: operator.pow, ast.Mod: operator.mod}
    unary = {ast.UAdd: operator.pos, ast.USub: operator.neg}

    def visit(node):
        if isinstance(node, ast.Expression): return visit(node.body)
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value
        if isinstance(node, ast.Name) and node.id in constants:
            return constants[node.id]
        if isinstance(node, ast.BinOp) and type(node.op) in binary:
            return binary[type(node.op)](visit(node.left), visit(node.right))
        if isinstance(node, ast.UnaryOp) and type(node.op) in unary:
            return unary[type(node.op)](visit(node.operand))
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            name = node.func.id
            if name not in functions: raise ValueError("Function is not allowed")
            return functions[name](*(visit(arg) for arg in node.args))
        raise ValueError("Invalid expression")

    tree = ast.parse(source, mode="eval")
    result = visit(tree)
    if isinstance(result, complex) or not math.isfinite(result):
        raise ValueError("Result is outside the supported range")
    if isinstance(result, float):
        result = round(result, 10)
        if result.is_integer(): result = int(result)
    return result


def pretty_expression(value):
    return str(value).replace("**", "^*").replace("*", "×").replace("/", "÷").replace("^*", "^ ")


def update_display():
    display_var.set(pretty_expression(expression) if expression else "0")


def set_expression(value):
    global expression
    expression = str(value)
    update_display()


def calculate(event=None):
    global expression
    if not expression: return
    try:
        set_expression(calculate_value(expression))
    except Exception as err:
        set_expression("Error")


def press(value):
    global expression
    if expression == "Error": expression = ""
    # Prevent consecutive decimal points in the current number.
    if value == ".":
        current = expression.split("+")[-1].split("-")[-1].split("*")[-1].split("/")[-1]
        if "." in current: return
    expression += str(value)
    update_display()


def clear(): set_expression("")


def delete():
    global expression
    if expression == "Error": expression = ""
    else: expression = expression[:-1]
    update_display()


def current_value():
    if not expression or expression == "Error": raise ValueError("Enter a number first")
    return calculate_value(expression)


def apply_unary(function_name):
    try:
        value = current_value()
        result = scientific_functions()[function_name](value)
        set_expression(result)
    except Exception as err: show_error(err)


def apply_power(power):
    try: set_expression(current_value() ** power)
    except Exception as err: show_error(err)


def apply_percent():
    try: set_expression(current_value() / 100)
    except Exception as err: show_error(err)


def change_sign():
    try: set_expression(-current_value())
    except Exception as err:
        if expression: show_error(err)


def insert_constant(value):
    global expression
    if expression == "Error": expression = ""
    if expression and (expression[-1].isdigit() or expression.endswith(")") or expression.endswith("pi") or expression.endswith("e")):
        expression += "*"
    expression += value
    update_display()


def toggle_degree():
    global degree_mode
    degree_mode = not degree_mode
    mode_var.set("DEG" if degree_mode else "RAD")


def toggle_second():
    global second_mode
    second_mode = not second_mode
    second_button.config(text="2ND ON" if second_mode else "2ND")
    for label, button in science_buttons.items():
        if label in inverse_labels:
            button.config(text=inverse_labels[label] if second_mode else label)


def memory_action(action):
    global memory
    try:
        if action == "MC": memory = 0.0
        elif action == "MR":
            global expression
            if expression and (expression[-1].isdigit() or expression.endswith(")")):
                expression += "*"
            expression += str(memory)
            update_display()
        elif action == "M+": memory += current_value()
        elif action == "M-": memory -= current_value()
        memory_var.set(f"MEM: {memory:g}")
    except Exception as err: show_error(err)


inverse_labels = {"sin": "sin⁻¹", "cos": "cos⁻¹", "tan": "tan⁻¹",
                  "sinh": "sinh⁻¹", "cosh": "cosh⁻¹", "tanh": "tanh⁻¹"}
science_buttons = {}


def scientific_click(label):
    if label in ("sin", "cos", "tan", "sinh", "cosh", "tanh"):
        name = ("a" + label) if second_mode else label
        apply_unary(name)
    elif label == "√": apply_unary("sqrt")
    elif label == "∛": apply_unary("cbrt")
    elif label == "1/x": apply_unary("reciprocal")
    elif label == "ln": apply_unary("ln")
    elif label == "log": apply_unary("log")
    elif label == "log₂": apply_unary("log2")
    elif label == "x!": apply_unary("factorial")
    elif label == "eˣ": apply_unary("exp")
    elif label == "10ˣ": apply_unary("pow10")
    elif label == "2ˣ": apply_unary("pow2")
    elif label == "x²": apply_power(2)
    elif label == "x³": apply_power(3)
    elif label == "xʸ": press("**")
    elif label == "π": insert_constant("pi")
    elif label == "e": insert_constant("e")
    elif label == "Rand": set_expression(random.random())
    elif label == "DEG/RAD": toggle_degree()
    elif label in ("MC", "MR", "M+", "M-"): memory_action(label)
    elif label == "2ND": toggle_second()
    elif label == "(" or label == ")": press(label)


science_layout = [
    ["2ND", "x²", "x³", "xʸ"],
    ["√", "∛", "1/x", "x!"],
    ["sin", "cos", "tan", "ln"],
    ["sinh", "cosh", "tanh", "log"],
    ["eˣ", "10ˣ", "log₂", "π"],
    ["e", "Rand", "(", ")"],
    ["MC", "MR", "M+", "M-"],
    ["DEG/RAD", "", "", ""]
]
for r, row in enumerate(science_layout):
    science_grid.rowconfigure(r, weight=1)
    for c, label in enumerate(row):
        science_grid.columnconfigure(c, weight=1)
        if not label: continue
        btn = make_button(science_grid, label, lambda x=label: scientific_click(x),
                          PURPLE if label in ("2ND", "DEG/RAD") else KEY, font_size=9)
        btn.grid(row=r, column=c, sticky="nsew", padx=3, pady=3)
        science_buttons[label] = btn
second_button = science_buttons["2ND"]

# Standard keypad on right
keypad_title = tk.Label(keypad_panel, text="STANDARD KEYPAD", bg=PANEL, fg=MUTED,
                        font=("Segoe UI", 9, "bold"))
keypad_title.pack(anchor="w", padx=12, pady=(10, 5))
keypad = tk.Frame(keypad_panel, bg=PANEL)
keypad.pack(fill="both", expand=True, padx=7, pady=(0, 5))
keypad_rows = [
    ["(", ")", "e", "×"],
    ["7", "8", "9", "−"],
    ["4", "5", "6", "+"],
    ["1", "2", "3", "="],
    ["0", ".", "π", "÷"]
]


def keypad_click(value):
    if value == "=": calculate()
    elif value == "÷": press("/")
    elif value == "×": press("*")
    elif value == "−": press("-")
    elif value == "+": press("+")
    elif value == "π": insert_constant("pi")
    elif value == "e": insert_constant("e")
    else: press(value)

for r, row in enumerate(keypad_rows):
    keypad.rowconfigure(r, weight=1)
    for c, value in enumerate(row):
        keypad.columnconfigure(c, weight=1)
        if not value:
            continue
        color = ACCENT if value in ("÷", "×", "−", "+", "=") else KEY
        fg = "#111827" if color == ACCENT else WHITE
        btn = make_button(keypad, value, lambda x=value: keypad_click(x), color, fg, 13)
        btn.grid(row=r, column=c, sticky="nsew", padx=3, pady=3)

# Dedicated bottom action row
bottom = tk.Frame(scientific_tab, bg=BG)
bottom.pack(fill="x", padx=14, pady=(5, 7))
for i in range(4): bottom.columnconfigure(i, weight=1, uniform="actions")
for i, (label, command, color) in enumerate([
    ("AC", clear, RED), ("DEL", delete, KEY), ("%", apply_percent, KEY),
    ("±", change_sign, KEY)
]):
    make_button(bottom, label, command, color, WHITE, 11).grid(
        row=0, column=i, sticky="nsew", padx=4, pady=2)

# Keyboard input is captured ONLY when the scientific display has focus.
# Other Entry/Text fields throughout the app remain fully editable.
def keyboard_input(event):
    if notebook.select() != str(scientific_tab):
        return
    if root.focus_get() is not display:
        return

    key = event.char
    if key and (key.isalnum() or key in ".+-*/()%"):
        # Letters enable expressions such as sin(30), sqrt(25), log(100), pi and e.
        press(key)
    elif key == "^":
        press("**")
    elif event.keysym in ("Return", "KP_Enter"):
        calculate()
    elif event.keysym == "BackSpace":
        delete()
    elif event.keysym == "Escape":
        clear()
    elif event.keysym == "space":
        return "break"
    else:
        return "break"
    return "break"

root.bind("<KeyPress>", keyboard_input)

# ============================================================
# HEALTH CALCULATORS
# ============================================================
heading(health_tab, "Health & Fitness Calculators")
health_menu = ttk.Notebook(health_tab)
health_menu.pack(fill="both", expand=True, padx=12, pady=5)
bmi_tab, bmr_tab, bodyfat_tab = [tk.Frame(health_menu, bg=BG) for _ in range(3)]
health_menu.add(bmi_tab, text="BMI")
health_menu.add(bmr_tab, text="BMR & Calories")
health_menu.add(bodyfat_tab, text="Body Fat")

heading(bmi_tab, "BMI Calculator")
bmi_weight = make_entry(bmi_tab, "Weight (kg)")
bmi_height = make_entry(bmi_tab, "Height (cm)")
bmi_result = result_label(bmi_tab)
def calculate_bmi():
    try:
        w, h = number(bmi_weight), number(bmi_height) / 100
        if w <= 0 or h <= 0: raise ValueError("Weight and height must be positive")
        bmi = w / h**2
        category = "Underweight" if bmi < 18.5 else "Normal weight" if bmi < 25 else "Overweight" if bmi < 30 else "Obesity"
        bmi_result.config(text=f"BMI: {bmi:.2f}\nCategory: {category}")
    except Exception as err: show_error(err)
make_button(bmi_tab, "Calculate BMI", calculate_bmi, GREEN).pack(pady=10)

heading(bmr_tab, "BMR & Daily Calorie Estimate")
bmr_weight = make_entry(bmr_tab, "Weight (kg)")
bmr_height = make_entry(bmr_tab, "Height (cm)")
bmr_age = make_entry(bmr_tab, "Age (years)")
gender_var = tk.StringVar(value="Male")
activity_options = {"Sedentary": 1.2, "Light activity": 1.375, "Moderate activity": 1.55,
                    "Very active": 1.725, "Extra active": 1.9}
tk.Label(bmr_tab, text="Gender", bg=BG, fg=MUTED).pack()
ttk.Combobox(bmr_tab, textvariable=gender_var, values=["Male", "Female"], state="readonly").pack(pady=5)
tk.Label(bmr_tab, text="Activity Level", bg=BG, fg=MUTED).pack()
activity_box = ttk.Combobox(bmr_tab, values=list(activity_options), state="readonly")
activity_box.set("Sedentary")
activity_box.pack(pady=5)
bmr_result = result_label(bmr_tab)
def calculate_bmr():
    try:
        w, h, age = number(bmr_weight), number(bmr_height), number(bmr_age)
        if min(w, h, age) <= 0: raise ValueError("Enter positive values")
        bmr = 10*w + 6.25*h - 5*age + (5 if gender_var.get() == "Male" else -161)
        calories = bmr * activity_options[activity_box.get()]
        bmr_result.config(text=f"BMR: {bmr:.0f} kcal/day\nEstimated daily maintenance: {calories:.0f} kcal/day")
    except Exception as err: show_error(err)
make_button(bmr_tab, "Calculate BMR", calculate_bmr, GREEN).pack(pady=10)

heading(bodyfat_tab, "Body Fat Estimate")
fat_bmi = make_entry(bodyfat_tab, "BMI")
fat_age = make_entry(bodyfat_tab, "Age")
fat_gender = tk.StringVar(value="Male")
ttk.Combobox(bodyfat_tab, textvariable=fat_gender, values=["Male", "Female"], state="readonly").pack(pady=7)
fat_result = result_label(bodyfat_tab)
def calculate_bodyfat():
    try:
        bmi, age = number(fat_bmi), number(fat_age)
        if bmi <= 0 or age <= 0: raise ValueError("Enter positive values")
        sex = 1 if fat_gender.get() == "Male" else 0
        fat = 1.2*bmi + 0.23*age - 10.8*sex - 5.4
        fat_result.config(text=f"Estimated body fat: {fat:.2f}%\nScreening estimate only; not a body-composition measurement.")
    except Exception as err: show_error(err)
make_button(bodyfat_tab, "Estimate Body Fat", calculate_bodyfat, GREEN).pack(pady=10)

# ============================================================
# LIVE CURRENCY CONVERTER (Frankfurter API)
# ============================================================
heading(currency_tab, "Live Currency Converter")
currency_codes = ["INR", "USD", "EUR", "GBP", "AED", "AUD", "CAD", "JPY", "CNY", "SGD",
                  "CHF", "NZD", "SAR", "BDT", "PKR", "ZAR", "THB", "MYR", "HKD", "KRW"]
currency_amount = make_entry(currency_tab, "Amount", "1")
currency_from = tk.StringVar(value="USD")
currency_to = tk.StringVar(value="INR")
for label, variable in [("From Currency", currency_from), ("To Currency", currency_to)]:
    tk.Label(currency_tab, text=label, bg=BG, fg=MUTED).pack()
    ttk.Combobox(currency_tab, textvariable=variable, values=currency_codes, state="readonly").pack(pady=6)
currency_result = result_label(currency_tab)
currency_status = tk.Label(currency_tab, text="Live rates need an internet connection.", bg=BG, fg=MUTED)
currency_status.pack(pady=4)
def convert_currency():
    try:
        amount = number(currency_amount)
        if amount < 0: raise ValueError("Amount cannot be negative")
        source, target = currency_from.get(), currency_to.get()
        if source == target:
            currency_result.config(text=f"{amount:,.2f} {source} = {amount:,.2f} {target}")
            return
        currency_status.config(text="Fetching latest available reference rate...")
        root.update_idletasks()
        url = "https://api.frankfurter.app/latest?" + urllib.parse.urlencode({"from": source, "to": target})
        request = urllib.request.Request(url, headers={"User-Agent": "SmartCalculator/1.0"})
        with urllib.request.urlopen(request, timeout=12) as response:
            data = json.loads(response.read().decode("utf-8"))
        rate = data["rates"][target]
        currency_result.config(text=f"{amount:,.2f} {source} = {amount*rate:,.2f} {target}\n1 {source} = {rate:.6f} {target}\nRate date: {data['date']}")
        currency_status.config(text="Reference rate loaded successfully.")
    except Exception as err:
        currency_status.config(text="Could not retrieve the exchange rate.")
        show_error("Currency conversion failed. Check your internet connection and selected currencies.\n\n" + str(err))
make_button(currency_tab, "Convert Currency", convert_currency, GREEN).pack(pady=14)

# ============================================================
# UNIT CONVERTER
# ============================================================
heading(units_tab, "Measurement & Unit Converter")
unit_category = tk.StringVar(value="Length")
unit_amount = make_entry(units_tab, "Enter Value", "1")
unit_from, unit_to = tk.StringVar(), tk.StringVar()
unit_result = result_label(units_tab)
unit_data = {
    "Length": {"mm": .001, "cm": .01, "m": 1, "km": 1000, "inch": .0254, "feet": .3048, "yard": .9144, "mile": 1609.344},
    "Weight": {"mg": .000001, "g": .001, "kg": 1, "tonne": 1000, "pound": .45359237, "ounce": .0283495},
    "Volume": {"ml": .001, "litre": 1, "m³": 1000, "gallon (US)": 3.785411784, "cup (US)": .236588},
    "Area": {"sq mm": .000001, "sq cm": .0001, "sq m": 1, "sq km": 1000000, "sq feet": .09290304, "sq yard": .83612736, "acre": 4046.8564224, "hectare": 10000}
}
def update_units(event=None):
    category = unit_category.get()
    options = ["Celsius", "Fahrenheit", "Kelvin"] if category == "Temperature" else list(unit_data[category])
    unit_from_box["values"] = options
    unit_to_box["values"] = options
    unit_from.set(options[0]); unit_to.set(options[1] if len(options) > 1 else options[0])
tk.Label(units_tab, text="Measurement Type", bg=BG, fg=MUTED).pack()
unit_category_box = ttk.Combobox(units_tab, textvariable=unit_category,
    values=["Length", "Weight", "Volume", "Temperature", "Area"], state="readonly")
unit_category_box.pack(pady=7)
unit_category_box.bind("<<ComboboxSelected>>", update_units)
for label, variable in [("Convert From", unit_from), ("Convert To", unit_to)]:
    tk.Label(units_tab, text=label, bg=BG, fg=MUTED).pack()
    box = ttk.Combobox(units_tab, textvariable=variable, state="readonly")
    box.pack(pady=5)
    if label == "Convert From": unit_from_box = box
    else: unit_to_box = box
def temperature_convert(value, source, target):
    c = value if source == "Celsius" else (value-32)*5/9 if source == "Fahrenheit" else value-273.15
    return c if target == "Celsius" else c*9/5+32 if target == "Fahrenheit" else c+273.15
def convert_units():
    try:
        value, source, target, category = number(unit_amount), unit_from.get(), unit_to.get(), unit_category.get()
        result = temperature_convert(value, source, target) if category == "Temperature" else value*unit_data[category][source]/unit_data[category][target]
        unit_result.config(text=f"{value:g} {source} = {result:.8g} {target}")
    except Exception as err: show_error(err)
make_button(units_tab, "Convert Measurement", convert_units, GREEN).pack(pady=13)
update_units()

# ============================================================
# FINANCIAL CALCULATORS
# ============================================================
heading(finance_tab, "Financial Calculators")
finance_menu = ttk.Notebook(finance_tab)
finance_menu.pack(fill="both", expand=True, padx=12, pady=5)
fin_tabs = {}
for key, title in [("percent", "Percentage"), ("gst", "GST"), ("discount", "Discount"),
                   ("emi", "EMI"), ("interest", "Interest")]:
    fin_tabs[key] = tk.Frame(finance_menu, bg=BG)
    finance_menu.add(fin_tabs[key], text=title)

# Percentage
p_tab = fin_tabs["percent"]; heading(p_tab, "Percentage Calculator")
percent_value = make_entry(p_tab, "Percentage (%)"); percent_total = make_entry(p_tab, "Total Value")
percent_result = result_label(p_tab)
def calculate_percentage():
    try:
        p, total = number(percent_value), number(percent_total)
        percent_result.config(text=f"{p:g}% of {total:g} = {p*total/100:.2f}")
    except Exception as err: show_error(err)
make_button(p_tab, "Calculate Percentage", calculate_percentage, GREEN).pack(pady=10)

# GST
g_tab = fin_tabs["gst"]; heading(g_tab, "GST Calculator")
gst_amount = make_entry(g_tab, "Amount (₹)"); gst_rate = make_entry(g_tab, "GST Rate (%)", "18")
gst_type = tk.StringVar(value="Add GST")
ttk.Combobox(g_tab, textvariable=gst_type, values=["Add GST", "Remove GST"], state="readonly").pack(pady=7)
gst_result = result_label(g_tab)
def calculate_gst():
    try:
        amount, rate = number(gst_amount), number(gst_rate)
        if amount < 0 or rate < 0: raise ValueError("Values cannot be negative")
        if gst_type.get() == "Add GST": base, tax, total = amount, amount*rate/100, amount*(1+rate/100)
        else:
            if rate == -100: raise ValueError("Invalid GST rate")
            base = amount/(1+rate/100); tax = amount-base; total = amount
        gst_result.config(text=f"Base Amount: ₹{base:,.2f}\nGST Amount: ₹{tax:,.2f}\nTotal Amount: ₹{total:,.2f}")
    except Exception as err: show_error(err)
make_button(g_tab, "Calculate GST", calculate_gst, GREEN).pack(pady=10)

# Discount
d_tab = fin_tabs["discount"]; heading(d_tab, "Discount Calculator")
original_price = make_entry(d_tab, "Original Price (₹)"); discount_rate = make_entry(d_tab, "Discount (%)")
discount_result = result_label(d_tab)
def calculate_discount():
    try:
        price, rate = number(original_price), number(discount_rate)
        if price < 0 or not 0 <= rate <= 100: raise ValueError("Enter a valid price and discount from 0 to 100")
        discount = price*rate/100
        discount_result.config(text=f"Original Price: ₹{price:,.2f}\nDiscount: ₹{discount:,.2f}\nFinal Price: ₹{price-discount:,.2f}")
    except Exception as err: show_error(err)
make_button(d_tab, "Calculate Discount", calculate_discount, GREEN).pack(pady=10)

# EMI
e_tab = fin_tabs["emi"]; heading(e_tab, "Loan EMI Calculator")
loan_amount = make_entry(e_tab, "Loan Amount (₹)"); loan_interest = make_entry(e_tab, "Annual Interest Rate (%)"); loan_years = make_entry(e_tab, "Loan Duration (Years)")
emi_result = result_label(e_tab)
def calculate_emi():
    try:
        principal, annual, years = number(loan_amount), number(loan_interest), number(loan_years)
        if principal <= 0 or annual < 0 or years <= 0: raise ValueError("Enter valid loan details")
        months_float = years*12
        if not months_float.is_integer(): raise ValueError("Loan duration must result in a whole number of months")
        months = int(months_float); rate = annual/1200
        emi = principal/months if rate == 0 else principal*rate*(1+rate)**months/((1+rate)**months-1)
        total = emi*months
        emi_result.config(text=f"Monthly EMI: ₹{emi:,.2f}\nTotal Interest: ₹{total-principal:,.2f}\nTotal Payment: ₹{total:,.2f}")
    except Exception as err: show_error(err)
make_button(e_tab, "Calculate EMI", calculate_emi, GREEN).pack(pady=10)

# Simple / compound interest
i_tab = fin_tabs["interest"]; heading(i_tab, "Interest Calculator")
interest_principal = make_entry(i_tab, "Principal Amount (₹)"); interest_rate = make_entry(i_tab, "Annual Interest Rate (%)"); interest_years = make_entry(i_tab, "Time (Years)")
interest_type = tk.StringVar(value="Simple Interest")
ttk.Combobox(i_tab, textvariable=interest_type, values=["Simple Interest", "Compound Interest"], state="readonly").pack(pady=7)
interest_result = result_label(i_tab)
def calculate_interest():
    try:
        p, r, t = number(interest_principal), number(interest_rate), number(interest_years)
        if min(p, r, t) < 0: raise ValueError("Values cannot be negative")
        total = p*(1+r/100)**t if interest_type.get() == "Compound Interest" else p+p*r*t/100
        interest_result.config(text=f"Interest: ₹{total-p:,.2f}\nTotal Amount: ₹{total:,.2f}")
    except Exception as err: show_error(err)
make_button(i_tab, "Calculate Interest", calculate_interest, GREEN).pack(pady=10)

# ============================================================
# AGE & DATE CALCULATORS
# ============================================================
heading(date_tab, "Age & Date Calculators")
date_menu = ttk.Notebook(date_tab)
date_menu.pack(fill="both", expand=True, padx=12, pady=5)
age_tab, difference_tab = tk.Frame(date_menu, bg=BG), tk.Frame(date_menu, bg=BG)
date_menu.add(age_tab, text="Age Calculator"); date_menu.add(difference_tab, text="Date Difference")
heading(age_tab, "Calculate Your Age")
dob_entry = make_entry(age_tab, "Date of Birth (YYYY-MM-DD)", "1995-09-16")
age_result = result_label(age_tab)
def calculate_age():
    try:
        dob = datetime.strptime(dob_entry.get().strip(), "%Y-%m-%d").date(); today = date.today()
        if dob > today: raise ValueError("Date of birth cannot be in the future")
        years = today.year-dob.year; months = today.month-dob.month; days = today.day-dob.day
        if days < 0:
            months -= 1
            previous_month = date(today.year-1, 12, 1) if today.month == 1 else date(today.year, today.month-1, 1)
            days += (date(today.year, today.month, 1)-previous_month).days
        if months < 0: years -= 1; months += 12
        age_result.config(text=f"Age: {years} Years, {months} Months, {days} Days\nTotal Days Lived: {(today-dob).days:,}")
    except Exception as err: show_error("Enter date in YYYY-MM-DD format.\n" + str(err))
make_button(age_tab, "Calculate Age", calculate_age, GREEN).pack(pady=10)

heading(difference_tab, "Date Difference Calculator")
start_date = make_entry(difference_tab, "Start Date (YYYY-MM-DD)")
end_date = make_entry(difference_tab, "End Date (YYYY-MM-DD)")
date_result = result_label(difference_tab)
def calculate_date_difference():
    try:
        start = datetime.strptime(start_date.get().strip(), "%Y-%m-%d").date()
        end = datetime.strptime(end_date.get().strip(), "%Y-%m-%d").date()
        days = abs((end-start).days)
        years, remainder = divmod(days, 365); months, days_left = divmod(remainder, 30)
        date_result.config(text=f"Total Difference: {abs((end-start).days):,} Days\nApproximate: {years} Years, {months} Months, {days_left} Days")
    except Exception as err: show_error("Enter both dates in YYYY-MM-DD format.\n" + str(err))
make_button(difference_tab, "Calculate Date Difference", calculate_date_difference, GREEN).pack(pady=10)


# ============================================================
# GRAPHING AND STATISTICS
# ============================================================
heading(graphstats_tab, "Graphing & Statistical Analysis")

graph_stats_menu = ttk.Notebook(graphstats_tab)
graph_stats_menu.pack(fill="both", expand=True, padx=12, pady=6)
graph_tab = tk.Frame(graph_stats_menu, bg=BG)
stats_tab = tk.Frame(graph_stats_menu, bg=BG)
graph_stats_menu.add(graph_tab, text="Function Graph")
graph_stats_menu.add(stats_tab, text="Statistics")

# Function graph: uses the same safe AST evaluator as the scientific calculator.
heading(graph_tab, "2D Function Plotter", size=16)
graph_controls = tk.Frame(graph_tab, bg=BG)
graph_controls.pack(fill="x", padx=22, pady=5)

tk.Label(graph_controls, text="Function y =", bg=BG, fg=MUTED,
         font=("Segoe UI", 10, "bold")).grid(row=0, column=0, padx=5, pady=5)
graph_expression = tk.Entry(graph_controls, bg=CARD, fg=WHITE,
                            insertbackground=WHITE, relief="flat",
                            font=("Segoe UI", 12), width=22)
graph_expression.insert(0, "sin(x)")
graph_expression.grid(row=0, column=1, padx=5, pady=5, ipady=6)

tk.Label(graph_controls, text="X min", bg=BG, fg=MUTED).grid(row=0, column=2, padx=4)
graph_xmin = tk.Entry(graph_controls, bg=CARD, fg=WHITE, insertbackground=WHITE,
                      relief="flat", width=8)
graph_xmin.insert(0, "-10")
graph_xmin.grid(row=0, column=3, padx=4, ipady=6)

tk.Label(graph_controls, text="X max", bg=BG, fg=MUTED).grid(row=0, column=4, padx=4)
graph_xmax = tk.Entry(graph_controls, bg=CARD, fg=WHITE, insertbackground=WHITE,
                      relief="flat", width=8)
graph_xmax.insert(0, "10")
graph_xmax.grid(row=0, column=5, padx=4, ipady=6)

graph_status = tk.Label(graph_tab, text="Examples: x**2, sin(x), cos(x), log(x)",
                        bg=BG, fg=MUTED, font=("Segoe UI", 9))
graph_status.pack(anchor="w", padx=24, pady=(0, 5))

graph_canvas = tk.Canvas(graph_tab, bg="#F8FAFC", highlightthickness=1,
                         highlightbackground="#334155", height=300)
graph_canvas.pack(fill="both", expand=True, padx=22, pady=8)

def draw_graph(event=None):
    graph_canvas.delete("all")
    width = max(graph_canvas.winfo_width(), 300)
    height = max(graph_canvas.winfo_height(), 220)
    try:
        expression_text = graph_expression.get().strip()
        xmin = float(graph_xmin.get())
        xmax = float(graph_xmax.get())
        if not expression_text:
            raise ValueError("Enter a function such as x**2 or sin(x)")
        if not math.isfinite(xmin) or not math.isfinite(xmax) or xmin >= xmax:
            raise ValueError("X min must be smaller than X max")

        samples = []
        # Graph trigonometric functions in radians, the usual graphing convention.
        previous_degree_mode = degree_mode
        try:
            globals()["degree_mode"] = False
            for i in range(601):
                x = xmin + (xmax - xmin) * i / 600
                try:
                    y = float(calculate_value(expression_text, x))
                    if math.isfinite(y) and abs(y) < 1e8:
                        samples.append((x, y))
                    else:
                        samples.append((x, None))
                except Exception:
                    samples.append((x, None))
        finally:
            globals()["degree_mode"] = previous_degree_mode

        valid_y = [y for _, y in samples if y is not None]
        if not valid_y:
            raise ValueError("This function has no plottable values in the selected range")
        ymin, ymax = min(valid_y), max(valid_y)
        if math.isclose(ymin, ymax):
            padding = max(1.0, abs(ymin) * 0.1)
            ymin -= padding
            ymax += padding
        else:
            padding = (ymax - ymin) * 0.08
            ymin -= padding
            ymax += padding

        left, right, top, bottom_margin = 55, width - 20, 18, height - 38
        plot_w, plot_h = right - left, bottom_margin - top
        def px(x): return left + (x - xmin) / (xmax - xmin) * plot_w
        def py(y): return bottom_margin - (y - ymin) / (ymax - ymin) * plot_h

        # Grid and axes.
        for i in range(6):
            gx = left + i * plot_w / 5
            gy = top + i * plot_h / 5
            graph_canvas.create_line(gx, top, gx, bottom_margin, fill="#E2E8F0")
            graph_canvas.create_line(left, gy, right, gy, fill="#E2E8F0")
            xv = xmin + i * (xmax - xmin) / 5
            yv = ymax - i * (ymax - ymin) / 5
            graph_canvas.create_text(gx, bottom_margin + 16, text=f"{xv:.2g}",
                                     fill="#475569", font=("Arial", 8))
            graph_canvas.create_text(left - 8, gy, text=f"{yv:.2g}",
                                     fill="#475569", anchor="e", font=("Arial", 8))

        if xmin <= 0 <= xmax:
            graph_canvas.create_line(px(0), top, px(0), bottom_margin,
                                     fill="#64748B", width=2)
        if ymin <= 0 <= ymax:
            graph_canvas.create_line(left, py(0), right, py(0),
                                     fill="#64748B", width=2)

        previous = None
        for x, y in samples:
            if y is None or y < ymin - 2*(ymax-ymin) or y > ymax + 2*(ymax-ymin):
                previous = None
                continue
            point = (px(x), py(y))
            if previous is not None:
                # Avoid drawing vertical asymptote jumps as long diagonal lines.
                if abs(point[1] - previous[1]) < plot_h * 0.7:
                    graph_canvas.create_line(*previous, *point, fill="#2563EB", width=2)
            previous = point

        graph_canvas.create_text(left, 7, text="y", fill="#0F172A", anchor="w")
        graph_canvas.create_text(right, bottom_margin + 27, text="x",
                                 fill="#0F172A", anchor="e")
        graph_status.config(text=f"Plotted y = {expression_text}   |   X range: {xmin:g} to {xmax:g}",
                            fg=GREEN)
    except Exception as err:
        graph_status.config(text=f"Graph error: {err}", fg=RED)

make_button(graph_controls, "Plot Graph", draw_graph, BLUE).grid(
    row=0, column=6, padx=8, pady=4)
graph_canvas.bind("<Configure>", draw_graph)
graph_tab.bind("<Visibility>", lambda event: draw_graph() if event.widget == graph_tab else None)

# Statistics: comma- or space-separated numeric dataset.
heading(stats_tab, "Descriptive Statistics", size=16)
stats_input = tk.Text(stats_tab, height=4, bg=CARD, fg=WHITE,
                      insertbackground=WHITE, relief="flat",
                      font=("Consolas", 11), wrap="word")
stats_input.pack(fill="x", padx=24, pady=8)
stats_input.insert("1.0", "10, 12, 15, 18, 20, 20, 25")
tk.Label(stats_tab, text="Enter numbers separated by commas or spaces.",
         bg=BG, fg=MUTED, font=("Segoe UI", 9)).pack(anchor="w", padx=24)
stats_result = tk.Label(stats_tab, text="Statistics will appear here",
                        bg=PANEL, fg=GREEN, justify="left", anchor="w",
                        font=("Consolas", 11), padx=16, pady=14)
stats_result.pack(fill="both", expand=True, padx=24, pady=12)

def calculate_statistics():
    try:
        raw = stats_input.get("1.0", "end").replace(",", " ").replace(";", " ")
        values = [float(item) for item in raw.split()]
        if not values:
            raise ValueError("Enter at least one number")
        if not all(math.isfinite(v) for v in values):
            raise ValueError("All values must be finite numbers")

        import statistics as st
        count = len(values)
        total = sum(values)
        mean_value = st.mean(values)
        median_value = st.median(values)
        modes = st.multimode(values)
        minimum, maximum = min(values), max(values)
        data_range = maximum - minimum
        variance_pop = st.pvariance(values)
        std_pop = st.pstdev(values)
        if count > 1:
            variance_sample = st.variance(values)
            std_sample = st.stdev(values)
            quartiles = st.quantiles(values, n=4, method="inclusive")
            q1, q3 = quartiles[0], quartiles[2]
            sample_text = f"Sample variance: {variance_sample:.6g}\\nSample std. dev.: {std_sample:.6g}\\n"
        else:
            q1 = q3 = values[0]
            sample_text = "Sample variance/std. dev.: need at least 2 values\\n"

        mode_text = ("No repeated value" if len(modes) == count
                     else ", ".join(f"{v:g}" for v in modes))
        stats_result.config(text=(
            f"Count: {count}                 Sum: {total:.6g}\\n"
            f"Mean: {mean_value:.6g}                 Median: {median_value:.6g}\\n"
            f"Mode(s): {mode_text}\\n"
            f"Minimum: {minimum:.6g}              Maximum: {maximum:.6g}\\n"
            f"Range: {data_range:.6g}\\n"
            f"Q1: {q1:.6g}                       Q3: {q3:.6g}\\n"
            f"Population variance: {variance_pop:.6g}\\n"
            f"Population std. dev.: {std_pop:.6g}\\n"
            f"{sample_text}"
        ))
    except Exception as err:
        show_error(err)

make_button(stats_tab, "Calculate Statistics", calculate_statistics, GREEN).pack(pady=8)


# Footer
footer = tk.Label(root, text="ALL-IN-ONE SMART CALCULATOR  •  PYTHON + TKINTER",
                  bg=BG, fg=MUTED, font=("Segoe UI", 8, "bold"))
footer.pack(pady=(0, 3))

root.mainloop()
