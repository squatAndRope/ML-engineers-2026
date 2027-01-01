"""Build the practice notebooks for Sessions 1-14, Session 16 and the extra materials.

Only decks whose <deck>.qmd is in the project root are built; the blocks of the old
Sessions 2-14 (moved to _archive/ in Dec 2026) stay here for reference.

For every session this writes
    notebooks/<deck>.ipynb                      exercises with empty cells
    notebooks/solutions/<deck>-solutions.ipynb  the same tasks with worked solutions

Run from the project root:  python3 scripts/make_notebooks.py
The tasks follow the practice slides of each deck; edit them here, not in the .ipynb files.
"""
from pathlib import Path

import nbformat
from nbformat.v4 import new_code_cell, new_markdown_cell, new_notebook

SITE = "https://squatandrope.github.io/ML-engineers-2026"
REPO = "squatAndRope/ML-engineers-2026"

DATA_SETUP = '''\
# Setup: run this cell first. It downloads course data into a local data/ folder (once).
from pathlib import Path
import urllib.request

BASE = "https://squatandrope.github.io/ML-engineers-2026/data/"

def get_data(name):
    """Download a course data file to data/<name> if it is not there yet; return the path."""
    path = Path("data") / name
    if not path.exists():
        path.parent.mkdir(exist_ok=True)
        urllib.request.urlretrieve(BASE + name, path)
    return path'''

PANDAS_SETUP = DATA_SETUP + '''

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(get_data("bracket.csv"))
df.shape'''

BRACKET_FUNCS = '''\
# Functions from earlier sessions
def bending_stress(F, t, L=150, b=40):
    """Max bending stress of a rectangular cantilever, MPa (F in N, lengths in mm)."""
    return 6 * F * L / (b * t ** 2)

def deflection(F, t, L=150, b=40, E=200_000):
    """Tip deflection of a rectangular cantilever, mm (F in N, lengths in mm, E in MPa)."""
    return 4 * F * L ** 3 / (E * b * t ** 3)'''

# Each session: (deck, title, cells). Cell kinds:
#   ("md", text)                      markdown in both notebooks
#   ("code", code)                    code in both notebooks
#   ("task", text, starter, solution) task text; starter code (exercises) / solution (solutions)
#   ("answer", text)                  markdown only in the solutions notebook
S = []

# --------------------------------------------------------------------------- Session 1
S.append(("session01-basics", "Python language basics", [
    ("md", "## Part 1 — the bracket in numbers\n\n"
           "A welded cantilever bracket: width $b = 40$ mm, length $L = 150$ mm, thickness $t = 12$ mm, "
           "tip load $F = 1500$ N, steel S355 (yield 355 MPa), $E = 200\\,000$ MPa.\n\n"
           "Bending stress: $\\sigma = \\dfrac{6FL}{b\\,t^2}$"),
    ("code", "F = 1500      # N\nL = 150       # mm\nb = 40        # mm\nt = 12        # mm\n"
             "E = 200_000   # MPa\n\nsigma_MPa = 6 * F * L / (b * t ** 2)\nprint(f\"sigma = {sigma_MPa:.1f} MPa\")"),
    ("task", "**1.** Compute the tip deflection $\\delta = \\dfrac{4FL^3}{E\\,b\\,t^3}$.\n\n"
             "**2.** Compute the safety factor `sf = 355 / sigma_MPa`.\n\n"
             "**3.** Print both with an f-string, deflection with 3 decimals.",
     "# your code here\n",
     "delta_mm = 4 * F * L ** 3 / (E * b * t ** 3)\nsf = 355 / sigma_MPa\n"
     "print(f\"deflection = {delta_mm:.3f} mm, safety factor = {sf:.2f}\")"),
    ("md", "## Part 2 — data types and what you can do with them\n\n"
           "The type of a value decides which operations work on it. Python counts positions **from 0**."),
    ("code", 'grade = "S355J2"                           # str: steel grade\n'
             'loads_N = [1200, 1500, 900, 2100, 1500]    # list: measured loads, N\n'
             'dims_mm = (40, 12, 150)                    # tuple: b, t, L in mm'),
    ("task", "**1. Slicing.** From `grade` take the yield strength `\"355\"` with a slice and turn it into an `int`. "
             "Then take the quality class `\"J2\"`. Check with `type()`.",
     "# your code here\n",
     'yield_MPa = int(grade[1:4])     # positions 1, 2, 3 — stop (4) not included\n'
     'quality = grade[4:]             # from 4 to the end\n'
     'print(yield_MPa, quality, type(yield_MPa), type(quality))'),
    ("task", "**2. Strings.** Someone typed the grade by hand as `\"  s355j2 \"`. "
             "Clean it with string methods so that it equals `grade`. Is `\"J2\"` in it?",
     'raw = "  s355j2 "\n\n# your code here\n',
     'raw = "  s355j2 "\n\nclean = raw.strip().upper()\nprint(clean, clean == grade, "J2" in clean)'),
    ("task", "**3. Lists.** Print the number of loads, the first and the last one, the largest, "
             "and the mean load rounded to 1 decimal (`sum` / `len`). Then a new measurement of 1800 N arrives: "
             "add it to the list and print the loads sorted from the largest.",
     "# your code here\n",
     'print(len(loads_N), loads_N[0], loads_N[-1], max(loads_N))\n'
     'mean_N = sum(loads_N) / len(loads_N)\nprint(round(mean_N, 1))\n\n'
     'loads_N.append(1800)\nprint(sorted(loads_N, reverse=True))'),
    ("task", "**4. `in` and booleans.** Was a load of 2100 N measured? Was 1000 N **not** measured? "
             "Is the largest load above 2000 N **and** the smallest above 500 N?",
     "# your code here\n",
     'print(2100 in loads_N, 1000 not in loads_N)\nprint(max(loads_N) > 2000 and min(loads_N) > 500)'),
    ("task", "**5. Tuples.** Unpack `dims_mm` into `b, t, L` in one line and compute the bending stress "
             "for the largest load. What happens if you try `dims_mm[1] = 15`? Write it in a text cell.",
     "# your code here\n",
     'b, t, L = dims_mm\nsigma_max_MPa = 6 * max(loads_N) * L / (b * t ** 2)\n'
     'print(f"sigma = {sigma_max_MPa:.1f} MPa")'),
    ("answer", "`dims_mm[1] = 15` stops with `TypeError: 'tuple' object does not support item assignment` — "
               "a tuple cannot be changed after it is created."),
    ("task", "**6. Two labels, one list.** Run the cell below. Before you run it, predict what `print(loads_N)` shows. "
             "Then fix the first line so that `loads_N` stays unchanged.",
     'loads_backup = loads_N\nloads_backup.append(0)\nprint(loads_N)\n',
     'loads_backup = loads_N             # NOT a copy: a second label\nloads_backup.append(0)\n'
     'print(loads_N)                     # the 0 is here too\n\n'
     'loads_N = [1200, 1500, 900, 2100, 1500, 1800]   # start again\n'
     'loads_backup = loads_N.copy()      # a real copy\nloads_backup.append(0)\n'
     'print(loads_N, loads_backup)'),
    ("md", "## Part 3 — values from a file\n\nValues read from files arrive as **text**."),
    ("task", "**1.** The thickness comes as `\"12\"` and the load as `\"1,5 kN\"`. "
             "Convert both to numbers in mm and N (hint: `.replace(\",\", \".\")`, then `* 1000`).",
     't_text = "12"\nload_text = "1,5 kN"\n\n# your code here\n',
     't_text = "12"\nload_text = "1,5 kN"\n\n'
     't = float(t_text)\nF = float(load_text.replace(" kN", "").replace(",", ".")) * 1000\n'
     'print(t, F, type(t), type(F))'),
    ("task", "**2.** Compute stress, deflection and safety factor; print them with units and sensible decimals.",
     "# your code here\n",
     "sigma_MPa = 6 * F * L / (b * t ** 2)\ndelta_mm = 4 * F * L ** 3 / (E * b * t ** 3)\nsf = 355 / sigma_MPa\n"
     "print(f\"stress {sigma_MPa:.1f} MPa | deflection {delta_mm:.3f} mm | SF {sf:.2f}\")"),
    ("task", "**3.** Write one boolean `acceptable` that is `True` only if SF ≥ 1.5 **and** deflection ≤ 1 mm.",
     "# your code here\n",
     "acceptable = sf >= 1.5 and delta_mm <= 1.0\nacceptable"),
    ("task", "**4.** Check that `sigma_MPa * b * t**2 / (6 * L)` gives back the load — "
             "use a tolerance, not `==`.",
     "# your code here\n",
     "F_back = sigma_MPa * b * t ** 2 / (6 * L)\nprint(F_back, F_back == F, abs(F_back - F) < 1e-9)"),
    ("task", "**5.** Which of the lines you wrote are **expressions**, which are **statements**? "
             "Write the answer in a text cell.",
     "", None),
    ("answer", "Assignments (`t = float(t_text)`, `sf = 355 / sigma_MPa`) are statements: they store a value. "
               "The right-hand sides (`float(t_text)`, `355 / sigma_MPa`), `sf >= 1.5` and "
               "`abs(F_back - F) < 1e-9` are expressions: they have a value. `print(...)` is used as a statement."),
]))

# --------------------------------------------------------------------------- Session 2
# Small steps: an example to run, then a task of 1-3 lines with the expected result.
S.append(("session02-control-functions", "Control flow and functions", [
    ("md", "**How this notebook works.** Each step has an **example** (just run it: Shift + Enter) "
           "and a **task** (write 1–3 lines in the empty cell). Under each task you see "
           "**✓ Expected** — compare your result with it. If you get an error, read the last line "
           "of the message: it usually says what is wrong."),

    # ---------------------------------------------------------------- Part 1: if
    ("md", "## Part 1 — `if`: decisions\n\n"
           "### Step 1. `if`\n\n"
           "The indented line runs **only** when the condition is `True`. "
           "Note the colon `:` and the 4 spaces."),
    ("code", 'sf = 1.2\n\nif sf < 1.5:\n    print("Safety factor too low")'),
    ("task", "**Task 1.** The thickness is `t = 6` (mm). If `t` is less than 8, print `\"too thin\"`.\n\n"
             "✓ Expected: `too thin`",
     "t = 6\n\n# your code here\n",
     't = 6\n\nif t < 8:\n    print("too thin")'),
    ("task", "**Task 1b.** Change `t = 6` to `t = 10` in your cell and run it again. What is printed? Why?",
     None, None),
    ("answer", "Nothing: `10 < 8` is `False`, so the indented `print` is skipped."),

    ("md", "### Step 2. `if` / `else`\n\n`else` catches every case that is not caught by `if`. "
           "Exactly one of the two blocks runs."),
    ("code", 'load_N = 2500\n\nif load_N > 2000:\n    print("high load")\nelse:\n    print("normal load")'),
    ("task", "**Task 2.** The stress is `stress_MPa = 280`. If it is greater than 355, print `\"yield exceeded\"`, "
             "otherwise print `\"below yield\"`.\n\n✓ Expected: `below yield`",
     "stress_MPa = 280\n\n# your code here\n",
     'stress_MPa = 280\n\nif stress_MPa > 355:\n    print("yield exceeded")\nelse:\n    print("below yield")'),

    ("md", "### Step 3. `if` / `elif` / `else`\n\nMore than two cases. Python checks from the top "
           "and runs **the first** branch that is true."),
    ("code", 'sf = 1.7\n\nif sf >= 2.0:\n    print("OK, with margin")\nelif sf >= 1.5:\n    print("OK")\n'
             'else:\n    print("too low")'),
    ("task", "**Task 3.** The deflection is `deflection_mm = 0.7`. Print:\n\n"
             "- `\"very stiff\"` if it is at most 0.5 mm,\n"
             "- `\"OK\"` if it is at most 1.0 mm,\n"
             "- `\"too flexible\"` otherwise.\n\n"
             "✓ Expected: `OK`. Then try `0.3` and `1.4`.",
     "deflection_mm = 0.7\n\n# your code here\n",
     'deflection_mm = 0.7\n\nif deflection_mm <= 0.5:\n    print("very stiff")\nelif deflection_mm <= 1.0:\n'
     '    print("OK")\nelse:\n    print("too flexible")'),

    ("md", "### Step 4. Two conditions: `and`, `or`\n\n`and`: both must be true. `or`: at least one."),
    ("code", 'sf = 1.6\ndeflection_mm = 1.4\n\nif sf >= 1.5 and deflection_mm <= 1.0:\n    print("accepted")\n'
             'else:\n    print("rejected")'),
    ("task", "**Task 4.** A plate is usable if its thickness `t` is **between 8 and 20 mm** (both included). "
             "With `t = 25`, print `\"usable\"` or `\"not usable\"`.\n\n"
             "✓ Expected: `not usable`. Then try `t = 12`.",
     "t = 25\n\n# your code here\n",
     't = 25\n\nif t >= 8 and t <= 20:\n    print("usable")\nelse:\n    print("not usable")'),

    ("md", "### Step 5. Fix the errors\n\nThe cell below has **three** mistakes. Run it, read the error, "
           "fix one mistake, run again — until it works."),
    ("task", "**Task 5.** Fix the code.\n\n✓ Expected: `OK`",
     'sf = 1.8\n\nif sf = 1.8\nprint("OK")\n',
     'sf = 1.8\n\nif sf == 1.8:        # == compares, : opens the block\n    print("OK")         # indented'),
    ("answer", "The three mistakes: `=` instead of `==`, the missing `:`, and the missing indentation."),

    # ---------------------------------------------------------------- Part 2: for
    ("md", "## Part 2 — `for`: repetition\n\n"
           "### Step 6. A loop over a list\n\n"
           "The indented block runs once **for each** item. `load` gets the next value each time."),
    ("code", "loads = [800, 1200, 1500, 2100]\n\nfor load in loads:\n    print(load)"),
    ("task", "**Task 6.** Print every thickness in the list, one per line.\n\n✓ Expected: `8`, `10`, `12`, `16`",
     "thicknesses = [8, 10, 12, 16]\n\n# your code here\n",
     "thicknesses = [8, 10, 12, 16]\n\nfor t in thicknesses:\n    print(t)"),

    ("md", "### Step 7. A calculation inside the loop"),
    ("code", 'loads = [800, 1200, 1500, 2100]\n\nfor load in loads:\n    load_kN = load / 1000\n'
             '    print(load, "N =", load_kN, "kN")'),
    ("task", "**Task 7.** The lengths are in mm. For each one, print it in metres (divide by 1000).\n\n"
             "✓ Expected: `150 mm = 0.15 m`, `200 mm = 0.2 m`, `250 mm = 0.25 m`",
     "lengths_mm = [150, 200, 250]\n\n# your code here\n",
     'lengths_mm = [150, 200, 250]\n\nfor L in lengths_mm:\n    print(L, "mm =", L / 1000, "m")'),

    ("md", "### Step 8. `for` + `if`: only some items\n\nTwo levels of indentation: "
           "`if` inside the loop, `print` inside the `if`."),
    ("code", 'loads = [800, 1200, 1500, 2100]\n\nfor load in loads:\n    if load > 1000:\n'
             '        print(load, "is above 1000 N")'),
    ("task", "**Task 8.** Print only the safety factors that are **below 1.5**.\n\n"
             "✓ Expected: `1.2` and `1.4`",
     "sfs = [2.1, 1.2, 1.8, 1.4, 1.6]\n\n# your code here\n",
     "sfs = [2.1, 1.2, 1.8, 1.4, 1.6]\n\nfor sf in sfs:\n    if sf < 1.5:\n        print(sf)"),

    ("md", "### Step 9. Counting\n\n1) start at 0, 2) add 1 inside the loop, 3) print **after** the loop "
           "(no indentation)."),
    ("code", "loads = [800, 1200, 1500, 2100]\n\ncount = 0\nfor load in loads:\n    if load > 1000:\n"
             "        count = count + 1\nprint(count)"),
    ("task", "**Task 9.** How many safety factors are **at least 1.5**?\n\n✓ Expected: `3`",
     "sfs = [2.1, 1.2, 1.8, 1.4, 1.6]\n\n# your code here\n",
     "sfs = [2.1, 1.2, 1.8, 1.4, 1.6]\n\ncount = 0\nfor sf in sfs:\n    if sf >= 1.5:\n        count = count + 1\n"
     "print(count)"),
    ("task", "**Task 9b.** The same pattern adds numbers up: start with `total = 0` and add each load. "
             "What is the sum of all loads?\n\n✓ Expected: `5600` (check: `sum(loads)` gives the same)",
     "loads = [800, 1200, 1500, 2100]\n\n# your code here\n",
     "loads = [800, 1200, 1500, 2100]\n\ntotal = 0\nfor load in loads:\n    total = total + load\nprint(total)"),

    ("md", "### Step 10. `range()`: numbers without typing a list\n\n`range(start, stop, step)` — "
           "the **stop** value is not included (like slicing)."),
    ("code", "for t in range(8, 13):\n    print(t)"),
    ("task", "**Task 10.** Print the loads from 500 N to 3000 N in steps of 500 N.\n\n"
             "✓ Expected: `500`, `1000`, `1500`, `2000`, `2500`, `3000`",
     "# your code here\n",
     "for load in range(500, 3001, 500):\n    print(load)"),

    ("md", "### Step 11. All together: stress for several thicknesses\n\n"
           "Bending stress of our bracket: $\\sigma = \\dfrac{6FL}{b\\,t^2}$ with $F = 1500$ N, "
           "$L = 150$ mm, $b = 40$ mm."),
    ("code", "for t in [8, 10, 12, 16]:\n    sigma = 6 * 1500 * 150 / (40 * t ** 2)\n"
             "    print(t, \"mm:\", round(sigma, 1), \"MPa\")"),
    ("task", "**Task 11.** Copy the loop and add an `if`: after the stress, print `\"OK\"` if the safety factor "
             "`355 / sigma` is at least 1.5, otherwise `\"FAIL\"`.\n\n"
             "✓ Expected: 8 and 10 mm `FAIL`, 12 and 16 mm `OK`",
     "# your code here\n",
     "for t in [8, 10, 12, 16]:\n    sigma = 6 * 1500 * 150 / (40 * t ** 2)\n    sf = 355 / sigma\n"
     "    if sf >= 1.5:\n        print(t, \"mm:\", round(sigma, 1), \"MPa OK\")\n    else:\n"
     "        print(t, \"mm:\", round(sigma, 1), \"MPa FAIL\")"),

    # ---------------------------------------------------------------- Part 3: functions
    ("md", "## Part 3 — functions\n\n"
           "### Step 12. Your first function\n\n"
           "`def` defines it (nothing is computed yet). Calling `to_kN(1500)` runs it. "
           "`return` gives the result back."),
    ("code", "def to_kN(load_N):\n    return load_N / 1000\n\nprint(to_kN(1500))\nprint(to_kN(2100))"),
    ("task", "**Task 12.** Write `to_mm(length_cm)` that converts centimetres to millimetres "
             "(multiply by 10). Check it with `to_mm(1.2)`.\n\n✓ Expected: `12.0`",
     "# your code here\n",
     "def to_mm(length_cm):\n    return length_cm * 10\n\nprint(to_mm(1.2))"),

    ("md", "### Step 13. Two parameters\n\nThe values go in the same order as the parameters."),
    ("code", "def area(b, t):\n    return b * t\n\nprint(area(40, 12))"),
    ("task", "**Task 13.** Write `safety_factor(stress_MPa, yield_MPa)` that returns `yield_MPa / stress_MPa`. "
             "Check it with a stress of 234.4 MPa and S355.\n\n✓ Expected: about `1.51` "
             "(use `round(..., 2)`)",
     "# your code here\n",
     "def safety_factor(stress_MPa, yield_MPa):\n    return yield_MPa / stress_MPa\n\n"
     "print(round(safety_factor(234.4, 355), 2))"),

    ("md", "### Step 14. A default value\n\n`yield_MPa=355` is used when you do not give the value."),
    ("code", "def safety_factor(stress_MPa, yield_MPa=355):\n    return yield_MPa / stress_MPa\n\n"
             "print(safety_factor(200))         # S355\nprint(safety_factor(200, 235))    # S235"),
    ("task", "**Task 14.** Write `to_kN(load_N, digits=1)` that returns the load in kN rounded to `digits` "
             "decimals. Call it as `to_kN(1234)` and `to_kN(1234, 3)`.\n\n✓ Expected: `1.2` and `1.234`",
     "# your code here\n",
     "def to_kN(load_N, digits=1):\n    return round(load_N / 1000, digits)\n\nprint(to_kN(1234))\nprint(to_kN(1234, 3))"),

    ("md", "### Step 15. `return` or `print`?\n\nA function that only prints gives **nothing** back "
           "(`None`). Run the cell and compare."),
    ("code", "def area_print(b, t):\n    print(b * t)\n\ndef area_return(b, t):\n    return b * t\n\n"
             "x = area_print(40, 12)\ny = area_return(40, 12)\nprint(\"x =\", x, \" y =\", y)"),
    ("task", "**Task 15.** Which one can you use in a calculation, e.g. `area_...(40, 12) * 2`? Try both.",
     "# your code here\n",
     "print(area_return(40, 12) * 2)     # 960\n# area_print(40, 12) * 2  -> TypeError: None * 2"),
    ("answer", "Only `area_return`. `area_print` prints 480, but gives back `None`, and `None * 2` is a `TypeError`."),

    ("md", "### Step 16. Our formula as a function"),
    ("code", 'def bending_stress(F, t, L=150, b=40):\n'
             '    """Bending stress of the bracket, MPa (F in N, lengths in mm)."""\n'
             '    return 6 * F * L / (b * t ** 2)\n\nprint(bending_stress(1500, 12))'),
    ("task", "**Task 16.** Use `bending_stress` for F = 2000 N and t = 10 mm. Then the same with a "
             "longer bracket, `L=200`.\n\n✓ Expected: `450.0` and `600.0`",
     "# your code here\n",
     "print(bending_stress(2000, 10))\nprint(bending_stress(2000, 10, L=200))"),

    ("md", "### Step 17. A function with `if` inside\n\nA function can have several `return`s; "
           "the first one reached ends the function."),
    ("code", 'def size_class(t):\n    if t < 10:\n        return "thin"\n    else:\n        return "thick"\n\n'
             'print(size_class(8), size_class(16))'),
    ("task", "**Task 17.** Write `verdict(sf)` that returns `\"OK\"` if `sf` is at least 1.5, "
             "otherwise `\"FAIL\"`.\n\n✓ Expected: `verdict(1.6)` → `OK`, `verdict(1.2)` → `FAIL`",
     "# your code here\n",
     'def verdict(sf):\n    if sf >= 1.5:\n        return "OK"\n    else:\n        return "FAIL"\n\n'
     'print(verdict(1.6), verdict(1.2))'),

    ("md", "### Step 18. Functions in a loop\n\nNow Task 11 is much shorter."),
    ("task", "**Task 18.** With `bending_stress`, `safety_factor` (Step 14) and `verdict`, loop over the "
             "thicknesses `[8, 10, 12, 16]` for F = 1500 N and print the thickness and the verdict.\n\n"
             "✓ Expected: `8 FAIL`, `10 FAIL`, `12 OK`, `16 OK`",
     "# your code here\n",
     "for t in [8, 10, 12, 16]:\n    sf = safety_factor(bending_stress(1500, t))\n    print(t, verdict(sf))"),

    # ---------------------------------------------------------------- Part 4: extra
    ("md", "## Part 4 — extra (optional)\n\nFor those who finished early. Tip deflection of the bracket: "
           "$\\delta = \\dfrac{4FL^3}{E\\,b\\,t^3}$, $E = 200\\,000$ MPa."),
    ("task", "**Extra 1.** Write `deflection(F, t, L=150, b=40, E=200_000)`.\n\n"
             "✓ Expected: `deflection(1500, 12)` → about `1.465`",
     "# your code here\n",
     'def deflection(F, t, L=150, b=40, E=200_000):\n'
     '    """Tip deflection of the bracket, mm (F in N, lengths in mm, E in MPa)."""\n'
     '    return 4 * F * L ** 3 / (E * b * t ** 3)\n\nprint(round(deflection(1500, 12), 3))'),
    ("task", "**Extra 2.** Write `is_acceptable(F, t)` that returns `True` only if the safety factor is at least 1.5 "
             "**and** the deflection is at most 2 mm.\n\n"
             "✓ Expected: `is_acceptable(1500, 12)` → `True`, `is_acceptable(3000, 8)` → `False`",
     "# your code here\n",
     "def is_acceptable(F, t):\n    sf = safety_factor(bending_stress(F, t))\n"
     "    return sf >= 1.5 and deflection(F, t) <= 2.0\n\nprint(is_acceptable(1500, 12), is_acceptable(3000, 8))"),
    ("task", "**Extra 3.** For F = 2000 N, loop over the thicknesses 8–20 mm (`range`) and print each "
             "thickness that is acceptable. Which is the smallest?\n\n✓ Expected: the first one printed is `14`",
     "# your code here\n",
     "for t in range(8, 21):\n    if is_acceptable(2000, t):\n        print(t)"),
]))

# --------------------------------------------------------------------------- Session 3
# Small steps, as in Session 2: an example to run, then a task of 1-3 lines with the expected result.
S.append(("session03-data-structures", "Lists and dictionaries", [
    ("md", "**How this notebook works.** Each step has an **example** (just run it: Shift + Enter) "
           "and a **task** (write 1–3 lines in the empty cell). Compare your result with **✓ Expected**.\n\n"
           "**Run the setup cell first** — it defines `bending_stress` from Session 2."),
    ("code", '# Setup: run this cell first\ndef bending_stress(F, t, L=150, b=40):\n'
             '    """Bending stress of the bracket, MPa (F in N, lengths in mm)."""\n'
             '    return 6 * F * L / (b * t ** 2)'),

    # ---------------------------------------------------------------- Part 1: lists
    ("md", "## Part 1 — lists\n\n### Step 1. Indexing and slicing (recap)\n\n"
           "Python counts from **0**; `[-1]` is the last item; in `[a:b]` the end `b` is not included."),
    ("code", "thicknesses = [8, 10, 12, 16, 20]\n\nprint(thicknesses[0], thicknesses[-1])\nprint(thicknesses[1:3])"),
    ("task", "**Task 1.** Print the first load, the last load, and the three loads in the middle.\n\n"
             "✓ Expected: `500 1500` and `[750, 1000, 1250]`",
     "loads = [500, 750, 1000, 1250, 1500]\n\n# your code here\n",
     "loads = [500, 750, 1000, 1250, 1500]\n\nprint(loads[0], loads[-1])\nprint(loads[1:4])"),

    ("md", "### Step 2. Functions on lists\n\n`len`, `sum`, `max`, `min` work on any list of numbers."),
    ("code", "loads = [500, 750, 1000, 1250, 1500]\n\nprint(len(loads), sum(loads), max(loads), min(loads))"),
    ("task", "**Task 2.** Compute the **mean** load: the sum divided by the number of loads.\n\n✓ Expected: `1000.0`",
     "# your code here\n",
     "print(sum(loads) / len(loads))"),

    ("md", "### Step 3. `sorted` and `in`\n\n`sorted()` gives a **new**, sorted list. "
           "`x in a_list` is `True` or `False`."),
    ("code", "print(sorted([3, 1, 2]))\nprint(sorted([3, 1, 2], reverse=True))\nprint(2 in [3, 1, 2])"),
    ("task", "**Task 3.** Print the safety factors sorted from the **largest**. Is `1.4` in the list?\n\n"
             "✓ Expected: `[2.1, 1.8, 1.6, 1.4, 1.2]` and `True`",
     "sfs = [2.1, 1.2, 1.8, 1.4, 1.6]\n\n# your code here\n",
     "sfs = [2.1, 1.2, 1.8, 1.4, 1.6]\n\nprint(sorted(sfs, reverse=True))\nprint(1.4 in sfs)"),

    ("md", "### Step 4. Adding to a list: `.append()`"),
    ("code", "loads = [500, 750]\nloads.append(1000)\nprint(loads)"),
    ("task", "**Task 4.** Start with an empty list `measured = []`. Add the measurements 1200 and 1350. "
             "Print the list and its length.\n\n✓ Expected: `[1200, 1350]` and `2`",
     "measured = []\n\n# your code here\n",
     "measured = []\nmeasured.append(1200)\nmeasured.append(1350)\nprint(measured)\nprint(len(measured))"),

    ("md", "### Step 5. Building a list in a loop\n\n1) start with `[]`, 2) `append` inside the loop, "
           "3) use the list **after** the loop."),
    ("code", "loads_N = [800, 1200, 1500]\n\nloads_kN = []\nfor F in loads_N:\n    loads_kN.append(F / 1000)\n"
             "print(loads_kN)"),
    ("task", "**Task 5.** For the thicknesses `[8, 10, 12, 16]` and F = 1500 N, build a list of stresses "
             "(use `bending_stress`, rounded to 1 decimal).\n\n"
             "✓ Expected: `[527.3, 337.5, 234.4, 131.8]`",
     "# your code here\n",
     "stresses = []\nfor t in [8, 10, 12, 16]:\n    stresses.append(round(bending_stress(1500, t), 1))\nprint(stresses)"),

    ("md", "### Step 6. Keeping only some items\n\n`append` inside an `if`."),
    ("code", "loads = [800, 1200, 1500, 2100]\n\nhigh = []\nfor F in loads:\n    if F > 1000:\n        high.append(F)\n"
             "print(high)"),
    ("task", "**Task 6.** Build a list of the thicknesses from `[8, 10, 12, 16]` that are OK for F = 1500 N "
             "(safety factor `355 / stress` at least 1.5).\n\n✓ Expected: `[12, 16]`",
     "# your code here\n",
     "ok = []\nfor t in [8, 10, 12, 16]:\n    if 355 / bending_stress(1500, t) >= 1.5:\n        ok.append(t)\nprint(ok)"),

    # ---------------------------------------------------------------- Part 2: dictionaries
    ("md", "## Part 2 — dictionaries\n\n### Step 7. A dictionary: values by name\n\n"
           "`{key: value, ...}`. You read a value with its **key** in square brackets."),
    ("code", 'bracket = {"t_mm": 12, "F_N": 1500, "L_mm": 150}\n\nprint(bracket["t_mm"])'),
    ("task", "**Task 7.** Print the load from `bracket`. Then compute the stress with `bending_stress`, "
             "taking the load and the thickness from the dictionary.\n\n✓ Expected: `1500` and `234.375`",
     "# your code here\n",
     'print(bracket["F_N"])\nprint(bending_stress(bracket["F_N"], bracket["t_mm"]))'),

    ("md", "### Step 8. Adding and changing\n\n`d[\"new key\"] = value` adds; `d[\"existing key\"] = value` changes."),
    ("code", 'material = {"grade": "S355"}\nmaterial["yield_MPa"] = 355\nprint(material)'),
    ("task", "**Task 8.** Add the width `\"b_mm\": 40` to `bracket` and change the load to 2000 N. Print `bracket`.\n\n"
             "✓ Expected: `{'t_mm': 12, 'F_N': 2000, 'L_mm': 150, 'b_mm': 40}`",
     "# your code here\n",
     'bracket["b_mm"] = 40\nbracket["F_N"] = 2000\nprint(bracket)'),

    ("md", "### Step 9. A lookup table\n\nA dictionary as a small table: steel grade → yield strength."),
    ("code", 'yield_MPa = {"S235": 235, "S275": 275, "S355": 355}\n\nprint(yield_MPa["S355"])'),
    ("task", "**Task 9.** With `grade = \"S275\"`, print its yield strength, and the safety factor for a stress "
             "of 150 MPa, rounded to 2 decimals.\n\n✓ Expected: `275` and `1.83`",
     'grade = "S275"\n\n# your code here\n',
     'grade = "S275"\n\nprint(yield_MPa[grade])\nprint(round(yield_MPa[grade] / 150, 2))'),

    ("md", "### Step 10. A missing key\n\nA key that does not exist gives a `KeyError`. "
           "Remove the `#` in the cell below, run it and read the last line of the error. Then put the `#` back."),
    ("code", '# yield_MPa["S460"]'),
    ("task", "**Task 10.** Check with `in` whether `\"S460\"` is in `yield_MPa`. Then add it with the value 460 "
             "and print how many grades there are.\n\n✓ Expected: `False`, then `4`",
     "# your code here\n",
     'print("S460" in yield_MPa)\nyield_MPa["S460"] = 460\nprint(len(yield_MPa))'),

    ("md", "### Step 11. A loop over a dictionary\n\n`.items()` gives the key **and** the value."),
    ("code", 'yield_MPa = {"S235": 235, "S275": 275, "S355": 355}\n\nfor grade, fy in yield_MPa.items():\n'
             '    print(grade, fy)'),
    ("task", "**Task 11.** The stress is 180 MPa. For each grade, print the grade, the safety factor "
             "(rounded to 2 decimals) and `\"OK\"` or `\"FAIL\"` (OK = at least 1.5).\n\n"
             "✓ Expected: `S235 1.31 FAIL`, `S275 1.53 OK`, `S355 1.97 OK`",
     "# your code here\n",
     'for grade, fy in yield_MPa.items():\n    sf = fy / 180\n    if sf >= 1.5:\n'
     '        print(grade, round(sf, 2), "OK")\n    else:\n        print(grade, round(sf, 2), "FAIL")'),

    # ---------------------------------------------------------------- Part 3: list of dicts
    ("md", "## Part 3 — a table of runs\n\nA list of dictionaries is a table: each dictionary is one **row**, "
           "the keys are the **columns**.\n\n### Step 12. One row, one value"),
    ("code", 'runs = [\n    {"run": "R1", "t_mm": 10, "F_N": 1000},\n    {"run": "R2", "t_mm": 12, "F_N": 1500},\n'
             '    {"run": "R3", "t_mm": 12, "F_N": 2500},\n    {"run": "R4", "t_mm": 16, "F_N": 3000},\n]\n\n'
             'print(runs[0])\nprint(runs[0]["t_mm"])'),
    ("task", "**Task 12.** Print the load of the **last** run.\n\n✓ Expected: `3000`",
     "# your code here\n",
     'print(runs[-1]["F_N"])'),

    ("md", "### Step 13. A loop over the rows\n\n`run` is one dictionary at a time."),
    ("code", 'for run in runs:\n    print(run["run"], run["t_mm"])'),
    ("task", "**Task 13.** For each run, print its name and the load in kN.\n\n"
             "✓ Expected: `R1 1.0`, `R2 1.5`, `R3 2.5`, `R4 3.0`",
     "# your code here\n",
     'for run in runs:\n    print(run["run"], run["F_N"] / 1000)'),

    ("md", "### Step 14. A new column\n\nAdd a key to every row inside the loop."),
    ("code", 'for run in runs:\n    run["stress_MPa"] = round(bending_stress(run["F_N"], run["t_mm"]), 1)\n\nprint(runs[0])'),
    ("task", "**Task 14.** Add a column `\"sf\"` to every run: `355 / stress`, rounded to 2 decimals. "
             "Then print the name and the safety factor of each run.\n\n"
             "✓ Expected: `R1 1.58`, `R2 1.51`, `R3 0.91`, `R4 1.35`",
     "# your code here\n",
     'for run in runs:\n    run["sf"] = round(355 / run["stress_MPa"], 2)\n\nfor run in runs:\n    print(run["run"], run["sf"])'),

    ("md", "### Step 15. Filtering rows"),
    ("task", "**Task 15.** Build a list of the **names** of the runs with a safety factor below 1.5.\n\n"
             "✓ Expected: `['R3', 'R4']`",
     "# your code here\n",
     'weak = []\nfor run in runs:\n    if run["sf"] < 1.5:\n        weak.append(run["run"])\nprint(weak)'),

    ("md", "### Step 16. A statistic over a column"),
    ("task", "**Task 16.** Compute the mean stress of all runs, rounded to 1 decimal. "
             "Hint: first build a list of the stresses, then `sum` / `len`.\n\n✓ Expected: `278.4`",
     "# your code here\n",
     'stresses = []\nfor run in runs:\n    stresses.append(run["stress_MPa"])\nprint(round(sum(stresses) / len(stresses), 1))'),

    ("md", "### Step 17. Coming soon: pandas\n\nJust run it. pandas shows the same list of dictionaries as a "
           "**table**. Steps 13–16 become one line each — from Session 6."),
    ("code", 'import pandas as pd\n\ntable = pd.DataFrame(runs)\ntable'),
    ("code", 'table["stress_MPa"].mean()'),

    # ---------------------------------------------------------------- Part 4: extra
    ("md", "## Part 4 — extra (optional)"),
    ("task", "**Extra 1.** For each run, print its name and a list of the steel grades from `yield_MPa` that "
             "give a safety factor of at least 1.5.\n\n"
             "✓ Expected: `R1 ['S355']`, `R2 ['S355']`, `R3 []`, `R4 []`",
     "# your code here\n",
     'for run in runs:\n    good = []\n    for grade, fy in yield_MPa.items():\n'
     '        if fy / run["stress_MPa"] >= 1.5:\n            good.append(grade)\n    print(run["run"], good)'),
    ("task", "**Extra 2.** A short way to build a list: `[expression for item in a_list]` "
             "(a *list comprehension*). Build the list of all thicknesses this way.\n\n"
             "✓ Expected: `[10, 12, 12, 16]`",
     "# your code here\n",
     'print([run["t_mm"] for run in runs])'),
    ("task", "**Extra 3.** Make a dictionary that maps each run name to its stress, e.g. "
             "`{'R1': 225.0, ...}`. Then print the stress of R3 from it.\n\n✓ Expected: `390.6`",
     "# your code here\n",
     'stress_by_run = {}\nfor run in runs:\n    stress_by_run[run["run"]] = run["stress_MPa"]\nprint(stress_by_run["R3"])'),
]))

# --------------------------------------------------------------------------- Session 4
# Practice, no new topics: fix broken cells, f-strings, import math, a report built step by step.
S.append(("session04-working-with-code", "Practice and reading errors", [
    ("md", "**How this notebook works.** Part 1: every cell has **one** mistake — run it, read the **last line** "
           "of the error, fix it, run again. Parts 2–4: an example to run, then a task of 1–3 lines. "
           "Compare your result with **✓ Expected**."),

    # ---------------------------------------------------------------- Part 1: errors
    ("md", "## Part 1 — fix the code\n\n### Step 1. `SyntaxError`\n\nPython cannot read the code. "
           "Look just before the `^`."),
    ("task", "**Task 1.** Fix the cell.\n\n✓ Expected: `too low`",
     'sf = 1.2\nif sf < 1.5\n    print("too low")\n',
     'sf = 1.2\nif sf < 1.5:                  # the colon was missing\n    print("too low")'),

    ("md", "### Step 2. `IndentationError`"),
    ("task", "**Task 2.** Fix the cell.\n\n✓ Expected: `8`, `10`, `12`",
     "for t in [8, 10, 12]:\nprint(t)\n",
     "for t in [8, 10, 12]:\n    print(t)                  # the block must be indented"),

    ("md", "### Step 3. `NameError`: a typo"),
    ("task", "**Task 3.** Fix the cell.\n\n✓ Expected: `1.5145...`",
     "stress_MPa = 234.4\nsf = 355 / stres_MPa\nprint(sf)\n",
     "stress_MPa = 234.4\nsf = 355 / stress_MPa          # stres → stress\nprint(sf)"),

    ("md", "### Step 4. `NameError`: the order of the lines\n\nPython runs the lines from top to bottom. "
           "A name exists only **after** the line that creates it. (In Colab the same happens when "
           "a cell above was not run.)"),
    ("task", "**Task 4.** Fix the cell.\n\n✓ Expected: `480`",
     "print(area_mm2)\narea_mm2 = 40 * 12\n",
     "area_mm2 = 40 * 12\nprint(area_mm2)                # first create, then use"),

    ("md", "### Step 5. `TypeError`: text + number"),
    ("task", "**Task 5.** Fix the cell (use an f-string).\n\n✓ Expected: `Thickness: 12 mm`",
     't = 12\nprint("Thickness: " + t + " mm")\n',
     't = 12\nprint(f"Thickness: {t} mm")'),

    ("md", "### Step 6. No error, but a wrong result\n\nThe most dangerous case: Python is happy, the number is wrong."),
    ("task", "**Task 6.** The thickness was read from a file as text. Doubling it should give 24. Fix it.\n\n"
             "✓ Expected: `24`",
     't_text = "12"\nprint(t_text * 2)\n',
     't_text = "12"\nprint(int(t_text) * 2)          # "12" * 2 is "1212"'),

    ("md", "### Step 7. `ValueError`"),
    ("task", "**Task 7.** The load came from a spreadsheet with a decimal comma. Fix it.\n\n✓ Expected: `1.5`",
     'load_kN = float("1,5")\nprint(load_kN)\n',
     'load_kN = float("1,5".replace(",", "."))\nprint(load_kN)'),

    ("md", "### Step 8. `KeyError`"),
    ("task", "**Task 8.** Fix the cell.\n\n✓ Expected: `355`",
     'yield_MPa = {"S235": 235, "S355": 355}\nprint(yield_MPa["s355"])\n',
     'yield_MPa = {"S235": 235, "S355": 355}\nprint(yield_MPa["S355"])        # keys are case-sensitive'),

    ("md", "### Step 9. `IndexError`"),
    ("task", "**Task 9.** Print the **last** load. Fix the cell.\n\n✓ Expected: `1500`",
     "loads = [500, 750, 1000, 1250, 1500]\nprint(loads[5])\n",
     "loads = [500, 750, 1000, 1250, 1500]\nprint(loads[-1])               # positions 0..4; or loads[4]"),

    ("md", "### Step 10. Wrong result: brackets\n\n$\\sigma = \\dfrac{6FL}{b\\,t^2}$ with F = 1500 N, "
           "L = 150 mm, b = 40 mm, t = 12 mm should be **234.375** MPa."),
    ("task", "**Task 10.** The cell gives a wrong number. Fix it.\n\n✓ Expected: `234.375`",
     "F, L, b, t = 1500, 150, 40, 12\nsigma = 6 * F * L / b * t ** 2\nprint(sigma)\n",
     "F, L, b, t = 1500, 150, 40, 12\nsigma = 6 * F * L / (b * t ** 2)    # the whole denominator in brackets\nprint(sigma)"),

    # ---------------------------------------------------------------- Part 2: f-strings
    ("md", "## Part 2 — f-strings\n\n### Step 11. Decimals\n\n`{value:.1f}`: 1 decimal, `.2f`: 2, `.0f`: none."),
    ("code", 'sigma = 234.375\n\nprint(sigma)\nprint(f"stress = {sigma:.1f} MPa")\nprint(f"stress = {sigma:.0f} MPa")'),
    ("task", "**Task 11.** Print the safety factor `355 / sigma` with 2 decimals.\n\n✓ Expected: `SF = 1.51`",
     "# your code here\n",
     'print(f"SF = {355 / sigma:.2f}")'),

    ("md", "### Step 12. Several values in one line"),
    ("code", 't, F = 12, 1500\nprint(f"t = {t} mm, F = {F} N")'),
    ("task", "**Task 12.** Print one line with the thickness, the load **in kN** (1 decimal) and the stress "
             "(1 decimal).\n\n✓ Expected: `t = 12 mm, F = 1.5 kN, stress = 234.4 MPa`",
     "# your code here\n",
     'print(f"t = {t} mm, F = {F / 1000:.1f} kN, stress = {sigma:.1f} MPa")'),

    ("md", "### Step 13. f-strings in a loop"),
    ("task", "**Task 13.** For the thicknesses `[8, 10, 12, 16]` and F = 1500 N, print one line per thickness.\n\n"
             "✓ Expected: `t = 8 mm: 527.3 MPa`, `t = 10 mm: 337.5 MPa`, `t = 12 mm: 234.4 MPa`, "
             "`t = 16 mm: 131.8 MPa`",
     "# your code here\n",
     'for t in [8, 10, 12, 16]:\n    sigma = 6 * 1500 * 150 / (40 * t ** 2)\n    print(f"t = {t} mm: {sigma:.1f} MPa")'),

    ("md", "### Step 14. Percent\n\n`{value:.0%}` multiplies by 100 and adds `%`."),
    ("code", 'print(f"{0.25:.0%}")'),
    ("task", "**Task 14.** The stress is 234.4 MPa, the yield strength 355 MPa. Print how much of the yield "
             "strength is used, as a percent.\n\n✓ Expected: `utilisation: 66%`",
     "# your code here\n",
     'print(f"utilisation: {234.4 / 355:.0%}")'),

    # ---------------------------------------------------------------- Part 3: import math
    ("md", "## Part 3 — `import math`\n\n### Step 15. Using a module\n\nAfter `import math` type `math.` and "
           "press Tab: Colab shows everything inside."),
    ("code", "import math\n\nprint(math.sqrt(144))\nprint(math.pi)"),
    ("task", "**Task 15.** The cross-section area of a round bar is $A = \\pi d^2 / 4$. Print it for d = 20 mm "
             "with 1 decimal.\n\n✓ Expected: `A = 314.2 mm²`",
     "d = 20\n\n# your code here\n",
     'd = 20\n\nA = math.pi * d ** 2 / 4\nprint(f"A = {A:.1f} mm²")'),

    ("md", "### Step 16. Rounding up: `math.ceil`\n\n`round` rounds to the nearest; `math.ceil` always **up**. "
           "In design you round a needed thickness up."),
    ("code", "print(round(13.2), math.ceil(13.2))"),
    ("task", "**Task 16.** The calculation says 10.68 mm and 15.42 mm are needed. Which plate thicknesses "
             "(whole mm) do you choose?\n\n✓ Expected: `11` and `16`",
     "# your code here\n",
     "print(math.ceil(10.68), math.ceil(15.42))"),

    # ---------------------------------------------------------------- Part 4: report
    ("md", "## Part 4 — a bracket report, step by step\n\nFour bracket designs, S355, L = 150 mm, b = 40 mm. "
           "Run the cell, then build the report one step at a time."),
    ("code", 'def bending_stress(F, t, L=150, b=40):\n    """Bending stress of the bracket, MPa (F in N, lengths in mm)."""\n'
             '    return 6 * F * L / (b * t ** 2)\n\n'
             'designs = [\n    {"id": "B1", "t_mm": 10, "F_N": 1200},\n    {"id": "B2", "t_mm": 12, "F_N": 1500},\n'
             '    {"id": "B3", "t_mm": 14, "F_N": 2500},\n    {"id": "B4", "t_mm": 16, "F_N": 2000},\n]'),
    ("task", "**Step 17.** Write `safety_factor(stress_MPa, yield_MPa=355)`.\n\n"
             "✓ Expected: `safety_factor(177.5)` → `2.0`",
     "# your code here\n",
     "def safety_factor(stress_MPa, yield_MPa=355):\n    return yield_MPa / stress_MPa\n\nprint(safety_factor(177.5))"),
    ("task", "**Step 18.** Write `verdict(sf)` that returns `\"OK\"` if `sf >= 1.5`, otherwise `\"FAIL\"`.\n\n"
             "✓ Expected: `verdict(2.0)` → `OK`, `verdict(1.2)` → `FAIL`",
     "# your code here\n",
     'def verdict(sf):\n    if sf >= 1.5:\n        return "OK"\n    else:\n        return "FAIL"\n\nprint(verdict(2.0), verdict(1.2))'),
    ("task", "**Step 19.** In a loop over `designs`, add three keys to every design: `\"stress_MPa\"`, `\"sf\"` and "
             "`\"verdict\"`. Print `designs[0]`.\n\n"
             "✓ Expected: `{'id': 'B1', 't_mm': 10, 'F_N': 1200, 'stress_MPa': 270.0, 'sf': 1.3148..., 'verdict': 'FAIL'}`",
     "# your code here\n",
     'for d in designs:\n    d["stress_MPa"] = bending_stress(d["F_N"], d["t_mm"])\n'
     '    d["sf"] = safety_factor(d["stress_MPa"])\n    d["verdict"] = verdict(d["sf"])\n\nprint(designs[0])'),
    ("task", "**Step 20.** Print one report line per design with an f-string (stress 1 decimal, SF 2 decimals).\n\n"
             "✓ Expected:\n\n```\nB1: t = 10 mm, F = 1200 N, stress = 270.0 MPa, SF = 1.31 FAIL\n"
             "B2: t = 12 mm, F = 1500 N, stress = 234.4 MPa, SF = 1.51 OK\n"
             "B3: t = 14 mm, F = 2500 N, stress = 287.0 MPa, SF = 1.24 FAIL\n"
             "B4: t = 16 mm, F = 2000 N, stress = 175.8 MPa, SF = 2.02 OK\n```",
     "# your code here\n",
     'for d in designs:\n    print(f"{d[\'id\']}: t = {d[\'t_mm\']} mm, F = {d[\'F_N\']} N, '
     'stress = {d[\'stress_MPa\']:.1f} MPa, SF = {d[\'sf\']:.2f} {d[\'verdict\']}")'),
    ("md", "*Tip for Step 20:* inside an f-string with double quotes `f\"...\"`, write the keys with **single** "
           "quotes: `{d['id']}`."),
    ("task", "**Step 21.** Count the designs that are OK, and build a list of the ids that fail.\n\n"
             "✓ Expected: `2` and `['B1', 'B3']`",
     "# your code here\n",
     'n_ok = 0\nfailing = []\nfor d in designs:\n    if d["verdict"] == "OK":\n        n_ok = n_ok + 1\n'
     '    else:\n        failing.append(d["id"])\nprint(n_ok)\nprint(failing)'),
    ("task", "**Step 22.** Print a final line: how many designs passed out of how many.\n\n"
             "✓ Expected: `2 of 4 designs are OK`",
     "# your code here\n",
     'print(f"{n_ok} of {len(designs)} designs are OK")'),

    # ---------------------------------------------------------------- Part 5: extra
    ("md", "## Part 5 — extra (optional)\n\nWhich thickness does a failing bracket need? From the formula, "
           "the smallest thickness with SF = 1.5 is\n\n"
           "$$t_{min} = \\sqrt{\\dfrac{6 F L \\cdot 1.5}{b \\cdot 355}}$$"),
    ("task", "**Extra 1.** Write `t_min(F, L=150, b=40)` that returns this thickness (use `math.sqrt`).\n\n"
             "✓ Expected: `t_min(1200)` → about `10.68`",
     "# your code here\n",
     "def t_min(F, L=150, b=40):\n    return math.sqrt(6 * F * L * 1.5 / (b * 355))\n\nprint(round(t_min(1200), 2))"),
    ("task", "**Extra 2.** For every failing design, print the id and the plate thickness to choose "
             "(rounded **up** to whole mm).\n\n✓ Expected: `B1 needs 11 mm`, `B3 needs 16 mm`",
     "# your code here\n",
     'for d in designs:\n    if d["verdict"] == "FAIL":\n        print(f"{d[\'id\']} needs {math.ceil(t_min(d[\'F_N\']))} mm")'),
]))

# --------------------------------------------------------------------------- Session 5
# NumPy basics in small steps: an example to run, then a task of 1-3 lines with the expected result.
S.append(("session05-numpy", "NumPy: one calculation for many values", [
    ("md", "**How this notebook works.** Each step has an **example** (just run it: Shift + Enter) "
           "and a **task** (write 1–3 lines in the empty cell). Compare your result with **✓ Expected**.\n\n"
           "**Run the setup cell first.**"),
    ("code", '# Setup: run this cell first\nimport numpy as np\n\n'
             'def bending_stress(F, t, L=150, b=40):\n'
             '    """Bending stress of the bracket, MPa (F in N, lengths in mm)."""\n'
             '    return 6 * F * L / (b * t ** 2)'),

    # ---------------------------------------------------------------- Part 1: arrays
    ("md", "## Part 1 — arrays\n\n### Step 1. An array from a list\n\n"
           "Arithmetic on an array works on **every** item — no loop."),
    ("code", "loads = np.array([800, 1200, 1500, 2100])\n\nprint(loads)\nprint(loads / 1000)"),
    ("task", "**Task 1.** Make an array of the lengths 150, 200 and 250 mm and print them in metres.\n\n"
             "✓ Expected: `[0.15 0.2  0.25]`",
     "# your code here\n",
     "lengths_mm = np.array([150, 200, 250])\nprint(lengths_mm / 1000)"),

    ("md", "### Step 2. Multiplying every item"),
    ("code", "print(loads * 2)\nprint(loads + 100)"),
    ("task", "**Task 2.** Design loads are the measured loads times 1.35. Compute them for the loads "
             "1000, 1200 and 1500 N.\n\n✓ Expected: `[1350. 1620. 2025.]`",
     "# your code here\n",
     "measured = np.array([1000, 1200, 1500])\nprint(measured * 1.35)"),

    ("md", "### Step 3. A list is not an array\n\n`a_list * 2` repeats the list; `an_array * 2` doubles every number."),
    ("code", "print([12, 14] * 2)\nprint(np.array([12, 14]) * 2)"),
    ("task", "**Task 3.** Turn the list of thicknesses into an array and add a corrosion allowance of 2 mm "
             "to every thickness.\n\n✓ Expected: `[14 16 18]`",
     "thicknesses = [12, 14, 16]\n\n# your code here\n",
     "thicknesses = [12, 14, 16]\n\nt = np.array(thicknesses)\nprint(t + 2)"),

    ("md", "### Step 4. Our formula for many thicknesses\n\nThe same formula as before; `t` is now an array. "
           "`np.round(array, 1)` rounds every item."),
    ("code", "t = np.array([8, 10, 12, 16])\nsigma = 6 * 1500 * 150 / (40 * t ** 2)\nprint(np.round(sigma, 1))"),
    ("task", "**Task 4.** Compute the stresses for the same thicknesses with F = **2000** N, rounded to 1 decimal.\n\n"
             "✓ Expected: `[703.1 450.  312.5 175.8]`",
     "# your code here\n",
     "sigma_2000 = 6 * 2000 * 150 / (40 * t ** 2)\nprint(np.round(sigma_2000, 1))"),

    ("md", "### Step 5. One array from another"),
    ("task", "**Task 5.** Compute the safety factors `355 / stress` for the stresses of Task 4, "
             "rounded to 2 decimals.\n\n✓ Expected: `[0.5  0.79 1.14 2.02]`",
     "# your code here\n",
     "print(np.round(355 / sigma_2000, 2))"),

    ("md", "### Step 6. Functions work with arrays\n\nGive `bending_stress` an array, get an array back."),
    ("code", "print(bending_stress(1500, 12))\nprint(bending_stress(1500, np.array([10, 12, 16])))"),
    ("task", "**Task 6.** Now the **loads** are an array: 1000, 1500 and 2000 N, thickness 12 mm.\n\n"
             "✓ Expected: `[156.25  234.375 312.5  ]`",
     "# your code here\n",
     "print(bending_stress(np.array([1000, 1500, 2000]), 12))"),

    # ---------------------------------------------------------------- Part 2: values and statistics
    ("md", "## Part 2 — values and statistics\n\n### Step 7. `np.arange`\n\n"
           "Like `range(start, stop, step)`: the stop value is **not** included."),
    ("code", "print(np.arange(8, 17, 2))"),
    ("task", "**Task 7.** Make the thicknesses from 6 to 20 mm in steps of 2 mm (20 included).\n\n"
             "✓ Expected: `[ 6  8 10 12 14 16 18 20]`",
     "# your code here\n",
     "print(np.arange(6, 21, 2))"),

    ("md", "### Step 8. `np.linspace`\n\n`np.linspace(start, stop, number)`: N values, both ends included."),
    ("code", "print(np.linspace(8, 20, 5))"),
    ("task", "**Task 8.** Make 5 loads from 1000 to 3000 N.\n\n✓ Expected: `[1000. 1500. 2000. 2500. 3000.]`",
     "# your code here\n",
     "print(np.linspace(1000, 3000, 5))"),

    ("md", "### Step 9. Statistics\n\n`.min()`, `.max()`, `.mean()`, `.sum()` — one word each."),
    ("code", "loads = np.array([800, 1200, 1500, 2100])\nprint(loads.min(), loads.max(), loads.mean(), loads.sum())"),
    ("task", "**Task 9.** Five measured loads. Print the smallest, the largest and the mean.\n\n"
             "✓ Expected: `1185 1302 1229.0`",
     "measured = np.array([1210, 1185, 1250, 1198, 1302])\n\n# your code here\n",
     "measured = np.array([1210, 1185, 1250, 1198, 1302])\n\nprint(measured.min(), measured.max(), measured.mean())"),

    ("md", "### Step 10. Where is the largest value?\n\n`.argmax()` gives the **position** (from 0); "
           "indexing works as in a list."),
    ("code", "print(loads.argmax(), loads[loads.argmax()])"),
    ("task", "**Task 10.** At which position is the largest of the measured loads? Print the position and the value.\n\n"
             "✓ Expected: `4 1302`",
     "# your code here\n",
     "print(measured.argmax(), measured[measured.argmax()])"),

    ("md", "### Step 11. All together"),
    ("task", "**Task 11.** Make 7 thicknesses from 8 to 20 mm with `np.linspace`, compute the stresses for F = 1500 N "
             "with `bending_stress`, and print the largest and the smallest stress with 1 decimal.\n\n"
             "✓ Expected: `max 527.3 MPa, min 84.4 MPa`",
     "# your code here\n",
     't = np.linspace(8, 20, 7)\nsigma = bending_stress(1500, t)\nprint(f"max {sigma.max():.1f} MPa, min {sigma.min():.1f} MPa")'),

    # ---------------------------------------------------------------- Part 3: conditions
    ("md", "## Part 3 — conditions\n\n### Step 12. A condition on an array\n\n"
           "A comparison gives `True` / `False` for every item: a **mask**."),
    ("code", "loads = np.array([800, 1200, 1500, 2100])\nprint(loads > 1000)"),
    ("task", "**Task 12.** Which safety factors are below 1.5?\n\n"
             "✓ Expected: `[False  True False  True False]`",
     "sf = np.array([2.1, 1.2, 1.8, 1.4, 1.6])\n\n# your code here\n",
     "sf = np.array([2.1, 1.2, 1.8, 1.4, 1.6])\n\nprint(sf < 1.5)"),

    ("md", "### Step 13. Keeping only some items\n\n`array[mask]`: only the items where the mask is `True`."),
    ("code", "print(loads[loads > 1000])"),
    ("task", "**Task 13.** Print only the safety factors below 1.5.\n\n✓ Expected: `[1.2 1.4]`",
     "# your code here\n",
     "print(sf[sf < 1.5])"),

    ("md", "### Step 14. Counting\n\n`True` counts as 1, so `.sum()` of a mask counts the `True` items."),
    ("code", "print((loads > 1000).sum())"),
    ("task", "**Task 14.** How many safety factors are at least 1.5?\n\n✓ Expected: `3`",
     "# your code here\n",
     "print((sf >= 1.5).sum())"),

    ("md", "### Step 15. A mask from one array, items from another\n\nBoth arrays must have the same length."),
    ("code", "t = np.array([8, 10, 12, 14, 16])\nsf_t = 355 / bending_stress(1500, t)\nprint(np.round(sf_t, 2))"),
    ("task", "**Task 15.** Print the thicknesses whose safety factor `sf_t` is at least 1.5.\n\n"
             "✓ Expected: `[12 14 16]`",
     "# your code here\n",
     "print(t[sf_t >= 1.5])"),

    # ---------------------------------------------------------------- Part 4: load study
    ("md", "## Part 4 — a load study, step by step\n\nOur bracket, t = 12 mm, S355. "
           "Up to which load is it OK (SF ≥ 1.5)?"),
    ("task", "**Step 16.** Make the loads from 500 to 3000 N in steps of 250 N (3000 included). "
             "How many are there?\n\n✓ Expected: `11`",
     "# your code here\n",
     "loads = np.arange(500, 3001, 250)\nprint(len(loads))"),
    ("task", "**Step 17.** Compute the stresses and the safety factors for all loads. Print the safety factors "
             "rounded to 2 decimals.\n\n"
             "✓ Expected: `[4.54 3.03 2.27 1.82 1.51 1.3  1.14 1.01 0.91 0.83 0.76]`",
     "# your code here\n",
     "sigma = bending_stress(loads, 12)\nsf = 355 / sigma\nprint(np.round(sf, 2))"),
    ("task", "**Step 18.** How many loads are OK, and which?\n\n✓ Expected: `5` and `[ 500  750 1000 1250 1500]`",
     "# your code here\n",
     "ok = sf >= 1.5\nprint(ok.sum())\nprint(loads[ok])"),
    ("task", "**Step 19.** Print the largest load that is still OK, in a sentence.\n\n"
             "✓ Expected: `max load for t = 12 mm: 1500 N`",
     "# your code here\n",
     'print(f"max load for t = 12 mm: {loads[ok].max()} N")'),

    # ---------------------------------------------------------------- Part 5: extra
    ("md", "## Part 5 — extra (optional)"),
    ("task", "**Extra 1.** Repeat Steps 16–19 with a step of **10 N**. What is the largest load now?\n\n"
             "✓ Expected: `1510`",
     "# your code here\n",
     "loads_fine = np.arange(500, 3001, 10)\nsf_fine = 355 / bending_stress(loads_fine, 12)\n"
     "print(loads_fine[sf_fine >= 1.5].max())"),
    ("task", "**Extra 2.** Which share of the 11 loads from Step 16 is OK? Print it as a percent.\n\n"
             "Hint: `.mean()` of a mask is the share of `True` items.\n\n✓ Expected: `45% of the loads are OK`",
     "# your code here\n",
     'print(f"{ok.mean():.0%} of the loads are OK")'),
    ("task", "**Extra 3.** Two conditions on arrays: `&` means *and*; each condition in brackets. "
             "For F = 1500 N and the thicknesses 8–20 mm (`np.arange`), keep those with SF ≥ 1.5 **and** "
             "tip deflection ≤ 1 mm, where $\\delta = \\dfrac{4FL^3}{E\\,b\\,t^3}$, E = 200 000 MPa.\n\n"
             "✓ Expected: `[14 15 16 17 18 19 20]`",
     "# your code here\n",
     "t = np.arange(8, 21)\nsf_t = 355 / bending_stress(1500, t)\n"
     "delta = 4 * 1500 * 150 ** 3 / (200_000 * 40 * t ** 3)\nprint(t[(sf_t >= 1.5) & (delta <= 1.0)])"),
]))

# --------------------------------------------------------------------------- Extra: environment (outside the plan)
S.append(("extra-environment", "Your Python environment and reproducibility", [
    ("md", "## Part 1 — your environment\n\nDo the installation steps from the slides "
           "(Python 3.12 + setup script, or Google Colab). Then check what you have:"),
    ("code", "import sys, numpy, pandas, matplotlib\n"
             "print(\"Python\", sys.version.split()[0])\nprint(\"numpy\", numpy.__version__, \"| pandas\", pandas.__version__,\n"
             "      \"| matplotlib\", matplotlib.__version__)"),
    ("md", "## Part 2 — reproducibility"),
    ("code", DATA_SETUP),
    ("task", "**1.** Make the project structure: a `data/` folder (the setup cell does it), a `notebooks/` folder "
             "and a file `bracket.py` with your functions.",
     "# your code here\n",
     'Path("notebooks").mkdir(exist_ok=True)\nPath("bracket.py").write_text(\n'
     '    "def bending_stress(F, t, L=150, b=40):\\n"\n    "    return 6 * F * L / (b * t ** 2)\\n"\n)\n'
     'sorted(p.name for p in Path(".").iterdir() if not p.name.startswith("."))'),
    ("task", "**2.** Load `data/bracket.csv` with the `csv` module (Session 4) using a **relative** path; "
             "how many runs are there?",
     'path = get_data("bracket.csv")   # -> data/bracket.csv\n\n# your code here\n',
     'import csv\n\npath = get_data("bracket.csv")\nwith open(path, newline="") as f:\n'
     '    rows = list(csv.DictReader(f))\nprint(path, len(rows), "runs")'),
    ("task", "**3.** Draw 20 random loads between 500 and 3000 N with `np.random.default_rng(seed)` and compute "
             "the mean stress for $t = 12$ mm. Run the cell twice with and twice without a seed — compare.",
     "import numpy as np\nfrom bracket import bending_stress\n\n# your code here\n",
     "import numpy as np\nfrom bracket import bending_stress\n\n"
     "for seed in (None, None, 42, 42):\n    rng = np.random.default_rng(seed)\n"
     "    loads = rng.uniform(500, 3000, size=20)\n"
     "    print(f\"seed={seed}: mean stress {bending_stress(loads, 12).mean():.1f} MPa\")"),
    ("task", "**4.** Record the package versions: `pip freeze > requirements.txt` "
             "(in a notebook, start the line with `!`).",
     "# your code here\n",
     "!pip freeze > requirements.txt\nprint(open(\"requirements.txt\").read()[:300])"),
    ("md", "**5.** *Kernel → Restart Kernel and Run All Cells* (Colab: *Runtime → Restart and run all*). "
           "Fix whatever breaks.\n\n"
           "Checklist: ☐ `requirements.txt` ☐ seeds fixed ☐ relative paths ☐ restart-and-run-all works"),
]))

# --------------------------------------------------------------------------- Session 6
# pandas 1 in small steps: an example to run, then a task of 1-3 lines with the expected result.
URL_SETUP = ('# Setup: run this cell first\nimport pandas as pd\n\n'
             'url = "https://squatandrope.github.io/ML-engineers-2026/data/bracket.csv"')

S.append(("session06-pandas-table", "pandas: a first table", [
    ("md", "**How this notebook works.** Each step has an **example** (just run it: Shift + Enter) "
           "and a **task** (write 1–3 lines in the empty cell). Compare your result with **✓ Expected**.\n\n"
           "**Run the setup cell first.**"),
    ("code", URL_SETUP),

    # ---------------------------------------------------------------- Part 1: a small table
    ("md", "## Part 1 — a small table\n\n### Step 1. A table from a dictionary\n\n"
           "Key = column name, list = the values in that column."),
    ("code", 'df_small = pd.DataFrame({\n    "t_mm": [10, 12, 12, 16],\n    "F_N": [1000, 1500, 2500, 3000],\n})\ndf_small'),
    ("task", "**Task 1.** Make a table `steels` with the columns `\"grade\"` (S235, S355, S460) and "
             "`\"yield_MPa\"` (235, 355, 460). Show it.\n\n✓ Expected: a table with 3 rows and 2 columns",
     "# your code here\n",
     'steels = pd.DataFrame({\n    "grade": ["S235", "S355", "S460"],\n    "yield_MPa": [235, 355, 460],\n})\nsteels'),

    ("md", "### Step 2. One column\n\n`df[\"name\"]` gives one column. The name must be written exactly."),
    ("code", 'df_small["F_N"]'),
    ("task", "**Task 2.** Show the column `yield_MPa` of `steels`.\n\n✓ Expected: `235`, `355`, `460`",
     "# your code here\n",
     'steels["yield_MPa"]'),

    ("md", "### Step 3. Statistics of a column"),
    ("code", 'print(df_small["F_N"].mean(), df_small["F_N"].max())'),
    ("task", "**Task 3.** What is the mean yield strength of the three steels?\n\n✓ Expected: `350.0`",
     "# your code here\n",
     'print(steels["yield_MPa"].mean())'),

    ("md", "### Step 4. Calculations with a column\n\nLike a NumPy array: every value at once."),
    ("code", 'df_small["F_N"] / 1000'),
    ("task", "**Task 4.** The allowable stress is the yield strength divided by 1.5. Compute it for the three "
             "steels, rounded to 1 decimal (`.round(1)`).\n\n✓ Expected: `156.7`, `236.7`, `306.7`",
     "# your code here\n",
     '(steels["yield_MPa"] / 1.5).round(1)'),

    ("md", "### Step 5. A table from a list of dictionaries (Session 3)\n\nOne dictionary = one row."),
    ("task", "**Task 5.** Make a table from the list below and print its `.shape` (rows, columns).\n\n"
             "✓ Expected: `(3, 3)`",
     'designs = [\n    {"id": "B1", "t_mm": 10, "F_N": 1200},\n    {"id": "B2", "t_mm": 12, "F_N": 1500},\n'
     '    {"id": "B3", "t_mm": 14, "F_N": 2500},\n]\n\n# your code here\n',
     'designs = [\n    {"id": "B1", "t_mm": 10, "F_N": 1200},\n    {"id": "B2", "t_mm": 12, "F_N": 1500},\n'
     '    {"id": "B3", "t_mm": 14, "F_N": 2500},\n]\n\ntable = pd.DataFrame(designs)\nprint(table.shape)'),

    # ---------------------------------------------------------------- Part 2: reading the file
    ("md", "## Part 2 — reading the file\n\n### Step 6. `read_csv` and `head`\n\n"
           "300 calculation runs of our bracket. One row = one run. The columns are described on the "
           "[Data page](https://squatandrope.github.io/ML-engineers-2026/data.html)."),
    ("code", "df = pd.read_csv(url)\ndf.head()"),
    ("task", "**Task 6.** Show the first **10** rows (put the number in the brackets of `head`).\n\n"
             "✓ Expected: rows 0 to 9, the first one is `R001`",
     "# your code here\n",
     "df.head(10)"),

    ("md", "### Step 7. The size of the table"),
    ("code", "print(len(df))"),
    ("task", "**Task 7.** Print the shape of `df`: (rows, columns).\n\n✓ Expected: `(300, 8)`",
     "# your code here\n",
     "print(df.shape)"),

    ("md", "### Step 8. The column names"),
    ("task", "**Task 8.** Print the column names as a list (`list(df.columns)`).\n\n"
             "✓ Expected: `['run_id', 'thickness_mm', 'fillet_radius_mm', 'load_N', 'E_GPa', 'max_stress_MPa', "
             "'deflection_mm', 'safety_factor']`",
     "# your code here\n",
     "print(list(df.columns))"),

    ("md", "### Step 9. `describe`: all statistics at once"),
    ("code", "df.describe().round(1)"),
    ("task", "**Task 9.** Read the table above (no code needed): what is the **largest load**, and the "
             "**smallest thickness**? Write them in the cell as a comment.\n\n✓ Expected: `2996 N` and `8.1 mm`",
     "# largest load:\n# smallest thickness:\n",
     "# largest load: 2996 N  (row max, column load_N)\n# smallest thickness: 8.1 mm  (row min, column thickness_mm)"),

    # ---------------------------------------------------------------- Part 3: questions
    ("md", "## Part 3 — questions about one column\n\n### Step 10. The largest value"),
    ("code", 'print(df["load_N"].max())'),
    ("task", "**Task 10.** What is the largest stress in the data?\n\n✓ Expected: `1443.1`",
     "# your code here\n",
     'print(df["max_stress_MPa"].max())'),

    ("md", "### Step 11. The mean, rounded"),
    ("code", 'print(df["load_N"].mean().round(1))'),
    ("task", "**Task 11.** What is the mean deflection, rounded to 2 decimals?\n\n✓ Expected: `1.53`",
     "# your code here\n",
     'print(df["deflection_mm"].mean().round(2))'),

    ("md", "### Step 12. The range of a column"),
    ("task", "**Task 12.** Print the smallest and the largest thickness.\n\n✓ Expected: `8.1 19.9`",
     "# your code here\n",
     'print(df["thickness_mm"].min(), df["thickness_mm"].max())'),

    ("md", "### Step 13. Counting with a condition\n\nThe condition gives a mask (True / False per run); "
           "`.sum()` counts the `True` ones."),
    ("code", 'print((df["load_N"] > 2000).sum())'),
    ("task", "**Task 13.** How many runs have a safety factor **below 1.5**?\n\n✓ Expected: `179`",
     "# your code here\n",
     'print((df["safety_factor"] < 1.5).sum())'),

    ("md", "### Step 14. A share\n\n`.mean()` of a mask is the share of `True` values. `:.0%` prints it as a percent."),
    ("code", 'print(f"{(df[\'load_N\'] > 2000).mean():.0%}")'),
    ("task", "**Task 14.** Which share of the runs has a deflection **above 2 mm**?\n\n✓ Expected: `26%`",
     "# your code here\n",
     'print(f"{(df[\'deflection_mm\'] > 2).mean():.0%}")'),

    # ---------------------------------------------------------------- Part 4: five numbers
    ("md", "## Part 4 — the dataset in five numbers\n\nWrite a short report about the data, one line at a time, "
           "with f-strings."),
    ("task", "**Step 15.** The number of runs.\n\n✓ Expected: `300 runs`",
     "# your code here\n",
     'print(f"{len(df)} runs")'),
    ("task", "**Step 16.** The range of the loads in kN, with 1 decimal.\n\n✓ Expected: `loads from 0.2 to 3.0 kN`",
     "# your code here\n",
     'print(f"loads from {df[\'load_N\'].min() / 1000:.1f} to {df[\'load_N\'].max() / 1000:.1f} kN")'),
    ("task", "**Step 17.** How many runs are OK (safety factor at least 1.5), and which share.\n\n"
             "✓ Expected: `121 runs OK (40%)`",
     "# your code here\n",
     'ok = df["safety_factor"] >= 1.5\nprint(f"{ok.sum()} runs OK ({ok.mean():.0%})")'),
    ("task", "**Step 18.** The largest stress and the largest deflection, with their units.\n\n"
             "✓ Expected: `max stress 1443.1 MPa, max deflection 8.82 mm`",
     "# your code here\n",
     'print(f"max stress {df[\'max_stress_MPa\'].max():.1f} MPa, max deflection {df[\'deflection_mm\'].max():.2f} mm")'),
    ("md", "*Tip:* inside an f-string with double quotes, write the column names with **single** quotes: "
           "`f\"{df['load_N'].max()}\"`."),

    # ---------------------------------------------------------------- Part 5: extra
    ("md", "## Part 5 — extra (optional)"),
    ("task", "**Extra 1.** In which row is the largest stress? `.idxmax()` gives the row number (the index). "
             "Then print the `run_id` of that row: `df[\"run_id\"][row]`.\n\n✓ Expected: `51` and `R052`",
     "# your code here\n",
     'row = df["max_stress_MPa"].idxmax()\nprint(row)\nprint(df["run_id"][row])'),
    ("task", "**Extra 2.** How many runs are OK in **both** ways: safety factor at least 1.5 **and** deflection "
             "at most 1 mm? (`&`, each condition in brackets, as in Session 5.)\n\n✓ Expected: `119`",
     "# your code here\n",
     'print(((df["safety_factor"] >= 1.5) & (df["deflection_mm"] <= 1)).sum())'),
    ("task", "**Extra 3.** Read the second course file, `materials.csv`, from the same site and show it.\n\n"
             "✓ Expected: 3 rows: S235, S355, S460",
     "# your code here\n",
     'materials = pd.read_csv("https://squatandrope.github.io/ML-engineers-2026/data/materials.csv")\nmaterials'),
]))

# --------------------------------------------------------------------------- Review over the break
# One small step per topic of Sessions 1-6; new numbers so it is not a copy of the session notebooks.
S.append(("break-review", "Review over the break: Sessions 1–6", [
    ("md", "**How this notebook works.** One small step per topic of Sessions 1–6. Each task: 1–3 lines, "
           "then compare with **✓ Expected**. Do as many as you like — the slides of each session are linked "
           "on the [schedule page](https://squatandrope.github.io/ML-engineers-2026/).\n\n"
           "A steel plate in tension: width b = 50 mm, thickness t = 16 mm, grade S460."),

    ("md", "## Session 1 — values and types"),
    ("task", "**R1.** The thickness was read from a file as text: `t_text = \"16\"`. Turn it into a number and "
             "compute the area `b * t` with b = 50 mm.\n\n✓ Expected: `800`",
     't_text = "16"\nb = 50\n\n# your code here\n',
     't_text = "16"\nb = 50\n\nt = int(t_text)\nprint(b * t)'),
    ("task", "**R2.** Take the yield strength out of the grade code with a slice and turn it into an `int`.\n\n"
             "✓ Expected: `460`",
     'code = "S460NL"\n\n# your code here\n',
     'code = "S460NL"\n\nprint(int(code[1:4]))'),

    ("md", "## Session 2 — `if`, `for`, `def`"),
    ("task", "**R3.** The utilisation is `u = 0.82`. Print `\"OK\"` if it is at most 0.8, `\"close to the limit\"` "
             "if it is at most 1.0, otherwise `\"overloaded\"`.\n\n✓ Expected: `close to the limit`",
     "u = 0.82\n\n# your code here\n",
     'u = 0.82\n\nif u <= 0.8:\n    print("OK")\nelif u <= 1.0:\n    print("close to the limit")\nelse:\n    print("overloaded")'),
    ("task", "**R4.** How many utilisations are above 0.9? (count in a loop)\n\n✓ Expected: `3`",
     "utils = [0.45, 0.92, 1.05, 0.71, 0.98]\n\n# your code here\n",
     "utils = [0.45, 0.92, 1.05, 0.71, 0.98]\n\ncount = 0\nfor u in utils:\n    if u > 0.9:\n        count = count + 1\nprint(count)"),
    ("task", "**R5.** Write `utilisation(stress_MPa, yield_MPa=460)` that returns stress / yield. "
             "Check it with 368 MPa.\n\n✓ Expected: `0.8`",
     "# your code here\n",
     "def utilisation(stress_MPa, yield_MPa=460):\n    return stress_MPa / yield_MPa\n\nprint(utilisation(368))"),
    ("task", "**R6.** Write `status(u)` that returns `\"OK\"` if `u` is at most 1, otherwise `\"FAIL\"`.\n\n"
             "✓ Expected: `status(0.8)` → `OK`, `status(1.05)` → `FAIL`",
     "# your code here\n",
     'def status(u):\n    if u <= 1:\n        return "OK"\n    else:\n        return "FAIL"\n\nprint(status(0.8), status(1.05))'),

    ("md", "## Session 3 — lists and dictionaries"),
    ("task", "**R7.** Build a list of utilisations (with `utilisation` from R5, rounded to 2 decimals) for the "
             "stresses below.\n\n✓ Expected: `[0.26, 0.54, 1.07, 0.65]`",
     "stresses = [120, 250, 490, 300]\n\n# your code here\n",
     "stresses = [120, 250, 490, 300]\n\nutils = []\nfor s in stresses:\n    utils.append(round(utilisation(s), 2))\nprint(utils)"),
    ("task", "**R8.** Add the key `\"area_mm2\"` (b × t) to the dictionary and print it.\n\n"
             "✓ Expected: `{'b_mm': 50, 't_mm': 16, 'grade': 'S460', 'area_mm2': 800}`",
     'plate = {"b_mm": 50, "t_mm": 16, "grade": "S460"}\n\n# your code here\n',
     'plate = {"b_mm": 50, "t_mm": 16, "grade": "S460"}\n\nplate["area_mm2"] = plate["b_mm"] * plate["t_mm"]\nprint(plate)'),
    ("task", "**R9.** Look up the yield strength of the plate's grade in the dictionary.\n\n✓ Expected: `460`",
     'yield_MPa = {"S235": 235, "S355": 355, "S460": 460}\n\n# your code here\n',
     'yield_MPa = {"S235": 235, "S355": 355, "S460": 460}\n\nprint(yield_MPa[plate["grade"]])'),
    ("task", "**R10.** Build a list of the ids of the members with a stress above 460 MPa.\n\n✓ Expected: `['M2']`",
     'members = [\n    {"id": "M1", "stress_MPa": 120},\n    {"id": "M2", "stress_MPa": 490},\n'
     '    {"id": "M3", "stress_MPa": 300},\n]\n\n# your code here\n',
     'members = [\n    {"id": "M1", "stress_MPa": 120},\n    {"id": "M2", "stress_MPa": 490},\n'
     '    {"id": "M3", "stress_MPa": 300},\n]\n\nover = []\nfor m in members:\n    if m["stress_MPa"] > 460:\n'
     '        over.append(m["id"])\nprint(over)'),

    ("md", "## Session 4 — f-strings and errors"),
    ("task", "**R11.** Print the utilisation of M2 as a percent.\n\n✓ Expected: `M2: 490 MPa, utilisation 107%`",
     "# your code here\n",
     'm = members[1]\nprint(f"{m[\'id\']}: {m[\'stress_MPa\']} MPa, utilisation {utilisation(m[\'stress_MPa\']):.0%}")'),
    ("task", "**R12.** The cell has **two** mistakes. Fix them.\n\n✓ Expected: `120`, `490`, `300`",
     'for m in members\n    print(m["Stress_MPa"])\n',
     'for m in members:                 # the colon\n    print(m["stress_MPa"])        # keys are case-sensitive'),

    ("md", "## Session 5 — NumPy"),
    ("task", "**R13.** Make an array of the stresses from R7 and compute all utilisations at once "
             "(rounded to 2 decimals).\n\n✓ Expected: `[0.26 0.54 1.07 0.65]`",
     "import numpy as np\n\n# your code here\n",
     "import numpy as np\n\ns = np.array(stresses)\nprint(np.round(s / 460, 2))"),
    ("task", "**R14.** How many of these utilisations are above 0.6? (a mask and `.sum()`)\n\n✓ Expected: `2`",
     "# your code here\n",
     "print((s / 460 > 0.6).sum())"),
    ("task", "**R15.** Five loads from 10 000 to 50 000 N (`np.linspace`). The stress in the plate is "
             "F / (b · t). Compute it.\n\n✓ Expected: `[12.5 25.  37.5 50.  62.5]`",
     "# your code here\n",
     "F = np.linspace(10_000, 50_000, 5)\nprint(F / (50 * 16))"),

    ("md", "## Session 6 — pandas"),
    ("task", "**R16.** Make a table from `members` (R10) and print the mean stress, rounded to 1 decimal.\n\n"
             "✓ Expected: `303.3`",
     "import pandas as pd\n\n# your code here\n",
     'import pandas as pd\n\nm_table = pd.DataFrame(members)\nprint(m_table["stress_MPa"].mean().round(1))'),
    ("task", "**R17.** Read the bracket data and count the runs with a thickness above 15 mm.\n\n✓ Expected: `121`",
     'url = "https://squatandrope.github.io/ML-engineers-2026/data/bracket.csv"\n\n# your code here\n',
     'url = "https://squatandrope.github.io/ML-engineers-2026/data/bracket.csv"\n\n'
     'df = pd.read_csv(url)\nprint((df["thickness_mm"] > 15).sum())'),
    ("task", "**R18.** What is the largest deflection in the data?\n\n✓ Expected: `8.819`",
     "# your code here\n",
     'print(df["deflection_mm"].max())'),
    ("task", "**R19.** Which share of the runs has a load above 2000 N? Print it as a percent.\n\n✓ Expected: `37%`",
     "# your code here\n",
     'print(f"{(df[\'load_N\'] > 2000).mean():.0%}")'),
    ("task", "**R20.** Read `materials.csv` and compute the allowable stress (yield / 1.5) of each grade, "
             "rounded to 1 decimal.\n\n✓ Expected: `156.7`, `236.7`, `306.7`",
     "# your code here\n",
     'materials = pd.read_csv("https://squatandrope.github.io/ML-engineers-2026/data/materials.csv")\n'
     '(materials["yield_MPa"] / 1.5).round(1)'),
    ("md", "**Well done!** After the break (5 Jan): pandas 2 — choosing rows and columns."),
]))

# --------------------------------------------------------------------------- Extra: Git (outside the plan)
GIT_STEPS = [
    ("Your turn (15 min)", [
        ("Configure your name and e-mail in Git.",
         'git config --global user.name  "Your Name"\ngit config --global user.email "you@example.com"\n'
         'git config --global init.defaultBranch main'),
        ("`git init` your course folder, add a `.gitignore` with `.venv/`.",
         'cd ml-course\ngit init\necho ".venv/" >> .gitignore\necho ".ipynb_checkpoints/" >> .gitignore'),
        ("Commit `bracket.py`, `requirements.txt` and your notebook.",
         'git add .gitignore bracket.py requirements.txt notebooks/\ngit commit -m "Add bracket functions and first notebook"'),
        ("Change the docstring of a function, look at `git diff`, commit again.",
         'git diff\ngit add bracket.py\ngit commit -m "Document units in bending_stress"'),
        ("`git log --oneline` — two commits?", 'git log --oneline'),
    ]),
    ("Practice (25 min)", [
        ("Create an empty repository on GitHub and push. Refresh the page — your files are there.",
         'git remote add origin https://github.com/<you>/ml-course.git\ngit push -u origin main'),
        ("Create a branch `deflection`, add a `deflection()` function, commit, merge into `main`.",
         'git switch -c deflection\n# edit bracket.py: add deflection()\ngit add bracket.py\n'
         'git commit -m "Add deflection function"\ngit switch main\ngit merge deflection'),
        ("Simulate a conflict: on a branch change the default `L` to 200, on `main` change it to 180, "
         "then merge. Resolve the conflict and commit.",
         'git switch -c longer\n# edit: L=200\ngit commit -am "Bracket length 200 mm"\ngit switch main\n'
         '# edit: L=180\ngit commit -am "Bracket length 180 mm"\ngit merge longer        # CONFLICT\n'
         '# open bracket.py, keep the right value, delete <<<<<<< ======= >>>>>>>\n'
         'git add bracket.py\ngit commit -m "Merge longer: keep L=180 (agreed design)"'),
        ("Push and look at the history on GitHub.", 'git push'),
    ]),
]

def git_cells():
    cells = [("md", "Git works in the **terminal**, not in Python. Keep this notebook open next to the terminal "
                    "and tick off the steps. (In Colab you can run shell commands in a cell with `!`, "
                    "but for this session use your own computer.)")]
    for part, steps in GIT_STEPS:
        cells.append(("md", f"## {part}"))
        for i, (task, cmd) in enumerate(steps, start=1):
            cells.append(("md", f"☐ **{i}.** {task}"))
            cells.append(("answer", f"```bash\n{cmd}\n```"))
    return cells

S.append(("extra-git", "Version control with Git", git_cells()))

# --------------------------------------------------------------------------- Session 7
# pandas 2 in small steps: choosing columns, rows with a condition, sorting.
S.append(("session07-pandas-select", "pandas: choosing rows and columns", [
    ("md", "**How this notebook works.** Each step has an **example** (just run it: Shift + Enter) "
           "and a **task** (write 1–3 lines in the empty cell). Compare your result with **✓ Expected**.\n\n"
           "**Run the setup cell first.**"),
    ("code", URL_SETUP + "\n\ndf = pd.read_csv(url)\ndf.head()"),

    # ---------------------------------------------------------------- Part 1: columns
    ("md", "## Part 1 — columns\n\n### Step 1. Several columns\n\nA **list** of names in the brackets: "
           "two pairs of brackets."),
    ("code", 'df[["run_id", "load_N"]].head()'),
    ("task", "**Task 1.** Show the columns `run_id`, `thickness_mm` and `deflection_mm` (first 5 rows).\n\n"
             "✓ Expected: a table with 3 columns; the first row is `R001  17.3  0.502`",
     "# your code here\n",
     'df[["run_id", "thickness_mm", "deflection_mm"]].head()'),

    ("md", "### Step 2. The list of names in a variable"),
    ("code", 'inputs = ["thickness_mm", "fillet_radius_mm", "load_N", "E_GPa"]\ndf[inputs].head(3)'),
    ("task", "**Task 2.** Make a list `outputs` with the three output columns (`max_stress_MPa`, `deflection_mm`, "
             "`safety_factor`) and show the first 3 rows of only these columns.\n\n"
             "✓ Expected: 3 rows, 3 columns",
     "# your code here\n",
     'outputs = ["max_stress_MPa", "deflection_mm", "safety_factor"]\ndf[outputs].head(3)'),

    ("md", "### Step 3. Statistics of the chosen columns"),
    ("task", "**Task 3.** `describe()` of the output columns, rounded to 2 decimals.\n\n"
             "✓ Expected: the mean stress is `357.26`",
     "# your code here\n",
     "df[outputs].describe().round(2)"),

    ("md", "### Step 4. Fix the error\n\nRun the cell and read the last line of the error."),
    ("task", "**Task 4.** Fix the cell.\n\n✓ Expected: a table with the columns `run_id` and `load_N`",
     '# df["run_id", "load_N"].head()     # remove the # and run, then fix\n',
     'df[["run_id", "load_N"]].head()     # a list of names needs its own brackets'),

    # ---------------------------------------------------------------- Part 2: rows
    ("md", "## Part 2 — rows\n\n### Step 5. A condition chooses rows\n\n"
           "`df[mask]`: only the rows where the condition is `True`. `len()` counts them."),
    ("code", 'heavy = df[df["load_N"] > 2500]\nprint(len(heavy))\nheavy.head(3)'),
    ("task", "**Task 5.** How many runs have a plate thinner than 10 mm?\n\n✓ Expected: `59`",
     "# your code here\n",
     'thin = df[df["thickness_mm"] < 10]\nprint(len(thin))'),

    ("md", "### Step 6. A question about the selection"),
    ("task", "**Task 6.** What is the smallest safety factor among the `heavy` runs?\n\n✓ Expected: `0.246`",
     "# your code here\n",
     'print(heavy["safety_factor"].min())'),

    ("md", "### Step 7. Rows, then columns"),
    ("code", 'heavy[["run_id", "load_N", "safety_factor"]].head(3)'),
    ("task", "**Task 7.** Choose the runs with a thickness of **at least 18 mm** and show only `run_id`, "
             "`thickness_mm` and `safety_factor` (first 3 rows).\n\n"
             "✓ Expected: `R003 18.3 1.192`, `R006 19.7 1.558`, `R012 19.1 1.731`",
     "# your code here\n",
     'thick = df[df["thickness_mm"] >= 18]\nthick[["run_id", "thickness_mm", "safety_factor"]].head(3)'),

    ("md", "### Step 8. A selection compared with all runs"),
    ("task", "**Task 8.** Print the mean safety factor of the `thick` runs and of all runs, rounded to 2 decimals.\n\n"
             "✓ Expected: `3.44` and `2.13`",
     "# your code here\n",
     'print(thick["safety_factor"].mean().round(2))\nprint(df["safety_factor"].mean().round(2))'),

    ("md", "### Step 9. Two conditions\n\n`&` = and. Each condition in its **own** round brackets."),
    ("code", 'print(len(df[(df["load_N"] > 2500) & (df["thickness_mm"] > 15)]))'),
    ("task", "**Task 9.** How many runs are thinner than 10 mm **and** have a load above 2000 N?\n\n✓ Expected: `20`",
     "# your code here\n",
     'print(len(df[(df["thickness_mm"] < 10) & (df["load_N"] > 2000)]))'),

    ("md", "### Step 10. One run by its name\n\n`==` compares; text in quotes."),
    ("task", "**Task 10.** Show the row of the run `R100`.\n\n✓ Expected: thickness `19.5`, safety factor `3.508`",
     "# your code here\n",
     'df[df["run_id"] == "R100"]'),

    # ---------------------------------------------------------------- Part 3: sorting
    ("md", "## Part 3 — sorting\n\n### Step 11. From the largest\n\n`ascending=False`: from the largest. "
           "`.head(3)`: the first 3."),
    ("code", 'df.sort_values("load_N", ascending=False).head(3)'),
    ("task", "**Task 11.** Which three runs have the **largest stress**? Show `run_id` and `max_stress_MPa`.\n\n"
             "✓ Expected: `R052 1443.1`, `R273 1264.8`, `R292 1252.8`",
     "# your code here\n",
     'df.sort_values("max_stress_MPa", ascending=False).head(3)[["run_id", "max_stress_MPa"]]'),

    ("md", "### Step 12. From the smallest\n\nWithout `ascending=False`: from the smallest."),
    ("task", "**Task 12.** Which three runs have the **smallest deflection**?\n\n"
             "✓ Expected: `R226 0.060`, `R241 0.069`, `R083 0.073`",
     "# your code here\n",
     'df.sort_values("deflection_mm").head(3)[["run_id", "deflection_mm"]]'),

    ("md", "### Step 13. The five weakest runs"),
    ("task", "**Task 13.** Show the five runs with the smallest safety factor, with the columns `run_id`, "
             "`thickness_mm`, `load_N` and `safety_factor`.\n\n"
             "✓ Expected: the first one is `R052  8.1  2708.0  0.246`",
     "# your code here\n",
     'cols = ["run_id", "thickness_mm", "load_N", "safety_factor"]\ndf.sort_values("safety_factor").head(5)[cols]'),

    # ---------------------------------------------------------------- Part 4: investigation
    ("md", "## Part 4 — a short investigation, step by step\n\n**Question:** what do the runs with a too low "
           "safety factor (SF < 1.5) have in common?"),
    ("task", "**Step 14.** Choose the weak runs and count them.\n\n✓ Expected: `179`",
     "# your code here\n",
     'weak = df[df["safety_factor"] < 1.5]\nprint(len(weak))'),
    ("task", "**Step 15.** Compare the mean thickness: weak runs and all runs (1 decimal).\n\n"
             "✓ Expected: `weak 12.7 mm, all 13.8 mm`",
     "# your code here\n",
     'print(f"weak {weak[\'thickness_mm\'].mean():.1f} mm, all {df[\'thickness_mm\'].mean():.1f} mm")'),
    ("task", "**Step 16.** Compare the mean load (no decimals).\n\n✓ Expected: `weak 2097 N, all 1592 N`",
     "# your code here\n",
     'print(f"weak {weak[\'load_N\'].mean():.0f} N, all {df[\'load_N\'].mean():.0f} N")'),
    ("task", "**Step 17.** Are there weak runs with a **thick** plate (at least 16 mm)? How many?\n\n✓ Expected: `39`",
     "# your code here\n",
     'print(len(weak[weak["thickness_mm"] >= 16]))'),
    ("task", "**Step 18.** Write your conclusion in one or two sentences (a text cell or a comment): what makes a "
             "run weak?",
     None, None),
    ("answer", "The weak runs carry a clearly higher load on average (about 2100 N against 1600 N) and are a bit "
               "thinner (12.7 against 13.8 mm). A thick plate alone is not enough: 39 weak runs have t ≥ 16 mm, "
               "so the load matters most. We check this with plots in Sessions 12–13."),

    # ---------------------------------------------------------------- Part 5: extra
    ("md", "## Part 5 — extra (optional)"),
    ("task", "**Extra 1.** `|` means *or*. How many runs are thinner than 9 mm **or** have a load above 2900 N?\n\n"
             "✓ Expected: `32`",
     "# your code here\n",
     'print(len(df[(df["thickness_mm"] < 9) | (df["load_N"] > 2900)]))'),
    ("task", "**Extra 2.** `.isin([...])` checks against a list. Show the runs `R001`, `R052` and `R100`.\n\n"
             "✓ Expected: 3 rows",
     "# your code here\n",
     'df[df["run_id"].isin(["R001", "R052", "R100"])]'),
    ("task", "**Extra 3.** Rows and columns in **one** step: `df.loc[mask, columns]`. Show `run_id` and "
             "`safety_factor` of the weak runs (first 5 rows).\n\n✓ Expected: the same as `weak[[\"run_id\", "
             "\"safety_factor\"]].head()`",
     "# your code here\n",
     'df.loc[df["safety_factor"] < 1.5, ["run_id", "safety_factor"]].head()'),
]))

# --------------------------------------------------------------------------- Extra: datasets and calculation plans (outside the plan)
S.append(("extra-data-fundamentals", "Data fundamentals", [
    ("code", DATA_SETUP),
    ("md", "## Part 1 — planning a series of calculations"),
    ("task", "With `itertools.product`, build a full grid for thickness 8–20 mm (step 2), fillet radius "
             "{2, 5, 8} mm and load {1000, 2000, 3000} N.\n\n"
             "**1.** How many runs is that?  **2.** How many would it be with 10 levels for each of the four inputs?",
     "import itertools\n\n# your code here\n",
     "import itertools\n\nthickness = range(8, 21, 2)\nradius = [2, 5, 8]\nload = [1000, 2000, 3000]\n"
     "plan = list(itertools.product(thickness, radius, load))\n"
     "print(len(plan), \"runs\")\nprint(10 ** 4, \"runs with 10 levels for 4 inputs\")"),
    ("task", "**3.** Write the plan to `plan.csv` with a header and a `run_id` column.",
     "# your code here\n",
     'with open("plan.csv", "w") as f:\n    f.write("run_id,thickness_mm,fillet_radius_mm,load_N\\n")\n'
     '    for i, (t, r, F) in enumerate(plan, start=1):\n        f.write(f"P{i:03d},{t},{r},{F}\\n")\n'
     'print(open("plan.csv").read()[:120])'),
    ("md", "## Part 2 — the course dataset with plain Python"),
    ("code", 'import csv\n\nwith open(get_data("bracket.csv"), newline="") as f:\n    rows = list(csv.DictReader(f))\n'
             'for r in rows:                                  # text -> numbers\n'
             '    for k in r:\n        if k != "run_id":\n            r[k] = float(r[k])\nrows[0]'),
    ("task", "**1.** Find the minimum and maximum of each input column (the domain of applicability).",
     'inputs = ["thickness_mm", "fillet_radius_mm", "load_N", "E_GPa"]\n\n# your code here\n',
     'inputs = ["thickness_mm", "fillet_radius_mm", "load_N", "E_GPa"]\n'
     'for c in inputs:\n    values = [r[c] for r in rows]\n    print(f"{c:<18}{min(values):>9}{max(values):>9}")'),
    ("task", "**2.** Which run has the largest deflection? Print its full row.",
     "# your code here\n",
     'max(rows, key=lambda r: r["deflection_mm"])'),
    ("task", "**3.** Compute the mean stress separately for thickness < 12 mm and ≥ 12 mm.",
     "# your code here\n",
     'import statistics\n\nthin = [r["max_stress_MPa"] for r in rows if r["thickness_mm"] < 12]\n'
     'thick = [r["max_stress_MPa"] for r in rows if r["thickness_mm"] >= 12]\n'
     'print(f"t < 12 mm: {statistics.mean(thin):.0f} MPa ({len(thin)} runs)")\n'
     'print(f"t >= 12 mm: {statistics.mean(thick):.0f} MPa ({len(thick)} runs)")'),
    ("task", "**4.** Check: is `safety_factor` really `355 / max_stress_MPa` in every row (to 0.01)?",
     "# your code here\n",
     'bad = [r["run_id"] for r in rows if abs(355 / r["max_stress_MPa"] - r["safety_factor"]) > 0.01]\n'
     'print(len(bad), "inconsistent rows", bad[:5])'),
]))

# --------------------------------------------------------------------------- Session 8
# pandas 3 in small steps: new columns from formulas, functions on columns, labels, saving.
S.append(("session08-pandas-columns", "pandas: new columns", [
    ("md", "**How this notebook works.** Each step has an **example** (just run it: Shift + Enter) "
           "and a **task** (write 1–3 lines in the empty cell). Compare your result with **✓ Expected**.\n\n"
           "**Run the setup cell first.** The steps build on each other: run them from the top."),
    ("code", URL_SETUP + "\nimport numpy as np\n\ndf = pd.read_csv(url)\ndf.head(3)"),

    # ---------------------------------------------------------------- Part 1: formulas
    ("md", "## Part 1 — columns from formulas\n\n### Step 1. A new column\n\n"
           "`df[\"new name\"] = a calculation`. It runs for every row; the column is added at the end."),
    ("code", 'df["load_kN"] = df["load_N"] / 1000\ndf[["run_id", "load_N", "load_kN"]].head(3)'),
    ("task", "**Task 1.** Add a column `deflection_um` with the deflection in micrometres (× 1000). "
             "Show `run_id`, `deflection_mm` and `deflection_um` (first 3 rows).\n\n"
             "✓ Expected: `502.0`, `1714.0`, `787.0`",
     "# your code here\n",
     'df["deflection_um"] = df["deflection_mm"] * 1000\ndf[["run_id", "deflection_mm", "deflection_um"]].head(3)'),

    ("md", "### Step 2. Utilisation\n\nUtilisation = stress / yield strength. Above 1: the stress is above the yield strength."),
    ("task", "**Task 2.** Add a column `utilisation` = `max_stress_MPa` / 355. What is the largest utilisation "
             "(2 decimals)?\n\n✓ Expected: `4.07`",
     "# your code here\n",
     'df["utilisation"] = df["max_stress_MPa"] / 355\nprint(df["utilisation"].max().round(2))'),

    ("md", "### Step 3. Counting with the new column"),
    ("task", "**Task 3.** In how many runs is the utilisation above 1?\n\n✓ Expected: `118`",
     "# your code here\n",
     'print((df["utilisation"] > 1).sum())'),

    ("md", "### Step 4. A unit conversion"),
    ("task", "**Task 4.** Add `E_MPa` = `E_GPa` × 1000. Show the first 3 values.\n\n"
             "✓ Expected: `199400.0`, `195200.0`, `190900.0`",
     "# your code here\n",
     'df["E_MPa"] = df["E_GPa"] * 1000\ndf["E_MPa"].head(3)'),

    ("md", "### Step 5. A constant and a column\n\nThe length of the bracket is L = 150 mm for every run."),
    ("task", "**Task 5.** Add the slenderness `L_over_t` = 150 / `thickness_mm`. Print the first value "
             "rounded to 2 decimals.\n\n✓ Expected: `8.67`",
     "# your code here\n",
     'df["L_over_t"] = 150 / df["thickness_mm"]\nprint(df["L_over_t"][0].round(2))'),

    # ---------------------------------------------------------------- Part 2: functions
    ("md", "## Part 2 — functions on columns\n\n### Step 6. `bending_stress` on two columns\n\n"
           "The function from Session 2: give it columns, get a column back."),
    ("code", 'def bending_stress(F, t, L=150, b=40):\n    """Bending stress of the bracket (beam theory), MPa."""\n'
             '    return 6 * F * L / (b * t ** 2)'),
    ("task", "**Task 6.** Add `stress_beam_MPa` with `bending_stress(load, thickness)`. Show it next to "
             "`max_stress_MPa` (first 3 rows, 1 decimal).\n\n✓ Expected: `115.5`, `296.6`, `183.4`",
     "# your code here\n",
     'df["stress_beam_MPa"] = bending_stress(df["load_N"], df["thickness_mm"])\n'
     'df[["run_id", "stress_beam_MPa", "max_stress_MPa"]].head(3).round(1)'),

    ("md", "### Step 7. Data compared with our formula\n\nThe stress in the data is higher. By how much?"),
    ("task", "**Task 7.** Add `ratio` = `max_stress_MPa` / `stress_beam_MPa`. Print the first 3 values and the "
             "mean (2 decimals).\n\n✓ Expected: `1.47`, `1.78`, `1.62` and mean `1.57`",
     "# your code here\n",
     'df["ratio"] = df["max_stress_MPa"] / df["stress_beam_MPa"]\nprint(df["ratio"].head(3).round(2))\n'
     'print(df["ratio"].mean().round(2))'),

    ("md", "### Step 8. The stress concentration at the weld\n\nAt the weld fillet the stress is $K_t$ times the beam "
           "stress: $K_t = 1 + 0.3\\sqrt{t / r}$ (t = thickness, r = fillet radius). `np.sqrt` works on a column."),
    ("task", "**Task 8.** Add a column `Kt`. Then check: `ratio / Kt` should be close to 1. Print its smallest and "
             "largest value (2 decimals).\n\n✓ Expected: `Kt` starts with `1.49`, `1.79`, `1.59`; "
             "`ratio / Kt` from `0.97` to `1.03`",
     "# your code here\n",
     'df["Kt"] = 1 + 0.3 * np.sqrt(df["thickness_mm"] / df["fillet_radius_mm"])\nprint(df["Kt"].head(3).round(2))\n'
     'check = df["ratio"] / df["Kt"]\nprint(check.min().round(2), check.max().round(2))'),
    ("answer", "The data follow beam theory times the stress concentration within about ±3 % — the rest is the "
               "small numerical noise of the calculations."),

    ("md", "### Step 9. A function with `if`: `.apply`\n\n`if` needs **one** number. `.apply(function)` gives the "
           "function one value at a time and collects the results in a column."),
    ("code", 'def size_class(t):\n    if t < 12:\n        return "thin"\n    else:\n        return "thick"\n\n'
             'df["size"] = df["thickness_mm"].apply(size_class)\ndf[["run_id", "thickness_mm", "size"]].head(3)'),
    ("task", "**Task 9.** Write `verdict(sf)` (`\"OK\"` if at least 1.5, else `\"FAIL\"`) and add a column "
             "`verdict` with `.apply`. Show the first 3 rows of `run_id`, `safety_factor`, `verdict`.\n\n"
             "✓ Expected: `OK`, `FAIL`, `FAIL`",
     "# your code here\n",
     'def verdict(sf):\n    if sf >= 1.5:\n        return "OK"\n    else:\n        return "FAIL"\n\n'
     'df["verdict"] = df["safety_factor"].apply(verdict)\ndf[["run_id", "safety_factor", "verdict"]].head(3)'),

    # ---------------------------------------------------------------- Part 3: labels and saving
    ("md", "## Part 3 — labels and saving\n\n### Step 10. `value_counts`"),
    ("code", 'df["size"].value_counts()'),
    ("task", "**Task 10.** How many runs are `OK` and how many `FAIL`?\n\n✓ Expected: `FAIL 179`, `OK 121`",
     "# your code here\n",
     'df["verdict"].value_counts()'),

    ("md", "### Step 11. A report table with shorter names\n\n`rename(columns={old: new})` gives back a new table."),
    ("task", "**Task 11.** Make `report` with the columns `run_id`, `thickness_mm`, `load_kN`, `utilisation`, "
             "`verdict`; rename `thickness_mm` to `t_mm`. Print the column names.\n\n"
             "✓ Expected: `['run_id', 't_mm', 'load_kN', 'utilisation', 'verdict']`",
     "# your code here\n",
     'report = df[["run_id", "thickness_mm", "load_kN", "utilisation", "verdict"]]\n'
     'report = report.rename(columns={"thickness_mm": "t_mm"})\nprint(list(report.columns))'),

    ("md", "### Step 12. Saving\n\n`index=False`: without the row numbers. The file appears in the *Files* panel "
           "on the left (folder icon); right-click → *Download*."),
    ("task", "**Task 12.** Save `report` as `bracket_report.csv`. Read it back and print its shape.\n\n"
             "✓ Expected: `(300, 5)`",
     "# your code here\n",
     'report.to_csv("bracket_report.csv", index=False)\nprint(pd.read_csv("bracket_report.csv").shape)'),

    # ---------------------------------------------------------------- Part 4: report
    ("md", "## Part 4 — a report, step by step\n\nA run is **accepted** if the safety factor is at least 1.5 **and** "
           "the deflection is at most 1 mm."),
    ("task", "**Step 13.** Add a column `defl_ok` (`True` / `False`): deflection at most 1 mm. How many runs pass?\n\n"
             "✓ Expected: `164`",
     "# your code here\n",
     'df["defl_ok"] = df["deflection_mm"] <= 1.0\nprint(df["defl_ok"].sum())'),
    ("task", "**Step 14.** Add a column `accepted`: both conditions (`&`, brackets). How many runs are accepted?\n\n"
             "✓ Expected: `119`",
     "# your code here\n",
     'df["accepted"] = (df["safety_factor"] >= 1.5) & (df["deflection_mm"] <= 1.0)\nprint(df["accepted"].sum())'),
    ("task", "**Step 15.** Write `label(ok)` that returns `\"accepted\"` or `\"rejected\"`, add a column `label` "
             "with `.apply`, and count the labels.\n\n✓ Expected: `rejected 181`, `accepted 119`",
     "# your code here\n",
     'def label(ok):\n    if ok:\n        return "accepted"\n    else:\n        return "rejected"\n\n'
     'df["label"] = df["accepted"].apply(label)\ndf["label"].value_counts()'),
    ("task", "**Step 16.** Show the five accepted runs with the **smallest** safety factor (the closest to the limit), "
             "with `run_id`, `thickness_mm`, `load_kN`, `safety_factor`, `deflection_mm`.\n\n"
             "✓ Expected: all five have a safety factor just above 1.5",
     "# your code here\n",
     'accepted = df[df["accepted"]]\ncols = ["run_id", "thickness_mm", "load_kN", "safety_factor", "deflection_mm"]\n'
     'accepted.sort_values("safety_factor").head(5)[cols]'),
    ("task", "**Step 17.** Save the accepted runs (all columns) as `accepted_runs.csv` and check the number of rows.\n\n"
             "✓ Expected: `119`",
     "# your code here\n",
     'accepted.to_csv("accepted_runs.csv", index=False)\nprint(len(pd.read_csv("accepted_runs.csv")))'),

    # ---------------------------------------------------------------- Part 5: extra
    ("md", "## Part 5 — extra (optional)"),
    ("task", "**Extra 1.** Compute the deflection with the formula $\\delta = \\dfrac{4FL^3}{E\\,b\\,t^3}$ "
             "(use `E_MPa`, L = 150, b = 40) and compare with `deflection_mm`: what is the largest absolute "
             "difference? (`.abs().max()`)\n\n✓ Expected: below `0.001` mm — only rounding",
     "# your code here\n",
     'delta = 4 * df["load_N"] * 150 ** 3 / (df["E_MPa"] * 40 * df["thickness_mm"] ** 3)\n'
     'print((delta - df["deflection_mm"]).abs().max())'),
    ("task", "**Extra 2.** `np.where(condition, value_if_true, value_if_false)` makes a label column without "
             "a function. Make `verdict2` this way and check that it equals `verdict` everywhere.\n\n"
             "✓ Expected: `True`",
     "# your code here\n",
     'df["verdict2"] = np.where(df["safety_factor"] >= 1.5, "OK", "FAIL")\nprint((df["verdict"] == df["verdict2"]).all())'),
    ("task", "**Extra 3.** Which two runs have the largest `ratio`? Show `run_id`, `thickness_mm`, "
             "`fillet_radius_mm`, `ratio`. What do they have in common?\n\n"
             "✓ Expected: `R235` and `R295` — thick plates with a very small fillet radius (1.1 mm)",
     "# your code here\n",
     'df.sort_values("ratio", ascending=False).head(2)[["run_id", "thickness_mm", "fillet_radius_mm", "ratio"]]'),
]))

# --------------------------------------------------------------------------- Extra: NumPy in more depth (outside the plan)
S.append(("extra-numpy", "NumPy", [
    ("code", DATA_SETUP + "\n\nimport numpy as np"),
    ("task", "**1.** Load columns 1–7 of `bracket.csv` with `np.loadtxt` into `D` (300 × 7).\n\n"
             "Columns: thickness, fillet radius, load, E, max stress, deflection, safety factor.",
     "# your code here\n",
     'D = np.loadtxt(get_data("bracket.csv"), delimiter=",", skiprows=1, usecols=range(1, 8))\n'
     't, r, F, E, stress, defl, sf = D.T            # one 1-D array per column\nD.shape'),
    ("task", "**2.** Recompute the nominal bending stress for all 300 runs from `load_N` and `thickness_mm` — no loop.",
     "# your code here\n",
     "nominal = 6 * F * 150 / (40 * t ** 2)\nnominal[:5].round(1), stress[:5]"),
    ("task", "**3.** With a mask, find how many runs have SF < 1 and their mean thickness.",
     "# your code here\n",
     "mask = sf < 1\nprint(mask.sum(), \"runs with SF < 1; mean thickness\", t[mask].mean().round(2), \"mm\")"),
    ("task", "**4.** Compute mean and std of every column with one call (`axis=`).",
     "# your code here\n",
     "np.set_printoptions(suppress=True)\nprint(D.mean(axis=0).round(2))\nprint(D.std(axis=0).round(2))"),
    ("task", "**5.** Broadcasting: a table of SF (nominal formula, S355) for t = 8…20 mm (step 2) × "
             "F = 500…3000 N (step 500). Which combinations pass SF ≥ 1.5?",
     "# your code here\n",
     "tt = np.arange(8, 21, 2)[:, None]      # column\nFF = np.arange(500, 3001, 500)[None, :]  # row\n"
     "SF = 355 / (6 * FF * 150 / (40 * tt ** 2))\nprint(SF.round(2))\nprint(SF >= 1.5)"),
]))

# --------------------------------------------------------------------------- Session 9
# Data quality 1 in small steps: reading a messy export, types, missing values, duplicates.
RAW_SETUP = ('# Setup: run this cell first\nimport pandas as pd\n\n'
             'raw_url = "https://squatandrope.github.io/ML-engineers-2026/data/bracket_raw.csv"')

S.append(("session09-data-quality1", "Data quality 1: types, missing values, duplicates", [
    ("md", "**How this notebook works.** Each step has an **example** (just run it: Shift + Enter) "
           "and a **task** (write 1–3 lines in the empty cell). Compare your result with **✓ Expected**.\n\n"
           "**Run the setup cell first.** The steps build on each other: run them from the top.\n\n"
           "The file `bracket_raw.csv` contains the same 300 bracket runs as `bracket.csv`, exported badly."),
    ("code", RAW_SETUP),

    # ---------------------------------------------------------------- Part 1: reading and types
    ("md", "## Part 1 — reading and types\n\n### Step 1. A first attempt"),
    ("code", "first = pd.read_csv(raw_url)\nfirst.head(2)"),
    ("task", "**Task 1.** Print the shape of `first` and the number of columns. What went wrong?\n\n"
             "✓ Expected: `(303, 1)`: everything in **one** column",
     "# your code here\n",
     "print(first.shape)\nprint(len(first.columns))"),
    ("answer", "The values are separated by `;`, not by `,` — pandas found no commas and put each line in one column."),

    ("md", "### Step 2. Telling pandas the format\n\n`sep=\";\"`: the separator. `decimal=\",\"`: a decimal comma."),
    ("task", "**Task 2.** Read the file again into `raw` with `sep=\";\"` and `decimal=\",\"`. Print the shape "
             "and show the first 3 rows.\n\n✓ Expected: `(303, 9)`",
     "# your code here\n",
     'raw = pd.read_csv(raw_url, sep=";", decimal=",")\nprint(raw.shape)\nraw.head(3)'),

    ("md", "### Step 3. The types\n\n`float64` = numbers; `object` or `str` = text."),
    ("task", "**Task 3.** Print `raw.dtypes`. Which columns are text although they should be numbers?\n\n"
             "✓ Expected: `load_N` and `max_stress_MPa` (`run_id` and `solver_status` are text on purpose)",
     "# your code here\n",
     "print(raw.dtypes)"),

    ("md", "### Step 4. Text → numbers\n\nWork on a **copy**: `raw` stays as it came. `errors=\"coerce\"`: "
           "what is not a number becomes missing (`NaN`)."),
    ("code", 'clean = raw.copy()\nclean["load_N"] = pd.to_numeric(clean["load_N"], errors="coerce")\nprint(clean["load_N"].dtype)'),
    ("task", "**Task 4.** Convert `max_stress_MPa` the same way and print its type.\n\n✓ Expected: `float64`",
     "# your code here\n",
     'clean["max_stress_MPa"] = pd.to_numeric(clean["max_stress_MPa"], errors="coerce")\nprint(clean["max_stress_MPa"].dtype)'),

    ("md", "### Step 5. A small example: commas and text\n\n`to_numeric` does not understand a decimal comma. "
           "Replace it first: `.str.replace(\",\", \".\")`."),
    ("code", 'values = pd.Series(["12.5", "n/a", "13,1"])\nprint(pd.to_numeric(values, errors="coerce"))'),
    ("task", "**Task 5.** Convert `values` so that `13,1` becomes `13.1` (and `n/a` stays missing).\n\n"
             "✓ Expected: `12.5`, `NaN`, `13.1`",
     "# your code here\n",
     'print(pd.to_numeric(values.str.replace(",", "."), errors="coerce"))'),

    # ---------------------------------------------------------------- Part 2: missing values
    ("md", "## Part 2 — missing values\n\n### Step 6. Counting them\n\n`.isna()`: `True` for a missing cell. "
           "`.sum()` counts per column."),
    ("code", "clean.isna().sum()"),
    ("task", "**Task 6.** How many missing cells are there **in total**? (Hint: `.sum()` twice.)\n\n✓ Expected: `17`",
     "# your code here\n",
     "print(clean.isna().sum().sum())"),

    ("md", "### Step 7. Which rows?"),
    ("code", 'clean[clean["deflection_mm"].isna()][["run_id", "deflection_mm"]]'),
    ("task", "**Task 7.** Show the `run_id` of the rows where `E_GPa` is missing.\n\n"
             "✓ Expected: `R083`, `R196`, `R116`, `R210`",
     "# your code here\n",
     'clean[clean["E_GPa"].isna()][["run_id", "E_GPa"]]'),

    ("md", "### Step 8. Filling an input\n\nE is an **input**. All runs use the same steel; the nominal value "
           "200 GPa is a defensible choice."),
    ("task", "**Task 8.** Fill the missing `E_GPa` with `200.0` and check that none are missing.\n\n✓ Expected: `0`",
     "# your code here\n",
     'clean["E_GPa"] = clean["E_GPa"].fillna(200.0)\nprint(clean["E_GPa"].isna().sum())'),

    ("md", "### Step 9. Dropping rows without an output\n\nStress and deflection are **outputs**: we cannot invent them."),
    ("task", "**Task 9.** Drop the rows where `deflection_mm` **or** `max_stress_MPa` is missing "
             "(`dropna(subset=[...])`). How many rows are left?\n\n✓ Expected: `294`",
     "# your code here\n",
     'clean = clean.dropna(subset=["deflection_mm", "max_stress_MPa"])\nprint(len(clean))'),

    ("md", "### Step 10. What is still missing?"),
    ("task", "**Task 10.** Count the missing values again. Then show `run_id`, `max_stress_MPa` and "
             "`solver_status` of the rows that still have a missing value. What happened in these runs?\n\n"
             "✓ Expected: 4 missing `safety_factor`; `solver_status` = `diverged`",
     "# your code here\n",
     'print(clean.isna().sum())\nclean[clean["safety_factor"].isna()][["run_id", "max_stress_MPa", "solver_status"]]'),
    ("answer", "The solver did not converge: the stress is 0 and there is no safety factor. These are failed "
               "calculations — we deal with them in Session 10."),

    # ---------------------------------------------------------------- Part 3: duplicates
    ("md", "## Part 3 — duplicates\n\n### Step 11. Counting identical rows"),
    ("task", "**Task 11.** How many rows are exact copies of an earlier row?\n\n✓ Expected: `3`",
     "# your code here\n",
     "print(clean.duplicated().sum())"),

    ("md", "### Step 12. Looking at one"),
    ("code", 'clean[clean["run_id"] == "R006"]'),
    ("task", "**Task 12.** Show the rows of the run `R078`.\n\n✓ Expected: two identical rows",
     "# your code here\n",
     'clean[clean["run_id"] == "R078"]'),

    ("md", "### Step 13. Removing and checking"),
    ("task", "**Task 13.** Remove the duplicates, print the number of rows, and check that every `run_id` "
             "appears only once (`.is_unique`).\n\n✓ Expected: `291` and `True`",
     "# your code here\n",
     'clean = clean.drop_duplicates()\nprint(len(clean))\nprint(clean["run_id"].is_unique)'),

    # ---------------------------------------------------------------- Part 4: with a log
    ("md", "## Part 4 — clean it again, step by step, with a log\n\nThe same cleaning from the start, but every "
           "step writes one line into a list `log`: **what**, **how many rows**. This is the record you can "
           "show to a colleague."),
    ("task", "**Step 14.** Start with `log = []` and `data = raw.copy()`. Convert `load_N` and `max_stress_MPa` "
             "to numbers and add a line to the log.\n\n✓ Expected: `['converted load_N and max_stress_MPa to numbers']`",
     "# your code here\n",
     'log = []\ndata = raw.copy()\nfor col in ["load_N", "max_stress_MPa"]:\n'
     '    data[col] = pd.to_numeric(data[col], errors="coerce")\nlog.append("converted load_N and max_stress_MPa to numbers")\nprint(log)'),
    ("task", "**Step 15.** Count the missing `E_GPa` values, fill them with 200, and log it with the number.\n\n"
             "✓ Expected: `E_GPa: filled 4 missing values with 200 GPa`",
     "# your code here\n",
     'n = data["E_GPa"].isna().sum()\ndata["E_GPa"] = data["E_GPa"].fillna(200.0)\n'
     'log.append(f"E_GPa: filled {n} missing values with 200 GPa")\nprint(log[-1])'),
    ("task", "**Step 16.** Drop the rows without stress or deflection and log how many were dropped "
             "(rows before − rows after).\n\n✓ Expected: `dropped 9 runs without stress or deflection`",
     "# your code here\n",
     'before = len(data)\ndata = data.dropna(subset=["deflection_mm", "max_stress_MPa"])\n'
     'log.append(f"dropped {before - len(data)} runs without stress or deflection")\nprint(log[-1])'),
    ("task", "**Step 17.** Drop the duplicates and log how many.\n\n✓ Expected: `dropped 3 duplicated rows`",
     "# your code here\n",
     'before = len(data)\ndata = data.drop_duplicates()\nlog.append(f"dropped {before - len(data)} duplicated rows")\nprint(log[-1])'),
    ("task", "**Step 18.** Print the whole log, one line per step, and the final number of runs.\n\n"
             "✓ Expected: 4 lines, then `291 runs`",
     "# your code here\n",
     'for line in log:\n    print("-", line)\nprint(len(data), "runs")'),
    ("task", "**Step 19.** Save `data` as `bracket_step1.csv` (a normal comma file, `index=False`) and check "
             "its shape by reading it back.\n\n✓ Expected: `(291, 9)`",
     "# your code here\n",
     'data.to_csv("bracket_step1.csv", index=False)\nprint(pd.read_csv("bracket_step1.csv").shape)'),

    # ---------------------------------------------------------------- Part 5: extra
    ("md", "## Part 5 — extra (optional)"),
    ("task", "**Extra 1.** `.isna().mean()` gives the **share** of missing values per column. Print it for `raw` "
             "after the type conversion (use a fresh copy), as percent with 1 decimal (`* 100`, `.round(1)`).\n\n"
             "✓ Expected: `deflection_mm 2.0`, `E_GPa 1.3`, `safety_factor 1.3`, `max_stress_MPa 1.0`",
     "# your code here\n",
     'tmp = raw.copy()\nfor col in ["load_N", "max_stress_MPa"]:\n    tmp[col] = pd.to_numeric(tmp[col], errors="coerce")\n'
     'print((tmp.isna().mean() * 100).round(1))'),
    ("task", "**Extra 2.** How many rows have **at least one** missing value? (`.isna().any(axis=1)` gives one "
             "`True`/`False` per row.)\n\n✓ Expected: `17`",
     "# your code here\n",
     'print(tmp.isna().any(axis=1).sum())'),
    ("task", "**Extra 3.** Why is filling a missing deflection with the mean a bad idea? Compute the mean "
             "deflection and look at the thickness of run `R175` (one of the rows without deflection). "
             "Would the mean fit this run?",
     "# your code here\n",
     'print(data["deflection_mm"].mean().round(2))\nraw[raw["run_id"] == "R175"][["run_id", "thickness_mm", "load_N"]]'),
    ("answer", "The mean deflection is about 1.5 mm, but R175 has a 10 mm plate and only about 210 N: its real "
               "deflection is far smaller. A filled mean would be a made-up result — and a model trained on it "
               "would learn it."),
]))

# --------------------------------------------------------------------------- Extra: pandas reference (outside the plan)
S.append(("extra-pandas", "pandas: loading and inspecting data", [
    ("code", PANDAS_SETUP),
    ("task", "**1.** How many runs, which types, which ranges?",
     "# your code here\n",
     "df.info()\ndf.describe().loc[[\"min\", \"max\"]].round(2)"),
    ("task", "**2.** How many runs exceed yield (SF < 1)? What share is that?",
     "# your code here\n",
     "n = (df[\"safety_factor\"] < 1).sum()\nprint(n, \"runs,\", f\"{n / len(df):.0%}\")"),
    ("task", "**3.** Show the 5 runs with the **smallest** safety factor — which inputs do they have in common?",
     "# your code here\n",
     "df.nsmallest(5, \"safety_factor\")"),
    ("answer", "They combine thin plates, small fillet radii and high loads."),
    ("task", "**4.** Add `nominal_stress_MPa` and `Kt` (= max stress / nominal stress). Is `Kt` larger for small "
             "or for large fillet radii? (Compare means for `r < 3` and `r > 6`.)",
     "# your code here\n",
     'df["nominal_stress_MPa"] = 6 * df["load_N"] * 150 / (40 * df["thickness_mm"] ** 2)\n'
     'df["Kt"] = df["max_stress_MPa"] / df["nominal_stress_MPa"]\n'
     'print("r < 3:", df.loc[df["fillet_radius_mm"] < 3, "Kt"].mean().round(2))\n'
     'print("r > 6:", df.loc[df["fillet_radius_mm"] > 6, "Kt"].mean().round(2))'),
    ("answer", "Small fillet radii give a larger stress concentration factor."),
    ("task", "**5.** Save runs with 1 ≤ SF < 1.5 (borderline designs) to `borderline.csv`.",
     "# your code here\n",
     'borderline = df[df["safety_factor"].between(1, 1.5, inclusive="left")]\n'
     'borderline.to_csv("borderline.csv", index=False)\nlen(borderline)'),
]))

# --------------------------------------------------------------------------- Session 10
# Data quality 2 in small steps: ranges and units, failed runs, one cleaning function from small functions.
STEP1_SETUP = ('# Setup: run this cell first\nimport pandas as pd\n\n'
               'step1_url = "https://squatandrope.github.io/ML-engineers-2026/data/bracket_step1.csv"\n'
               'raw_url = "https://squatandrope.github.io/ML-engineers-2026/data/bracket_raw.csv"')

S.append(("session10-data-quality2", "Data quality 2: impossible values, failed runs, one cleaning function", [
    ("md", "**How this notebook works.** Each step has an **example** (just run it: Shift + Enter) "
           "and a **task** (write 1–3 lines in the empty cell). Compare your result with **✓ Expected**.\n\n"
           "**Run the setup cell first.** The steps build on each other: run them from the top.\n\n"
           "`bracket_step1.csv` is the result of Session 9 (291 runs). Lost your own file? No problem: "
           "it is on the course site."),
    ("code", STEP1_SETUP),

    # ---------------------------------------------------------------- Part 1: ranges and units
    ("md", "## Part 1 — ranges and units\n\nThe calculation plan: thickness **8–20 mm**, load **200–3000 N**.\n\n"
           "### Step 1. Smallest and largest values"),
    ("code", 'df = pd.read_csv(step1_url)\nprint(df.shape)\ndf[["load_N", "max_stress_MPa"]].describe().loc[["min", "max"]]'),
    ("task", "**Task 1.** Print the smallest and the largest `thickness_mm`. Which one is impossible?\n\n"
             "✓ Expected: `-13.4` and `196.0` — both",
     "# your code here\n",
     'print(df["thickness_mm"].min())\nprint(df["thickness_mm"].max())'),

    ("md", "### Step 2. `.between`\n\n`.between(low, high)`: `True` inside the range (the limits included). "
           "`~` means **not**."),
    ("code", 'ok_t = df["thickness_mm"].between(8, 20)\nprint((~ok_t).sum(), "thicknesses outside 8–20 mm")'),
    ("task", "**Task 2.** How many loads are outside 200–3000 N?\n\n✓ Expected: `6`",
     "# your code here\n",
     'ok_load = df["load_N"].between(200, 3000)\nprint((~ok_load).sum())'),

    ("md", "### Step 3. Looking at them"),
    ("task", "**Task 3.** Show `run_id`, `thickness_mm`, `load_N` and `max_stress_MPa` of these 6 runs. "
             "Is the stress tiny too?\n\n✓ Expected: loads between `0.51` and `2.6`; the stress is normal (150–800 MPa)",
     "# your code here\n",
     'df[~ok_load][["run_id", "thickness_mm", "load_N", "max_stress_MPa"]]'),
    ("answer", "The stress fits a load of 500–2600 N. The loads were written in **kN**: multiply by 1000."),

    ("md", "### Step 4. Fixing only some rows: `.loc[rows, column]`\n\n`df.loc[rows, \"column\"] = ...` changes only "
           "these rows of this column. First a small example:"),
    ("code", 'small = pd.DataFrame({"load_N": [1500.0, 2.1, 800.0]})\nin_kN = small["load_N"] < 200\n'
             'small.loc[in_kN, "load_N"] = small.loc[in_kN, "load_N"] * 1000\nsmall'),
    ("task", "**Task 4.** Do the same on `df`. Then check that **all** loads are inside 200–3000 N (`.all()`), "
             "and print the new load of `R036`.\n\n✓ Expected: `True` and `510.0`",
     "# your code here\n",
     'in_kN = df["load_N"] < 200\ndf.loc[in_kN, "load_N"] = df.loc[in_kN, "load_N"] * 1000\n'
     'print(df["load_N"].between(200, 3000).all())\nprint(df[df["run_id"] == "R036"]["load_N"])'),

    ("md", "### Step 5. The thickness: we cannot know the right value\n\n196 → 19.6? −13.4 → 13.4? Maybe — but "
           "that is a **guess**. We remove these runs and write it down."),
    ("task", "**Task 5.** Show `run_id` and `thickness_mm` of the runs outside 8–20 mm.\n\n"
             "✓ Expected: `R107 -13.4` and `R032 196.0`",
     "# your code here\n",
     'df[~ok_t][["run_id", "thickness_mm"]]'),

    ("md", "### Step 6. Removing them"),
    ("task", "**Task 6.** Keep only the runs with a thickness inside 8–20 mm. How many runs are left?\n\n"
             "✓ Expected: `289`",
     "# your code here\n",
     'df = df[df["thickness_mm"].between(8, 20)]\nprint(len(df))'),

    # ---------------------------------------------------------------- Part 2: failed calculations
    ("md", "## Part 2 — failed calculations\n\n### Step 7. The solver status"),
    ("task", "**Task 7.** Count the values of `solver_status` (`value_counts`).\n\n"
             "✓ Expected: `converged 285`, `diverged 4`",
     "# your code here\n",
     'df["solver_status"].value_counts()'),

    ("md", "### Step 8. What does a failed run look like?"),
    ("task", "**Task 8.** Show `run_id`, `max_stress_MPa` and `safety_factor` of the `diverged` runs.\n\n"
             "✓ Expected: 4 rows, stress `0.0`, no safety factor (`NaN`)",
     "# your code here\n",
     'df[df["solver_status"] == "diverged"][["run_id", "max_stress_MPa", "safety_factor"]]'),
    ("answer", "Stress 0.0 is not a result — the calculation did not finish. A model would learn "
               "\"stress 0 = infinitely safe\"."),

    ("md", "### Step 9. Keep the converged runs"),
    ("task", "**Task 9.** Keep only the `converged` runs. Print the number of runs and the number of missing "
             "values in the whole table.\n\n✓ Expected: `285` and `0`",
     "# your code here\n",
     'df = df[df["solver_status"] == "converged"]\nprint(len(df))\nprint(df.isna().sum().sum())'),

    ("md", "### Step 10. A check between columns\n\nThe safety factor was calculated as 355 / stress. "
           "If the export is right, the two agree."),
    ("task", "**Task 10.** Compute `355 / max_stress_MPa`, subtract `safety_factor`, take `.abs()` and print the "
             "largest difference (4 decimals).\n\n✓ Expected: about `0.0005` — only rounding",
     "# your code here\n",
     'diff = (355 / df["max_stress_MPa"] - df["safety_factor"]).abs()\nprint(diff.max().round(4))'),

    # ---------------------------------------------------------------- Part 3: small functions
    ("md", "## Part 3 — one cleaning function, built from small functions\n\nNext week a new export comes, "
           "with the same problems. Instead of 15 steps by hand: **one call**.\n\n"
           "Each small function does **one** step: it takes a table and gives back a table. "
           "`df = df.copy()` at the start: we do not change the table that came in.\n\n"
           "### Step 11. Reading and types (example)"),
    ("code", 'def read_raw(path):\n    return pd.read_csv(path, sep=";", decimal=",")\n\n\n'
             'def fix_types(df):\n    df = df.copy()\n    for col in ["load_N", "max_stress_MPa"]:\n'
             '        df[col] = pd.to_numeric(df[col], errors="coerce")\n    return df\n\n\n'
             'raw = read_raw(raw_url)\nprint(fix_types(raw).dtypes)'),
    ("task", "**Task 11.** Call `fix_types(raw)`, store it as `t`, and print the shape of `t` and the type of "
             "`t[\"load_N\"]`.\n\n✓ Expected: `(303, 9)` and `float64`",
     "# your code here\n",
     't = fix_types(raw)\nprint(t.shape)\nprint(t["load_N"].dtype)'),

    ("md", "### Step 12. `fill_E`"),
    ("task", "**Task 12.** Write `fill_E(df)`: copy, fill the missing `E_GPa` with `200.0`, return. "
             "Test it: `fill_E(t)[\"E_GPa\"].isna().sum()`.\n\n✓ Expected: `0`",
     "def fill_E(df):\n    df = df.copy()\n    # your code here\n    return df\n\n\nprint(fill_E(t)[\"E_GPa\"].isna().sum())",
     'def fill_E(df):\n    df = df.copy()\n    df["E_GPa"] = df["E_GPa"].fillna(200.0)\n    return df\n\n\n'
     'print(fill_E(t)["E_GPa"].isna().sum())'),

    ("md", "### Step 13. `drop_missing_outputs`"),
    ("task", "**Task 13.** Write `drop_missing_outputs(df)`: return the table without the rows where "
             "`deflection_mm` or `max_stress_MPa` is missing. Test it on `t`: how many rows?\n\n✓ Expected: `294`",
     "def drop_missing_outputs(df):\n    # your code here\n\n\n",
     'def drop_missing_outputs(df):\n    return df.dropna(subset=["deflection_mm", "max_stress_MPa"])\n\n\n'
     'print(len(drop_missing_outputs(t)))'),

    ("md", "### Step 14. `fix_kN`"),
    ("task", "**Task 14.** Write `fix_kN(df)`: copy, multiply the loads below 200 by 1000 (Step 4), return. "
             "Test it on `t`: the smallest load?\n\n✓ Expected: `203.0`",
     "def fix_kN(df):\n    df = df.copy()\n    # your code here\n    return df\n\n\n",
     'def fix_kN(df):\n    df = df.copy()\n    in_kN = df["load_N"] < 200\n'
     '    df.loc[in_kN, "load_N"] = df.loc[in_kN, "load_N"] * 1000\n    return df\n\n\n'
     'print(fix_kN(t)["load_N"].min())'),

    ("md", "### Step 15. `keep_valid`\n\nTwo conditions together: `&`, each in its own round brackets (Session 7)."),
    ("task", "**Task 15.** Write `keep_valid(df)`: keep only the rows with a thickness inside 8–20 mm **and** "
             "`solver_status` equal to `converged`. Test it on `t`: how many rows?\n\n✓ Expected: `297`",
     "def keep_valid(df):\n    # your code here\n\n\n",
     'def keep_valid(df):\n    ok = df["thickness_mm"].between(8, 20) & (df["solver_status"] == "converged")\n'
     '    return df[ok]\n\n\nprint(len(keep_valid(t)))'),

    ("md", "### Step 16. Everything in one function\n\nThe order matters: types first, the units before the ranges."),
    ("task", "**Task 16.** Complete `clean(path)` and run it on `raw_url`. Print the shape.\n\n"
             "✓ Expected: `(285, 9)` — the same as Parts 1–2 and Session 9 together",
     'def clean(path):\n    df = read_raw(path)\n    df = fix_types(df)\n    # your code here: fill_E, drop_missing_outputs, '
     'drop_duplicates, fix_kN, keep_valid\n    return df\n\n\ndata = clean(raw_url)\nprint(data.shape)',
     'def clean(path):\n    df = read_raw(path)\n    df = fix_types(df)\n    df = fill_E(df)\n'
     '    df = drop_missing_outputs(df)\n    df = df.drop_duplicates()\n    df = fix_kN(df)\n    df = keep_valid(df)\n'
     '    return df\n\n\ndata = clean(raw_url)\nprint(data.shape)'),

    # ---------------------------------------------------------------- Part 4: checks
    ("md", "## Part 4 — checks\n\n### Step 17. `assert`\n\n`assert condition, \"message\"`: nothing happens if the "
           "condition is `True`; an `AssertionError` with your message if it is `False`."),
    ("code", 'x = 5\nassert x > 0, "x must be positive"\nprint("passed")'),
    ("task", "**Task 17.** Write an `assert` that every `run_id` in `data` is unique (`.is_unique`), "
             "with the message `\"duplicated run IDs\"`.\n\n✓ Expected: no error",
     "# your code here\n",
     'assert data["run_id"].is_unique, "duplicated run IDs"\nprint("passed")'),

    ("md", "### Step 18. A `check` function"),
    ("task", "**Task 18.** Write `check(df)` with three asserts: unique `run_id`; no missing values "
             "(`df.notna().all().all()`); all loads inside 200–3000 N. At the end print `\"all checks passed\"`. "
             "Run it on `data`.\n\n✓ Expected: `all checks passed`",
     "def check(df):\n    # your code here\n    print(\"all checks passed\")\n\n\ncheck(data)",
     'def check(df):\n    assert df["run_id"].is_unique, "duplicated run IDs"\n'
     '    assert df.notna().all().all(), "missing values left"\n'
     '    assert df["load_N"].between(200, 3000).all(), "load outside the plan (unit?)"\n'
     '    print("all checks passed")\n\n\ncheck(data)'),

    ("md", "### Step 19. A check that stops bad data\n\nRun `check` on the table **before** cleaning. "
           "It should stop with a message — that is the point."),
    ("task", "**Task 19.** Run `check(t)` (the raw data with fixed types). Read the last line of the error: "
             "which check failed?\n\n✓ Expected: `AssertionError: duplicated run IDs`",
     "# check(t)     # remove the # and run\n",
     '# check(t)     # AssertionError: duplicated run IDs\n# the first assert that is False stops the function'),

    ("md", "### Step 20. Compare with the clean reference file"),
    ("task", "**Task 20.** Load `bracket.csv` (the same 300 runs, never broken) into `ref`. Print the number of "
             "rows and the mean `max_stress_MPa` (1 decimal) of `ref` and of `data`.\n\n"
             "✓ Expected: `300 357.3` and `285 356.7`",
     'ref_url = "https://squatandrope.github.io/ML-engineers-2026/data/bracket.csv"\n# your code here\n',
     'ref_url = "https://squatandrope.github.io/ML-engineers-2026/data/bracket.csv"\nref = pd.read_csv(ref_url)\n'
     'print(len(ref), ref["max_stress_MPa"].mean().round(1))\nprint(len(data), data["max_stress_MPa"].mean().round(1))'),
    ("answer", "15 runs were removed because they could not be trusted; the mean stress barely changes. "
               "In a real project you would ask for these 15 runs to be recalculated."),

    # ---------------------------------------------------------------- Part 5: extra
    ("md", "## Part 5 — extra (optional)"),
    ("task", "**Extra 1.** Add a fourth check to `check`: every thickness inside 8–20 mm. Run it on `data` "
             "(passes) and on `fix_kN(drop_missing_outputs(fill_E(t))).drop_duplicates()` (fails — which message?).\n\n"
             "✓ Expected: passes; then `AssertionError: missing values left`",
     "# your code here\n",
     'def check(df):\n    assert df["run_id"].is_unique, "duplicated run IDs"\n'
     '    assert df.notna().all().all(), "missing values left"\n'
     '    assert df["load_N"].between(200, 3000).all(), "load outside the plan (unit?)"\n'
     '    assert df["thickness_mm"].between(8, 20).all(), "thickness outside the plan"\n'
     '    print("all checks passed")\n\n\ncheck(data)\n'
     'almost = fix_kN(drop_missing_outputs(fill_E(t))).drop_duplicates()\n'
     '# check(almost)   # AssertionError: missing values left (the diverged runs have no safety factor)'),
    ("answer", "Surprise: the first failing check is *missing values left* — the 4 diverged runs still have no "
               "safety factor. The asserts run in order and the first `False` one stops the function."),
    ("task", "**Extra 2.** Which `run_id`s are in `ref` but not in `data`? (`set(...) - set(...)`) "
             "How many?\n\n✓ Expected: `15`",
     "# your code here\n",
     'removed = set(ref["run_id"]) - set(data["run_id"])\nprint(len(removed))\nprint(sorted(removed))'),
    ("task", "**Extra 3.** Outliers: stress values far above the rest. Compute the quartiles `q1, q3 = "
             "data[\"max_stress_MPa\"].quantile([0.25, 0.75])` and count the runs above `q3 + 1.5 * (q3 - q1)`. "
             "Look at their thickness and load: are they wrong, or just thin and heavily loaded?\n\n"
             "✓ Expected: `7` runs — thin plates with a high load: real, keep them",
     "# your code here\n",
     'q1, q3 = data["max_stress_MPa"].quantile([0.25, 0.75])\nfar = data[data["max_stress_MPa"] > q3 + 1.5 * (q3 - q1)]\n'
     'print(len(far))\nfar[["run_id", "thickness_mm", "fillet_radius_mm", "load_N", "max_stress_MPa"]]'),
]))

# --------------------------------------------------------------------------- Extra: data cleaning in one go (outside the plan)
S.append(("extra-data-quality", "Data cleaning in one go", [
    ("code", PANDAS_SETUP),
    ("md", "## Recap"),
    ("task", "**1.** How many runs have thickness above 15 mm **and** SF below 1.5?\n\n"
             "**2.** Add a column `deflection_um` (micrometres).  **3.** Which run has the largest deflection?",
     "# your code here\n",
     'print(((df["thickness_mm"] > 15) & (df["safety_factor"] < 1.5)).sum())\n'
     'df["deflection_um"] = df["deflection_mm"] * 1000\ndf.loc[df["deflection_um"].idxmax()]'),
    ("md", "## Cleaning `bracket_raw.csv`\n\nStart from the raw export yourself — do not copy the slides."),
    ("task", "**1.** Read it correctly and list every problem you find (types, gaps, duplicates, ranges, status).",
     'raw_path = get_data("bracket_raw.csv")\n\n# your code here\n',
     'raw_path = get_data("bracket_raw.csv")\nraw = pd.read_csv(raw_path, sep=";", decimal=",")\n'
     'print(raw.dtypes, "\\n")\nprint(raw.isna().sum(), "\\n")\n'
     'print(raw.duplicated().sum(), "identical rows,", raw["run_id"].duplicated().sum(), "repeated IDs")\n'
     'print(raw["solver_status"].value_counts())\nraw.describe().loc[["min", "max"]]'),
    ("answer", "Problems: `load_N` and `max_stress_MPa` are text (mixed decimal separators, `n/a`); missing E, "
               "deflection and stress; exact duplicates; loads entered in kN; thicknesses outside the plan "
               "(negative, ×10); failed solver runs."),
    ("task", "**2.** For each problem decide: fix, drop, or flag — and write why in a comment.\n\n"
             "**3.** Write `clean_bracket(path)` returning the clean data and a report of how many rows were "
             "removed **for which reason**.",
     "def clean_bracket(path):\n    ...\n",
     'def to_number(col):\n    """Text -> float; accepts decimal commas and dots, bad values become NaN."""\n'
     '    return pd.to_numeric(col.astype(str).str.replace(",", "."), errors="coerce")\n\n\n'
     'def clean_bracket(path):\n    """Read and clean a raw bracket export. Returns (clean DataFrame, report dict)."""\n'
     '    df = pd.read_csv(path, sep=";", decimal=",")\n    report = {"rows_in": len(df)}\n\n'
     '    def drop(mask, reason):\n        nonlocal df\n        report[reason] = int(mask.sum())\n        df = df[~mask]\n\n'
     '    for c in ["load_N", "max_stress_MPa"]:          # fix: text -> number\n        df[c] = to_number(df[c])\n'
     '    drop(df.duplicated(), "exact duplicate")         # drop: no information lost\n'
     '    in_kN = df["load_N"] < 10                        # fix: unit is certain (kN -> N)\n'
     '    df.loc[in_kN, "load_N"] *= 1000\n    report["load fixed kN->N"] = int(in_kN.sum())\n'
     '    report["E filled with 200 GPa"] = int(df["E_GPa"].isna().sum())   # fix: same steel, nominal E\n'
     '    df["E_GPa"] = df["E_GPa"].fillna(200.0)\n'
     '    drop(df["solver_status"] != "converged", "solver not converged")\n'
     '    drop(~df["thickness_mm"].between(8, 20), "thickness outside plan")   # cannot guess -> flag for re-run\n'
     '    drop(df[["max_stress_MPa", "deflection_mm"]].isna().any(axis=1), "missing output")  # never invent outputs\n'
     '    df["safety_factor"] = 355 / df["max_stress_MPa"]    # recompute, consistent\n'
     '    report["rows_out"] = len(df)\n    return df.drop(columns="solver_status").reset_index(drop=True), report\n\n'
     'clean, report = clean_bracket(raw_path)\nreport'),
    ("task", "**4.** Compare your clean data with `bracket.csv` (the reference): same number of rows? Same mean stress?",
     "# your code here\n",
     'print(len(clean), "vs", len(df))\n'
     'print(round(clean["max_stress_MPa"].mean(), 1), "vs", round(df["max_stress_MPa"].mean(), 1))\n'
     'missing = set(df["run_id"]) - set(clean["run_id"])\nprint(len(missing), "reference runs not in the clean data")'),
    ("answer", "285 vs 300 runs: the 15 missing runs were removed because their raw values could not be trusted "
               "(solver not converged, impossible thickness, missing outputs). The mean stress agrees within 0.2 %. "
               "In a real project you would ask for these runs to be re-calculated rather than guess them."),
]))

# --------------------------------------------------------------------------- Session 11
# groupby in small steps: one number per group, classes with pd.cut, crosstab and pivot_table.
S.append(("session11-groupby", "groupby: one number per group", [
    ("md", "**How this notebook works.** Each step has an **example** (just run it: Shift + Enter) "
           "and a **task** (write 1–3 lines in the empty cell). Compare your result with **✓ Expected**.\n\n"
           "**Run the setup cell first.** The steps build on each other: run them from the top."),
    ("code", URL_SETUP + '\n\ndf = pd.read_csv(url)\n\n\ndef verdict(sf):\n    if sf >= 1.5:\n        return "OK"\n'
             '    else:\n        return "FAIL"\n\n\ndf["verdict"] = df["safety_factor"].apply(verdict)\n'
             'df["verdict"].value_counts()'),

    # ---------------------------------------------------------------- Part 1: groupby
    ("md", "## Part 1 — groupby\n\n### Step 1. One number per group\n\n`df.groupby(\"group\")[\"column\"].mean()`: "
           "split the rows by the group, take the mean of the column in each group."),
    ("code", 'df.groupby("verdict")["load_N"].mean().round(0)'),
    ("task", "**Task 1.** The mean `thickness_mm` of the FAIL runs and of the OK runs (1 decimal).\n\n"
             "✓ Expected: `FAIL 12.7`, `OK 15.5`",
     "# your code here\n",
     'df.groupby("verdict")["thickness_mm"].mean().round(1)'),

    ("md", "### Step 2. The same by hand\n\n`groupby` does nothing new: it is the row selection from Session 7, "
           "for every group at once."),
    ("task", "**Task 2.** Choose only the FAIL runs and print their mean thickness (1 decimal). "
             "The same number as in Task 1?\n\n✓ Expected: `12.7`",
     "# your code here\n",
     'fail = df[df["verdict"] == "FAIL"]\nprint(fail["thickness_mm"].mean().round(1))'),

    ("md", "### Step 3. Another group column\n\nThe function `size_class` from Session 8: thin below 12 mm."),
    ("code", 'def size_class(t):\n    if t < 12:\n        return "thin"\n    else:\n        return "thick"\n\n\n'
             'df["size"] = df["thickness_mm"].apply(size_class)\ndf["size"].value_counts()'),
    ("task", "**Task 3.** The mean `max_stress_MPa` per `size` (1 decimal).\n\n✓ Expected: `thick 235.8`, `thin 573.1`",
     "# your code here\n",
     'df.groupby("size")["max_stress_MPa"].mean().round(1)'),

    ("md", "### Step 4. Several statistics: `.agg`\n\nA **list** of statistic names: `\"count\"`, `\"mean\"`, "
           "`\"median\"`, `\"min\"`, `\"max\"`, `\"std\"`."),
    ("code", 'df.groupby("verdict")["load_N"].agg(["count", "mean", "max"]).round(0)'),
    ("task", "**Task 4.** The `count`, `min` and `max` of `safety_factor` per `size`.\n\n"
             "✓ Expected: thick `192`, min `0.483`; thin `108`, min `0.246`",
     "# your code here\n",
     'df.groupby("size")["safety_factor"].agg(["count", "min", "max"])'),

    ("md", "### Step 5. Several columns\n\nA **list** of columns: two pairs of brackets."),
    ("task", "**Task 5.** The mean `max_stress_MPa` and `deflection_mm` per `size` (2 decimals).\n\n"
             "✓ Expected: thick `235.84` and `0.73`; thin `573.11` and `2.96`",
     "# your code here\n",
     'df.groupby("size")[["max_stress_MPa", "deflection_mm"]].mean().round(2)'),

    ("md", "### Step 6. The median"),
    ("task", "**Task 6.** The **median** `deflection_mm` per `verdict`.\n\n✓ Expected: `FAIL 1.759`, `OK 0.391`",
     "# your code here\n",
     'df.groupby("verdict")["deflection_mm"].median()'),

    # ---------------------------------------------------------------- Part 2: classes
    ("md", "## Part 2 — classes from numbers\n\n### Step 7. `pd.cut`\n\n`bins`: the limits (4 limits → 3 classes). "
           "`labels`: the names. A value **on** a limit goes to the lower class."),
    ("code", 'df["t_class"] = pd.cut(df["thickness_mm"], bins=[8, 12, 16, 20], labels=["8-12", "12-16", "16-20"])\n'
             'df[["run_id", "thickness_mm", "t_class"]].head()'),
    ("task", "**Task 7.** How many runs are in each thickness class? Use `value_counts()` and `.sort_index()` "
             "(the order of the classes).\n\n✓ Expected: `8-12 110`, `12-16 94`, `16-20 96`",
     "# your code here\n",
     'df["t_class"].value_counts().sort_index()'),

    ("md", "### Step 8. `groupby` on classes\n\nWith `pd.cut` classes always write `observed=True` in `groupby`."),
    ("task", "**Task 8.** The `count`, `mean` and `min` of `safety_factor` per `t_class` (2 decimals).\n\n"
             "✓ Expected: mean `1.05`, `2.26`, `3.23` — thicker plate, higher safety factor",
     "# your code here\n",
     'df.groupby("t_class", observed=True)["safety_factor"].agg(["count", "mean", "min"]).round(2)'),

    ("md", "### Step 9. Load classes"),
    ("task", "**Task 9.** Make a column `F_class` from `load_N` with the limits `200, 1000, 2000, 3000` and the "
             "labels `low`, `medium`, `high`. Count the runs per class.\n\n"
             "✓ Expected: `low 88`, `medium 102`, `high 110`",
     "# your code here\n",
     'df["F_class"] = pd.cut(df["load_N"], bins=[200, 1000, 2000, 3000], labels=["low", "medium", "high"])\n'
     'df["F_class"].value_counts().sort_index()'),

    ("md", "### Step 10. The mean per load class"),
    ("task", "**Task 10.** The mean `safety_factor` per `F_class` (2 decimals). In which class is it below 1.5?\n\n"
             "✓ Expected: `low 4.68`, `medium 1.35`, `high 0.81`",
     "# your code here\n",
     'df.groupby("F_class", observed=True)["safety_factor"].mean().round(2)'),

    # ---------------------------------------------------------------- Part 3: two groupings
    ("md", "## Part 3 — two groupings\n\n### Step 11. Counting combinations: `pd.crosstab`\n\n"
           "Rows × columns; each cell = how many runs."),
    ("code", 'pd.crosstab(df["t_class"], df["verdict"])'),
    ("task", "**Task 11.** A crosstab of `F_class` and `verdict`.\n\n"
             "✓ Expected: `low 7 81`, `medium 65 37`, `high 107 3` (FAIL, OK)",
     "# your code here\n",
     'pd.crosstab(df["F_class"], df["verdict"])'),

    ("md", "### Step 12. Shares\n\n`normalize=\"index\"`: each row adds up to 1."),
    ("task", "**Task 12.** The same crosstab as shares (2 decimals). Which share of the high-load runs fails?\n\n"
             "✓ Expected: `0.97`",
     "# your code here\n",
     'pd.crosstab(df["F_class"], df["verdict"], normalize="index").round(2)'),

    ("md", "### Step 13. How well is the design space covered?\n\nA cell with 2 runs tells you little."),
    ("task", "**Task 13.** A crosstab of `t_class` and `F_class`. Which cell has the fewest runs?\n\n"
             "✓ Expected: `16-20` with `medium` load: `24` runs — every cell has at least 24",
     "# your code here\n",
     'pd.crosstab(df["t_class"], df["F_class"])'),

    ("md", "### Step 14. `pivot_table`: a mean in each cell"),
    ("code", 'pd.pivot_table(df, values="max_stress_MPa", index="t_class", columns="verdict",\n'
             '               aggfunc="mean", observed=True).round(0)'),
    ("task", "**Task 14.** A pivot table of the mean `safety_factor`, `t_class` as rows, `F_class` as columns "
             "(2 decimals). Which cells are below 1.5?\n\n"
             "✓ Expected: `8-12` medium and high; `12-16` medium and high; `16-20` high",
     "# your code here\n",
     'pd.pivot_table(df, values="safety_factor", index="t_class", columns="F_class",\n'
     '               aggfunc="mean", observed=True).round(2)'),

    # ---------------------------------------------------------------- Part 4: investigation
    ("md", "## Part 4 — which designs are safe? Step by step\n\nThe third input: the weld fillet radius. "
           "A small radius means a larger stress concentration (Session 8)."),
    ("task", "**Step 15.** Make `r_class` from `fillet_radius_mm` with the limits `0, 3, 5.5, 8` and the labels "
             "`small`, `medium`, `large`. Count the runs per class.\n\n"
             "✓ Expected: `small 82`, `medium 116`, `large 102`",
     "# your code here\n",
     'df["r_class"] = pd.cut(df["fillet_radius_mm"], bins=[0, 3, 5.5, 8], labels=["small", "medium", "large"])\n'
     'df["r_class"].value_counts().sort_index()'),
    ("task", "**Step 16.** The mean `max_stress_MPa` per `r_class` (1 decimal).\n\n"
             "✓ Expected: `small 452.1`, `medium 366.7`, `large 270.3`",
     "# your code here\n",
     'df.groupby("r_class", observed=True)["max_stress_MPa"].mean().round(1)'),
    ("task", "**Step 17.** The share of FAIL and OK per `r_class` (crosstab, shares, 2 decimals).\n\n"
             "✓ Expected: OK share `0.29`, `0.39`, `0.51`",
     "# your code here\n",
     'pd.crosstab(df["r_class"], df["verdict"], normalize="index").round(2)'),
    ("task", "**Step 18.** Choose the high-load runs (`F_class == \"high\"`) into `high`. How many are OK?\n\n"
             "✓ Expected: `FAIL 107`, `OK 3`",
     "# your code here\n",
     'high = df[df["F_class"] == "high"]\nhigh["verdict"].value_counts()'),
    ("task", "**Step 19.** Among `high`: the mean `thickness_mm` and `fillet_radius_mm` per `verdict` (1 decimal).\n\n"
             "✓ Expected: OK `19.4` mm thick, FAIL `13.8` mm",
     "# your code here\n",
     'high.groupby("verdict")[["thickness_mm", "fillet_radius_mm"]].mean().round(1)'),
    ("task", "**Step 20.** Write your conclusion in two or three sentences: which designs are safe?", None, None),
    ("answer", "The load decides most: 92 % of low-load runs are OK, 97 % of high-load runs fail. The thickness "
               "comes second, the fillet radius third (a larger radius helps). A high load is survived only by "
               "the thickest plates (about 19–20 mm)."),

    # ---------------------------------------------------------------- Part 5: extra
    ("md", "## Part 5 — extra (optional)"),
    ("task", "**Extra 1.** Named statistics: `.agg(runs=(\"run_id\", \"count\"), sf_min=(\"safety_factor\", \"min\"))` "
             "gives the columns your own names. Make this table per `t_class`, with a third column `stress_max`.\n\n"
             "✓ Expected: `stress_max` `1443.1`, `735.6`, `469.8`",
     "# your code here\n",
     'df.groupby("t_class", observed=True).agg(\n    runs=("run_id", "count"),\n    sf_min=("safety_factor", "min"),\n'
     '    stress_max=("max_stress_MPa", "max"),\n)'),
    ("task", "**Extra 2.** `groupby` with **two** columns: `df.groupby([\"t_class\", \"F_class\"], observed=True)`. "
             "Take the mean `safety_factor` and add `.unstack()` at the end. Compare with Task 14.\n\n"
             "✓ Expected: the same table",
     "# your code here\n",
     'df.groupby(["t_class", "F_class"], observed=True)["safety_factor"].mean().unstack().round(2)'),
    ("task", "**Extra 3.** `pd.qcut(column, 4)` makes 4 classes with the **same number** of runs (quartiles). "
             "Try it on `load_N` and count the runs per class.\n\n✓ Expected: `75` in each class",
     "# your code here\n",
     'pd.qcut(df["load_N"], 4).value_counts().sort_index()'),
]))

# --------------------------------------------------------------------------- Extra: reshaping and combining tables (outside the plan)
S.append(("extra-reshaping", "Reshaping and combining tables", [
    ("code", PANDAS_SETUP + '\n\ndf["t_class"] = pd.cut(df["thickness_mm"], bins=[8, 12, 16, 20],\n'
             '                       labels=["8–12", "12–16", "16–20"], include_lowest=True)'),
    ("task", "**1.** Classify load into 3 classes with `pd.qcut`. For each load class × thickness class: number of "
             "runs, mean stress, share of runs with SF < 1.5 (one `pivot_table` per statistic).",
     "# your code here\n",
     'df["F_class"] = pd.qcut(df["load_N"], 3, labels=["low F", "mid F", "high F"])\n'
     'df["weak"] = df["safety_factor"] < 1.5\nkw = dict(index="t_class", columns="F_class", observed=True)\n'
     'display(pd.pivot_table(df, values="run_id", aggfunc="count", **kw))\n'
     'display(pd.pivot_table(df, values="max_stress_MPa", aggfunc="mean", **kw).round(0))\n'
     'pd.pivot_table(df, values="weak", aggfunc="mean", **kw).round(2)'),
    ("task", "**2.** From `bracket_loadcases.csv`: melt to long format, find the governing load case per run, "
             "and its safety factor for S355.",
     'wide = pd.read_csv(get_data("bracket_loadcases.csv"))\n\n# your code here\n',
     'wide = pd.read_csv(get_data("bracket_loadcases.csv"))\n'
     'long = wide.melt(id_vars=["run_id", "thickness_mm", "fillet_radius_mm"],\n'
     '                 var_name="load_case", value_name="stress_MPa")\n'
     'long["load_case"] = long["load_case"].str.replace("stress_", "")\n'
     'governing = long.loc[long.groupby("run_id")["stress_MPa"].idxmax()].copy()\n'
     'governing["sf"] = 355 / governing["stress_MPa"]\n'
     'print(governing["load_case"].value_counts())\ngoverning.head()'),
    ("task", "**3.** Using a `\"cross\"` merge with `materials.csv`: for every run, which is the **cheapest** steel "
             "grade (lowest yield) that gives SF ≥ 1.5? How many runs need S460? How many cannot be saved by any grade?",
     'materials = pd.read_csv(get_data("materials.csv"))\n\n# your code here\n',
     'materials = pd.read_csv(get_data("materials.csv"))\n'
     'check = df[["run_id", "max_stress_MPa"]].merge(materials, how="cross")\n'
     'check["sf"] = check["yield_MPa"] / check["max_stress_MPa"]\n'
     'ok = check[check["sf"] >= 1.5]\ncheapest = ok.loc[ok.groupby("run_id")["yield_MPa"].idxmin(), ["run_id", "material"]]\n'
     'print(cheapest["material"].value_counts())\n'
     'print(len(df) - len(cheapest), "runs cannot reach SF 1.5 with any grade")'),
]))

# --------------------------------------------------------------------------- Session 12
# Plots in small steps: scatter, histogram, box plot, line, bar, subplots, saving.
S.append(("session12-plots", "Plots: one question, one picture", [
    ("md", "**How this notebook works.** Each step has an **example** (just run it: Shift + Enter) "
           "and a **task** (write a few lines in the empty cell). Compare your plot with **✓ Expected**.\n\n"
           "**Run the setup cell first.** Every plot follows the same pattern:\n\n"
           "```python\nfig, ax = plt.subplots()\nax.something(x, y)\nax.set_xlabel(\"quantity, unit\")\n"
           "ax.set_ylabel(\"quantity, unit\")\nplt.show()\n```"),
    ("code", URL_SETUP + '\nimport numpy as np\nimport matplotlib.pyplot as plt\n\ndf = pd.read_csv(url)\n'
             'df["t_class"] = pd.cut(df["thickness_mm"], bins=[8, 12, 16, 20], labels=["8-12", "12-16", "16-20"])\n'
             'ok = df[df["safety_factor"] >= 1.5]\nfail = df[df["safety_factor"] < 1.5]\nprint(len(ok), len(fail))'),

    # ---------------------------------------------------------------- Part 1: scatter
    ("md", "## Part 1 — scatter\n\n### Step 1. A first scatter plot\n\n`ax.scatter(x, y)`: one point per run."),
    ("code", 'fig, ax = plt.subplots()\nax.scatter(df["thickness_mm"], df["max_stress_MPa"])\n'
             'ax.set_xlabel("thickness, mm")\nax.set_ylabel("max stress, MPa")\nplt.show()'),
    ("task", "**Task 1.** A scatter plot of `load_N` (x) against `max_stress_MPa` (y), with both axis labels "
             "and units.\n\n✓ Expected: the stress rises with the load, with a wide spread (the thickness differs)",
     "# your code here\n",
     'fig, ax = plt.subplots()\nax.scatter(df["load_N"], df["max_stress_MPa"])\nax.set_xlabel("load, N")\n'
     'ax.set_ylabel("max stress, MPa")\nplt.show()'),

    ("md", "### Step 2. A title with the message\n\n`s=10`: smaller points. `ax.set_title(\"...\")`: what should the "
           "reader see?"),
    ("task", "**Task 2.** The same plot with `s=10` and a title that says the message in a few words.\n\n"
             "✓ Expected: e.g. *Higher load, higher stress*",
     "# your code here\n",
     'fig, ax = plt.subplots()\nax.scatter(df["load_N"], df["max_stress_MPa"], s=10)\nax.set_xlabel("load, N")\n'
     'ax.set_ylabel("max stress, MPa")\nax.set_title("Higher load, higher stress")\nplt.show()'),

    ("md", "### Step 3. A limit line\n\n`ax.axhline(value)`: a horizontal line; `linestyle=\"--\"`: dashed."),
    ("task", "**Task 3.** A scatter plot of `thickness_mm` against `safety_factor`, with a dashed line at 1.5.\n\n"
             "✓ Expected: most thin plates (below 12 mm) lie below the line",
     "# your code here\n",
     'fig, ax = plt.subplots()\nax.scatter(df["thickness_mm"], df["safety_factor"], s=10)\n'
     'ax.axhline(1.5, color="black", linestyle="--")\nax.set_xlabel("thickness, mm")\nax.set_ylabel("safety factor")\n'
     'plt.show()'),

    ("md", "### Step 4. Two groups, two colours\n\nTwo `ax.scatter` calls, each with a `label=`; `ax.legend()` shows "
           "the labels. `ok` and `fail` are made in the setup cell."),
    ("code", 'fig, ax = plt.subplots()\nax.scatter(ok["load_N"], ok["max_stress_MPa"], s=10, label="OK")\n'
             'ax.scatter(fail["load_N"], fail["max_stress_MPa"], s=10, label="FAIL")\nax.set_xlabel("load, N")\n'
             'ax.set_ylabel("max stress, MPa")\nax.legend()\nplt.show()'),
    ("task", "**Task 4.** `thickness_mm` against `deflection_mm`, OK and FAIL in two colours, with a legend.\n\n"
             "✓ Expected: the large deflections are at thin plates, and they are mostly FAIL",
     "# your code here\n",
     'fig, ax = plt.subplots()\nax.scatter(ok["thickness_mm"], ok["deflection_mm"], s=10, label="OK")\n'
     'ax.scatter(fail["thickness_mm"], fail["deflection_mm"], s=10, label="FAIL")\nax.set_xlabel("thickness, mm")\n'
     'ax.set_ylabel("deflection, mm")\nax.legend()\nplt.show()'),

    ("md", "### Step 5. The deflection limit\n\nThe allowed deflection is 1 mm."),
    ("task", "**Task 5.** Add a dashed line at 1 mm to the plot of Task 4 (copy it). Then count the runs above "
             "the line.\n\n✓ Expected: `136`",
     "# your code here\n",
     'fig, ax = plt.subplots()\nax.scatter(ok["thickness_mm"], ok["deflection_mm"], s=10, label="OK")\n'
     'ax.scatter(fail["thickness_mm"], fail["deflection_mm"], s=10, label="FAIL")\n'
     'ax.axhline(1.0, color="black", linestyle="--", label="limit 1 mm")\nax.set_xlabel("thickness, mm")\n'
     'ax.set_ylabel("deflection, mm")\nax.legend()\nplt.show()\n\nprint((df["deflection_mm"] > 1.0).sum())'),

    # ---------------------------------------------------------------- Part 2: spread
    ("md", "## Part 2 — histogram and box plot\n\n### Step 6. A histogram\n\n`ax.hist(column, bins=30)`: 30 bars; "
           "each bar = how many runs fall into its range. `ax.axvline`: a vertical line."),
    ("code", 'fig, ax = plt.subplots()\nax.hist(df["safety_factor"], bins=30)\n'
             'ax.axvline(1.5, color="black", linestyle="--")\nax.set_xlabel("safety factor")\n'
             'ax.set_ylabel("number of runs")\nplt.show()'),
    ("task", "**Task 6.** A histogram of `max_stress_MPa` (30 bars) with a dashed line at the yield strength 355 MPa. "
             "How many runs are above it?\n\n✓ Expected: most runs below 400 MPa, a long tail to the right; `118` above",
     "# your code here\n",
     'fig, ax = plt.subplots()\nax.hist(df["max_stress_MPa"], bins=30)\nax.axvline(355, color="black", linestyle="--")\n'
     'ax.set_xlabel("max stress, MPa")\nax.set_ylabel("number of runs")\nplt.show()\n\n'
     'print((df["max_stress_MPa"] > 355).sum())'),

    ("md", "### Step 7. How was the plan filled?"),
    ("task", "**Task 7.** A histogram of `thickness_mm` with 12 bars. Is every thickness about equally common?\n\n"
             "✓ Expected: bars of similar height: the calculation plan covers 8–20 mm evenly",
     "# your code here\n",
     'fig, ax = plt.subplots()\nax.hist(df["thickness_mm"], bins=12)\nax.set_xlabel("thickness, mm")\n'
     'ax.set_ylabel("number of runs")\nplt.show()'),

    ("md", "### Step 8. A box plot\n\n`ax.boxplot([group1, group2, ...], tick_labels=[...])`: one box per group. "
           "The line in the box is the median."),
    ("code", 'thin = df[df["t_class"] == "8-12"]["max_stress_MPa"]\nmid = df[df["t_class"] == "12-16"]["max_stress_MPa"]\n'
             'thick = df[df["t_class"] == "16-20"]["max_stress_MPa"]\n\nfig, ax = plt.subplots()\n'
             'ax.boxplot([thin, mid, thick], tick_labels=["8-12", "12-16", "16-20"])\n'
             'ax.set_xlabel("thickness class, mm")\nax.set_ylabel("max stress, MPa")\nplt.show()'),
    ("task", "**Task 8.** A box plot of `safety_factor` per thickness class, with a dashed line at 1.5.\n\n"
             "✓ Expected: the medians rise (about 0.6, 1.4, 1.9); only the thickest class has its median above 1.5",
     "# your code here\n",
     'sf_thin = df[df["t_class"] == "8-12"]["safety_factor"]\nsf_mid = df[df["t_class"] == "12-16"]["safety_factor"]\n'
     'sf_thick = df[df["t_class"] == "16-20"]["safety_factor"]\n\nfig, ax = plt.subplots()\n'
     'ax.boxplot([sf_thin, sf_mid, sf_thick], tick_labels=["8-12", "12-16", "16-20"])\n'
     'ax.axhline(1.5, color="black", linestyle="--")\nax.set_xlabel("thickness class, mm")\n'
     'ax.set_ylabel("safety factor")\nplt.show()'),

    ("md", "### Step 9. OK against FAIL"),
    ("task", "**Task 9.** A box plot of `load_N` with two boxes: OK and FAIL.\n\n"
             "✓ Expected: the FAIL box lies much higher (median about 2200 N against 750 N)",
     "# your code here\n",
     'fig, ax = plt.subplots()\nax.boxplot([ok["load_N"], fail["load_N"]], tick_labels=["OK", "FAIL"])\n'
     'ax.set_ylabel("load, N")\nplt.show()'),

    # ---------------------------------------------------------------- Part 3: line, bar, saving
    ("md", "## Part 3 — line, bar, saving\n\n### Step 10. A line: a formula as a curve\n\n`ax.plot(x, y)`: points joined "
           "by a line. For a **function**, not for separate runs."),
    ("code", 't = np.linspace(8, 20, 50)\nstress = 6 * 1500 * 150 / (40 * t ** 2)\n\nfig, ax = plt.subplots()\n'
             'ax.plot(t, stress, label="1500 N")\nax.set_xlabel("thickness, mm")\nax.set_ylabel("beam stress, MPa")\n'
             'ax.legend()\nplt.show()'),
    ("task", "**Task 10.** Three curves in one plot: loads 1000, 2000 and 3000 N (three `ax.plot` calls, each with "
             "a `label`), and a dashed line at 355 MPa.\n\n"
             "✓ Expected: at 3000 N the beam stress stays above 355 MPa up to about 14 mm",
     "# your code here\n",
     'fig, ax = plt.subplots()\nfor F in [1000, 2000, 3000]:\n    ax.plot(t, 6 * F * 150 / (40 * t ** 2), label=f"{F} N")\n'
     'ax.axhline(355, color="black", linestyle="--", label="yield strength")\nax.set_xlabel("thickness, mm")\n'
     'ax.set_ylabel("beam stress, MPa")\nax.legend()\nplt.show()'),

    ("md", "### Step 11. A bar chart from `groupby`\n\n`ax.bar(names, values)`. The class names come from the index: "
           "`.index.astype(str)`."),
    ("code", 'mean_sf = df.groupby("t_class", observed=True)["safety_factor"].mean()\n\nfig, ax = plt.subplots()\n'
             'ax.bar(mean_sf.index.astype(str), mean_sf)\nax.set_xlabel("thickness class, mm")\n'
             'ax.set_ylabel("mean safety factor")\nplt.show()'),
    ("task", "**Task 11.** A bar chart of the mean `max_stress_MPa` per thickness class.\n\n"
             "✓ Expected: bars of about 567, 282 and 190 MPa",
     "# your code here\n",
     'mean_stress = df.groupby("t_class", observed=True)["max_stress_MPa"].mean()\nprint(mean_stress.round(0))\n\n'
     'fig, ax = plt.subplots()\nax.bar(mean_stress.index.astype(str), mean_stress)\n'
     'ax.set_xlabel("thickness class, mm")\nax.set_ylabel("mean max stress, MPa")\nplt.show()'),

    ("md", "### Step 12. Two plots side by side\n\n`plt.subplots(1, 2, figsize=(11, 4))`: 1 row, 2 plots: `ax[0]` "
           "and `ax[1]`. `plt.tight_layout()`: no overlapping labels."),
    ("task", "**Task 12.** Left: a histogram of `thickness_mm`; right: a histogram of `fillet_radius_mm` "
             "(12 bars each, labels with units).\n\n✓ Expected: both flat-ish: the plan covers both inputs evenly",
     "# your code here\n",
     'fig, ax = plt.subplots(1, 2, figsize=(11, 4))\nax[0].hist(df["thickness_mm"], bins=12)\n'
     'ax[0].set_xlabel("thickness, mm")\nax[0].set_ylabel("number of runs")\nax[1].hist(df["fillet_radius_mm"], bins=12)\n'
     'ax[1].set_xlabel("fillet radius, mm")\nplt.tight_layout()\nplt.show()'),

    ("md", "### Step 13. Saving\n\n`fig.savefig(\"name.png\", dpi=200, bbox_inches=\"tight\")`. The file appears in the "
           "*Files* panel on the left; right-click → *Download*."),
    ("task", "**Task 13.** Save the figure of Task 12 as `inputs.png`. Check that the file exists.\n\n"
             "✓ Expected: `True`",
     "import os\n\n# your code here\n",
     'import os\n\nfig.savefig("inputs.png", dpi=200, bbox_inches="tight")\nprint(os.path.exists("inputs.png"))'),

    # ---------------------------------------------------------------- Part 4: report figure
    ("md", "## Part 4 — a figure for a report, step by step\n\n**Goal:** one figure with two plots that answers "
           "*which runs fail?*"),
    ("task", "**Step 14.** Make load classes (`low`, `medium`, `high`; limits 200, 1000, 2000, 3000) and the share of "
             "FAIL runs per class in percent, as `share_fail`. Print it rounded.\n\n"
             "✓ Expected: `low 8`, `medium 64`, `high 97`",
     "# your code here\n",
     'df["F_class"] = pd.cut(df["load_N"], bins=[200, 1000, 2000, 3000], labels=["low", "medium", "high"])\n'
     'share_fail = (df["safety_factor"] < 1.5).groupby(df["F_class"], observed=True).mean() * 100\n'
     'print(share_fail.round(0))'),
    ("task", "**Step 15.** The left plot alone: `thickness_mm` against `load_N`, OK and FAIL in two colours, legend, "
             "labels.\n\n✓ Expected: FAIL in the top-left corner (thin and heavily loaded)",
     "# your code here\n",
     'fig, ax = plt.subplots()\nax.scatter(ok["thickness_mm"], ok["load_N"], s=10, label="OK")\n'
     'ax.scatter(fail["thickness_mm"], fail["load_N"], s=10, label="FAIL")\nax.set_xlabel("thickness, mm")\n'
     'ax.set_ylabel("load, N")\nax.legend()\nplt.show()'),
    ("task", "**Step 16.** The right plot alone: a bar chart of `share_fail` per load class.\n\n"
             "✓ Expected: three bars rising to almost 100 %",
     "# your code here\n",
     'fig, ax = plt.subplots()\nax.bar(share_fail.index.astype(str), share_fail)\nax.set_xlabel("load class")\n'
     'ax.set_ylabel("runs with SF < 1.5, %")\nplt.show()'),
    ("task", "**Step 17.** Both in one figure: `plt.subplots(1, 2, figsize=(11, 4))`, `ax[0]` and `ax[1]`. "
             "Add one title for the whole figure: `fig.suptitle(\"...\")`.\n\n"
             "✓ Expected: two plots side by side, one title above them",
     "# your code here\n",
     'fig, ax = plt.subplots(1, 2, figsize=(11, 4))\nax[0].scatter(ok["thickness_mm"], ok["load_N"], s=10, label="OK")\n'
     'ax[0].scatter(fail["thickness_mm"], fail["load_N"], s=10, label="FAIL")\nax[0].set_xlabel("thickness, mm")\n'
     'ax[0].set_ylabel("load, N")\nax[0].legend()\nax[1].bar(share_fail.index.astype(str), share_fail)\n'
     'ax[1].set_xlabel("load class")\nax[1].set_ylabel("runs with SF < 1.5, %")\n'
     'fig.suptitle("High load fails, unless the plate is thick")\nplt.tight_layout()\nplt.show()'),
    ("task", "**Step 18.** Save it as `which_runs_fail.png` and check that the file exists.\n\n✓ Expected: `True`",
     "# your code here\n",
     'fig.savefig("which_runs_fail.png", dpi=200, bbox_inches="tight")\nprint(os.path.exists("which_runs_fail.png"))'),

    # ---------------------------------------------------------------- Part 5: extra
    ("md", "## Part 5 — extra (optional)"),
    ("task", "**Extra 1.** Colour as a third variable: `sc = ax.scatter(x, y, c=df[\"safety_factor\"], cmap=\"viridis\")` "
             "and `fig.colorbar(sc, label=\"safety factor\")`. Plot `thickness_mm` against `load_N`, coloured by the "
             "safety factor. Use `vmax=5` so that a few very safe runs do not take all the colours.\n\n"
             "✓ Expected: the colour changes smoothly from the top left (low SF) to the bottom right (high SF)",
     "# your code here\n",
     'fig, ax = plt.subplots()\nsc = ax.scatter(df["thickness_mm"], df["load_N"], c=df["safety_factor"], cmap="viridis",\n'
     '                vmax=5, s=15)\nfig.colorbar(sc, label="safety factor")\nax.set_xlabel("thickness, mm")\n'
     'ax.set_ylabel("load, N")\nplt.show()'),
    ("task", "**Extra 2.** Predicted against calculated: compute the beam stress `6 * F * 150 / (40 * t**2)` for every "
             "run and plot it (y) against `max_stress_MPa` (x), with the line y = x (`ax.plot([0, 1500], [0, 1500], "
             "\"k--\")`).\n\n✓ Expected: all points **below** the line: the beam formula misses the weld "
             "stress concentration (Session 8)",
     "# your code here\n",
     'beam = 6 * df["load_N"] * 150 / (40 * df["thickness_mm"] ** 2)\nfig, ax = plt.subplots()\n'
     'ax.scatter(df["max_stress_MPa"], beam, s=10)\nax.plot([0, 1500], [0, 1500], "k--", label="perfect agreement")\n'
     'ax.set_xlabel("calculated stress, MPa")\nax.set_ylabel("beam formula, MPa")\nax.legend()\nplt.show()'),
    ("task", "**Extra 3.** pandas can plot directly: `df.plot.scatter(x=\"load_N\", y=\"deflection_mm\", s=10)` "
             "and `df[\"deflection_mm\"].plot.hist(bins=30)`. Try both. Good for a quick look; for a report use "
             "`fig, ax`.\n\n✓ Expected: two plots in two lines of code",
     "# your code here\n",
     'df.plot.scatter(x="load_N", y="deflection_mm", s=10)\nplt.show()\ndf["deflection_mm"].plot.hist(bins=30)\nplt.show()'),
]))

# --------------------------------------------------------------------------- Old Session 12: EDA (reworked as Session 13 next)
S.append(("session12-eda", "Exploratory analysis", [
    ("code", PANDAS_SETUP),
    ("md", "Full EDA of `bracket.csv` — finish with a findings list at the end."),
    ("task", "**1.** Distributions of all columns; which are skewed?",
     "# your code here\n",
     'num = df.select_dtypes("number")\nnum.hist(bins=30, figsize=(12, 6))\nplt.tight_layout()\n'
     'num.skew().round(2).sort_values()'),
    ("task", "**2.** Coverage: is there any region of (thickness, fillet radius) with few runs?",
     "# your code here\n",
     'pd.crosstab(pd.cut(df["thickness_mm"], [8, 11, 14, 17, 20], include_lowest=True),\n'
     '            pd.cut(df["fillet_radius_mm"], [1, 3, 5, 8], include_lowest=True))'),
    ("task", "**3.** Relationships: which input has the strongest effect on stress? On deflection?",
     "# your code here\n",
     'inputs = ["thickness_mm", "fillet_radius_mm", "load_N", "E_GPa"]\n'
     'df[inputs + ["max_stress_MPa", "deflection_mm"]].corr(method="spearman").loc[inputs, ["max_stress_MPa", "deflection_mm"]].round(2)'),
    ("task", "**4.** Physics: find a combination of inputs that makes **stress** linear "
             "(hint: nominal stress $6FL/(b t^2)$, and the fillet effect).",
     "# your code here\n",
     'df["nominal_MPa"] = 6 * df["load_N"] * 150 / (40 * df["thickness_mm"] ** 2)\n'
     'print("corr(stress, nominal):", df["max_stress_MPa"].corr(df["nominal_MPa"]).round(3))\n'
     'df["Kt"] = df["max_stress_MPa"] / df["nominal_MPa"]\n'
     'fig, ax = plt.subplots(1, 2, figsize=(11, 4))\n'
     'ax[0].scatter(df["nominal_MPa"], df["max_stress_MPa"], s=8)\n'
     'ax[0].set(xlabel="nominal stress 6FL/(bt²), MPa", ylabel="max stress, MPa")\n'
     'ax[1].scatter(df["fillet_radius_mm"], df["Kt"], s=8)\n'
     'ax[1].set(xlabel="fillet radius, mm", ylabel="Kt = max / nominal")\nplt.tight_layout()'),
    ("task", "**5.** Write 5 findings with numbers in a text cell. Commit the notebook.",
     "", None),
    ("answer", "Example: (1) SF and stress are right-skewed — a few thin, highly loaded runs dominate; "
               "(2) every thickness × radius cell has at least 15 runs — no empty region inside the plan; "
               "(3) load and thickness drive stress, thickness drives deflection; "
               "(4) stress ≈ Kt(r) × nominal stress — nearly linear in the nominal stress; "
               "(5) E barely matters for stress (statically determinate beam)."),
]))

# --------------------------------------------------------------------------- Extra: visualisation in more depth (outside the plan)
DATASHEET = '''\
import numpy as np

df["t_class"] = pd.cut(df["thickness_mm"], [8, 12, 16, 20], labels=["8–12", "12–16", "16–20"],
                       include_lowest=True)
nominal = 6 * df["load_N"] * 150 / (40 * df["thickness_mm"] ** 2)

fig, ax = plt.subplots(2, 2, figsize=(12, 9))

ax[0, 0].hist(df["safety_factor"], bins=40, range=(0, 6))
ax[0, 0].axvline(1, color="C1", ls="--", label="SF = 1 (yield)")
ax[0, 0].set(xlabel="safety factor, –", ylabel="number of runs", title="Safety factor")
ax[0, 0].legend()

groups = [g["max_stress_MPa"] for _, g in df.groupby("t_class", observed=True)]
ax[0, 1].boxplot(groups, tick_labels=["8–12", "12–16", "16–20"])
ax[0, 1].set(xlabel="thickness class, mm", ylabel="max stress, MPa", title="Stress by thickness")

sc = ax[1, 0].scatter(df["thickness_mm"], df["load_N"], c=df["safety_factor"].clip(0, 4), s=12, cmap="viridis")
tt, FF = np.meshgrid(np.linspace(8, 20, 100), np.linspace(200, 3000, 100))
cs = ax[1, 0].contour(tt, FF, 355 / (6 * FF * 150 / (40 * tt ** 2)), levels=[1.5], colors="k")
ax[1, 0].clabel(cs, fmt="SF 1.5 (nominal)")
fig.colorbar(sc, ax=ax[1, 0], label="safety factor (clipped at 4)")
ax[1, 0].set(xlabel="thickness, mm", ylabel="load, N", title="Design space")

ax[1, 1].scatter(df["max_stress_MPa"], nominal, s=8, alpha=.6)
lim = [0, df["max_stress_MPa"].max()]
ax[1, 1].plot(lim, lim, "k--", label="1:1")
ax[1, 1].set(xlabel="calculated max stress, MPa", ylabel="nominal formula, MPa",
             title="Nominal formula vs calculation")
ax[1, 1].legend()

fig.suptitle("Welded bracket — 300 calculation runs")
fig.tight_layout()
fig.savefig("datasheet.png", dpi=150)
fig.savefig("datasheet.pdf")'''

S.append(("extra-visualisation", "Visualisation in more depth", [
    ("code", PANDAS_SETUP),
    ("task", "Make a one-page **data sheet** figure for `bracket.csv` (2 × 2 subplots, saved as PNG and PDF):\n\n"
             "1. histogram of safety factor with the line SF = 1\n"
             "2. box plots of max stress per thickness class\n"
             "3. scatter thickness vs load, coloured by SF, with the SF = 1.5 contour of the nominal formula\n"
             "4. predicted (nominal formula) vs calculated stress with the 1:1 line\n\n"
             "All axes with units; one title for the whole figure.",
     "fig, ax = plt.subplots(2, 2, figsize=(12, 9))\n\n# your code here\n", DATASHEET),
    ("answer", "Note how far the nominal formula is from the calculation for small fillet radii: "
               "it does not include the stress concentration at the weld."),
]))

# --------------------------------------------------------------------------- Session 14
S.append(("session14-workshop", "Modules 1–2 workshop: from raw export to findings", [
    ("code", DATA_SETUP + "\n\nimport numpy as np\nimport pandas as pd\nimport matplotlib.pyplot as plt"),
    ("md", "**Option A — course data**: start from `bracket_raw.csv` only.  \n"
           "**Option B — your own data**: the same steps on results of your own calculations "
           "(only if the data may leave your organisation; otherwise anonymise or use Option A)."),
    ("task", "**1.** Produce a clean table identical in structure to `bracket.csv`; list every cleaning decision "
             "in a text cell.",
     'raw_path = get_data("bracket_raw.csv")\n\n# your code here (reuse clean_bracket from Session 10)\n',
     'raw_path = get_data("bracket_raw.csv")\n\n'
     'def to_number(col):\n    return pd.to_numeric(col.astype(str).str.replace(",", "."), errors="coerce")\n\n\n'
     'def clean_bracket(path):\n    """Read and clean a raw bracket export. Returns (clean DataFrame, report dict)."""\n'
     '    df = pd.read_csv(path, sep=";", decimal=",")\n    report = {"rows_in": len(df)}\n'
     '    for c in ["load_N", "max_stress_MPa"]:\n        df[c] = to_number(df[c])\n'
     '    n = len(df); df = df.drop_duplicates(); report["exact duplicate"] = n - len(df)\n'
     '    in_kN = df["load_N"] < 10; df.loc[in_kN, "load_N"] *= 1000; report["load fixed kN->N"] = int(in_kN.sum())\n'
     '    df["E_GPa"] = df["E_GPa"].fillna(200.0)\n'
     '    n = len(df); df = df[df["solver_status"] == "converged"]; report["not converged"] = n - len(df)\n'
     '    n = len(df); df = df[df["thickness_mm"].between(8, 20)]; report["thickness outside plan"] = n - len(df)\n'
     '    n = len(df); df = df.dropna(subset=["max_stress_MPa", "deflection_mm"]); report["missing output"] = n - len(df)\n'
     '    df["safety_factor"] = 355 / df["max_stress_MPa"]\n    report["rows_out"] = len(df)\n'
     '    return df.drop(columns="solver_status").reset_index(drop=True), report\n\n\n'
     'def validate(df):\n    assert df["run_id"].is_unique, "duplicate run IDs"\n'
     '    assert df.notna().all().all(), "missing values left"\n'
     '    assert df["thickness_mm"].between(8, 20).all(), "thickness out of plan range"\n'
     '    assert df["load_N"].between(200, 3000).all(), "load out of plan range (unit?)"\n'
     '    assert (df["max_stress_MPa"] > 0).all(), "non-positive stress"\n    return True\n\n\n'
     'df, report = clean_bracket(raw_path)\nvalidate(df)\nreference = pd.read_csv(get_data("bracket.csv"))\n'
     'print(list(df.columns) == list(reference.columns), len(df), "runs")\nreport'),
    ("task", "**2.** Which parameter has the strongest effect on the safety factor? Show it with one plot.",
     "# your code here\n",
     'inputs = ["thickness_mm", "fillet_radius_mm", "load_N", "E_GPa"]\n'
     'effect = df[inputs].corrwith(df["safety_factor"], method="spearman").round(2)\nprint(effect)\n'
     'fig, ax = plt.subplots(figsize=(6, 4))\n'
     'sc = ax.scatter(df["load_N"], df["safety_factor"], c=df["thickness_mm"], s=10, cmap="viridis")\n'
     'fig.colorbar(sc, label="thickness, mm")\nax.axhline(1.5, color="k", ls="--", lw=1)\n'
     'ax.set(xlabel="load, N", ylabel="safety factor, –", ylim=(0, 6), title="Safety factor vs load")'),
    ("answer", "Load has the strongest (negative) effect, then thickness (positive); the fillet radius matters less "
               "and E not at all. Colouring by thickness shows the second effect in the same plot."),
    ("task", "**3.** Which runs are borderline (1 ≤ SF < 1.5)? Save them to `borderline.csv`.",
     "# your code here\n",
     'borderline = df[df["safety_factor"].between(1, 1.5, inclusive="left")]\n'
     'borderline.to_csv("borderline.csv", index=False)\nlen(borderline)'),
    ("task", "**4.** Make the 2 × 2 data sheet figure (Session 13).",
     "# your code here\n", DATASHEET),
    ("md", "**Checklist** ☐ restart-and-run-all ☐ every cleaning step explained ☐ `validate()` passes "
           "☐ units on every axis ☐ notebook, `bracket.py`, `requirements.txt` committed and pushed"),
]))


# =========================================================================== NEW COURSE (from Dec 2026)
# Colab-centred and inductive: run → what do you see → predict → 🔍 the pitfall in pure Python → your turn.
# --------------------------------------------------------------------------- Session 2
PEOPLE_SETUP = ('# Setup: run this cell first\nimport pandas as pd\n\n'
                'url = "https://squatandrope.github.io/ML-engineers-2026/data/people.csv"')

S.append(("session02-first-table", "A first table: people, rows and types", [
    ("md", "**First: save your own copy.** *File → Save a copy in Drive* (*Файл → Зберегти копію на Диску*). "
           "A new tab opens with \"Copy of session02-first-table\": work there. Without a copy, your work is lost "
           "when you close the tab. Your copy is in the folder **Colab Notebooks** on your Google Drive.\n\n"
           "**How this notebook works.** Run the cells from the top: click a cell and press **Shift + Enter**. "
           "Some cells are examples: just run them and look. Some are **tasks**: write 1–2 lines in the empty "
           "cell and compare with **✓ Expected**.\n\n"
           "Some cells give an **error on purpose**. That is part of the lesson: read the **last line** of the message."),
    ("code", PEOPLE_SETUP),

    # ---------------------------------------------------------------- Part 1: a table from a file
    ("md", "## Part 1 — a table from a file\n\n### Step 1. One line, one table\n\n"
           "The setup cell did `import pandas as pd`: it brings in **pandas**, a library for tables, under the "
           "short name `pd`. Everyone uses this name, so code from the internet looks the same as yours.\n\n"
           "`pd.read_csv(url)` reads a CSV file into a **table** (*таблиця*). We call the table `df` (*data frame*)."),
    ("code", "df = pd.read_csv(url)\ndf"),
    ("task", "**Task 1.** How many rows and columns does the table have? Run `df.shape`.\n\n"
             "✓ Expected: `(13, 6)`: 13 rows, 6 columns",
     "# your code here\n", "df.shape"),

    ("md", "### Step 2. The first and the last rows\n\n`df.head()` shows the first 5 rows. "
           "With a big file you never print everything: you look at a few rows."),
    ("code", "df.head()"),
    ("task", "**Task 2.** Show the **last 3** rows with `df.tail(3)`. Have you seen the last name before?\n\n"
             "✓ Expected: Oleh Savchenko, Kateryna Rudenko, Taras Melnyk. Taras Melnyk is in the table **twice** "
             "(we come back to this in Session 5)",
     "# your code here\n", "df.tail(3)"),
    ("md", "**A big table.** Our table is small, so `df` shows it whole. Run the next cell: a table with "
           "800 rows (our data from Session 5). With more than 60 rows pandas shows only the **first 5** and the "
           "**last 5** rows, `…` in between, and the size at the bottom. Nothing is lost: only the display is short."),
    ("code", 'big = pd.read_csv("https://squatandrope.github.io/ML-engineers-2026/data/inspections_raw.csv")\nbig'),
    ("task", "**Task 2b.** How many rows and columns does `big` really have?\n\n✓ Expected: `(819, 12)`",
     "# your code here\n", "big.shape"),

    ("md", "### Step 3. One column\n\n`df[\"name of the column\"]`: the name in quotes, written exactly."),
    ("code", 'df["years_experience"]'),
    ("task", "**Task 3.** Show the column `city`.\n\n✓ Expected: 13 cities; some look strange "
             "(`kyiv `, ` KYIV`): Session 3",
     "# your code here\n", 'df["city"]'),

    ("md", "### Step 4. A number from a column"),
    ("code", 'print(df["years_experience"].mean())'),
    ("task", "**Task 4.** The longest and the shortest experience: `.max()` and `.min()`.\n\n✓ Expected: `25` and `4`",
     "# your code here\n", 'print(df["years_experience"].max())\nprint(df["years_experience"].min())'),

    # ---------------------------------------------------------------- Part 2: the pitfall
    ("md", "## Part 2 — something is wrong\n\n### Step 5. Add up the heights\n\n"
           "**Predict first:** the heights are around 170 cm, there are 13 people. "
           "About how much should the sum be? Write your guess, then run the cell."),
    ("code", 'df["height_cm"].sum()'),
    ("task", "**Task 5.** Is the result a number? What did pandas do with the heights?", None, None),
    ("answer", "It is not a number but one long text: `'172181165175 cm178…'`. pandas **glued the texts together** "
               "instead of adding numbers."),

    ("md", "### Step 6. 🔍 The same thing without pandas\n\nRun each line. Then change the numbers and run again."),
    ("code", 'print("172" + "181")\nprint(172 + 181)\nprint(type("172"), type(172))'),
    ("task", "**Task 6.** Predict, then run: `\"12\" * 3` and `int(\"12\") * 3`.\n\n"
             "✓ Expected: `'121212'` and `36`",
     "# your code here\n", 'print("12" * 3)\nprint(int("12") * 3)'),
    ("md", "**The rule:** the **type** decides what `+` and `*` do. Text + text = text glued together. "
           "Number + number = a sum. It looks the same on the screen: `172` and `\"172\"`."),

    ("md", "### Step 7. Which columns are text?\n\n`df.dtypes` shows the type of every column. "
           "\n\n| pandas shows | It means | Python (Session 1) |\n|---|---|---|\n"
           "| `int64` | whole numbers | `int` |\n| `float64` | decimal numbers | `float` |\n"
           "| `object` | **anything**: in practice, text | `str` |\n\n"
           "`64`: each number gets 64 bits of memory. For us `int64` is simply `int`. "
           "`object` = a box for **anything**. pandas 2 has no special type for text, so text goes "
           "into `object`: for text columns, and when numbers and text got **mixed**. "
           "**Warning sign:** `object` on a column that should hold numbers. "
           "The last line, `dtype: object`, is about the list of types itself: skip it.\n\n"
           "**Which pandas?** Colab has pandas 2.2: text shows as `object`. On your own computer (VS Code) you will "
           "probably install pandas 3: there text shows as `str`. Same meaning. Check: `pd.__version__`."),
    ("code", "print(pd.__version__)\ndf.dtypes"),
    ("task", "**Task 7.** Which column is a number? Which columns are text, but should be numbers?\n\n"
             "✓ Expected: only `years_experience` is a number. `height_cm` should be a number too",
     None, None),

    ("md", "### Step 8. Turn the column into numbers\n\n`.astype(int)` turns every value into a whole number, "
           "like `int(\"172\")` in Session 1. **This cell gives an error on purpose.**"),
    ("code", 'df["height_cm"].astype(int)'),
    ("task", "**Task 8.** Read the **last line** of the error. Which value could Python not turn into a number? "
             "Find that person in the table.\n\n✓ Expected: `'175 cm'`: Andrii Bondarenko (index 3)",
     "# your code here\n", 'df["height_cm"]'),
    ("md", "**One** value with text turns the **whole column** into text. That is why the sum glued everything."),

    # ---------------------------------------------------------------- Part 3: the fix
    ("md", "## Part 3 — fix it\n\n### Step 9. Replace the bad value, then change the type\n\n"
           "`.replace(\"175 cm\", \"175\")` swaps this one value. The `df[\"height_cm\"] = …` on the left "
           "**stores** the result back in the table."),
    ("code", 'df["height_cm"] = df["height_cm"].replace("175 cm", "175")\n'
             'df["height_cm"] = df["height_cm"].astype(int)\ndf.dtypes'),
    ("task", "**Task 9.** Now add up the heights again, and take the mean (1 decimal: `.round(1)`).\n\n"
             "✓ Expected: sum `2260`, mean `173.8`",
     "# your code here\n", 'print(df["height_cm"].sum())\nprint(df["height_cm"].mean().round(1))'),
    ("task", "**Task 10.** The mean height in **metres** (2 decimals).\n\n✓ Expected: `1.74`",
     "# your code here\n", 'print((df["height_cm"].mean() / 100).round(2))'),
    ("task", "**Task 11.** `birth_date` is text too. Run `df[\"birth_date\"].max()`. Who is the youngest person? "
             "Why does it work on text here?\n\n✓ Expected: `'1996-06-16'`: Kateryna Rudenko",
     "# your code here\n", 'df["birth_date"].max()'),
    ("answer", "Text is compared **letter by letter**, from the left. In the form year-month-day this gives the "
               "right order by chance. With `16.06.1996` it would not: real dates are a topic of their own."),
    ("task", "**Task 12.** **Predict first:** is the original value `\"175 cm\"` still in `df`? Check row 3 with "
             "`df[\"height_cm\"][3]`. Then read the file again and check row 3 there.\n\n"
             "✓ Expected: `175` in `df`; `'175 cm'` in the file",
     "# your code here\n", 'print(df["height_cm"][3])\nprint(pd.read_csv(url)["height_cm"][3])'),
    ("answer", "`df[\"height_cm\"] = …` **overwrote** the column: the old values are gone from `df`. The file did "
               "not change, so reading it again brings them back. Later (Session 8) we keep the raw data and "
               "change a **copy**."),

    # ---------------------------------------------------------------- Part 4: what happened
    ("md", "## Part 4 — what happened?\n\n"
           "- `pd.read_csv(url)` → a table; `df.shape`, `df.head()`, `df.tail()` → look at it\n"
           "- `df[\"column\"]` → one column; `.sum()`, `.mean()`, `.max()`, `.min()` → one number\n"
           "- `df.dtypes` → the type of every column. **Check it before you calculate.**\n"
           "- one text value makes the whole column text: `+` then glues instead of adding\n"
           "- `.astype(int)` changes the type; its error message names the value that does not fit\n"
           "- `df[\"column\"] = …` overwrites the column in `df`; the file stays as it was\n\n"
           "**Add to *My commands*:** `pd.read_csv`, `df.dtypes`, `.astype(int)`, each with your own example."),

    # ---------------------------------------------------------------- Part 5: at home
    ("md", "## Part 5 — at home\n\n"
           "**On our data (15 min).** Load the file again from the top (Runtime → Restart session, then run all). "
           "Without looking at your notes: find the column with the problem, find the bad value, fix it, "
           "and compute the mean height.\n\n"
           "**On your own data (15 min).** Take a table from your work.\n\n"
           "⚠️ **Do not upload work files to Colab**: Colab runs on Google's computers. Until Python is installed "
           "on your own computer (before Session 5), open the file in Excel and answer on paper:\n\n"
           "1. How many rows and columns does it have?\n"
           "2. Which columns **should** be numbers?\n"
           "3. Is there a value in such a column that is not a pure number (a unit, a comma, `n/a`, a note)?\n\n"
           "Bring the **answers**, not the file. Next time we start with: *what did you find?*"),

    # ---------------------------------------------------------------- Part 6: extra
    ("md", "## Part 6 — extra (optional)"),
    ("task", "**Extra 1.** `df.describe()` gives several numbers for every number column at once. "
             "Which columns does it show?\n\n✓ Expected: `height_cm` and `years_experience` (after the fix)",
     "# your code here\n", "df.describe()"),
    ("task", "**Extra 2.** `df.info()`: rows, columns, types and how many values are filled in, in one view.",
     "# your code here\n", "df.info()"),
    ("task", "**Extra 3.** Make a new column: the height in metres. "
             "`df[\"height_m\"] = df[\"height_cm\"] / 100`. Show the table.\n\n"
             "✓ Expected: a 7th column, e.g. `1.72` for Olena Kovalenko",
     "# your code here\n", 'df["height_m"] = df["height_cm"] / 100\ndf.head()'),
    ("task", "**Extra 4.** `pd` is only a nickname. Run `import pandas as tables` and read the file with "
             "`tables.read_csv(url)`. Does it work? Why do we still write `pd`?\n\n✓ Expected: `(13, 6)`: it works",
     "# your code here\n", 'import pandas as tables\ntables.read_csv(url).shape'),
    ("answer", "Any name works. `pd` is a habit of the whole pandas community: the documentation, Stack Overflow "
               "and chatbots all write `pd`, so their code reads the same as yours."),
]))


# --------------------------------------------------------------------------- Session 3
SAVE_COPY = ("**First: save your own copy.** *File → Save a copy in Drive* (*Файл → Зберегти копію на Диску*). "
             "A new tab opens with \"Copy of …\": work there. Without a copy, your work is lost when you close the tab. "
             "Your copy is in the folder **Colab Notebooks** on your Google Drive.\n\n")

S.append(("session03-text", "Text: cleaning names and categories", [
    ("md", SAVE_COPY + "**How this notebook works.** Run the cells from the top with **Shift + Enter**. "
           "Examples: run them and look. **Tasks**: write 1–2 lines and compare with **✓ Expected**. "
           "Where it says **Predict**, write your guess first, then run."),
    ("code", PEOPLE_SETUP + "\n\ndf = pd.read_csv(url)\ndf"),

    # ---------------------------------------------------------------- Part 1: how many cities?
    ("md", "## Part 1 — how many cities?\n\n### Step 1. Count the values\n\n"
           "`.value_counts()` counts how often each value appears in a column."),
    ("code", 'df["department"].value_counts()'),
    ("task", "**Task 1.** **Predict first:** the 13 people live in how many cities? Then count the values "
             "of `city`.\n\n✓ Expected: 9 rows. But there are only 5 cities: Kyiv, Kharkiv, Odesa, Lviv, Dnipro",
     "# your code here\n", 'df["city"].value_counts()'),

    ("md", "### Step 2. See every value exactly\n\n`.value_counts()` does not show spaces. "
           "`.unique()` shows each different value once, **in quotes**: now you see the spaces."),
    ("code", 'df["city"].unique()'),
    ("task", "**Task 2.** How many different values does `city` have? Use `.nunique()` (number of unique values).\n\n"
             "✓ Expected: `9`",
     "# your code here\n", 'df["city"].nunique()'),

    # ---------------------------------------------------------------- Part 2: text in pure Python
    ("md", "## Part 2 — 🔍 text without pandas\n\n### Step 3. Text is compared letter by letter\n\n"
           "For Python, `\"Kyiv\"` and `\"kyiv\"` are two different texts. A space is a letter too."),
    ("code", 'print("Kyiv" == "Kyiv")\nprint("Kyiv" == "kyiv")\nprint("Kyiv" == "Kyiv ")\nprint(len("Kyiv "))'),
    ("task", "**Task 3.** **Predict, then run:** `\" KYIV\" == \"KYIV\"` and `len(\" KYIV\")`.\n\n"
             "✓ Expected: `False` and `5`",
     "# your code here\n", 'print(" KYIV" == "KYIV")\nprint(len(" KYIV"))'),

    ("md", "### Step 4. Methods: tools that text carries with it\n\n"
           "`.strip()`: remove spaces at both ends. `.lower()`: small letters. `.upper()`: capitals. "
           "`.title()`: First Letter Capital. You can chain them: `.strip().title()`."),
    ("code", 'city = " KYIV"\nprint(city.strip())\nprint(city.lower())\nprint(city.strip().title())'),
    ("task", "**Task 4.** Turn `\"kyiv \"` into `\"Kyiv\"` with one line.\n\n✓ Expected: `Kyiv`",
     "# your code here\n", 'print("kyiv ".strip().title())'),

    ("md", "### Step 5. The trap of the day\n\n**Predict:** after the first line below, what does `print(city)` show?"),
    ("code", 'city = " KYIV"\ncity.strip()\nprint(city)'),
    ("task", "**Task 5.** The spaces are still there. Make the change **stick**: store the result back in `city`, "
             "then print it.\n\n✓ Expected: `Kyiv`",
     "# your code here\n", 'city = " KYIV"\ncity = city.strip().title()\nprint(city)'),
    ("md", "**The rule:** a method gives you a **new** text. The old text does not change. "
           "To keep the result, store it: `city = city.strip()`."),

    # ---------------------------------------------------------------- Part 3: the whole column
    ("md", "## Part 3 — the whole column\n\n### Step 6. A column is a Series: a vector\n\n"
           "One column, `df[\"years_experience\"]`, is a **Series**. Think of a vector from algebra: "
           "**v** = (v₁, v₂, …, v₁₃), plus an **index**: the row numbers 0–12. "
           "The whole table `df` is like a matrix: its columns are vectors of the same length."),
    ("code", 'exp = df["years_experience"]\nprint(type(exp))\nprint(len(exp))'),
    ("md", "Colab writes `pandas.core.series.Series`: the long name of the same thing. "
           "As 12·**v** multiplies **every component**, `exp * 12` works on every value:"),
    ("code", "exp * 12   # experience in months"),
    ("task", "**Task 6.** **Predict first:** `\" KYIV\".strip()` works on one text. What does "
             "`df[\"city\"].strip()` give? Run it.\n\n"
             "✓ Expected: `AttributeError: 'Series' object has no attribute 'strip'`. "
             "`.strip()` is a tool of **one** text; a vector of 13 texts does not have it",
     "# your code here\n", '# df["city"].strip()   # AttributeError'),

    ("md", "### Step 7. `.str`: the same method on every value\n\n"
           "`df[\"city\"].str.strip()` does `.strip()` on each of the 13 values: on every component of the vector."),
    ("code", 'df["city"].str.strip()'),
    ("task", "**Task 7.** **Predict:** how many different cities does `df[\"city\"]` have now? Check with `.nunique()`.\n\n"
             "✓ Expected: still `9`",
     "# your code here\n", 'df["city"].nunique()'),
    ("answer", "Step 7 only **showed** the result. `df` did not change: the same trap as in Step 5."),

    ("md", "### Step 8. Store it\n\n`df[\"city\"] = …` stores the result back in the table (as in Session 2)."),
    ("code", 'df["city"] = df["city"].str.strip()\ndf["city"].unique()'),
    ("task", "**Task 8.** Still 8 values: `Kyiv`, `kyiv`, `KYIV`. Add `.str.title()`, store it, and count the cities.\n\n"
             "✓ Expected: `Kyiv 5`, `Kharkiv 3`, `Lviv 2`, `Odesa 2`, `Dnipro 1`",
     "# your code here\n", 'df["city"] = df["city"].str.title()\ndf["city"].value_counts()'),

    ("md", "### Step 9. The names"),
    ("task", "**Task 9.** Clean the column `name` the same way (spaces, then First Letter Capital) and show it.\n\n"
             "✓ Expected: `Ivan Petrenko` and `Dmytro Kravchenko` now look like the others",
     "# your code here\n", 'df["name"] = df["name"].str.strip().str.title()\ndf["name"]'),
    ("task", "**Task 10.** Count the values of `name`. Who is in the table twice?\n\n"
             "✓ Expected: `Taras Melnyk 2` (duplicates: Session 5)",
     "# your code here\n", 'df["name"].value_counts()'),

    # ---------------------------------------------------------------- Part 4: pieces of text
    ("md", "## Part 4 — pieces of text\n\n### Step 10. Positions, as in Session 1\n\n"
           "`[0:4]` or `[:4]`: from position 0 up to (not including) 4. On a column: `.str[:4]`."),
    ("code", 'print("S355JR"[1:4])\nprint("1988-04-12"[:4])\ndf["birth_date"].str[:4]'),
    ("task", "**Task 11.** The year of birth is still **text** (`object`). Make it a number with `.astype(int)` "
             "(Session 2) and store it in a new column `birth_year`. Then compute `age = 2026 - birth_year` and "
             "its mean (1 decimal).\n\n✓ Expected: mean age `38.7`",
     "# your code here\n",
     'df["birth_year"] = df["birth_date"].str[:4].astype(int)\ndf["age"] = 2026 - df["birth_year"]\n'
     'print(df["age"].mean().round(1))'),
    ("task", "**Task 12.** The oldest and the youngest age.\n\n✓ Expected: `50` and `30`",
     "# your code here\n", 'print(df["age"].max())\nprint(df["age"].min())'),

    # ---------------------------------------------------------------- Part 5: what happened
    ("md", "## Part 5 — what happened?\n\n"
           "- for Python, `\"Kyiv\"`, `\"kyiv \"` and `\" KYIV\"` are **three different texts**: case and spaces count\n"
           "- `.value_counts()` shows the problem (too many groups); `.unique()` shows the values in quotes\n"
           "- a method gives a **new** text; the old one stays. Store it: `df[\"city\"] = df[\"city\"].str.strip()`\n"
           "- one column = a **Series**: a vector of values with an index\n"
           "- `.str.something()`: the text method on every value of the column\n"
           "- `.str[:4]`: a piece of every value\n\n"
           "**Add to *My commands*:** `.value_counts()`, `.str.strip()` / `.str.title()`, `.str[:4]`, "
           "each with your own example."),

    # ---------------------------------------------------------------- Part 6: at home
    ("md", "## Part 6 — at home\n\n"
           "**On our data (15 min).** Restart the session (*Runtime → Restart session*) and run the setup cell. "
           "Without your notes: clean `city` and `name` and check with `.value_counts()`. "
           "Then write the column `department` in capitals (`.str.upper()`).\n\n"
           "**On your own data (15 min).** Take a table from your work. ⚠️ **Do not upload work files to Colab.** "
           "Open the file in Excel, choose one text column (a type of equipment, a status, a place) and answer on paper:\n\n"
           "1. How many different values does it have?\n"
           "2. Are some of them the **same thing written differently** (case, spaces, abbreviations)?\n"
           "3. Write down two examples.\n\n"
           "Bring the **answers**, not the file."),

    # ---------------------------------------------------------------- Part 7: extra
    ("md", "## Part 7 — extra (optional)"),
    ("task", "**Extra 1.** `.str.split()` cuts a text at the spaces into a list; `.str[-1]` takes its last element. "
             "Make a column `last_name`.\n\n✓ Expected: `Kovalenko`, `Petrenko`, …",
     "# your code here\n", 'df["last_name"] = df["name"].str.split().str[-1]\ndf["last_name"]'),
    ("task", "**Extra 2.** `.str.contains(\"enko\")` gives `True` / `False` for every name. How many last names "
             "contain `enko`? (`True` counts as 1.)\n\n✓ Expected: `9`",
     "# your code here\n", 'print(df["name"].str.contains("enko").sum())'),
    ("task", "**Extra 3.** `.str.len()`: the length of every text. What is the longest city name?\n\n"
             "✓ Expected: `7` letters (Kharkiv)",
     "# your code here\n", 'print(df["city"].str.len().max())'),
]))


# --------------------------------------------------------------------------- Session 4
SIGNAL_SETUP = ('# Setup: run this cell first\nimport numpy as np\nimport pandas as pd\n\n'
                'url = "https://squatandrope.github.io/ML-engineers-2026/data/vibration_signal.csv"')

S.append(("session04-numpy", "NumPy: thousands of numbers at once", [
    ("md", SAVE_COPY + "**How this notebook works.** Run the cells from the top with **Shift + Enter**. "
           "Examples: run them and look. **Tasks**: write 1–2 lines and compare with **✓ Expected**. "
           "Where it says **Predict**, write your guess first, then run."),
    ("code", SIGNAL_SETUP + "\n\nsig = pd.read_csv(url)\nsig.head()"),

    # ---------------------------------------------------------------- Part 1: the signal
    ("md", "## Part 1 — one sensor, many numbers\n\n### Step 1. What is in the file?\n\n"
           "One vibration sensor on a pump. `time_s`: the time in seconds. "
           "`acceleration_g`: the acceleration in **g** (1 g = 9.81 m/s²)."),
    ("task", "**Task 1.** How many rows does the table have? Use `.shape` (Session 2).\n\n"
             "✓ Expected: `(100000, 2)`: 100 000 rows (measurements) and 2 columns",
     "# your code here\n", "sig.shape"),
    ("md", "`.shape` has **no** brackets: it is something the table **has** (an attribute). "
           "`.head()` has brackets: something the table **does** (a method)."),
    ("task", "**Task 2.** How long is the recording? Print the largest value of `time_s` (`.max()`, Session 2).\n\n"
             "✓ Expected: `9.9999`: 10 seconds, so 10 000 measurements per second",
     "# your code here\n", 'print(sig["time_s"].max())'),

    ("md", "### Step 2. Look at it\n\nOne line draws the signal. We learn plots later: for now, run it and look."),
    ("code", 'sig.plot(x="time_s", y="acceleration_g")'),
    ("task", "**Task 3.** Look at the plot. How many sharp peaks (impacts) do you see, and at about which seconds?\n\n"
             "✓ Expected: 5 impacts, at about 1.3, 3.8, 5.1, 7.6 and 9.2 s",
     "", None),

    # ---------------------------------------------------------------- Part 2: list vs array
    ("md", "## Part 2 — 🔍 a list is not an array\n\n### Step 3. Convert g to m/s²\n\n"
           "Here are the first 5 values, typed as a Python **list** (Session 1). To get m/s², we want to "
           "multiply **every** value by 9.81. First a warm-up: what does `*` do to a list?"),
    ("task", "**Task 4.** **Predict, then run:** `[1, 2] * 2` and `[0.5, 1.0] * 3`.\n\n"
             "✓ Expected: `[1, 2, 1, 2]` and `[0.5, 1.0, 0.5, 1.0, 0.5, 1.0]`: the list is **repeated**, "
             "not multiplied",
     "# your code here\n", "print([1, 2] * 2)\nprint([0.5, 1.0] * 3)"),
    ("md", "`* 2` on a list: the list **twice**. No error, and the result looks fine, but it is not maths.\n\n"
           "**Predict:** so what does `first * 9.81` give? The list repeated 9.81 times?"),
    ("code", "first = [-0.0021, 0.1737, -0.1261, 0.3883, 0.2951]\nfirst * 9.81"),
    ("md", "An error: `can't multiply sequence by non-int of type 'float'`. A list (*sequence*) can be repeated "
           "only a **whole** number of times (`int`). 9.81 times is impossible.\n\n"
           "The error is the **lucky** case. `first * 2` gives no error: 10 values instead of 5, and nobody notices."),

    ("md", "### Step 4. A NumPy array: maths on every number\n\n"
           "`np.array(list)` turns a list into an **array** (масив). On an array, `* 9.81` multiplies "
           "**every** number."),
    ("code", "print(np.array([1, 2]) * 2)"),
    ("task", "**Task 5.** Convert the 5 values to m/s² with an array.\n\n"
             "1. Turn the list `first` into an array and store it as `a5`.\n"
             "2. Print `a5` multiplied by 9.81.\n\n"
             "✓ Expected: `[-0.020601  1.703997 -1.237041  3.809223  2.894931]`",
     "# your code here\n", "a5 = np.array(first)\nprint(a5 * 9.81)"),

    ("md", "### Step 5. An array has one type\n\nAll numbers in an array have **the same type**. "
           "**Predict** each line, then run."),
    ("code", 'print(np.array([1, 2.5]))\nprint(np.array([1, "2"]))'),
    ("task", "**Task 6.** **Predict, then run:** `np.array([1.5, \"2 g\"])`. Which problem from Session 2 "
             "is this?\n\n"
             "✓ Expected: `'1.5'` and `'2 g'`, both in quotes: **both** are text now. The same as `\"175 cm\"`, "
             "which made the whole `height_cm` column text",
     "# your code here\n", 'np.array([1.5, "2 g"])'),
    ("md", "**The rule:** a list repeats with `*`, an array calculates. An array has one type: one text "
           "makes **all** values text."),

    # ---------------------------------------------------------------- Part 3: the whole signal
    ("md", "## Part 3 — 100 000 numbers at once\n\n### Step 6. A column as an array\n\n"
           "`.to_numpy()` gives the values of a column as a NumPy array. A pandas **number** column **is** a NumPy array inside."),
    ("code", 'a = sig["acceleration_g"].to_numpy()\nt = sig["time_s"].to_numpy()\nprint(type(a))\nprint(a.size)\nprint(a)'),
    ("task", "**Task 7.** Convert the whole signal to m/s².\n\n"
             "1. Multiply `a` by 9.81 and store the result as `a_ms2` (as `a5 * 9.81` in Step 4).\n"
             "2. Print three numbers of `a_ms2`: the **mean**, the **largest** and the **smallest** value. "
             "Round each to 2 decimals with `.round(2)`.\n\n"
             "✓ Expected: mean `0.01`, largest `33.97`, smallest `-33.42`. The mean is about 0: the pump shakes "
             "back and forth",
     "# your code here\n",
     "a_ms2 = a * 9.81\nprint(a_ms2.mean().round(2))\nprint(a_ms2.max().round(2))\nprint(a_ms2.min().round(2))"),
    ("md", "100 000 multiplications in one line, without a loop, in a fraction of a second."),

    ("md", "### Step 7. A condition: `True` / `False` for every number\n\n"
           "`a_ms2 > 15` compares **every** value with 15. `True` counts as 1, so `.sum()` counts them."),
    ("code", "is_impact = a_ms2 > 15\nprint(is_impact)\nprint(is_impact.sum())"),
    ("md", "`a_ms2[is_impact]` keeps only the values where `is_impact` is `True`."),
    ("code", "a_ms2[is_impact]"),
    ("task", "**Task 8.** **When** were the values above 15 m/s²? Use the same `is_impact` on the time array `t`, "
             "as `a_ms2[is_impact]` above.\n\n"
             "✓ Expected: 48 times, all near 1.3, 3.8, 5.1, 7.6 and 9.2 s: the 5 impacts from the plot",
     "# your code here\n", "t[is_impact]"),
    ("task", "**Task 9.** What percent of all measurements is above 15 m/s²?\n\n"
             "1. `is_impact.mean()` gives the share of `True`, from 0 to 1.\n"
             "2. Multiply it by 100 to get %, and round to 3 decimals.\n\n✓ Expected: `0.048` %",
     "# your code here\n", "print((is_impact.mean() * 100).round(3))"),

    # ---------------------------------------------------------------- Part 4: pandas and NumPy
    ("md", "## Part 4 — pandas and NumPy\n\n### Step 8. The same numbers\n\n"
           "pandas keeps every **number** column as a NumPy array. That is why `df[\"col\"].mean()` and `.max()` "
           "worked in Session 2. A text column is different: NumPy cannot calculate with text."),
    ("task", "**Task 10.** Print two means, 3 decimals each: of the pandas column `sig[\"acceleration_g\"]` "
             "and of the array `a`. Are they the same?\n\n"
             "✓ Expected: both `0.001`: the same numbers inside",
     "# your code here\n", 'print(sig["acceleration_g"].mean().round(3))\nprint(a.mean().round(3))'),

    # ---------------------------------------------------------------- Part 5: what happened
    ("md", "## Part 5 — what happened?\n\n"
           "- a **list** repeats with `*` and cannot do `* 9.81`; a NumPy **array** calculates on every number\n"
           "- an array has **one type**: one text makes all values text (like `object` in pandas)\n"
           "- `.to_numpy()`: a column as an array; a pandas **number** column is a NumPy array inside\n"
           "- `a > 15`: `True` / `False` for every value; `.sum()` counts, `a[a > 15]` keeps them\n"
           "- the same condition works on another array of the same length: `t[a > 15]`\n\n"
           "**Add to *My commands*:** `np.array()`, `.to_numpy()`, `a[a > limit]`, each with your own example."),

    # ---------------------------------------------------------------- Part 6: at home
    ("md", "## Part 6 — at home\n\n"
           "**On our data (15 min).** Restart the session (*Runtime → Restart session*) and run the setup cell. "
           "Without your notes: take `time_s` and `acceleration_g` as arrays, convert to m/s², count the "
           "measurements **below −15** m/s². When did they happen?\n\n"
           "**On your own data (15 min).** Take a table from your work with one column of measurements. "
           "⚠️ **Do not upload work files to Colab.** In Excel, answer on paper:\n\n"
           "1. How many values are in the column?\n"
           "2. What are the mean and the maximum? (`=AVERAGE()`, `=MAX()`)\n"
           "3. What limit matters for this measurement in your work? How many values are above it? "
           "(`=COUNTIF(range; \">limit\")`)\n\n"
           "Bring the **answers**, not the file. Next time we do the same in Python, on your computer."),

    # ---------------------------------------------------------------- Part 7: extra
    ("md", "## Part 7 — extra (optional)"),
    ("task", "**Extra 1.** Impacts go both ways, up and down. How many values are **above 15 or below −15**?\n\n"
             "Hint: `np.abs(a_ms2)` makes every value positive (−20 becomes 20). Then count the values above 15.\n\n"
             "✓ Expected: `74`",
     "# your code here\n", "print((np.abs(a_ms2) > 15).sum())"),
    ("task", "**Extra 2.** Plot only the first 0.2 s (the first 2000 rows): "
             "`sig.head(2000).plot(x=\"time_s\", y=\"acceleration_g\")`. How many waves do you see?\n\n"
             "✓ Expected: about 5: the pump turns about 25 times per second (1475 rpm)",
     "# your code here\n", 'sig.head(2000).plot(x="time_s", y="acceleration_g")'),
    ("task", "**Extra 3.** The standard deviation (стандартне відхилення) says how far the values usually are "
             "from the mean. Print `a_ms2.std()`, 2 decimals.\n\n✓ Expected: `6.14`",
     "# your code here\n", "print(a_ms2.std().round(2))"),
]))


# --------------------------------------------------------------------------- Session 5
REG_SETUP = ('# Setup: run this cell first\nimport pandas as pd\n\n'
             'url = "https://squatandrope.github.io/ML-engineers-2026/data/inspections_raw.csv"')

XL_SETUP = ('# Setup: run this cell first\nimport pandas as pd\n\n'
            'url = "https://squatandrope.github.io/ML-engineers-2026/data/inspections_2026_H1.xlsx"')

S.append(("session05-duplicates", "The register in Excel: sheets and duplicates", [
    ("md", SAVE_COPY + "**How this notebook works.** Run the cells from the top with **Shift + Enter**. "
           "Examples: run them and look. **Tasks**: write 1–2 lines and compare with **✓ Expected**. "
           "Where it says **Predict**, write your guess first, then run."),
    ("code", XL_SETUP),

    # ---------------------------------------------------------------- Part 1: the sheets
    ("md", "## Part 1 — the sheets\n\n"
           "**The case.** A plant sends its inspection register as an **Excel file**: one sheet per month, "
           "January to June 2026. Your manager asks: *do high vibrations warn of a failure?* "
           "First you need all months in **one** table.\n\n"
           "Want to see the file in Excel too? Download it: "
           "[inspections_2026_H1.xlsx](https://squatandrope.github.io/ML-engineers-2026/data/inspections_2026_H1.xlsx). "
           "It is our fictional training file, not a work file.\n\n"
           "### Step 1. Which sheets are in the file?\n\n"
           "`pd.ExcelFile(url).sheet_names` lists the sheets: the tabs at the bottom of Excel."),
    ("code", "xl = pd.ExcelFile(url)\nprint(xl.sheet_names)"),
    ("task", "**Task 1.** How many sheets does the file have? (`len()`, Session 1)\n\n✓ Expected: `6`: January to June",
     "# your code here\n", "print(len(xl.sheet_names))"),

    ("md", "### Step 2. One sheet\n\n"
           "`pd.read_excel` works like `pd.read_csv`. `sheet_name=\"Jan\"` says **which** sheet."),
    ("code", 'jan = pd.read_excel(url, sheet_name="Jan")\nprint(jan.shape)\njan.head()'),
    ("task", "**Task 2.** Read the February sheet into `feb` and print its shape.\n\n✓ Expected: `(131, 12)`",
     "# your code here\n", 'feb = pd.read_excel(url, sheet_name="Feb")\nprint(feb.shape)'),

    # ---------------------------------------------------------------- Part 2: the trap
    ("md", "## Part 2 — the trap of the day\n\n### Step 3. No sheet name\n\n"
           "**Predict:** without `sheet_name`, do we get the whole file, all 6 months?"),
    ("code", "df = pd.read_excel(url)\nprint(df.shape)"),
    ("task", "**Task 3.** 137 rows: the same as January? Print `jan.shape` and compare.\n\n"
             "✓ Expected: `(137, 12)` both times. Without `sheet_name`, pandas reads only the **first** sheet. "
             "No error, no warning: 5 months are missing",
     "# your code here\n", 'print(df.shape)\nprint(jan.shape)'),
    ("md", "**The rule:** a file is not a sheet. Look at `sheet_names` first, then check the number of rows."),

    # ---------------------------------------------------------------- Part 3: 🔍 gluing lists
    ("md", "## Part 3 — 🔍 gluing lists\n\n### Step 4. `+` glues two lists\n\n"
           "Session 4: `+` glues two lists. The second one comes **after** the first."),
    ("code", 'jan_ids = ["I-1", "I-2"]\nfeb_ids = ["I-3", "I-4", "I-5"]\nprint(jan_ids + feb_ids)\n'
             'print(len(jan_ids + feb_ids))'),
    ("task", "**Task 4.** **Predict, then run:** `jan_ids + feb_ids + jan_ids`. How many values? "
             "Does `+` notice that January is there twice?\n\n"
             "✓ Expected: 7 values, `I-1` and `I-2` twice. Gluing does **not** check for repeats",
     "# your code here\n", "all_ids = jan_ids + feb_ids + jan_ids\nprint(all_ids)\nprint(len(all_ids))"),

    # ---------------------------------------------------------------- Part 4: one table
    ("md", "## Part 4 — all sheets in one table\n\n### Step 5. `pd.concat`: glue tables\n\n"
           "`pd.concat([jan, feb])` glues tables one under another, like `+` for lists. "
           "`ignore_index=True` numbers the rows again from 0."),
    ("task", "**Task 5.** Glue `jan` and `feb` into `two_months` and print the shape.\n\n"
             "✓ Expected: `(268, 12)`: 137 + 131",
     "# your code here\n", "two_months = pd.concat([jan, feb], ignore_index=True)\nprint(two_months.shape)"),
    ("md", "Six sheets, one by one, is a lot of typing. `sheet_name=None` reads **all** sheets at once. "
           "`sheets` then holds 6 tables, each under its sheet name (a *dictionary*: Session 9). "
           "`pd.concat` glues them all."),
    ("code", "sheets = pd.read_excel(url, sheet_name=None)\nprint(len(sheets))\n"
             "df = pd.concat(sheets, ignore_index=True)\nprint(df.shape)"),
    ("task", "**Task 6.** **Predict first:** 819 rows. Every inspection has its own `inspection_id`. "
             "How many **different** numbers? Check with `.nunique()` (Session 3).\n\n"
             "✓ Expected: `794`. The plant reported 794 inspections, but the table has 819 rows!",
     "# your code here\n", 'print(df["inspection_id"].nunique())'),

    # ---------------------------------------------------------------- Part 5: duplicates
    ("md", "## Part 5 — duplicates\n\n### Step 6. 🔍 What is a duplicate?\n\n"
           "Three rows written as lists. `==` on two lists compares them value by value."),
    ("code", 'row_57 = ["I-00058", "13.01.2026", "PMP-017", 2.9]\n'
             'row_58 = ["I-00058", "13.01.2026", "PMP-017", 2.9]\n'
             'row_x  = ["I-00058", "13.01.2026", " PMP-017", 2.9]'),
    ("task", "**Task 7.** **Predict first**, then check: `row_57 == row_58`? And `row_57 == row_x`?\n\n"
             "✓ Expected: `True`, then `False`. `==` compares **every** value, character by character: "
             "one space makes a different row. Pandas compares rows the same way",
     "# your code here\n", "print(row_57 == row_58)\nprint(row_57 == row_x)"),

    ("md", "### Step 7. What is duplicated?\n\n"
           "`.value_counts()` (Session 3) counts how often each value appears. The most frequent come first. "
           "We store the result as `counts`: for every `inspection_id`, how many times it appears."),
    ("code", 'counts = df["inspection_id"].value_counts()\ncounts'),
    ("task", "**Task 8.** Look at `counts` above: at the top, numbers that appear **2** times; at the bottom, "
             "**1** time.\n\n**Predict:** does any inspection appear **3** times or more? Check with `counts.max()`.\n\n"
             "✓ Expected: `2`. Every repeat is a **pair**: one number, written twice. None appears three times",
     "# your code here\n", "print(counts.max())"),
    ("task", "**Task 9.** How many numbers appear twice? Two steps:\n\n"
             "1. Run `counts > 1`. You get `True` / `False` for every number: `True` = this number repeats\n"
             "2. Count the `True`: put step 1 in brackets and add `.sum()`: `(counts > 1).sum()`. "
             "`True` counts as 1 (Session 4)\n\n"
             "✓ Expected: step 1: a column of `True` / `False`. Step 2: `25`.\n\n"
             "25 numbers appear twice: 25 pairs = **50 rows**. In each pair one row is extra: **25 rows** to remove, "
             "819 − 25 = 794",
     "# step 1\n\n\n# step 2\n",
     "# step 1\nprint(counts > 1)\n\n# step 2\nprint((counts > 1).sum())"),

    ("md", "### Step 8. Look at one pair\n\n"
           "`counts` said: `I-00058` appears twice. Where are these two rows? We ask pandas for the rows where "
           "`inspection_id` is `\"I-00058\"`, like `a_ms2[a_ms2 > 15]` in Session 4 (more in Session 6)."),
    ("code", 'df[df["inspection_id"] == "I-00058"]'),
    ("task", "**Task 10.** Compare the two rows column by column. **Predict:** the same inspection written twice, "
             "or two different inspections that got one number?\n\n"
             "✓ Expected: the same in **every** column, row 57 and row 58: a **copy**. "
             "If one value were different, it would be two inspections with one number: then we do **not** delete, "
             "we ask the plant",
     "", None),

    ("md", "### Step 9. Check all 25 pairs at once\n\n"
           "By eye: 25 pairs × 12 columns = 300 comparisons. Pandas does it for us: `.duplicated()` compares every "
           "row with the rows above, in **every** column, like `==` on the lists in Step 6. "
           "`True` = this row is the same as a row above."),
    ("code", "is_duplicate = df.duplicated()\nis_duplicate"),
    ("task", "**Task 11.** How many rows are the same as a row above? (`True` counts as 1, so `.sum()`.) "
             "Compare with the 25 pairs from Task 9.\n\n"
             "✓ Expected: `25`: the same. Every pair is a copy like `I-00058`. None is two inspections",
     "# your code here\n", "print(is_duplicate.sum())"),

    ("md", "### Step 10. Which inspections are they?\n\n25 copies in 819 rows. Do not search by eye: **ask pandas**. "
           "`df[is_duplicate]` keeps only the rows where `is_duplicate` is `True`, as `a_ms2[is_impact]` "
           "in Session 4. A good name reads like a sentence: \"the rows that are duplicates\"."),
    ("code", "df[is_duplicate]"),
    ("md", "The first repeat is row **58**. It repeats row 57: the same inspection `I-00058`.\n\n"
           "**Predict:** is row 57 `True` too?\n\n"
           "`is_duplicate[58]` gives one value, by row number, as `[0]` in a list (Session 1)."),
    ("code", "print(is_duplicate[57])\nprint(is_duplicate[58])"),
    ("answer", "Rows 57 and 58: only **58** is `True` in `is_duplicate`. The first copy stays `False`. "
               "So `.drop_duplicates()` keeps one copy of each inspection."),

    ("md", "### Step 11. Both copies, side by side\n\n"
           "`df[is_duplicate]` shows only the **second** copies. To see the whole pair, we need `True` for **both** "
           "copies: `keep=False`."),
    ("code", "all_copies = df.duplicated(keep=False)\nprint(all_copies.sum())"),
    ("md", "50: 25 pairs = 50 rows. `df[all_copies]` keeps these 50 rows. "
           "`.sort_values(\"inspection_id\")` sorts them by number, so the two copies stand together."),
    ("task", "**Task 12.** Store `df[all_copies].sort_values(\"inspection_id\")` as `pairs` and show the first 6 rows. "
             "Compare each pair column by column.\n\n"
             "✓ Expected: 3 pairs (`I-00058`, `I-00074`, `I-00147`). In each pair **every** column is the same: "
             "a real copy, not two inspections",
     "# your code here\n", 'pairs = df[all_copies].sort_values("inspection_id")\npairs.head(6)'),
    ("md", "### What do we do with them?\n\n"
           "| What you see | What you do |\n|---|---|\n"
           "| copies the same in **every** column | remove: `.drop_duplicates()` keeps the first |\n"
           "| the same number, **other** values | do **not** delete: ask the plant which one is right |\n"
           "| after any change | write it down: *25 identical copies removed* |\n\n"
           "In our file: only the first case."),

    ("md", "### Step 12. Remove them\n\n**Predict:** after the first line, what does `df.shape` show?"),
    ("code", "df.drop_duplicates()\ndf.shape"),
    ("task", "**Task 13.** Still 819: the same trap as in Session 3. A method gives a **new** table; `df` did "
             "not change. Store the result and check the shape.\n\n✓ Expected: `(794, 12)`: the plant's number",
     "# your code here\n", "df = df.drop_duplicates()\ndf.shape"),

    # ---------------------------------------------------------------- Part 6: what happened
    ("md", "## Part 6 — what happened?\n\n"
           "- `pd.ExcelFile(url).sheet_names`: which sheets are in the file\n"
           "- `pd.read_excel(url, sheet_name=\"Jan\")`: one sheet. **Without** `sheet_name`: only the first sheet, "
           "silently\n"
           "- `+` glues lists; `pd.concat([...], ignore_index=True)` glues tables. Gluing does not check for repeats\n"
           "- `sheet_name=None` + `pd.concat`: all sheets in one table\n"
           "- a duplicate: the same in **every** column, character by character. One space makes a different row\n"
           "- `.value_counts()` shows what repeats; `.duplicated()` counts; `df[df.duplicated()]` shows; "
           "`.sort_values()` puts the copies together; `df = df.drop_duplicates()` removes them\n\n"
           "**Add to *My commands*:** `pd.read_excel`, `pd.concat`, `.duplicated()`, `.sort_values()`, `.drop_duplicates()`, "
           "each with your own example."),

    # ---------------------------------------------------------------- Part 7: at home
    ("md", "## Part 7 — at home\n\n"
           "**On our data (15 min).** Restart the session (*Runtime → Restart session*) and run the setup cell. "
           "Without your notes: all sheets in one table, the number of duplicates, the rows after removing them.\n\n"
           "**On your own data (15 min).** Take an Excel file from your work. ⚠️ **Do not upload work files to "
           "Colab.** Answer on paper:\n\n"
           "1. How many sheets? One sheet per month, per object, per something else?\n"
           "2. Do all sheets have the **same columns**, in the same order?\n"
           "3. Anything that would break the gluing: a title row above the header, a total row at the bottom, "
           "merged cells?\n\n"
           "Bring the **answers**, not the file."),

    # ---------------------------------------------------------------- Part 8: extra
    ("md", "## Part 8 — extra (optional)"),
    ("task", "**Extra 1.** Without `ignore_index=True`, pandas keeps the sheet name in the row number. "
             "Run `pd.concat(sheets).head()` and look at the left side. Then `pd.concat(sheets).tail()`.\n\n"
             "✓ Expected: `(Jan, 0)`, `(Jan, 1)`… and `(Jun, …)` at the end: you can see which sheet each row came from",
     "# your code here\n", "pd.concat(sheets).tail()"),
    ("task", "**Extra 2.** The plant has **60** pieces of equipment. How many different `equipment_id` does "
             "the table have? Then try `.str.strip().str.upper()` first (Session 3, do not store it).\n\n"
             "✓ Expected: `168`, then `60`. The same ID is written in different ways: Session 9",
     "# your code here\n",
     'print(df["equipment_id"].nunique())\nprint(df["equipment_id"].str.strip().str.upper().nunique())'),
    ("task", "**Extra 3.** Which columns make two rows \"the same\"? `subset=` compares only the columns you name. "
             "Load the file again as `raw` (all sheets, `pd.concat`) and count:\n\n"
             "1. `raw.duplicated(subset=\"inspection_id\")`: the same number\n"
             "2. `raw.duplicated(subset=[\"equipment_id\", \"inspection_date\"])`: the same equipment on the same day\n\n"
             "✓ Expected: `25` and `25`. Here the same rows. After cleaning `equipment_id` (Session 9) the second "
             "number grows: hidden duplicates",
     "# your code here\n",
     'raw = pd.concat(pd.read_excel(url, sheet_name=None), ignore_index=True)\n'
     'print(raw.duplicated(subset="inspection_id").sum())\n'
     'print(raw.duplicated(subset=["equipment_id", "inspection_date"]).sum())'),
    ("task", "**Extra 4.** `.info()` shows every column on one screen: its type and how many values are "
             "**not empty**. Which columns have empty values?\n\n"
             "✓ Expected: `inspector`, `temperature_C`, `comment`",
     "# your code here\n", "df.info()"),
]))


# --------------------------------------------------------------------------- Session 6
S.append(("session06-select", "Filtering: ask the register questions", [
    ("md", SAVE_COPY + "**How this notebook works.** Run the cells from the top with **Shift + Enter**. "
           "Examples: run them and look. **Tasks**: write 1–2 lines and compare with **✓ Expected**. "
           "Where it says **Predict**, write your guess first, then run."),
    ("code", XL_SETUP),
    ("md", "**Where we stopped (Session 5).** Three lines: read all sheets, glue them, remove the copies."),
    ("code", "sheets = pd.read_excel(url, sheet_name=None)\n"
             "df = pd.concat(sheets, ignore_index=True)\n"
             "df = df.drop_duplicates()\nprint(df.shape)"),
    ("md", "You should see `(794, 12)`. If not, run the cells again from the top.\n\n"
           "**The case.** Your manager: *show me only the inspections with high vibration.* "
           "Did that equipment fail more often?"),

    # ---------------------------------------------------------------- Part 1: columns
    ("md", "## Part 1 — columns\n\n### Step 1. One column, or several\n\n"
           "One column: `df[\"status\"]`. For several columns, first make a **list** of names (Session 1), then "
           "choose them from the table:"),
    ("code", 'columns = ["inspection_id", "equipment_id", "vibration_mm_s"]   # a list of names\n'
             'df[columns].head()                                              # choose these columns'),
    ("md", "The same in one line. Now you see **two** pairs of brackets, and each does its own job:\n\n"
           "- **outer** `df[ … ]`: choose from the table\n"
           "- **inner** `[\"a\", \"b\"]`: the list of names"),
    ("code", 'df[["inspection_id", "equipment_id", "vibration_mm_s"]].head()'),
    ("task", "**Task 1.** Show only `inspection_date`, `inspector` and `status`, first 5 rows.\n\n"
             "✓ Expected: a table with 3 columns",
     "# your code here\n", 'df[["inspection_date", "inspector", "status"]].head()'),

    ("md", "### Step 2. A column that \"does not exist\"\n\n**Predict:** the register has a column with the "
           "pressure in bar. What happens?"),
    ("code", 'df["pressure_bar"]'),
    ("md", "`KeyError`: pandas did not find this name. Look at the names **exactly**, in quotes:"),
    ("code", "df.columns"),
    ("task", "**Task 2.** Find the problem in the name and show the first 5 pressures.\n\n"
             "✓ Expected: the name is `'pressure_bar '`, with a **space** at the end (as `'kyiv '` in Session 3). "
             "`df[\"pressure_bar \"].head()` works. We rename it in Session 9",
     "# your code here\n", 'df["pressure_bar "].head()'),

    # ---------------------------------------------------------------- Part 2: rows
    ("md", "## Part 2 — rows that meet a condition\n\n### Step 3. 🔍 `=` stores, `==` asks\n\n"
           "`=` **stores** a value in a name. `==` **asks**: are they equal? The answer is `True` or `False`."),
    ("code", "x = 5\nprint(x == 5)\nprint(x == 7)\nprint(x > 3 and x < 10)"),
    ("task", "**Task 3.** **Predict, then run:** `status = \"OK\"`, then `status == \"ok\"`.\n\n"
             "✓ Expected: `False`: case counts (Session 3)",
     "# your code here\n", 'status = "OK"\nprint(status == "ok")'),

    ("md", "### Step 4. A condition: `True` / `False` for every row\n\n"
           "As in NumPy (Session 4): `df[\"vibration_mm_s\"] > 5` compares every row with 5."),
    ("code", 'high = df["vibration_mm_s"] > 5\nprint(high.sum())\nhigh.head()'),
    ("md", "`df[high]` keeps only the rows where `high` is `True`, as `a_ms2[is_impact]` in Session 4."),
    ("code", 'df[high].head()'),
    ("task", "**Task 4.** Old equipment: installed **before 1990**.\n\n"
             "1. Store the condition on `install_year` as `old`\n"
             "2. Count the `True` with `.sum()`\n"
             "3. Show the first 5 of these rows\n\n"
             "✓ Expected: `198` inspections",
     "# your code here\n", 'old = df["install_year"] < 1990\nprint(old.sum())\ndf[old].head()'),

    # ---------------------------------------------------------------- Part 3: two conditions
    ("md", "## Part 3 — two conditions, and the trap\n\n### Step 5. High vibration **and** old equipment\n\n"
           "**Predict:** does this work?"),
    ("code", 'df[(df["vibration_mm_s"] > 5) and (df["install_year"] < 1990)]'),
    ("md", "`ValueError: The truth value of a Series is ambiguous`. `and` wants **one** `True` or `False`, "
           "but gets a Series: a vector of 794. On columns: `&` (and), `|` (or), and **each condition in brackets**."),
    ("code", 'high_and_old = (df["vibration_mm_s"] > 5) & (df["install_year"] < 1990)\nprint(high_and_old.sum())'),
    ("task", "**Task 5.** Close to the limit: how many inspections had a vibration **above 4** and **not above 5** "
             "(`<= 5`)? Two conditions, each in brackets, with `&` between them.\n\n✓ Expected: `48`",
     "# your code here\n", 'close = (df["vibration_mm_s"] > 4) & (df["vibration_mm_s"] <= 5)\n'
                           'print(close.sum())'),
    ("md", "**The rule:** a condition on a column gives `True` / `False` for every row. Combine with `&` and `|`, "
           "never with `and` / `or`, and put **brackets** around each condition."),

    # ---------------------------------------------------------------- Part 4: detective round
    ("md", "## Part 4 — 🕵️ detective round (15 min)\n\n"
           "Work in pairs. Each question needs one or two lines of code. There is no *Expected* here: "
           "you are the detective, and we compare the answers together.\n\n"
           "On paper, for each question: the **command**, the **answer**, and: *is it strange?*\n\n"
           "| Your tools | What they do | From |\n|---|---|---|\n"
           "| `df[condition]` | only the rows where it is `True` | today |\n"
           "| `(…) & (…)` | both conditions | today |\n"
           "| `condition.sum()` | how many `True` | Session 4 |\n"
           "| `.min()`, `.max()` | the smallest, the largest | Session 2 |\n"
           "| `.value_counts()` | how often each value appears | Session 3 |\n\n"
           "Stuck for 2 minutes? Take the next question."),
    ("task", "**Question 1.** How many inspections had a vibration above 5 mm/s?",
     "# your code here\n", 'high = df["vibration_mm_s"] > 5\nprint(high.sum())'),
    ("answer", "70"),
    ("task", "**Question 2.** How many inspections were followed by a failure? "
             "(`failed_within_30d` is `\"yes\"`)",
     "# your code here\n", 'failed = df["failed_within_30d"] == "yes"\nprint(failed.sum())'),
    ("answer", "115 of 794: 14.5 %"),
    ("task", "**Question 3.** How many had **both**: a vibration above 5 **and** a failure?",
     "# your code here\n", "print((high & failed).sum())"),
    ("answer", "51 of the 70 with high vibration: 73 %, against 14.5 % in the whole register. Vibration warns."),
    ("task", "**Question 4.** What is the highest vibration? Which equipment had it?\n\n"
             "*Hint: first `.max()`, then show the rows that are equal (`==`) to it.*",
     "# your code here\n", 'top = df["vibration_mm_s"].max()\nprint(top)\n'
                           'df[df["vibration_mm_s"] == top][["inspection_id", "equipment_id", "vibration_mm_s"]]'),
    ("answer", "7.5 mm/s, **two** rows: `HX-311` and `PMP-019`"),
    ("task", "**Question 5.** What is the highest temperature (in °C)?",
     "# your code here\n", 'print(df["temperature_C"].max())'),
    ("answer", "357.95. Strange: 13 values are above 300. They are in **Kelvin** (Session 8)"),
    ("task", "**Question 6.** What is the lowest vibration?",
     "# your code here\n", 'print(df["vibration_mm_s"].min())'),
    ("answer", "−1.0. Strange: a vibration cannot be negative. The sensor gave no reading (Session 8)"),
    ("task", "**Question 7.** In which year was the oldest equipment installed?",
     "# your code here\n", 'print(df["install_year"].min())'),
    ("answer", "1895. Strange: a typo (Session 8)"),
    ("task", "**Question 8.** How many inspections did pump `PMP-017` have? What was its highest vibration?",
     "# your code here\n", 'pump_17 = df[df["equipment_id"] == "PMP-017"]\nprint(len(pump_17))\n'
                           'print(pump_17["vibration_mm_s"].max())'),
    ("answer", "8 inspections, 3.1 mm/s. But 5 more are written another way, for example `pmp-017`: "
               "really 13, and 3.2 mm/s (Session 9)"),
    ("task", "**Question 9.** How many inspections of pumps? (`equipment_type` is `\"pump\"`) "
             "Then check all the spellings with `.value_counts()`.",
     "# your code here\n", 'print((df["equipment_type"] == "pump").sum())\ndf["equipment_type"].value_counts()'),
    ("answer", "264 with `== \"pump\"`. But there are also `PUMP`, `Pump` and `pump ` with a space: really 332 (Session 9)"),
    ("task", "**★ Finished early?** Which inspector did the most inspections?",
     "# your code here\n", 'df["inspector"].value_counts()'),
    ("answer", "I. Tkachenko: 147"),
    ("task", "**Your report.** In your own words: does high vibration warn of a failure? "
             "Which answers do you **not** trust, and why?",
     "", None),
    ("answer", "Yes: 73 % failed, against 14.5 % in the whole register. Not to trust yet: 357.95 °C, −1 mm/s, 1895, "
               "and the counts for PMP-017 and pumps."),

    # ---------------------------------------------------------------- Part 5: what happened
    ("md", "## Part 5 — what happened?\n\n"
           "- `df[[\"a\", \"b\"]]`: several columns, a list of names inside\n"
           "- `KeyError`: the name is not there. Look at `df.columns`, in quotes: spaces count\n"
           "- `=` stores, `==` asks\n"
           "- `df[condition]`: only the rows where the condition is `True` (as `a_ms2[is_impact]` in NumPy)\n"
           "- two conditions: `(…) & (…)`, `(…) | (…)`; `and` gives a `ValueError`\n"
           "- a correct command can give a wrong answer, if the data is wrong. Look at `.min()` and `.max()` first\n\n"
           "**Add to *My commands*:** `df[[\"a\", \"b\"]]`, `df[condition]`, `&` / `|`, each with your own example."),

    # ---------------------------------------------------------------- Part 6: at home
    ("md", "## Part 6 — at home\n\n"
           "**On our data (15 min).** Restart the session (*Runtime → Restart session*) and run the setup cell. "
           "Without your notes, from Excel to the answer: how many **valves** (`equipment_type` is `\"valve\"`) had "
           "vibration above 5? ✓ Expected: `15`. But there are 19: why does `==` miss some of them?\n\n"
           "**On your own data (15 min).** Take a table from your work. ⚠️ **Do not upload work files to Colab.** "
           "In Excel (*Data → Filter*, *Дані → Фільтр*), answer on paper:\n\n"
           "1. Which rows are **suspicious** in your work (a limit, a status, a date)? Write the condition in words.\n"
           "2. How many rows meet it?\n"
           "3. Write the same condition as Python, with `&` or `|` and brackets.\n\n"
           "Bring the **answers**, not the file."),

    # ---------------------------------------------------------------- Part 7: extra
    ("md", "## Part 7 — extra (optional)"),
    ("md", "**One bracket or two?** One bracket gives a **Series**: one vector (Session 3). "
           "Two brackets give a **DataFrame**: a table, even with one name inside."),
    ("code", 'print(type(df["status"]))\nprint(type(df[["status"]]))'),
    ("task", "**Extra 1.** **Predict:** does `df[[\"status\"]].str.lower()` work? Run it, then fix it.\n\n"
             "✓ Expected: `AttributeError: 'DataFrame' object has no attribute 'str'`. "
             "`.str` is for one column (a Series): `df[\"status\"].str.lower()`",
     "# your code here\n", 'df["status"].str.lower().head()'),
    ("task", "**Extra 2.** `|` means **or**. How many rows are suspicious: vibration below 0 **or** "
             "temperature above 200?\n\n✓ Expected: `21`: 8 with vibration −1 and 13 in Kelvin",
     "# your code here\n", 'odd = (df["vibration_mm_s"] < 0) | (df["temperature_C"] > 200)\nprint(odd.sum())'),
    ("task", "**Extra 3.** `.isin([...])` checks against a list. How many inspections have `status` "
             "`\"Defect\"` or `\"NOK\"`?\n\n✓ Expected: `27`. But 7 more are written `\"defect\"`: the real number is 34 (Session 9)",
     "# your code here\n", 'print(df["status"].isin(["Defect", "NOK"]).sum())\ndf["status"].value_counts()'),
]))


# --------------------------------------------------------------------------- Session 7
S.append(("session07-numbers", "Numbers as text and missing values", [
    ("md", SAVE_COPY + "**How this notebook works.** Run the cells from the top with **Shift + Enter**. "
           "Examples: run them and look. **Tasks**: write 1–2 lines and compare with **✓ Expected**. "
           "Where it says **Predict**, write your guess first, then run."),
    ("code", XL_SETUP.replace("import pandas as pd", "import numpy as np\nimport pandas as pd")
             + "\n\nsheets = pd.read_excel(url, sheet_name=None)\ndf = pd.concat(sheets, ignore_index=True)\n"
               "df = df.drop_duplicates()   # Session 5\ndf.shape"),

    # ---------------------------------------------------------------- Part 1: pressure is text
    ("md", "## Part 1 — pressure is text\n\n"
           "**The case.** High vibration warns of a failure (Session 6). Your manager asks: *and high pressure? "
           "Look at everything above 50 bar.*\n\n### Step 1. The highest pressure\n\n"
           "Start with the maximum. Mind the space in the name `\"pressure_bar \"` (Session 6)."),
    ("code", 'print(df["pressure_bar "].max())\ndf[["inspection_id", "pressure_bar "]].head(4)'),
    ("md", "The maximum is `9.9`, but the fourth row has `48.2`. Something is wrong. Look at the type:"),
    ("code", 'print(df["pressure_bar "].dtype)'),
    ("md", "`object` (or `str` in a newer pandas): the column is **text**. Python compares text like words in a "
           "dictionary, letter by letter."),
    ("task", "**Task 1.** **Predict, then run:** `48.2 > 9.9` and `\"48.2\" > \"9.9\"`.\n\n"
             "✓ Expected: `True` and `False`. The letter `\"9\"` comes after `\"4\"`",
     "# your code here\n", 'print(48.2 > 9.9)\nprint("48.2" > "9.9")'),

    ("md", "### Step 2. Why is it text?"),
    ("task", "**Task 2.** Try to make numbers: `.astype(float)` on the column `\"pressure_bar \"`. "
             "Read the last line of the error.\n\n"
             "✓ Expected: `ValueError: could not convert string to float: '13,2'`",
     "# your code here\n", '# df["pressure_bar "].astype(float)   # ValueError: \'13,2\''),
    ("md", "`13,2`: a **decimal comma**. With Ukrainian settings in Excel it is normal. Python wants a **point**: "
           "`13.2`.\n\n`.str.contains(\",\")` gives `True` where a value has a comma."),
    ("task", "**Task 3.** How many values have a comma? Add `.sum()`.\n\n✓ Expected: `239`",
     "# your code here\n", 'print(df["pressure_bar "].str.contains(",").sum())'),

    ("md", "### Step 3. Comma to point, text to number\n\n"
           "First the text: `.str.replace(\",\", \".\")` changes `,` to `.` in every value. The result is still text."),
    ("code", 'pressure = df["pressure_bar "].str.replace(",", ".")\npressure.head(4)'),
    ("task", "**Task 4.** Now the numbers: `pd.to_numeric(pressure)`. **Store** the result in the column "
             "`\"pressure_bar \"`, then print its maximum.\n\n✓ Expected: `60.3`",
     "# your code here\n", 'df["pressure_bar "] = pd.to_numeric(pressure)\nprint(df["pressure_bar "].max())'),
    ("task", "**Task 5.** The manager's question. Make the condition `high_pressure` (above 50 bar) and count "
             "the rows.\n\n✓ Expected: `70`",
     "# your code here\n", 'high_pressure = df["pressure_bar "] > 50\nprint(high_pressure.sum())'),
    ("task", "**Task 6.** How many of these 70 failed? Take the rows `df[high_pressure]`, the column "
             "`\"failed_within_30d\"`, and `.value_counts()`.\n\n"
             "✓ Expected: `no 65`, `yes 5`. That is 7 %; in the whole register 14.5 %. Here, high pressure is not a warning",
     "# your code here\n", 'df[high_pressure]["failed_within_30d"].value_counts()'),

    # ---------------------------------------------------------------- Part 2: empty cells
    ("md", "## Part 2 — empty cells\n\n**The case goes on.** An auditor asks: *who did each inspection? "
           "Is anything missing?*\n\n### Step 4. Where are the gaps?\n\n"
           "pandas shows a missing value as `NaN` (*not a number*). `.isna()` gives `True` where a value is missing; "
           "`.sum()` counts them, for **every column** at once."),
    ("code", "df.isna().sum()"),
    ("task", "**Task 7.** Three columns have gaps. Write for each one: is it lost information, or is it normal?\n\n"
             "✓ Expected: `inspector` 39 and `temperature_C` 14 are lost information. `comment` 644 is normal: "
             "nothing to say",
     "", None),

    ("md", "### Step 5. 🔍 `NaN` is not equal to itself\n\nIn code, a missing value is `np.nan`. "
           "**Predict:** how many missing temperatures will this find?"),
    ("code", 'no_temperature = df["temperature_C"] == np.nan\nprint(no_temperature.sum())'),
    ("md", "**Zero**, and no error. Ask Python directly:"),
    ("code", "x = np.nan\nprint(x == np.nan)\nprint(x == x)"),
    ("md", "`NaN` means *unknown*. Is one unknown temperature equal to another? Nobody knows, so `==` says "
           "`False`, **always**.\n\n**The rule:** look for gaps with `.isna()`, never with `==`."),
    ("task", "**Task 8.** Make the condition `no_temperature` the right way and count the rows.\n\n✓ Expected: `14`",
     "# your code here\n", 'no_temperature = df["temperature_C"].isna()\nprint(no_temperature.sum())'),

    ("md", "### Step 6. Fill the gap, or leave it?\n\n`.fillna(value)` puts a value in every gap. "
           "**Predict:** what happens to the mean temperature if we fill with `0`?"),
    ("code", 'temperature = df["temperature_C"]\nprint(temperature.mean().round(1))\n'
             'print(temperature.fillna(0).mean().round(1))'),
    ("md", "14 inspections at 0 °C never happened: we would **invent** data. `.mean()` skips `NaN` by itself, "
           "so we leave the gaps.\n\nA missing name is different: `\"unknown\"` is honest."),
    ("task", "**Task 9.** Fill the missing `inspector` with `\"unknown\"` and **store** it in the column. "
             "Then count the values of the column.\n\n✓ Expected: the last line is `unknown 39`",
     "# your code here\n",
     'df["inspector"] = df["inspector"].fillna("unknown")\ndf["inspector"].value_counts()'),

    # ---------------------------------------------------------------- Part 3: detective round
    ("md", "## Part 3 — 🕵️ detective round (15 min, in pairs)\n\n"
           "Now there is no **✓ Expected**. For each question write on paper: the **command**, the **answer**, and "
           "*is it strange?* One or two lines of code are enough. Stuck for 2 minutes? Take the next question.\n\n"
           "You need Tasks 4 and 9 done: pressure as numbers, and `\"unknown\"` inspectors."),
    ("task", "**Question 1.** What is the mean pressure (1 decimal)?",
     "# your code here\n", 'print(df["pressure_bar "].mean().round(1))'),
    ("answer", "20.5 bar"),
    ("task", "**Question 2.** What is the lowest pressure?",
     "# your code here\n", 'print(df["pressure_bar "].min())'),
    ("answer", "3.9 bar"),
    ("task", "**Question 3.** Which equipment types work above 50 bar? "
             "(Use `high_pressure` from Task 5.)",
     "# your code here\n", 'df[high_pressure]["equipment_type"].value_counts()'),
    ("answer", "Only valves. Strange: four spellings, `valve`, `Valve`, `VALVE` and `valve ` with a space (Session 9)"),
    ("task", "**Question 4.** How many inspections had pressure above 50 bar **and** vibration above 5 mm/s?",
     "# your code here\n", 'high_vibration = df["vibration_mm_s"] > 5\nprint((high_pressure & high_vibration).sum())'),
    ("answer", "1"),
    ("task", "**Question 5.** How many inspections have an unknown inspector **and** a failure within 30 days?",
     "# your code here\n", 'unknown = df["inspector"] == "unknown"\nfailed = df["failed_within_30d"] == "yes"\n'
     'print((unknown & failed).sum())'),
    ("answer", "4. For these failures nobody can ask the inspector what they saw"),
    ("task", "**Question 6.** Who did the most inspections, and how many?",
     "# your code here\n", 'df["inspector"].value_counts()'),
    ("answer", "I. Tkachenko, 147"),
    ("task", "**★ Finished early?** `df.dropna()` removes every row with **any** gap. How many of 794 rows stay? "
             "Why so few?",
     "# your code here\n", "print(df.dropna().shape)"),
    ("answer", "Only 148: `comment` is empty in 644 rows, so they went too, with all their good data. "
               "`df.dropna(subset=[\"temperature_C\"])` looks only at this column: 780 rows stay"),

    # ---------------------------------------------------------------- Part 4: what happened
    ("md", "## Part 4 — what happened?\n\n"
           "- numbers stored as text give **no error, but a wrong maximum**. Look at the type first\n"
           "- `.str.replace(\",\", \".\")`: fix the text; `pd.to_numeric()`: make it numbers; store it with `=`\n"
           "- `.isna().sum()`: the gaps in every column at once\n"
           "- `NaN == NaN` is `False`: `== np.nan` never finds anything\n"
           "- `.fillna()`: fine for a name (`\"unknown\"`), dangerous for a measurement\n\n"
           "**Add to *My commands*:** `.str.replace()`, `pd.to_numeric()`, `.isna()`, `.fillna()`, each with your own example."),

    # ---------------------------------------------------------------- Part 5: at home
    ("md", "## Part 5 — at home\n\n"
           "**On our data (15 min).** Restart the session (*Runtime → Restart session*) and run the setup cell. "
           "Without your notes: how many inspections had pressure above **40** bar?\n\n✓ Expected: `151`\n\n"
           "**On your own data (15 min).** Take a table from your work. ⚠️ **Do not upload work files to Colab.** "
           "In Excel, answer on paper:\n\n"
           "1. Which columns should be numbers? Tip: Excel puts text **on the left** of a cell and numbers on the right.\n"
           "2. How many empty cells has each important column? (*Filter → (Blanks)*, *Фільтр → (Пусті)*)\n"
           "3. Which gaps are **normal** (like `comment`), which are lost information?\n\n"
           "Bring the **answers**, not the file."),

    # ---------------------------------------------------------------- Part 6: extra
    ("md", "## Part 6 — extra (optional)\n\n### 🔍 Decimals are approximate\n\n"
           "1 bar = 0.1 MPa. 12 inspections measured **13.8 bar**, that is 1.38 MPa. **Predict:** how many rows "
           "will `mpa == 1.38` find?"),
    ("code", 'mpa = df["pressure_bar "] * 0.1\nprint((mpa == 1.38).sum())\nprint(13.8 * 0.1)\nprint(0.1 + 0.2 == 0.3)'),
    ("md", "The computer stores decimals in **binary**. `0.1` has no exact binary form, like 1/3 has no exact "
           "decimal form. The tiny error shows up after a calculation."),
    ("task", "**Extra 1.** `np.isclose(a, b)` asks: **almost** equal? Count the rows with 1.38 MPa again.\n\n"
             "✓ Expected: `12`. Never compare calculated decimals with `==`; `>` and `<` are safe",
     "# your code here\n", "print(np.isclose(mpa, 1.38).sum())"),
    ("task", "**Extra 2.** `pd.to_numeric(..., errors=\"coerce\")` does not stop: every value it cannot read "
             "becomes `NaN`. Load the file again as `raw` and try it on `\"pressure_bar \"` **without** the "
             "replace. How many values are lost?\n\n"
             "✓ Expected: `239`. Dangerous: no error, the data just disappears",
     "# your code here\n",
     'raw = pd.concat(pd.read_excel(url, sheet_name=None), ignore_index=True).drop_duplicates()\n'
     'lost = pd.to_numeric(raw["pressure_bar "], errors="coerce")\nprint(lost.isna().sum())'),
]))


# --------------------------------------------------------------------------- Session 8
REG_NP_SETUP = REG_SETUP.replace("import pandas as pd", "import numpy as np\nimport pandas as pd")
S.append(("session08-fix", "Fixing values safely: copies", [
    ("md", SAVE_COPY + "**How this notebook works.** Run the cells from the top with **Shift + Enter**. "
           "Examples: run them and look. **Tasks**: write 1–2 lines and compare with **✓ Expected**. "
           "Where it says **Predict**, write your guess first, then run."),
    ("code", REG_NP_SETUP + "\n\nraw = pd.read_csv(url).drop_duplicates()   # Session 5\nraw.shape"),

    # ---------------------------------------------------------------- Part 1: the edges
    ("md", "## Part 1 — the edges\n\n### Step 1. The smallest and the largest value\n\n"
           "Impossible values hide at the edges. `.max()` and `.min()` (Session 2) show them first."),
    ("code", 'print(raw["temperature_C"].max())\nprint(raw["temperature_C"].min())'),
    ("task", "**Task 1.** The smallest `vibration_mm_s` and the smallest `install_year`. Which is impossible?\n\n"
             "✓ Expected: `-1.0` (a vibration cannot be negative) and `1895` (no power plant then)",
     "# your code here\n", 'print(raw["vibration_mm_s"].min())\nprint(raw["install_year"].min())'),
    ("task", "**Task 2.** How many temperatures are above 200? How many vibrations are below 0? "
             "(A condition, then `.sum()`: Session 6.)\n\n✓ Expected: `13` and `8`",
     "# your code here\n",
     'print((raw["temperature_C"] > 200).sum())\nprint((raw["vibration_mm_s"] < 0).sum())'),
    ("task", "**Task 3.** The 13 hot values minus 273.15, 1 decimal. Only show them, do not store. "
             "What were they?\n\n"
             "✓ Expected: 46.0 to 84.8: normal temperatures. Someone wrote **Kelvin**",
     "# your code here\n",
     'hot = raw["temperature_C"] > 200\n(raw[hot]["temperature_C"] - 273.15).round(1)'),

    # ---------------------------------------------------------------- Part 2: fix it
    ("md", "## Part 2 — fix it with `.loc`\n\n### Step 2. Change only some cells\n\n"
           "`.loc[rows, column] = value` changes only these cells. Rows: a condition (Session 6). "
           "`-1` means \"no reading\": the value is **unknown**, so `np.nan` (Session 7), not 0.\n\n"
           "We want to keep `raw` as in the file, so we fix a table called `clean`:"),
    ("code", 'clean = raw\nneg = clean["vibration_mm_s"] < 0\nclean.loc[neg, "vibration_mm_s"] = np.nan\n'
             'print(clean["vibration_mm_s"].isna().sum())'),
    ("task", "**Task 4.** **Predict first:** we changed `clean`. How many `-1` are in `raw` now? "
             "Then check, and run `print(clean is raw)`.\n\n"
             "✓ Expected: `0` and `True`. `raw` changed too!",
     "# your code here\n", 'print((raw["vibration_mm_s"] < 0).sum())\nprint(clean is raw)'),
    ("md", "**The trap of the day:** `clean = raw` does **not** copy the table. It is a second name for the "
           "**same** table. Everything you do to `clean` happens to `raw`."),

    # ---------------------------------------------------------------- Part 3: 🔍 two names
    ("md", "## Part 3 — 🔍 two names, one list\n\n### Step 3. The same with a list\n\n"
           "Session 1: a name is a label on a value. `b = a` puts a **second label** on the same list."),
    ("code", "a = [20, 21, 22]\nb = a\nb[0] = 99\nprint(a)\nprint(b is a)"),
    ("task", "**Task 5.** **Predict, then run:**\n\n```python\nc = a.copy()\nc[0] = 0\nprint(a)\nprint(c is a)\n```\n\n"
             "✓ Expected: `[99, 21, 22]` and `False`. `.copy()` makes a **new** list: `a` does not change",
     "# your code here\n", "c = a.copy()\nc[0] = 0\nprint(a)\nprint(c is a)"),
    ("md", "**The rule:** `=` gives a second name. `.copy()` gives a new object. Tables too: "
           "`clean = raw.copy()`."),

    # ---------------------------------------------------------------- Part 4: start again
    ("md", "## Part 4 — start again, with a copy\n\n### Step 4. Read the file again\n\n"
           "Our `raw` is broken: the `-1` are gone. Read it again, then make a **copy**."),
    ("code", "raw = pd.read_csv(url).drop_duplicates()\nclean = raw.copy()\nprint(clean is raw)"),
    ("task", "**Task 6.** In `clean`, change the `-1` vibrations to `np.nan`. Then count the `-1` in `raw` and "
             "the `NaN` in `clean`.\n\n✓ Expected: `8` in `raw` (unchanged), `8` `NaN` in `clean`",
     "# your code here\n",
     'neg = clean["vibration_mm_s"] < 0\nclean.loc[neg, "vibration_mm_s"] = np.nan\n'
     'print((raw["vibration_mm_s"] < 0).sum())\nprint(clean["vibration_mm_s"].isna().sum())'),

    ("md", "### Step 5. Kelvin back to °C\n\nThe right side is computed first, only for the hot rows; "
           "then `.loc` puts the result back into the same cells."),
    ("code", 'hot = clean["temperature_C"] > 200\nkelvin = clean.loc[hot, "temperature_C"]\n'
             'clean.loc[hot, "temperature_C"] = kelvin - 273.15\nprint((clean["temperature_C"] > 200).sum())'),
    ("task", "**Task 7.** The largest temperature in `clean` and in `raw`.\n\n✓ Expected: `87.5` and `357.95`",
     "# your code here\n", 'print(clean["temperature_C"].max())\nprint(raw["temperature_C"].max())'),
    ("task", "**Task 8.** The mean temperature in `raw` and in `clean` (1 decimal). How much did 13 wrong "
             "values change it?\n\n✓ Expected: `67.6` and `63.0`: 4.6 °C",
     "# your code here\n",
     'print(raw["temperature_C"].mean().round(1))\nprint(clean["temperature_C"].mean().round(1))'),

    ("md", "### Step 6. Swapped digits\n\nWhat did `HX-311` have in its other inspections?"),
    ("code", 'raw[raw["equipment_id"] == "HX-311"]["install_year"].value_counts()'),
    ("md", "`1985` ten times, `1895` once: two digits were swapped. `VLV-203` has the same story: "
           "`1986` twelve times, and `1896` once, in a row where the ID is written `' vlv-203 '` (Session 9). Here we **know** the right value, so we fix it, not `NaN`."),
    ("task", "**Task 9.** In `clean`, change `1895` to `1985` and `1896` to `1986`. Then the smallest "
             "`install_year` in `clean` and in `raw`.\n\n✓ Expected: `1984` and `1895`",
     "# your code here\n",
     'clean.loc[clean["install_year"] == 1895, "install_year"] = 1985\n'
     'clean.loc[clean["install_year"] == 1896, "install_year"] = 1986\n'
     'print(clean["install_year"].min())\nprint(raw["install_year"].min())'),
    ("md", "**Our cleaning log:** `temperature_C` Kelvin (13) → − 273.15; `vibration_mm_s` `-1` (8) → `NaN`; "
           "`install_year` swapped digits (2) → 1985, 1986. `raw` + the log: anyone can repeat it."),

    # ---------------------------------------------------------------- Part 5: what happened
    ("md", "## Part 5 — what happened?\n\n"
           "- impossible values hide at the edges: `.min()`, `.max()`\n"
           "- find the reason first: a unit (Kelvin), an error code (`-1`), a typo (1895)\n"
           "- `.loc[rows, column] = value` changes only these cells\n"
           "- `clean = raw` is a **second name**, not a copy. `clean = raw.copy()`\n"
           "- keep `raw` as in the file; fix `clean`; write the log\n\n"
           "**Add to *My commands*:** `.loc[rows, column] = value`, `.copy()`, each with your own example."),

    # ---------------------------------------------------------------- Part 6: at home
    ("md", "## Part 6 — at home\n\n"
           "**On our data (15 min).** Restart the session (*Runtime → Restart session*) and run the setup cell. "
           "Without your notes: `clean = raw.copy()`, fix the three columns, and compare the mean temperature "
           "of `raw` and `clean`.\n\n"
           "**On your own data (15 min).** Take a table from your work. ⚠️ **Do not upload work files to Colab.** "
           "In Excel, **first save a copy of the file** (the `.copy()` of Excel). Sort a number column both ways "
           "and answer on paper:\n\n"
           "1. The smallest and the largest value: are they possible?\n"
           "2. An impossible one: what is it probably? A unit, an error code, a typo?\n"
           "3. Can you fix it, or must it stay empty?\n\n"
           "Bring the **answers**, not the file."),

    # ---------------------------------------------------------------- Part 7: extra
    ("md", "## Part 7 — extra (optional)"),
    ("task", "**Extra 1.** Why `.loc`? Try it without: **predict**, then run.\n\n"
             "```python\ntest = raw.copy()\nhot = test[\"temperature_C\"] > 200\ntest[hot][\"temperature_C\"] = 0\n"
             "print((test[\"temperature_C\"] > 200).sum())\n```\n\n"
             "✓ Expected: still `13`, and a warning. `test[hot]` is a temporary piece; the change goes there, "
             "not into `test`. Use `test.loc[hot, \"temperature_C\"] = 0`",
     "# your code here\n",
     'test = raw.copy()\nhot = test["temperature_C"] > 200\ntest.loc[hot, "temperature_C"] = 0\n'
     'print((test["temperature_C"] > 200).sum())'),
    ("task", "**Extra 2.** Fill the missing `inspector` in `clean` with `\"unknown\"` (Session 7). "
             "Then count the missing inspectors in `raw` and in `clean`.\n\n✓ Expected: `39` and `0`",
     "# your code here\n",
     'clean["inspector"] = clean["inspector"].fillna("unknown")\n'
     'print(raw["inspector"].isna().sum())\nprint(clean["inspector"].isna().sum())'),
]))


# --------------------------------------------------------------------------- Session 9: categories
CLEAN_7_8_SETUP = (
    XL_SETUP.replace("import pandas as pd", "import numpy as np\nimport pandas as pd") + "\n\n"
    "# Session 5: all sheets in one table, no copies. raw stays as it is\n"
    "sheets = pd.read_excel(url, sheet_name=None)\n"
    "raw = pd.concat(sheets, ignore_index=True).drop_duplicates()\n"
    "df = raw.copy()\n\n"
    "# Session 7: pressure as numbers, unknown inspectors\n"
    'df["pressure_bar "] = pd.to_numeric(df["pressure_bar "].str.replace(",", "."))\n'
    'df["inspector"] = df["inspector"].fillna("unknown")\n\n'
    "# Session 8: -1 is no reading, Kelvin to Celsius\n"
    'no_reading = df["vibration_mm_s"] < 0\n'
    'df.loc[no_reading, "vibration_mm_s"] = np.nan\n'
    'kelvin = df["temperature_C"] > 200\n'
    'df.loc[kelvin, "temperature_C"] = df["temperature_C"] - 273.15\n'
    "df.shape")

S.append(("session09-categories", "Categories, dictionaries and hidden duplicates", [
    ("md", SAVE_COPY + "**How this notebook works.** Run the cells from the top with **Shift + Enter**. "
           "Examples: run them and look. **Tasks**: write 1–2 lines and compare with **✓ Expected**. "
           "Where it says **Predict**, write your guess first, then run.\n\n"
           "The setup cell is long: it repeats our fixes from Sessions 5, 7 and 8. Read the comments, then run it."),
    ("code", CLEAN_7_8_SETUP),

    # ---------------------------------------------------------------- Part 1: one name for one thing
    ("md", "## Part 1 — one name for one thing\n\n"
           "**The case.** The auditor calls: *one heat exchanger, inspected twice on the same day, with the same "
           "numbers?* But we removed all copies in Session 5. Before we can answer, every piece of equipment needs "
           "**one** name.\n\n### Step 1. The ID"),
    ("code", 'print(df["equipment_id"].nunique())\ndf["equipment_id"].unique()[:12]'),
    ("md", "The plant has 60 pieces of equipment. We see 168 IDs: spaces and small letters, like the cities in Session 3."),
    ("task", "**Task 1.** Clean `equipment_id`: `.str.strip()`, then `.str.upper()`. **Store** it, and count the "
             "different IDs again.\n\n✓ Expected: `60`",
     "# your code here\n",
     'df["equipment_id"] = df["equipment_id"].str.strip().str.upper()\nprint(df["equipment_id"].nunique())'),

    ("md", "### Step 2. Type and status"),
    ("code", 'df["equipment_type"].unique()'),
    ("task", "**Task 2.** Clean `equipment_type`: no spaces, small letters (`.str.lower()`). Store it and show "
             "`.value_counts()`.\n\n✓ Expected: `pump` 332, `valve` 261, `heat exchanger` 201",
     "# your code here\n",
     'df["equipment_type"] = df["equipment_type"].str.strip().str.lower()\ndf["equipment_type"].value_counts()'),
    ("task", "**Task 3.** The same for `status`.\n\n✓ Expected: `ok` 760, `defect` 25, `nok` 9",
     "# your code here\n",
     'df["status"] = df["status"].str.strip().str.lower()\ndf["status"].value_counts()'),
    ("md", "`nok` is another **word**: no text method can help. We asked the plant: *NOK is what the old form called "
           "a defect*."),

    # ---------------------------------------------------------------- Part 2: a dictionary
    ("md", "## Part 2 — a dictionary\n\n### Step 3. 🔍 `{key: value}`\n\n"
           "A dictionary: you ask with the **key**, you get the **value**."),
    ("code", 'meaning = {"nok": "defect"}\nprint(meaning["nok"])'),
    ("task", "**Task 4.** **Predict, then run:** `meaning[\"ok\"]`.\n\n"
             "✓ Expected: `KeyError: 'ok'`. This key is not in the dictionary",
     "# your code here\n", '# meaning["ok"]   # KeyError: \'ok\''),
    ("task", "**Task 5.** Make a dictionary `full_name` with two keys: `\"PMP\"` → `\"pump\"` and "
             "`\"VLV\"` → `\"valve\"`. Print the value for `\"VLV\"`.\n\n✓ Expected: `valve`",
     "# your code here\n", 'full_name = {"PMP": "pump", "VLV": "valve"}\nprint(full_name["VLV"])'),

    ("md", "### Step 4. Translate a column\n\n`.map(dictionary)` translates every value. **Predict:** how many "
           "statuses will be missing (`NaN`) after this?"),
    ("code", 'new_status = df["status"].map(meaning)\nprint(new_status.isna().sum())'),
    ("md", "**785**, and no error. `ok` and `defect` are not in the dictionary, so `.map()` gives `NaN`. "
           "Luckily we did not store it in `df`.\n\n"
           "`.replace(dictionary)` changes only the values that are in the dictionary and leaves the rest."),
    ("task", "**Task 6.** Use `.replace(meaning)` on `status`, store it, and show `.value_counts()`.\n\n"
             "✓ Expected: `ok` 760, `defect` 34",
     "# your code here\n", 'df["status"] = df["status"].replace(meaning)\ndf["status"].value_counts()'),

    ("md", "### Step 5. Rename a column\n\nThe same idea, old name → new name: "
           "`df.rename(columns={\"old\": \"new\"})`. It gives a **new** table: store it with `df = …`."),
    ("task", "**Task 7.** Rename `\"pressure_bar \"` (with the space) to `\"pressure_bar\"`. Then print the maximum of "
             "`df[\"pressure_bar\"]`.\n\n✓ Expected: `60.3`, and no `KeyError`",
     "# your code here\n",
     'df = df.rename(columns={"pressure_bar ": "pressure_bar"})\nprint(df["pressure_bar"].max())'),

    # ---------------------------------------------------------------- Part 3: hidden duplicates
    ("md", "## Part 3 — hidden duplicates\n\n### Step 6. The same equipment, twice on the same day?\n\n"
           "`.duplicated(subset=[...])` compares only the columns in the list. First in `raw`, with the old IDs:"),
    ("code", 'same_day = ["equipment_id", "inspection_date"]\nprint(raw.duplicated(subset=same_day).sum())'),
    ("task", "**Task 8.** Now the same in `df`, with clean IDs.\n\n"
             "✓ Expected: `15`. The different spellings were hiding the copies",
     "# your code here\n", "print(df.duplicated(subset=same_day).sum())"),
    ("md", "Look at one pair. What is different?"),
    ("code", 'one_day = df["inspection_date"] == "2026-02-16"\nhx_312 = df["equipment_id"] == "HX-312"\n'
             "df[one_day & hx_312]"),
    ("md", "Only `inspection_id`. Is it so in all 15 pairs? Take the table **without** this column and count the "
           "full copies:"),
    ("code", 'without_number = df.drop(columns="inspection_id")\nprint(without_number.duplicated().sum())'),
    ("task", "**Task 9.** Also 15: real copies, entered twice. Remove them: `.drop_duplicates(subset=same_day)`. "
             "**Store** the result and print the shape.\n\n✓ Expected: `(779, 12)`",
     "# your code here\n", "df = df.drop_duplicates(subset=same_day)\nprint(df.shape)"),

    # ---------------------------------------------------------------- Part 4: detective round
    ("md", "## Part 4 — 🕵️ detective round (in pairs)\n\n"
           "No **✓ Expected** here. For each question write on paper: the **command**, the **answer**, and "
           "*is it strange?* Stuck for 2 minutes? Take the next question.\n\n"
           "You need Task 9 done: `df` has 779 rows. Compare questions 1–3 with your answers from Session 6."),
    ("task", "**Question 1.** How many inspections of pumps are there?",
     "# your code here\n", 'pump = df["equipment_type"] == "pump"\nprint(pump.sum())'),
    ("answer", "327. In Session 6 we found 264: the other spellings were missing"),
    ("task", "**Question 2.** How many times was `PMP-017` inspected?",
     "# your code here\n", 'pmp_017 = df["equipment_id"] == "PMP-017"\nprint(pmp_017.sum())'),
    ("answer", "13. In Session 6 we found 8"),
    ("task", "**Question 3.** What was its highest vibration?",
     "# your code here\n", 'print(df[pmp_017]["vibration_mm_s"].max())'),
    ("answer", "3.2 mm/s. In Session 6: 3.1. The highest value was in a row with another spelling"),
    ("task", "**Question 4.** How many inspections ended with the status `defect`?",
     "# your code here\n", 'defect = df["status"] == "defect"\nprint(defect.sum())'),
    ("answer", "34"),
    ("task", "**Question 5.** How many of them failed within 30 days?",
     "# your code here\n", 'failed = df["failed_within_30d"] == "yes"\nprint((defect & failed).sum())'),
    ("answer", "14 of 34"),
    ("task", "**Question 6.** And how many had the status `ok`, and failed?",
     "# your code here\n", 'ok = df["status"] == "ok"\nprint((ok & failed).sum())'),
    ("answer", "100. Strange and important: most failures had the status `ok`. The status alone does not warn you"),
    ("task", "**★ Finished early?** The final answer for the manager: how many inspections had vibration above 5, "
             "and how many of them failed? Compare with 51 of 70 from Session 6.",
     "# your code here\n",
     'high = df["vibration_mm_s"] > 5\nprint(high.sum())\nprint((high & failed).sum())'),
    ("answer", "50 of 69 (72 %), in the whole register 114 of 779 (14.6 %). The answer stays, and now we can sign it"),

    # ---------------------------------------------------------------- Part 5: what happened
    ("md", "## Part 5 — what happened?\n\n"
           "- clean the text first: `.str.strip()`, `.str.upper()` or `.str.lower()`\n"
           "- another word for the same thing: a **dictionary**, after you ask\n"
           "- `.map()` makes `NaN` from every value that is not in the dictionary; `.replace()` leaves it\n"
           "- `.duplicated(subset=[...])` compares only some columns. Clean first, then look for copies again\n\n"
           "**Add to *My commands*:** `{key: value}`, `.replace()`, `.rename(columns=...)`, "
           "`.duplicated(subset=[...])`, each with your own example."),

    # ---------------------------------------------------------------- Part 6: at home
    ("md", "## Part 6 — at home\n\n"
           "**On our data (15 min).** Restart the session (*Runtime → Restart session*) and run the setup cell. "
           "Without your notes: clean `equipment_id` and `equipment_type`, remove the hidden copies. "
           "How many inspections of **valves** are there?\n\n✓ Expected: `257`\n\n"
           "**On your own data (15 min).** Take a table from your work. ⚠️ **Do not upload work files to Colab.** "
           "In Excel, answer on paper:\n\n"
           "1. One column with categories: which spellings mean the same? (*Filter*, *Фільтр*, shows the list)\n"
           "2. Write the dictionary: `{\"old word\": \"right word\", …}`\n"
           "3. Which 2–3 columns together say \"this is the same record\"?\n\n"
           "Bring the **answers**, not the file."),

    # ---------------------------------------------------------------- Part 7: extra
    ("md", "## Part 7 — extra (optional)"),
    ("task", "**Extra 1.** `.map()` is useful when the dictionary is **complete**. Make a new column `days` from "
             "`equipment_type`: a pump is inspected every 30 days, a valve every 60, a heat exchanger every 90 "
             "(invented numbers). Check that no value is missing.\n\n✓ Expected: `0` missing",
     "# your code here\n",
     'interval = {"pump": 30, "valve": 60, "heat exchanger": 90}\ndf["days"] = df["equipment_type"].map(interval)\n'
     'print(df["days"].isna().sum())'),
    ("task", "**Extra 2.** The first three letters of an ID say the type: `.str[:3]` (Session 3). Count them.\n\n"
             "✓ Expected: `PMP` 327, `VLV` 257, `HX-` 195: the same as `equipment_type`",
     "# your code here\n", 'df["equipment_id"].str[:3].value_counts()'),
]))


# --------------------------------------------------------------------------- Session 10: groups
CLEAN_ALL_SETUP = (
    XL_SETUP.replace("import pandas as pd", "import numpy as np\nimport pandas as pd") + "\n\n"
    "# Session 5: all sheets in one table, no copies. raw stays as it is\n"
    "sheets = pd.read_excel(url, sheet_name=None)\n"
    "raw = pd.concat(sheets, ignore_index=True).drop_duplicates()\n"
    "df = raw.copy()\n\n"
    "# Session 7: pressure as numbers, unknown inspectors\n"
    'df = df.rename(columns={"pressure_bar ": "pressure_bar"})\n'
    'df["pressure_bar"] = pd.to_numeric(df["pressure_bar"].str.replace(",", "."))\n'
    'df["inspector"] = df["inspector"].fillna("unknown")\n\n'
    "# Session 8: -1 is no reading, Kelvin to Celsius, two typos in the year\n"
    'no_reading = df["vibration_mm_s"] < 0\n'
    'df.loc[no_reading, "vibration_mm_s"] = np.nan\n'
    'kelvin = df["temperature_C"] > 200\n'
    'df.loc[kelvin, "temperature_C"] = df["temperature_C"] - 273.15\n'
    'df["install_year"] = df["install_year"].replace({1895: 1985, 1896: 1986})\n\n'
    "# Session 9: one name for one thing, hidden copies\n"
    'df["equipment_id"] = df["equipment_id"].str.strip().str.upper()\n'
    'df["equipment_type"] = df["equipment_type"].str.strip().str.lower()\n'
    'df["status"] = df["status"].str.strip().str.lower().replace({"nok": "defect"})\n'
    'df = df.drop_duplicates(subset=["equipment_id", "inspection_date"])\n'
    "df.shape")

S.append(("session10-groups", "New columns and groups: what fails more often?", [
    ("md", SAVE_COPY + "**How this notebook works.** Run the cells from the top with **Shift + Enter**. "
           "Examples: run them and look. **Tasks**: write 1–2 lines and compare with **✓ Expected**. "
           "Where it says **Predict**, write your guess first, then run.\n\n"
           "The setup cell repeats **all** our fixes from Sessions 5–9. Read the comments, then run it. "
           "You should see `(779, 12)`."),
    ("code", CLEAN_ALL_SETUP),

    # ---------------------------------------------------------------- Part 1: new columns
    ("md", "## Part 1 — new columns\n\n"
           "**The case.** Your manager has money for extra checks: *pumps, valves or heat exchangers? Which ones fail "
           "most often?*\n\n### Step 1. 🔍 Why 0 and 1?"),
    ("code", "example = [1, 0, 0, 1, 0]   # 1 = failed\nprint(sum(example))\nprint(sum(example) / len(example))"),
    ("md", "The **sum** of 0/1 counts the failures. The **mean** is the **share**: 0.4 = 40 %."),
    ("md", "### Step 2. From words to numbers\n\n"
           "`df[\"new name\"] = …` makes a **new column**. `.map(dictionary)` translates the words (Session 9)."),
    ("task", "**Task 1.** Make the dictionary `yes_no`: `\"yes\"` → `1`, `\"no\"` → `0`. Then make the column `failed` from "
             "`failed_within_30d` with `.map()`. Check how many values are missing.\n\n✓ Expected: `0`",
     "# your code here\n",
     'yes_no = {"yes": 1, "no": 0}\ndf["failed"] = df["failed_within_30d"].map(yes_no)\n'
     'print(df["failed"].isna().sum())'),
    ("task", "**Task 2.** Now one word is enough: the sum and the mean (3 decimals) of `failed`.\n\n"
             "✓ Expected: `114` and `0.146` (14.6 %)",
     "# your code here\n", 'print(df["failed"].sum())\nprint(df["failed"].mean().round(3))'),

    ("md", "### Step 3. Calculate a column"),
    ("task", "**Task 3.** Make the column `age`: 2026 minus `install_year`. Print the youngest and the oldest.\n\n"
             "✓ Expected: `11` and `42`",
     "# your code here\n", 'df["age"] = 2026 - df["install_year"]\nprint(df["age"].min())\nprint(df["age"].max())'),
    ("task", "**Task 4.** Make the column `old`: is `age` above 30? (`True` / `False`.) How many rows are `True`?\n\n"
             "✓ Expected: `297`",
     "# your code here\n", 'df["old"] = df["age"] > 30\nprint(df["old"].sum())'),
    ("code", 'df[["equipment_id", "install_year", "age", "old", "failed"]].head()'),

    # ---------------------------------------------------------------- Part 2: groups
    ("md", "## Part 2 — groups\n\n### Step 4. All groups at once\n\nBy hand, one type at a time:"),
    ("code", 'pump = df["equipment_type"] == "pump"\nprint(df[pump]["failed"].sum())'),
    ("md", "`.groupby()` does it for **every** type. Read from left to right: make groups, take the column, "
           "one number for each group."),
    ("code", 'df.groupby("equipment_type")["failed"].sum()'),
    ("md", "Pumps have the most failures: 46. **Predict:** are pumps the worst?"),
    ("task", "**Task 5.** The same line, but with `.mean()` instead of `.sum()` (3 decimals: `.round(3)`).\n\n"
             "✓ Expected: `heat exchanger` 0.144, `pump` 0.141, `valve` 0.156. Pumps have the **lowest** share",
     "# your code here\n", 'df.groupby("equipment_type")["failed"].mean().round(3)'),
    ("md", "There are simply more inspections of pumps. `.agg([...])` shows several numbers together:"),
    ("code", 'df.groupby("equipment_type")["failed"].agg(["sum", "count", "mean"]).round(3)'),
    ("md", "**The rule:** groups have different sizes, so compare **shares**, not sums. And look at `count`."),

    ("md", "### Step 5. Another question\n\nThe three types are almost the same. Ask another column."),
    ("task", "**Task 6.** The share of failures for old and not old equipment (column `old`).\n\n"
             "✓ Expected: `False` 0.120, `True` 0.189",
     "# your code here\n", 'df.groupby("old")["failed"].mean().round(3)'),

    # ---------------------------------------------------------------- Part 3: detective round
    ("md", "## Part 3 — 🕵️ detective round (in pairs)\n\n"
           "**Where should the money go?** No **✓ Expected** here. For each question write on paper: the **command**, "
           "the **answer**, and *would I spend money because of it?* Stuck for 2 minutes? Take the next question.\n\n"
           "You need the column `failed` from Task 1."),
    ("task", "**Question 1.** Make a column `high`: vibration above 5. What share failed with and without high vibration?",
     "# your code here\n", 'df["high"] = df["vibration_mm_s"] > 5\ndf.groupby("high")["failed"].mean().round(3)'),
    ("answer", "72.5 % with high vibration, 9.0 % without. Yes: this is where to look first"),
    ("task", "**Question 2.** What share failed for each `status`?",
     "# your code here\n", 'df.groupby("status")["failed"].mean().round(3)'),
    ("answer", "`defect` 41.2 %, `ok` 13.4 %. A defect is a warning, but weaker than high vibration"),
    ("task", "**Question 3.** Which inspector has the highest share of failures? "
             "(Add `.sort_values(ascending=False)`.)",
     "# your code here\n",
     'df.groupby("inspector")["failed"].mean().round(3).sort_values(ascending=False)'),
    ("answer", "M. Shevchenko, 17.0 %. But inspectors do not cause failures: small differences between groups "
               "happen by chance. No money for this one"),
    ("task", "**Question 4.** Which piece of equipment (`equipment_id`) has the highest share? "
             "How many inspections does it have? (Use `.agg([...])` and `.sort_values(\"mean\", ascending=False)`.)",
     "# your code here\n",
     'by_id = df.groupby("equipment_id")["failed"].agg(["sum", "count", "mean"]).round(3)\n'
     'by_id.sort_values("mean", ascending=False).head()'),
    ("answer", "PMP-005: 7 of 12 (58.3 %). Only 12 inspections, so it is a reason to look closer, not a proof"),
    ("task", "**Question 5.** The mean vibration of the inspections that failed (`failed` is 1) and did not fail (0)?",
     "# your code here\n", 'df.groupby("failed")["vibration_mm_s"].mean().round(1)'),
    ("answer", "4.4 and 2.3 mm/s"),
    ("task", "**Question 6.** The safety report needs pressure in MPa (1 bar = 0.1 MPa). Make the column "
             "`pressure_MPa`. What is the highest value (2 decimals)?",
     "# your code here\n",
     'df["pressure_MPa"] = df["pressure_bar"] * 0.1\nprint(round(df["pressure_MPa"].max(), 2))'),
    ("answer", "6.03 MPa"),
    ("task", "**★ Finished early?** Two columns make smaller groups: `df.groupby([\"old\", \"high\"])`. "
             "Which of the four groups fails most often?",
     "# your code here\n",
     'df.groupby(["old", "high"])["failed"].agg(["count", "mean"]).round(3)'),
    ("answer", "Old **and** high vibration: 83.3 %, 24 inspections. Not old, no high vibration: only 6.4 %"),

    # ---------------------------------------------------------------- Part 4: what happened
    ("md", "## Part 4 — what happened?\n\n"
           "- `df[\"new\"] = …`: a new column from words, from a calculation, or from a condition\n"
           "- 0/1: the **sum** counts, the **mean** is the share\n"
           "- `df.groupby(\"group\")[\"column\"].mean()`: one number for each group\n"
           "- groups of different sizes: compare **shares**, not sums, and look at `count`\n\n"
           "**Add to *My commands*:** `df[\"new\"] = …`, `.groupby()`, `.agg([...])`, each with your own example."),

    # ---------------------------------------------------------------- Part 5: at home
    ("md", "## Part 5 — at home\n\n"
           "**On our data (15 min).** Restart the session (*Runtime → Restart session*) and run the setup cell. "
           "Without your notes: what share of inspections failed for equipment older than **35** years, and for the "
           "rest?\n\n✓ Expected: `0.218` and `0.120`\n\n"
           "**On your own data (15 min).** Take a table from your work. ⚠️ **Do not upload work files to Colab.** "
           "Answer on paper:\n\n"
           "1. Which column could you **calculate**? (an age, a difference, a ratio, above a limit)\n"
           "2. Which groups would you compare? Are they the same size?\n"
           "3. Your own \"failed yes/no\": what would be 1, and what 0?\n\n"
           "Bring the **answers**, not the file."),

    # ---------------------------------------------------------------- Part 6: extra
    ("md", "## Part 6 — extra (optional)"),
    ("task", "**Extra 1.** Several columns at once: the mean `vibration_mm_s`, `temperature_C` and `pressure_bar` for each "
             "`equipment_type` (1 decimal). Put a **list** of names after `.groupby()`.\n\n"
             "✓ Expected: pumps vibrate the most (3.0), heat exchangers are the hottest (79.3), valves have the highest "
             "pressure (41.3)",
     "# your code here\n",
     'df.groupby("equipment_type")[["vibration_mm_s", "temperature_C", "pressure_bar"]].mean().round(1)'),
    ("task", "**Extra 2.** How many pieces of equipment had **no** failure at all? (Group by `equipment_id`, sum, then a "
             "condition and `.sum()`.)\n\n✓ Expected: `19` of 60",
     "# your code here\n",
     'failures = df.groupby("equipment_id")["failed"].sum()\nprint((failures == 0).sum())'),
]))


# --------------------------------------------------------------------------- Session 11: plots
PLOT_SETUP = (
    CLEAN_ALL_SETUP.replace("import pandas as pd", "import pandas as pd\nimport matplotlib.pyplot as plt", 1)
    .replace("\ndf.shape", '\n\n# Session 10: new columns\ndf["failed"] = df["failed_within_30d"].map({"yes": 1, "no": 0})\n'
                           'df["age"] = 2026 - df["install_year"]\ndf.shape'))

S.append(("session11-plots", "Plots: which columns help to predict a failure?", [
    ("md", SAVE_COPY + "**How this notebook works.** Run the cells from the top with **Shift + Enter**. "
           "Examples: run them and look. **Tasks**: write a few lines and compare with **✓ Expected**. "
           "Where it says **Predict**, write your guess first, then run.\n\n"
           "The setup cell repeats all our fixes and the new columns from Session 10. You should see `(779, 14)`."),
    ("code", PLOT_SETUP),

    # ---------------------------------------------------------------- Part 1: one column
    ("md", "## Part 1 — one column\n\n"
           "**The case.** Your manager: *from February, a model should warn us before a failure.* A model learns from "
           "columns. Which ones do we give it?\n\n### Step 1. A histogram\n\n"
           "`plt.hist(column, bins=30)` cuts the range into 30 intervals and counts the rows in each. "
           "First `raw`, before cleaning:"),
    ("code", 'plt.hist(raw["temperature_C"], bins=30)\nplt.xlabel("temperature, °C")\nplt.ylabel("inspections")\nplt.show()'),
    ("task", "**Task 1.** What is the small group on the right?\n\n"
             "✓ Expected: 13 temperatures in Kelvin (Session 8). One plot shows them at once",
     "", None),
    ("task", "**Task 2.** The same histogram for the clean table `df`. Copy the cell above and change one word. "
             "How many hills do you see?\n\n"
             "✓ Expected: three hills, about 50, 63 and 79 °C: valves, pumps, heat exchangers",
     "# your code here\n",
     'plt.hist(df["temperature_C"], bins=30)\nplt.xlabel("temperature, °C")\nplt.ylabel("inspections")\nplt.show()'),

    ("md", "### Step 2. Your own histogram"),
    ("task", "**Task 3.** A histogram of `vibration_mm_s` from `df`, 30 bins, both axes named, **with the unit**. "
             "Where are most values?\n\n✓ Expected: most are between 1 and 3 mm/s, with a long tail to 7.5",
     "# your code here\n",
     'plt.hist(df["vibration_mm_s"], bins=30)\nplt.xlabel("vibration, mm/s")\nplt.ylabel("inspections")\nplt.show()'),

    ("md", "### Step 3. Failed or not: two histograms in one plot\n\n"
           "The same `bins` for both, so we can compare. `alpha=0.6` makes the colours transparent."),
    ("code", 'failed = df["failed"] == 1\nnot_failed = df["failed"] == 0\nsteps = [0, 1, 2, 3, 4, 5, 6, 7, 8]\n\n'
             'plt.hist(df[not_failed]["vibration_mm_s"], bins=steps, alpha=0.6, label="no failure")\n'
             'plt.hist(df[failed]["vibration_mm_s"], bins=steps, alpha=0.6, label="failed")\n'
             'plt.xlabel("vibration, mm/s")\nplt.ylabel("inspections")\nplt.legend()\nplt.show()'),
    ("task", "**Task 4.** From which vibration are there more failures than good inspections?\n\n"
             "✓ Expected: from 5 mm/s. The two groups stand apart, so vibration helps a model",
     "", None),

    # ---------------------------------------------------------------- Part 2: two columns
    ("md", "## Part 2 — two columns\n\n### Step 4. A scatter plot\n\n"
           "`plt.scatter(x, y)`: one point for each inspection. `s=10`: small points."),
    ("code", 'plt.scatter(df["pressure_bar"], df["temperature_C"], s=10)\nplt.xlabel("pressure, bar")\n'
             'plt.ylabel("temperature, °C")\nplt.show()'),
    ("md", "Higher pressure, lower temperature. `.corr()` gives one number: near 1 they go up together, near 0 no "
           "straight line, near −1 one goes up and the other down."),
    ("task", "**Task 5.** `df[\"pressure_bar\"].corr(df[\"temperature_C\"])`, 2 decimals.\n\n"
             "✓ Expected: `-0.79`: strong. **Predict:** does pressure cool the equipment?",
     "# your code here\n", 'print(df["pressure_bar"].corr(df["temperature_C"]).round(2))'),
    ("md", "### Step 5. Look inside the groups"),
    ("task", "**Task 6.** Take only the pumps: `pumps = df[df[\"equipment_type\"] == \"pump\"]`. "
             "The same correlation, only for `pumps`?\n\n"
             "✓ Expected: `-0.09`: almost nothing. The strong line came from three different **types** of equipment",
     "# your code here\n",
     'pumps = df[df["equipment_type"] == "pump"]\nprint(pumps["pressure_bar"].corr(pumps["temperature_C"]).round(2))'),
    ("md", "**The rule:** a strong correlation is not a cause. First ask: are there groups in my data?\n\n"
           "Now all number columns against `failed`:"),
    ("code", 'numbers = ["vibration_mm_s", "age", "temperature_C", "pressure_bar", "failed"]\n'
             'df[numbers].corr()["failed"].round(2)'),

    # ---------------------------------------------------------------- Part 3: detective round
    ("md", "## Part 3 — 🕵️ detective round (in pairs)\n\n"
           "**Choose the columns for the model.** No **✓ Expected** here. For each question: a plot or a number, and one "
           "sentence on paper: *what do I see?* Stuck for 2 minutes? Take the next question."),
    ("task", "**Question 1.** A histogram of `pressure_bar`. Why are there two separate groups?",
     "# your code here\n",
     'plt.hist(df["pressure_bar"], bins=30)\nplt.xlabel("pressure, bar")\nplt.ylabel("inspections")\nplt.show()'),
    ("answer", "Above about 20 bar there are only valves. Pumps and heat exchangers are below 16 bar"),
    ("task", "**Question 2.** Only for `pumps` (Task 6): a scatter plot, vibration to the right, temperature up. "
             "And the correlation?",
     "# your code here\n",
     'plt.scatter(pumps["vibration_mm_s"], pumps["temperature_C"], s=10)\nplt.xlabel("vibration, mm/s")\n'
     'plt.ylabel("temperature, °C")\nplt.show()\n'
     'print(pumps["vibration_mm_s"].corr(pumps["temperature_C"]).round(2))'),
    ("answer", "0.38: pumps that vibrate more are also a bit warmer. Here the group does not explain it: all are pumps"),
    ("task", "**Question 3.** PMP-005 had the highest share of failures (Session 10). Draw its vibration, row after row: "
             "`plt.plot(pump_5[\"vibration_mm_s\"], \"o-\")`, where `pump_5` has only the rows of PMP-005. What do you see?",
     "# your code here\n",
     'pump_5 = df[df["equipment_id"] == "PMP-005"]\nplt.plot(pump_5["vibration_mm_s"], "o-")\n'
     'plt.xlabel("row in the register")\nplt.ylabel("vibration, mm/s")\nplt.show()'),
    ("answer", "It grows all the time, from 3.3 to 7.3 mm/s. We could see the failure coming"),
    ("task", "**Question 4.** The same for PMP-017. What is different?",
     "# your code here\n",
     'pump_17 = df[df["equipment_id"] == "PMP-017"]\nplt.plot(pump_17["vibration_mm_s"], "o-")\n'
     'plt.xlabel("row in the register")\nplt.ylabel("vibration, mm/s")\nplt.show()'),
    ("answer", "It stays between 2.5 and 3.2 mm/s. Look at the numbers on the axis: the plot zooms in, so small changes look big"),
    ("task", "**Question 5.** The correlation of `temperature_C` with `failed` was 0.08 for all equipment. "
             "And only for `pumps`?",
     "# your code here\n", 'print(pumps["temperature_C"].corr(pumps["failed"]).round(2))'),
    ("answer", "0.23. 70 °C is hot for a pump, but cool for a heat exchanger. So temperature helps more **together** "
               "with the type"),
    ("task", "**Question 6.** Your list for the model: three columns you **give** it, and two you do **not**. "
             "Why? One sentence for each.",
     "", None),
    ("answer", "Give: `vibration_mm_s`, `age`, `temperature_C` together with `equipment_type`. Not: `inspection_id`, "
               "`inspector`, and **never** `failed_within_30d`: it is the answer itself, and nobody knows it on the day "
               "of the inspection"),
    ("task", "**★ Finished early?** Two plots from Questions 3 and 4 in one picture, with `label=` and `plt.legend()`. "
             "Now both pumps have the same axis.",
     "# your code here\n",
     'plt.plot(pump_5["vibration_mm_s"], "o-", label="PMP-005")\n'
     'plt.plot(pump_17["vibration_mm_s"], "o-", label="PMP-017")\n'
     'plt.xlabel("row in the register")\nplt.ylabel("vibration, mm/s")\nplt.legend()\nplt.show()'),

    # ---------------------------------------------------------------- Part 4: what happened
    ("md", "## Part 4 — what happened?\n\n"
           "- a histogram: where the values are, and which ones stand alone\n"
           "- a scatter plot: two columns, one point for each row. `.corr()`: a number from −1 to 1\n"
           "- a strong correlation can come from **groups**: look inside them\n"
           "- a good column for a model: the failures stand apart, and you know it **before** the failure\n\n"
           "**Add to *My commands*:** `plt.hist()`, `plt.scatter()`, `.corr()`, `plt.xlabel()`, each with your own example."),

    # ---------------------------------------------------------------- Part 5: at home
    ("md", "## Part 5 — at home\n\n"
           "**On our data (15 min).** Restart the session (*Runtime → Restart session*) and run the setup cell. "
           "Without your notes: a histogram of `vibration_mm_s`, only for **valves**, with both axes named. "
           "What is the largest value?\n\n✓ Expected: `7.1`\n\n"
           "**On your own data (15 min).** Take a table from your work. ⚠️ **Do not upload work files to Colab.** "
           "In Excel, select a number column and choose *Insert → Histogram* (*Вставлення → Гістограма*). "
           "Answer on paper:\n\n"
           "1. How many hills? Are there groups behind them?\n"
           "2. Does any value stand alone at the edge?\n"
           "3. What would you like to **predict**, and which 3 columns could help?\n\n"
           "Bring the **answers**, not the file."),

    # ---------------------------------------------------------------- Part 6: extra
    ("md", "## Part 6 — extra (optional)"),
    ("task", "**Extra 1.** Draw the histogram of `vibration_mm_s` three times: with `bins=5`, `bins=30` and `bins=200`. "
             "Which one tells you the most?\n\n"
             "✓ Expected: 30. With 5 you lose the shape, with 200 you see only noise",
     "# your code here\n",
     'plt.hist(df["vibration_mm_s"], bins=5)\nplt.show()\nplt.hist(df["vibration_mm_s"], bins=30)\nplt.show()\n'
     'plt.hist(df["vibration_mm_s"], bins=200)\nplt.show()'),
    ("task", "**Extra 2.** `plt.savefig(\"vibration.png\", dpi=150)` saves a plot as a picture for a report. Put it "
             "**before** `plt.show()`. Find the file in Colab: the folder icon on the left.\n\n"
             "✓ Expected: a file `vibration.png`",
     "# your code here\n",
     'plt.hist(df["vibration_mm_s"], bins=30)\nplt.xlabel("vibration, mm/s")\nplt.ylabel("inspections")\n'
     'plt.savefig("vibration.png", dpi=150)\nplt.show()'),
]))


# --------------------------------------------------------------------------- Session 12: a function and a folder
S.append(("session12-function", "One line of cleaning: a function and a project folder", [
    ("md", SAVE_COPY + '**How this notebook works.** Run the cells from the top with **Shift + Enter**. Examples: run them and look. **Tasks**: write a few lines and compare with **✓ Expected**. Where it says **Predict**, write your guess first, then run.\n\nToday the setup cell only **reads** the file. The cleaning is your job. You should see `(819, 12)`.'),
    ('code', '# Setup: run this cell first\nimport numpy as np\nimport pandas as pd\n\nurl = "https://squatandrope.github.io/ML-engineers-2026/data/inspections_2026_H1.xlsx"\nsheets = pd.read_excel(url, sheet_name=None)\nraw = pd.concat(sheets, ignore_index=True)\nraw.shape'),
    ('md', '## Part 1 — a function\n\n**The case.** The auditor: *show me how the raw file became this table.* Your manager: *the July file comes on Thursday. Can you do it again?* So we put all our cleaning in **one** place, with a name.\n\n### Step 1. 🔍 Your first function\n\n`def` saves a recipe. It runs only when you call it by name.'),
    ('code', 'def to_celsius(kelvin):\n    return kelvin - 273.15\n\nprint(to_celsius(353.15))\nprint(to_celsius(373.15))'),
    ('task', '**Task 1.** Write a function `to_bar(mpa)`: 1 MPa is 10 bar. Then print `to_bar(1.6)`.\n\nRemember the `:` at the end of the first line, and 4 spaces in the second.\n\n✓ Expected: `16.0`', '''# your code here
''', '''def to_bar(mpa):
    return mpa * 10

print(to_bar(1.6))'''),
    ('task', '**Task 2.** Write `to_age(year)`: 2026 minus the year. Then use it on a **whole column**: the largest value of `to_age(raw["install_year"])`.\n\n✓ Expected: `131`. **Think:** is the function wrong, or the data?', '''# your code here
''', '''def to_age(year):
    return 2026 - year

print(to_age(raw["install_year"]).max())'''),
    ('answer', 'The data: the year 1895 (Session 8). `raw` is not cleaned yet'),
    ('md', '### Step 2. The trap of the day\n\n**Predict:** what does this print?'),
    ('code', 'def to_mpa(bar):\n    bar / 10\n\nprint(to_mpa(16))'),
    ('task', '**Task 3.** No error, but `None`: nothing came back. Copy the function here and correct it.\n\n✓ Expected: `1.6`', '''# your code here
''', '''def to_mpa(bar):
    return bar / 10

print(to_mpa(16))'''),
    ('md', '### Step 3. All our cleaning in one function\n\nThe steps are in the order of our sessions. Every line has 4 spaces: it is **inside** the function. (In Colab: select lines and press **Tab** to move them to the right.)'),
    ('task', '**Task 4.** Three lines are missing: the ones from **Session 9**. Write them under the comments, then run.\n\n✓ Expected: `(779, 14)` and two names: `ok`, `defect`. If you see more names, look at your `status` line', '''def clean(raw):
    df = raw.copy()

    # Session 5: full copies
    df = df.drop_duplicates()

    # Session 7: pressure as numbers, unknown inspectors
    df = df.rename(columns={"pressure_bar ": "pressure_bar"})
    df["pressure_bar"] = pd.to_numeric(df["pressure_bar"].str.replace(",", "."))
    df["inspector"] = df["inspector"].fillna("unknown")

    # Session 8: -1 is no reading, Kelvin to Celsius, two typos in the year
    no_reading = df["vibration_mm_s"] < 0
    df.loc[no_reading, "vibration_mm_s"] = np.nan
    kelvin = df["temperature_C"] > 200
    df.loc[kelvin, "temperature_C"] = df["temperature_C"] - 273.15
    df["install_year"] = df["install_year"].replace({1895: 1985, 1896: 1986})

    # Session 9: one name for one thing. YOUR 3 LINES:
    # equipment_id: no spaces, capital letters

    # equipment_type: no spaces, small letters

    # status: no spaces, small letters, then "nok" becomes "defect"


    # Session 9: hidden copies
    df = df.drop_duplicates(subset=["equipment_id", "inspection_date"])

    # Session 10: new columns
    df["failed"] = df["failed_within_30d"].map({"yes": 1, "no": 0})
    df["age"] = 2026 - df["install_year"]

    return df

df = clean(raw)
print(df.shape)
print(df["status"].unique())''', '''def clean(raw):
    df = raw.copy()

    # Session 5: full copies
    df = df.drop_duplicates()

    # Session 7: pressure as numbers, unknown inspectors
    df = df.rename(columns={"pressure_bar ": "pressure_bar"})
    df["pressure_bar"] = pd.to_numeric(df["pressure_bar"].str.replace(",", "."))
    df["inspector"] = df["inspector"].fillna("unknown")

    # Session 8: -1 is no reading, Kelvin to Celsius, two typos in the year
    no_reading = df["vibration_mm_s"] < 0
    df.loc[no_reading, "vibration_mm_s"] = np.nan
    kelvin = df["temperature_C"] > 200
    df.loc[kelvin, "temperature_C"] = df["temperature_C"] - 273.15
    df["install_year"] = df["install_year"].replace({1895: 1985, 1896: 1986})

    # Session 9: one name for one thing
    df["equipment_id"] = df["equipment_id"].str.strip().str.upper()
    df["equipment_type"] = df["equipment_type"].str.strip().str.lower()
    df["status"] = df["status"].str.strip().str.lower().replace({"nok": "defect"})

    # Session 9: hidden copies
    df = df.drop_duplicates(subset=["equipment_id", "inspection_date"])

    # Session 10: new columns
    df["failed"] = df["failed_within_30d"].map({"yes": 1, "no": 0})
    df["age"] = 2026 - df["install_year"]

    return df

df = clean(raw)
print(df.shape)
print(df["status"].unique())'''),
    ('task', '**Task 5.** Is the original untouched? Print the largest `temperature_C` in `raw`, and in `df`.\n\n✓ Expected: `357.95` in `raw` (still Kelvin) and `87.5` in `df`', '''# your code here
''', '''print(raw["temperature_C"].max())
print(df["temperature_C"].max().round(2))'''),
    ('md', '## Part 2 — a project folder\n\n### Step 4. Make the folders, keep the raw file\n\n`data/raw`: the file as it came, nobody changes it. `data/clean`: made by the code.\n\n`urlretrieve` downloads the file exactly as it is. Run the cell, then click the **folder icon** on the left. Nothing there? Click *Refresh*.'),
    ('code', 'import os\nfrom urllib.request import urlretrieve\n\nos.makedirs("data/raw", exist_ok=True)\nos.makedirs("data/clean", exist_ok=True)\n\nurlretrieve(url, "data/raw/inspections_2026_H1.xlsx")\nprint(os.listdir("data/raw"))'),
    ('md', '### Step 5. Save the result, read it back'),
    ('task', '**Task 6.** Save `df` as `"data/clean/inspections_h1_clean.csv"` with `.to_csv(…, index=False)`. Read it back with `pd.read_csv()` as `check` and print its shape.\n\n✓ Expected: `(779, 14)`, the same as `df`', '''# your code here
''', '''df.to_csv("data/clean/inspections_h1_clean.csv", index=False)
check = pd.read_csv("data/clean/inspections_h1_clean.csv")
print(check.shape)'''),
    ('task', '**Task 7.** The same once more, but **without** `index=False`, as `"data/clean/test.csv"`. How many columns now? Which one is new?\n\n✓ Expected: 15. The new one is `Unnamed: 0`: the row numbers', '''# your code here
''', '''df.to_csv("data/clean/test.csv")
test_file = pd.read_csv("data/clean/test.csv")
print(test_file.shape)
print(test_file.columns[0])'''),
    ('md', '⚠️ Files in Colab are **temporary**. When the session ends, they are gone. To keep the clean file: folder icon → `⋮` next to the file → *Download* (*Завантажити*).'),
    ('md', '## Part 3 — 🕵️ detective round (in pairs)\n\nYour colleague is on holiday and left you this cleaning function. It runs without any error. **There are 5 mistakes in it.**\n\nFor each question: look at the **result** first, then find the line. Correct it **in this cell**, run it again, and go to the next question. Stuck for 2 minutes? Compare with your own `clean()`.'),
    ('task', "**The colleague's function.** Run it as it is. Then correct it here, one mistake after another.", '''def colleague_clean(raw):
    df = raw

    # Kelvin to Celsius
    kelvin = df["temperature_C"] > 200
    df.loc[kelvin, "temperature_C"] = df["temperature_C"] - 237.15

    # -1 is no reading
    no_reading = df["vibration_mm_s"] < 0
    df.loc[no_reading, "vibration_mm_s"] = 0

    # one name for one thing
    df["equipment_id"] = df["equipment_id"].str.strip().str.upper()
    df["status"] = df["status"].replace({"nok": "defect"}).str.strip().str.lower()

    # copies
    df = df.drop_duplicates(subset=["equipment_id"])
    return df


test = raw.copy()
result = colleague_clean(test)
print(result.shape)''', '''def colleague_clean(raw):
    df = raw.copy()

    # Kelvin to Celsius
    kelvin = df["temperature_C"] > 200
    df.loc[kelvin, "temperature_C"] = df["temperature_C"] - 273.15

    # -1 is no reading
    no_reading = df["vibration_mm_s"] < 0
    df.loc[no_reading, "vibration_mm_s"] = np.nan

    # one name for one thing
    df["equipment_id"] = df["equipment_id"].str.strip().str.upper()
    df["status"] = df["status"].str.strip().str.lower().replace({"nok": "defect"})

    # copies
    df = df.drop_duplicates(subset=["equipment_id", "inspection_date"])
    return df


test = raw.copy()
result = colleague_clean(test)
print(result.shape)'''),
    ('task', '**Question 1.** How many rows are left? How many should there be? Which line throws away too much?', '''# your code here
''', '''print(result.shape)
print(df.shape)'''),
    ('answer', '60 instead of 779. `subset=["equipment_id"]` keeps one row for each machine. Correct: `["equipment_id", "inspection_date"]`'),
    ('task', '**Question 2.** What is the largest temperature in `result`? Is it possible here? (Correct Question 1 first.)', '''# your code here
''', 'print(result["temperature_C"].max().round(2))'),
    ('answer', '120.8 °C before the correction. Two digits changed places: `237.15` instead of `273.15`. Correct: 87.5'),
    ('task', '**Question 3.** What is the smallest vibration in `result`? What did −1 mean, and what does this number mean?', '''# your code here
''', 'print(result["vibration_mm_s"].min())'),
    ('answer', '0 before the correction: a machine that does not vibrate at all. But −1 meant **no reading**. Correct: `np.nan`, then the smallest is 0.4'),
    ('task', '**Question 4.** Which names are in `status`? One is too many. The line looks correct: read it **from left to right**.', '''# your code here
''', 'print(result["status"].unique())'),
    ('answer', '`nok` is still there. `.replace()` looks for `nok`, but at that moment the text is still `NOK`. First `.str.strip().str.lower()`, then `.replace()`'),
    ('task', '**Question 5.** We gave the function the table `test`. Compare the largest temperature in `raw` and in `test`. What did the function do to **our** table?', '''# your code here
''', '''print(raw["temperature_C"].max())
print(test["temperature_C"].max())'''),
    ('answer', '`test` changed (87.5 instead of 357.95): `df = raw` is the same table with a second name. Correct: `df = raw.copy()`. Then both are 357.95'),
    ('task', '**Question 6.** Write one message to your colleague, 2 sentences: what was wrong, and what should they check every time?', '', None),
    ('answer', 'For example: *Your function ran without errors, but it lost 719 rows, changed the raw table and turned "no reading" into 0. After each cleaning, please check the number of rows, the smallest and largest values, the names, and that raw is untouched.*'),
    ('task', '**★ Finished early?** Write a function `report(table)` that prints the shape, the smallest and largest temperature, and the names in `status`. Use it on `df` and on `result`.\n\nThis one only prints, so it needs no `return`.', '''# your code here
''', '''def report(table):
    print(table.shape)
    print(table["temperature_C"].min(), table["temperature_C"].max())
    print(table["status"].unique())

report(df)
report(result)'''),
    ('md', '## Part 4 — what happened?\n\n- a function: a name, an input, a `return`. Written once, used many times\n- no `return`: you get `None`\n- `raw/` is never changed, `clean/` is always made by the code\n- no error message does **not** mean a correct result: check rows, smallest and largest, names, raw\n\n**Add to *My commands*:** `def … return`, `os.makedirs()`, `.to_csv(…, index=False)`, each with your own example.'),
    ('md', '## Part 5 — at home\n\n**On our data (15 min).** Restart the session (*Runtime → Restart session*). Without your notes: a function `to_fahrenheit(celsius)`: multiply by 1.8, then add 32. What is 100 °C?\n\n✓ Expected: `212.0`\n\n**On your own data (15 min).** Take a folder from your work. ⚠️ **Do not upload work files to Colab.** Answer on paper:\n\n1. Which file is the raw one? Can anybody change it by accident?\n2. Draw your folders: `raw`, `clean`, and a README with 3 lines\n3. Write the **steps** of your cleaning, in order, one line each\n\nBring the **answers**, not the file.'),
    ('md', '## Part 6 — extra (optional)'),
    ('task', '**Extra 1.** A function can have **two** inputs. Write `too_high(table, limit)`: it returns only the rows with `vibration_mm_s` above `limit`. How many rows for `too_high(df, 5)`?\n\n✓ Expected: `69`', '''# your code here
''', '''def too_high(table, limit):
    return table[table["vibration_mm_s"] > limit]

print(len(too_high(df, 5)))'''),
    ('task', '**Extra 2.** Your manager wants Excel, not CSV: `df.to_excel("data/clean/inspections_h1_clean.xlsx", index=False)`. Save it, read it back with `pd.read_excel()` and check the shape.\n\n✓ Expected: `(779, 14)`', '''# your code here
''', '''df.to_excel("data/clean/inspections_h1_clean.xlsx", index=False)
print(pd.read_excel("data/clean/inspections_h1_clean.xlsx").shape)'''),
]))


# --------------------------------------------------------------------------- Session 13: project
S.append(("session13-project", "Project: a new raw file, from cleaning to a table for ML", [
    ("md", SAVE_COPY + '**Today is a project.** You get a new raw file and make a table for a model. Almost every command is one you know: use your *My commands* page and your older notebooks.\n\nCompare with **✓ Expected** in Parts 1 and 2. Part 3 has no answers: you work in pairs.'),
    ('code', '''# Setup: run this cell first
import numpy as np
import pandas as pd

url = "https://squatandrope.github.io/ML-engineers-2026/data/inspections_2026_07.csv"'''),
    ('md', '## Part 1 — read the file\n\n**The case.** The July file is here. The plant changed its software. Your manager: *clean it, join it with January–June, and give me one table for the model.*\n\n### Step 1. Look, then read\n\n`pd.read_csv(url)` alone gives a `ParserError`. In a text editor the file looks like this:\n\n```\ninspection_id;inspection_date;equipment_id;equipment_type;install_year;...\nI-00879;2026-07-01;HX-314;heat exchanger;2013;T. Melnyk;79,6;4,0;2,1;OK;;no\n```'),
    ('task', '**Task 1.** Read the file as `july_raw`. Tell pandas two things: `sep=";"` and `decimal=","`. Print the shape.\n\n✓ Expected: `(137, 12)`. If you see 1 column, check `sep`', '''# your code here
''', '''july_raw = pd.read_csv(url, sep=";", decimal=",")
print(july_raw.shape)'''),
    ('task', '**Task 2.** Are the numbers really numbers? Print the largest `temperature_C`.\n\n✓ Expected: `362.75`. A number, but what unit? (Session 8)', '''# your code here
''', 'print(july_raw["temperature_C"].max())'),
    ('md', '## Part 2 — clean it, with the checklist\n\n### Step 2. Your function from Session 12'),
    ('task', '**Task 3.** Run this cell. You get an `AttributeError`: `.str` is for **text**, but in July one column is already a number. Find the line (the arrow in the error shows it), delete it, and run again.\n\n✓ Expected: `(132, 14)`', '''def clean(raw):
    df = raw.copy()

    # Session 5: full copies
    df = df.drop_duplicates()

    # Session 7: pressure as numbers, unknown inspectors
    df = df.rename(columns={"pressure_bar ": "pressure_bar"})
    df["pressure_bar"] = pd.to_numeric(df["pressure_bar"].str.replace(",", "."))
    df["inspector"] = df["inspector"].fillna("unknown")

    # Session 8: -1 is no reading, Kelvin to Celsius, two typos in the year
    no_reading = df["vibration_mm_s"] < 0
    df.loc[no_reading, "vibration_mm_s"] = np.nan
    kelvin = df["temperature_C"] > 200
    df.loc[kelvin, "temperature_C"] = df["temperature_C"] - 273.15
    df["install_year"] = df["install_year"].replace({1895: 1985, 1896: 1986})

    # Session 9: one name for one thing
    df["equipment_id"] = df["equipment_id"].str.strip().str.upper()
    df["equipment_type"] = df["equipment_type"].str.strip().str.lower()
    df["status"] = df["status"].str.strip().str.lower().replace({"nok": "defect"})

    # Session 9: hidden copies
    df = df.drop_duplicates(subset=["equipment_id", "inspection_date"])

    # Session 10: new columns
    df["failed"] = df["failed_within_30d"].map({"yes": 1, "no": 0})
    df["age"] = 2026 - df["install_year"]

    return df

july = clean(july_raw)
print(july.shape)''', '''def clean(raw):
    df = raw.copy()

    # Session 5: full copies
    df = df.drop_duplicates()

    # Session 7: one column name, unknown inspectors
    df = df.rename(columns={"pressure_bar ": "pressure_bar"})
    df["inspector"] = df["inspector"].fillna("unknown")

    # Session 8: -1 is no reading, Kelvin to Celsius, two typos in the year
    no_reading = df["vibration_mm_s"] < 0
    df.loc[no_reading, "vibration_mm_s"] = np.nan
    kelvin = df["temperature_C"] > 200
    df.loc[kelvin, "temperature_C"] = df["temperature_C"] - 273.15
    df["install_year"] = df["install_year"].replace({1895: 1985, 1896: 1986})

    # Session 9: one name for one thing
    df["equipment_id"] = df["equipment_id"].str.strip().str.upper()
    df["equipment_type"] = df["equipment_type"].str.strip().str.lower()
    df["status"] = df["status"].str.strip().str.lower().replace({"nok": "defect"})

    # Session 9: hidden copies
    df = df.drop_duplicates(subset=["equipment_id", "inspection_date"])

    # Session 10: new columns
    df["failed"] = df["failed_within_30d"].map({"yes": 1, "no": 0})
    df["age"] = 2026 - df["install_year"]

    return df

july = clean(july_raw)
print(july.shape)'''),
    ('answer', 'The line with `pd.to_numeric(… .str.replace(",", "."))`. The comma belongs to the **reading** (`decimal=","`), not to the cleaning'),
    ('md', '### Step 3. The checklist\n\nNo error. So is it correct? Check: **rows, numbers, names, missing, raw**.'),
    ('task', '**Task 4. Rows.** 137 before, 132 after. How many rows are full copies? Use `july_raw.duplicated().sum()`. And the others?\n\n✓ Expected: `3` full copies. The other 2 are hidden copies: the same equipment on the same day (Session 9)', '''# your code here
''', 'print(july_raw.duplicated().sum())'),
    ('task', '**Task 5. Numbers.** Run this cell. One value is impossible. Which one?\n\n✓ Expected: a year 1894, so an age of 132', '''numbers = ["install_year", "age", "temperature_C", "pressure_bar", "vibration_mm_s"]
print(july[numbers].min())
print(july[numbers].max())''', '''numbers = ["install_year", "age", "temperature_C", "pressure_bar", "vibration_mm_s"]
print(july[numbers].min())
print(july[numbers].max())'''),
    ('task', '**Task 6.** Which equipment is it? Show the row with `install_year` below 1950. Then show **all** rows of this equipment, only `inspection_date` and `install_year`. What is the correct year?\n\n✓ Expected: VLV-219. The other two rows say `1984`', '''# your code here
''', '''too_old = july["install_year"] < 1950
print(july[too_old]["equipment_id"])
one_valve = july["equipment_id"] == "VLV-219"
print(july[one_valve][["inspection_date", "install_year"]])'''),
    ('task', '**Task 7.** Go back to `clean()` in Task 3. Add `1894: 1984` to the dictionary of the years, run that cell again, and then this one.\n\n✓ Expected: `42`', 'print(july["age"].max())', '''def clean(raw):
    df = raw.copy()

    # Session 5: full copies
    df = df.drop_duplicates()

    # Session 7: one column name, unknown inspectors
    df = df.rename(columns={"pressure_bar ": "pressure_bar"})
    df["inspector"] = df["inspector"].fillna("unknown")

    # Session 8: -1 is no reading, Kelvin to Celsius, three typos in the year
    no_reading = df["vibration_mm_s"] < 0
    df.loc[no_reading, "vibration_mm_s"] = np.nan
    kelvin = df["temperature_C"] > 200
    df.loc[kelvin, "temperature_C"] = df["temperature_C"] - 273.15
    df["install_year"] = df["install_year"].replace({1894: 1984, 1895: 1985, 1896: 1986})

    # Session 9: one name for one thing
    df["equipment_id"] = df["equipment_id"].str.strip().str.upper()
    df["equipment_type"] = df["equipment_type"].str.strip().str.lower()
    df["status"] = df["status"].str.strip().str.lower().replace({"nok": "defect"})

    # Session 9: hidden copies
    df = df.drop_duplicates(subset=["equipment_id", "inspection_date"])

    # Session 10: new columns
    df["failed"] = df["failed_within_30d"].map({"yes": 1, "no": 0})
    df["age"] = 2026 - df["install_year"]

    return df

july = clean(july_raw)
print(july.shape)
print(july["age"].max())'''),
    ('md', '### Step 4. The rest of the checklist'),
    ('task', '**Task 8. Names.** Print `.unique()` for `equipment_type` and for `status`.\n\n✓ Expected: 3 types and 2 statuses', '''# your code here
''', '''print(july["equipment_type"].unique())
print(july["status"].unique())'''),
    ('task', '**Task 9. Missing, and raw.** Print `july.isna().sum()`. Which columns have missing values? Then the largest temperature in `july_raw`: still the same as in Task 2?\n\n✓ Expected: `temperature_C` 2, `vibration_mm_s` 1, `comment` 101. And `362.75`: raw is untouched', '''# your code here
''', '''print(july.isna().sum())
print(july_raw["temperature_C"].max())'''),
    ('md', '## Part 3 — 🕵️ the hand-over (in pairs)\n\nNo **✓ Expected** here. After each step print the **shape**, and explain every row that is gone.\n\nFirst, January–June. **Reading** is different (Excel, sheets, commas in the pressure), **cleaning** is the same function:'),
    ('code', '''sheets = pd.read_excel("https://squatandrope.github.io/ML-engineers-2026/data/inspections_2026_H1.xlsx", sheet_name=None)
h1_raw = pd.concat(sheets, ignore_index=True)
h1_raw["pressure_bar "] = pd.to_numeric(h1_raw["pressure_bar "].str.replace(",", "."))
h1 = clean(h1_raw)
print(h1.shape)'''),
    ('task', '**Question 1.** Join both tables with `pd.concat([h1, july], ignore_index=True)` (Session 5) as `both`. How many inspections?', '''# your code here
''', '''both = pd.concat([h1, july], ignore_index=True)
print(both.shape)'''),
    ('answer', '911 rows: 779 + 132. And still 14 columns, so the names of the columns are the same in both tables'),
    ('task', '**Question 2.** How many rows does `both.dropna()` leave? Which column is guilty?', '''# your code here
''', '''print(both.dropna().shape)
print(both.isna().sum())'''),
    ('answer', 'Only 173 of 911. `comment` is empty in most rows, and that is normal'),
    ('task', '**Question 3.** First choose the columns: `vibration_mm_s`, `temperature_C`, `pressure_bar`, `age`, `equipment_type` and `failed`. **Then** `.dropna()`. Call it `model_table`. How many rows now?', '''# your code here
''', '''columns = ["vibration_mm_s", "temperature_C", "pressure_bar", "age", "equipment_type", "failed"]
model_table = both[columns].dropna()
print(model_table.shape)'''),
    ('answer', '888 rows. 23 inspections without a temperature or a vibration are gone'),
    ('task', '**Question 4.** Make `X` (5 columns, a **list** of names, so two pairs of brackets) and `y` (one column, `failed`). Print both shapes. Why is `failed` not in `X`?', '''# your code here
''', '''X = model_table[["vibration_mm_s", "temperature_C", "pressure_bar", "age", "equipment_type"]]
y = model_table["failed"]
print(X.shape)
print(y.shape)'''),
    ('answer', '`(888, 5)` and `(888,)`. `failed` is the answer. If the model sees it, it does not learn, it copies'),
    ('task', '**Question 5.** How many failures are in `y`, and what share is it? A lazy "model" always says *no failure*. How often is it right? Would you buy it?', '''# your code here
''', '''print(y.sum())
print(y.mean().round(3))
print((1 - y.mean()).round(3))'''),
    ('answer', '129 failures, 14.5 %. The lazy model is right in 85.5 % and never warns us. So we need a better way to measure a model'),
    ('task', '**Question 6.** Save `model_table` as `"data/clean/for_model.csv"` (Session 12: make the folder, `index=False`), read it back and check the shape.', '''# your code here
''', '''import os

os.makedirs("data/clean", exist_ok=True)
model_table.to_csv("data/clean/for_model.csv", index=False)
check = pd.read_csv("data/clean/for_model.csv")
print(check.shape)'''),
    ('answer', '`(888, 6)`: five columns for X, and `failed` for y'),
    ('task', '**★ Finished early?** Write the README for the next person, 4 lines: which files, which months, how many rows and why some are gone, what 1 means in `failed`.', '', None),
    ('answer', 'For example: *Inspections January–July 2026, from inspections_2026_H1.xlsx and inspections_2026_07.csv. 888 rows: copies and 23 rows without a reading are removed. Temperature in °C, pressure in bar, vibration in mm/s, age in years (2026 minus the install year). failed = 1: the equipment failed within 30 days after the inspection.*'),
    ('md', '⚠️ Files in Colab are temporary. To keep `for_model.csv`: folder icon → `⋮` next to the file → *Download* (*Завантажити*).'),
    ('md', '## Part 4 — what happened?\n\n- reading is different for each system, cleaning is the same function\n- a function corrects only the mistakes it **knows**. The checklist finds the new ones: **rows, numbers, names, missing, raw**\n- first choose the columns, **then** `.dropna()`\n- X: what we give. y: what we want to predict\n\n**Add to *My commands*:** `sep=";"`, `decimal=","`, `.dropna()`, and the checklist.'),
    ('md', '## Part 5 — at home\n\n**On our data (15 min).** Restart the session (*Runtime → Restart session*). Without your notes: read the July file. What is the largest pressure?\n\n✓ Expected: `57.3`\n\n**On your own data (15 min).** One table from your work. ⚠️ **Do not upload work files to Colab.** On paper, one page:\n\n1. What would you like to **predict**? What is 1, and what is 0?\n2. Which columns are X? Do you know them **before** the event?\n3. Which 3 things must you clean first?\n\n**Keep this page.** In the machine learning part you will need a real question.'),
    ('md', '## Part 6 — extra (optional)'),
    ('task', '**Extra 1.** A model wants numbers, but `equipment_type` is a word. `pd.get_dummies(X)` makes a yes/no column for each type. How many columns now?\n\n✓ Expected: 7: four numbers and three types', '''# your code here
''', '''print(pd.get_dummies(X).shape)
print(pd.get_dummies(X).columns.tolist())'''),
    ('task', '**Extra 2.** Did July have a larger share of failures than January–June? (Session 10: the mean of `failed`.)\n\n✓ Expected: no: 12.9 % in July, 14.6 % before', '''# your code here
''', '''print(july["failed"].mean().round(3))
print(h1["failed"].mean().round(3))'''),
]))


# --------------------------------------------------------------------------- Session 16
# Linear regression on real data (possum). Part 1 together, Part 2 gaps with automatic checks:
# participants replace FILL (an undefined name, so a forgotten gap stops with a clear NameError).
REG_SETUP = '''\
# Setup: run this cell first
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

url = "https://squatandrope.github.io/ML-engineers-2026/data/possum.csv"

def check(name, value, expected, tolerance=0.01):
    """Compare your number with the expected one."""
    if abs(value - expected) <= tolerance:
        print(f"✓ {name}: {value:.2f}")
    else:
        print(f"✗ {name}: you have {value:.2f}, expected {expected:.2f}. Read the hint and try again")'''

S.append(("session16-linear-regression", "Regression: linear regression", [
    ("md", "**First: save your own copy.** *File → Save a copy in Drive* (*Файл → Зберегти копію на Диску*). "
           "A new tab opens with \"Copy of …\": work there. Without a copy, your work is lost when you close the tab.\n\n"
           "**How this notebook works.** Run the cells from the top with **Shift + Enter**.\n\n"
           "- **Part 1:** we do it together\n"
           "- **Part 2:** on your own. Replace every `FILL` in the code. The last line checks your number: ✓ or ✗\n"
           "- `NameError: name 'FILL' is not defined` means: one gap is still empty"),
    ("code", REG_SETUP),
    ("md", "**The case.** 104 brushtail possums were measured in Australia. "
           "Can we predict the **head length** from other measurements? The steps are the same as in a detector "
           "calibration, with much noisier data."),

    # ---------------------------------------------------------------- Part 1: together
    ("md", "## Part 1 — together (15 min)\n\n### Step 1. Load the data"),
    ("code", "raw = pd.read_csv(url)\nprint(raw.shape)\nprint(raw.isna().sum().sum(), \"gaps\")\n\n"
             "df = raw.dropna()\nprint(df.shape)\ndf.head()"),
    ("md", "`.dropna()` removes every row with a gap: 104 → **101** possums.\n\n"
           "| Column | Meaning | Unit |\n|---|---|---|\n"
           "| `hdlngth` | head length: our **target** | mm |\n"
           "| `totlngth` | total length: our first **feature** | cm |\n"
           "| `skullw` | skull width | mm |\n"
           "| `taill` | tail length | cm |\n"
           "| `chest`, `belly` | girth of chest and belly | cm |\n"
           "| `age` | age | years |"),
    ("md", "### Step 2. Look at the data\n\n**Predict:** do longer possums have longer heads? Is the trend roughly a line?"),
    ("code", 'df.plot.scatter(x="totlngth", y="hdlngth")\nplt.xlabel("total length, cm")\n'
             'plt.ylabel("head length, mm")\nplt.show()'),
    ("md", "### Step 3. Split: what will we test on?\n\n"
           "`X` is a **table** (two pairs of brackets), `y` is one column. "
           "The model never sees the test set during training."),
    ("code", 'X = df[["totlngth"]]\ny = df["hdlngth"]\n\n'
             'X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\n'
             'print(len(X_train), "for training,", len(X_test), "for the test")'),
    ("md", "`random_state=42` makes the random split the same for everybody, so we can compare our numbers."),
    ("md", "### Step 4. Fit the line and read the weights"),
    ("code", 'model = LinearRegression()\nmodel.fit(X_train, y_train)\n\n'
             'w = model.coef_[0]\nb = model.intercept_\nprint(f"head = {w:.2f} * length + {b:.2f}")'),
    ("md", "- **weight 0.55 mm per cm:** one cm longer possum, the head is about 0.55 mm longer\n"
           "- **offset 45.24 mm:** the head of a possum with length 0. No such possum: do not read it as biology"),
    ("code", 'xs = pd.DataFrame({"totlngth": [75, 97]})\n\nplt.scatter(X_train, y_train, label="training set")\n'
             'plt.scatter(X_test, y_test, label="test set")\nplt.plot(xs, model.predict(xs), color="black", label="model")\n'
             'plt.xlabel("total length, cm")\nplt.ylabel("head length, mm")\nplt.legend()\nplt.show()'),

    # ---------------------------------------------------------------- Part 2: on your own
    ("md", "## Part 2 — on your own (30 min)\n\nReplace every `FILL`, run the cell, read the check."),
    ("task", "### Step 5. Predict one possum\n\n"
             "**Task 5.** A possum is **90 cm** long. Calculate its head length by hand, from `w` and `b`.\n\n"
             "*Hint: ŷ = w · x + b.*",
     'head = FILL\n\ncheck("head length, mm", head, 94.32)',
     'head = w * 90 + b\n\ncheck("head length, mm", head, 94.32)'),
    ("task", "### Step 6. How big is the error?\n\n"
             "**Task 6.** Predict the **test** set and calculate three metrics.\n\n"
             "*Hint: every metric takes the measured values first, then the predicted ones: `(y_test, y_pred)`. "
             "RMSE is the square root of the mean squared error: `** 0.5`.*",
     'y_pred = model.predict(FILL)\n\nmae = mean_absolute_error(FILL, FILL)\n'
     'rmse = mean_squared_error(FILL, FILL) ** 0.5\nr2 = r2_score(FILL, FILL)\n\n'
     'check("MAE, mm", mae, 2.13)\ncheck("RMSE, mm", rmse, 2.78)\ncheck("R²", r2, 0.41)',
     'y_pred = model.predict(X_test)\n\nmae = mean_absolute_error(y_test, y_pred)\n'
     'rmse = mean_squared_error(y_test, y_pred) ** 0.5\nr2 = r2_score(y_test, y_pred)\n\n'
     'check("MAE, mm", mae, 2.13)\ncheck("RMSE, mm", rmse, 2.78)\ncheck("R²", r2, 0.41)'),
    ("task", "**In words:** what does MAE = 2.13 tell a biologist? Why is RMSE larger than MAE?", "", None),
    ("answer", "On new possums the model misses the head length by about 2.1 mm on average; heads are 82–103 mm long. "
               "RMSE is larger because it squares the errors, so a few large misses count more."),
    ("task", "### Step 7. Residuals: is a pattern left?\n\n"
             "**Task 7.** Calculate the residuals of the test set and plot them against the prediction. "
             "Then find the largest miss, without its sign.\n\n"
             "*Hint: residual = measured − predicted. `.abs()` removes the sign, `.max()` finds the largest.*",
     'residuals = FILL - FILL\n\nplt.scatter(y_pred, residuals)\nplt.axhline(0, color="black", linestyle="--")\n'
     'plt.xlabel("predicted head length, mm")\nplt.ylabel("residual, mm")\nplt.show()\n\n'
     'largest = FILL\ncheck("largest miss, mm", largest, 7.00)',
     'residuals = y_test - y_pred\n\nplt.scatter(y_pred, residuals)\nplt.axhline(0, color="black", linestyle="--")\n'
     'plt.xlabel("predicted head length, mm")\nplt.ylabel("residual, mm")\nplt.show()\n\n'
     'largest = residuals.abs().max()\ncheck("largest miss, mm", largest, 7.00)'),
    ("task", "**In words:** which picture from the slides is it: healthy, curve or funnel?", "", None),
    ("answer", "Closest to *healthy*: no clear curve and no clear funnel. With only 21 points, be careful with strong claims."),
    ("task", "### Step 8. Two features\n\n"
             "**Task 8.** Add the **skull width** as a second feature. The split is the same: same `random_state`.\n\n"
             "*Hint: a list of two names inside the brackets, as in Session 6.*",
     'X2 = df[[FILL, FILL]]\nX2_train, X2_test, y_train, y_test = train_test_split(\n'
     '    X2, y, test_size=0.2, random_state=42)\n\n'
     'model2 = LinearRegression()\nmodel2.fit(FILL, FILL)\ny_pred2 = model2.predict(FILL)\n\n'
     'print("weights:", model2.coef_.round(2))\ncheck("MAE, mm", mean_absolute_error(y_test, y_pred2), 1.46)\n'
     'check("R²", r2_score(y_test, y_pred2), 0.72)',
     'X2 = df[["totlngth", "skullw"]]\nX2_train, X2_test, y_train, y_test = train_test_split(\n'
     '    X2, y, test_size=0.2, random_state=42)\n\n'
     'model2 = LinearRegression()\nmodel2.fit(X2_train, y_train)\ny_pred2 = model2.predict(X2_test)\n\n'
     'print("weights:", model2.coef_.round(2))\ncheck("MAE, mm", mean_absolute_error(y_test, y_pred2), 1.46)\n'
     'check("R²", r2_score(y_test, y_pred2), 0.72)'),
    ("task", "**In words:** the weight of the total length was 0.55, now it is 0.35. Why did it change?", "", None),
    ("answer", "Long possums also have wide skulls (correlation about 0.5). With one feature, the length also took the "
               "credit of the skull width. Now 0.35 means: one cm longer, **with the same skull width**."),
    ("task", "### Step 9. A useless column\n\n"
             "**Predict:** we add a column of random numbers. Does R² on the **training** set go up or down?\n\n"
             "**Task 9.** Fill the gaps and compare.\n\n"
             "*Hint: `.score(X, y)` gives R². Use the training set.*",
     'rng = np.random.default_rng(0)\nX3 = X2.copy()\nX3["luck"] = rng.normal(size=len(X3))\n'
     'X3_train, X3_test, y_train, y_test = train_test_split(\n    X3, y, test_size=0.2, random_state=42)\n'
     'model3 = LinearRegression().fit(X3_train, y_train)\n\n'
     'before = model2.score(X2_train, y_train)\nafter = model3.score(FILL, FILL)\n\n'
     'check("training R² before", before, 0.598, 0.001)\ncheck("training R² after", after, 0.607, 0.001)\n'
     'print(f"{before:.3f} → {after:.3f}")',
     'rng = np.random.default_rng(0)\nX3 = X2.copy()\nX3["luck"] = rng.normal(size=len(X3))\n'
     'X3_train, X3_test, y_train, y_test = train_test_split(\n    X3, y, test_size=0.2, random_state=42)\n'
     'model3 = LinearRegression().fit(X3_train, y_train)\n\n'
     'before = model2.score(X2_train, y_train)\nafter = model3.score(X3_train, y_train)\n\n'
     'check("training R² before", before, 0.598, 0.001)\ncheck("training R² after", after, 0.607, 0.001)\n'
     'print(f"{before:.3f} → {after:.3f}")'),
    ("md", "Random numbers, and the training R² went **up**. It never falls when you add a feature. "
           "So never choose features by the training score."),
    ("task", "### ★ Finished early? Is the gain real?\n\n"
             "21 test possums are few. **Task 10.** Repeat the comparison on 20 different splits and count "
             "how often two features win.\n\n"
             "*Hint: the number of the split goes to `random_state`.*",
     'def mae_of(columns, seed):\n    """Test MAE of a linear model on these columns, for one split."""\n'
     '    a, b, c, d = train_test_split(df[columns], y, test_size=0.2, random_state=seed)\n'
     '    return mean_absolute_error(d, LinearRegression().fit(a, c).predict(b))\n\n'
     'wins = 0\nfor seed in range(20):\n    one = mae_of(["totlngth"], FILL)\n'
     '    two = mae_of(["totlngth", "skullw"], FILL)\n    if two < one:\n        wins = wins + 1\n\n'
     'check("wins of two features", wins, 16)',
     'def mae_of(columns, seed):\n    """Test MAE of a linear model on these columns, for one split."""\n'
     '    a, b, c, d = train_test_split(df[columns], y, test_size=0.2, random_state=seed)\n'
     '    return mean_absolute_error(d, LinearRegression().fit(a, c).predict(b))\n\n'
     'wins = 0\nfor seed in range(20):\n    one = mae_of(["totlngth"], seed)\n'
     '    two = mae_of(["totlngth", "skullw"], seed)\n    if two < one:\n        wins = wins + 1\n\n'
     'check("wins of two features", wins, 16)'),
    ("answer", "Two features win on 16 of 20 splits: the gain is real, but one single split can still mislead you. "
               "Cross-validation (Session 18) does this in a systematic way."),

    # ---------------------------------------------------------------- Part 3: what happened
    ("md", "## Part 3 — what happened?\n\n"
           "- look → split → fit → measure → check the residuals → improve\n"
           "- `X` is a table: `df[[\"a\"]]`, `y` is one column: `df[\"b\"]`\n"
           "- `.fit()` on the **training** set, metrics on the **test** set\n"
           "- MAE and RMSE have the unit of `y`; R² has no unit\n"
           "- a second useful feature helped; a useless one also raises the training R²\n\n"
           "**Add to *My commands*:** `train_test_split()`, `LinearRegression()`, `.fit()`, `.predict()`, "
           "`mean_absolute_error()`, each with your own example."),

    # ---------------------------------------------------------------- Part 4: at home
    ("md", "## Part 4 — at home (~30 min)\n\nRestart the session (*Runtime → Restart session*), run the setup cell "
           "and load the data again."),
    ("task", "**Home 1.** Without your notes: predict the head length from the **skull width** only.\n\n"
             "✓ Expected: MAE `1.71`, RMSE `2.23`, R² `0.62`",
     "# your code here\n",
     'df = pd.read_csv(url).dropna()\nX = df[["skullw"]]\ny = df["hdlngth"]\n'
     'X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\n\n'
     'model = LinearRegression().fit(X_train, y_train)\ny_pred = model.predict(X_test)\n\n'
     'check("MAE, mm", mean_absolute_error(y_test, y_pred), 1.71)\n'
     'check("RMSE, mm", mean_squared_error(y_test, y_pred) ** 0.5, 2.23)\ncheck("R²", r2_score(y_test, y_pred), 0.62)'),
    ("task", "**Home 2.** Take `totlngth`, `skullw` and **one more** feature of your choice. "
             "Is the test MAE better than `1.46`?",
     "# your code here\n",
     'for extra in ["taill", "chest", "belly", "age"]:\n    X = df[["totlngth", "skullw", extra]]\n'
     '    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\n'
     '    y_pred = LinearRegression().fit(X_train, y_train).predict(X_test)\n'
     '    print(extra, round(mean_absolute_error(y_test, y_pred), 2))'),
    ("answer", "Only the tail length gives a lower MAE on this split (1.39). The gain is small, and we looked at the test "
               "set several times to find it: check it on other splits before you believe it."),
    ("task", "**Home 3.** Explain your result in 3 sentences: the weight with its unit, the typical miss, "
             "and whether you would trust the model.", "", None),
    ("answer", "Example: *A skull wider by 1 mm goes with a head about 0.75 mm longer. On new possums the model misses by "
               "about 1.7 mm. I would trust it for a rough estimate of similar possums, not outside the measured range.*"),
    ("md", "**Home 4. Your own work.** On paper: one number you could predict with a line. What are x and y, "
           "and which error would still be acceptable? ⚠️ **Do not upload work files to Colab.**"),

    # ---------------------------------------------------------------- Part 5: extra
    ("md", "## Part 5 — extra (optional)"),
    ("task", "**Extra 1. Gradient descent.** This loop finds the line through (1, 2), (2, 4), (3, 5) step by step. "
             "Run it. Then change `rate` to `0.2` and the number of steps to `5`. What happens?\n\n"
             "✓ Expected: with `0.1` it gives `1.5 0.67`",
     'x_gd = np.array([1, 2, 3])\ny_gd = np.array([2, 4, 5])\nw, b = 0, 0\nrate = 0.1\n\n'
     'for step in range(1000):\n    error = (w * x_gd + b) - y_gd\n    w = w - rate * 2 * (error * x_gd).mean()\n'
     '    b = b - rate * 2 * error.mean()\n\nprint(round(w, 2), round(b, 2))',
     'x_gd = np.array([1, 2, 3])\ny_gd = np.array([2, 4, 5])\n\n'
     'for rate, steps in [(0.1, 1000), (0.2, 5)]:\n    w, b = 0, 0\n    for step in range(steps):\n'
     '        error = (w * x_gd + b) - y_gd\n        w = w - rate * 2 * (error * x_gd).mean()\n'
     '        b = b - rate * 2 * error.mean()\n        if rate == 0.2:\n            print("step", step + 1, "w =", round(w, 2))\n'
     '    print(rate, "→", round(w, 2), round(b, 2))'),
    ("answer", "With 0.2 the weight jumps over the answer to the other side, and each jump is larger: it diverges."),
    ("task", "**Extra 2. Two rulers.** We measure the length with a second ruler (1 mm of noise) and give the model "
             "both columns. Run it, compare the weights with 0.55. Then replace `LinearRegression()` by `Ridge(alpha=100)`.\n\n"
             "✓ Expected: large weights with opposite signs, but almost the same MAE",
     'rng = np.random.default_rng(0)\nT = df[["totlngth"]].copy()\nT["ruler2"] = T["totlngth"] + rng.normal(0, 0.1, len(T))\n'
     'a, b, c, d = train_test_split(T, df["hdlngth"], test_size=0.2, random_state=42)\n\n'
     'twins = LinearRegression().fit(a, c)\nprint(twins.coef_.round(2), round(mean_absolute_error(d, twins.predict(b)), 2))',
     'rng = np.random.default_rng(0)\nT = df[["totlngth"]].copy()\nT["ruler2"] = T["totlngth"] + rng.normal(0, 0.1, len(T))\n'
     'a, b, c, d = train_test_split(T, df["hdlngth"], test_size=0.2, random_state=42)\n\n'
     'for twins in [LinearRegression(), Ridge(alpha=100)]:\n    twins.fit(a, c)\n'
     '    print(twins, twins.coef_.round(2), round(mean_absolute_error(d, twins.predict(b)), 2))'),
    ("answer", "The two weights add up to about 0.55 in both models. Ridge keeps them small, "
               "so the credit is shared and the signs make sense again."),
]))


# --------------------------------------------------------------------------- build
def colab_url(path):
    return f"https://colab.research.google.com/github/{REPO}/blob/main/{path}"


def build(deck, title, cells, solutions):
    if deck.startswith("extra-"):
        label = "Extra"
    elif deck == "break-review":
        label = "Christmas break"
    else:
        label = f"Session {int(deck[7:9])}"
    kind = "Solutions" if solutions else "Practice"
    rel = f"notebooks/solutions/{deck}-solutions.ipynb" if solutions else f"notebooks/{deck}.ipynb"
    head = (f"# {label} · {title} — {kind}\n\n"
            + (f"Slides: [schedule]({SITE}/) · " if deck == "break-review" else f"Slides: [{deck}]({SITE}/{deck}.html) · ")
            + 
            f"[Open this notebook in Colab]({colab_url(rel)})\n\n"
            + ("Worked solutions. Try the tasks yourself first — there is usually more than one good answer."
               if solutions else
               "Work through the tasks top to bottom. Write your code in the empty cells; "
               "add your own cells whenever you like."))
    nb = new_notebook()
    nb.metadata = {"kernelspec": {"name": "python3", "display_name": "Python 3", "language": "python"},
                   "language_info": {"name": "python"}}
    out = [new_markdown_cell(head)]
    for c in cells:
        if c[0] == "md":
            out.append(new_markdown_cell(c[1]))
        elif c[0] == "code":
            out.append(new_code_cell(c[1]))
        elif c[0] == "answer":
            if solutions:
                out.append(new_markdown_cell("**Answer.** " + c[1] if not c[1].startswith("```") else c[1]))
        elif c[0] == "task":
            _, text, starter, solution = c
            out.append(new_markdown_cell(text))
            code = solution if solutions else starter
            if code is not None and code != "":
                out.append(new_code_cell(code))
            elif not solutions:
                out.append(new_markdown_cell("*Your answer:*"))
    nb.cells = out
    path = Path(rel)
    path.parent.mkdir(parents=True, exist_ok=True)
    nbformat.write(nb, path)
    return path


if __name__ == "__main__":
    for deck, title, cells in S:
        if not Path(f"{deck}.qmd").exists():      # old decks moved to _archive/: skip them
            continue
        for sol in (False, True):
            print(build(deck, title, cells, sol))
