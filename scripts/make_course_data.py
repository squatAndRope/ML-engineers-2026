"""Generate the datasets for the reworked course (Sessions 2-14).

All data are invented. Each problem in the raw files is planted on purpose and
belongs to the session in which the students find it:

  people.csv                 S2-S3   12 people (+1 duplicate), "175 cm", messy cities
  vibration_signal.csv       S4      one vibration sensor, 100 000 samples (NumPy)
  inspections_raw.csv        S5-S14  inspection register of a fictional power plant
  inspections_2026_07.csv    S12-13  the July export: ";" separator, decimal commas
  inspections_clean.csv      -       the true clean register, to check results

The register has a real relationship for Module 3: a failure within 30 days is
more likely with high vibration, high temperature and older equipment.
"""
from pathlib import Path

import numpy as np
import pandas as pd

OUT = Path(__file__).resolve().parent.parent / "data"
rng = np.random.default_rng(2026)


# --------------------------------------------------------------------------- people.csv
def make_people():
    rows = [
        ("Olena Kovalenko", "Kyiv", "1988-04-12", "172", 12, "inspection"),
        (" ivan petrenko", "kyiv ", "1979-11-03", "181", 21, "analysis"),
        ("Maria Shevchenko", "Lviv", "1992-07-25", "165", 8, "inspection"),
        ("Andrii Bondarenko", " KYIV", "1985-01-30", "175 cm", 15, "analysis"),
        ("Taras Melnyk", "Kharkiv", "1990-09-14", "178", 10, "inspection"),
        ("Iryna Tkachenko", "Odesa", "1983-05-08", "168", 18, "safety"),
        ("dmytro kravchenko ", "Kyiv", "1995-12-19", "183", 5, "analysis"),
        ("Natalia Oliinyk", "lviv", "1987-03-02", "170", 14, "safety"),
        ("Serhii Moroz", "Dnipro", "1976-08-27", "176", 25, "inspection"),
        ("Yulia Lysenko", "Kyiv", "1993-02-11", "162", 7, "analysis"),
        ("Oleh Savchenko", "Kharkiv ", "1981-10-05", "185", 19, "safety"),
        ("Kateryna Rudenko", "Odesa", "1996-06-16", "167", 4, "inspection"),
    ]
    df = pd.DataFrame(rows, columns=["name", "city", "birth_date", "height_cm",
                                     "years_experience", "department"])
    df = pd.concat([df, df.iloc[[4]]], ignore_index=True)       # Taras Melnyk twice
    df.to_csv(OUT / "people.csv", index=False)
    return df


# ------------------------------------------------------------------ vibration_signal.csv
def make_signal():
    fs, seconds = 10_000, 10                    # 10 kHz, 10 s -> 100 000 samples
    t = np.arange(fs * seconds) / fs
    f_run = 1475 / 60                           # pump at 1475 rpm, about 24.6 Hz
    a = (0.8 * np.sin(2 * np.pi * f_run * t)
         + 0.3 * np.sin(2 * np.pi * 2 * f_run * t + 0.4)
         + rng.normal(0, 0.15, t.size))
    for t0 in [1.3, 3.8, 5.1, 7.6, 9.2]:        # five impacts, decaying in ~20 ms
        k = t >= t0
        a[k] += 3.0 * np.exp(-(t[k] - t0) / 0.004) * np.sin(2 * np.pi * 900 * (t[k] - t0))
    df = pd.DataFrame({"time_s": t.round(4), "acceleration_g": a.round(4)})
    df.to_csv(OUT / "vibration_signal.csv", index=False)
    return df


# ------------------------------------------------------------------- inspection register
TYPES = {  # prefix, first number, count, vibration mm/s, temperature C, pressure bar
    "pump": ("PMP", 1, 25, (2.6, 0.7), 62, (8, 16)),
    "valve": ("VLV", 201, 20, (1.3, 0.4), 48, (20, 60)),
    "heat exchanger": ("HX", 301, 15, (1.9, 0.5), 78, (4, 10)),
}
INSPECTORS = ["O. Kovalenko", "I. Petrenko", "M. Shevchenko", "A. Bondarenko",
              "T. Melnyk", "I. Tkachenko"]
LEAKS = ["small leak at flange", "leak at valve stem", "seal leaking, oil on floor"]
OTHER = ["bearing noise", "paint damaged", "insulation missing", "checked after repair",
         "ok", "access difficult, partial check", "bolts retightened"]


def make_equipment():
    rows = []
    for etype, (prefix, first, n, (v_mu, v_sd), temp, p_range) in TYPES.items():
        for i in range(n):
            rows.append({
                "equipment_id": f"{prefix}-{first + i:03d}",
                "equipment_type": etype,
                "install_year": int(rng.integers(1984, 2016)),
                "v_base": max(0.5, rng.normal(v_mu, v_sd)),
                "t_base": temp + rng.normal(0, 3),
                "p_base": rng.uniform(*p_range),
                "worsening": rng.random() < 0.2,      # 1 in 5 units get worse over time
            })
    return pd.DataFrame(rows)


def true_inspections(eq, start, end):
    """One row per inspection with true values (clean)."""
    rows = []
    span = (end - start).days
    for _, e in eq.iterrows():
        day = start + pd.Timedelta(days=int(rng.integers(0, 14)))
        while day <= end:
            frac = (day - start).days / span
            vib = e.v_base + (4.5 * frac if e.worsening else 0) + rng.normal(0, 0.3)
            vib = round(max(0.2, vib), 1)
            temp = round(e.t_base + 1.8 * (vib - e.v_base) + rng.normal(0, 1.5), 1)
            leak = rng.random() < 0.04 + 0.03 * (vib > 5)
            comment = (rng.choice(LEAKS) if leak
                       else rng.choice(OTHER) if rng.random() < 0.15 else "")
            age = 2026 - e.install_year
            logit = -6.0 + 0.85 * vib + 0.05 * age + 0.06 * (temp - e.t_base) + 1.2 * leak
            failed = rng.random() < 1 / (1 + np.exp(-logit))
            rows.append({
                "inspection_date": day,
                "equipment_id": e.equipment_id,
                "equipment_type": e.equipment_type,
                "install_year": e.install_year,
                "inspector": rng.choice(INSPECTORS),
                "temperature_C": temp,
                "pressure_bar": round(e.p_base * rng.normal(1, 0.03), 1),
                "vibration_mm_s": vib,
                "status": "Defect" if (vib > 7.1 or leak) else "OK",
                "comment": comment,
                "failed_within_30d": "yes" if failed else "no",
            })
            day += pd.Timedelta(days=int(rng.integers(12, 17)))
    df = pd.DataFrame(rows).sort_values(["inspection_date", "equipment_id"], ignore_index=True)
    return df


def pick(n_rows, k, exclude=()):
    pool = np.setdiff1d(np.arange(n_rows), list(exclude))
    return rng.choice(pool, size=k, replace=False)


def id_variant(eid):
    """The same equipment ID, written differently."""
    return rng.choice([eid.lower(), f" {eid}", f"{eid} ", f" {eid.lower()} "])


def make_messy(clean, decimal="."):
    """Turn the true table into a raw export with planted problems. Returns strings."""
    n = len(clean)
    raw = clean.copy().astype(object)
    num = lambda x: str(x).replace(".", decimal)

    # dates: three formats (ISO 60 %, 14.03.2026 30 %, US 03/14/2026 10 %)
    fmt = rng.choice(["%Y-%m-%d", "%d.%m.%Y", "%m/%d/%Y"], size=n, p=[0.6, 0.3, 0.1])
    raw["inspection_date"] = [d.strftime(f) for d, f in zip(clean["inspection_date"], fmt)]

    # equipment ID and type: case and spaces (about 1 row in 6)
    k = pick(n, n // 6)
    raw.loc[k, "equipment_id"] = [id_variant(e) for e in clean.loc[k, "equipment_id"]]
    k = pick(n, n // 5)
    raw.loc[k, "equipment_type"] = [rng.choice([t.title(), t.upper(), t + " "])
                                    for t in clean.loc[k, "equipment_type"]]

    # numbers as text
    raw["temperature_C"] = clean["temperature_C"].map(num)
    raw["pressure_bar"] = clean["pressure_bar"].map(num)
    raw["vibration_mm_s"] = clean["vibration_mm_s"].map(num)
    raw["install_year"] = clean["install_year"].astype(str)
    if decimal == ".":                         # in the main file: some decimal commas
        k = pick(n, int(n * 0.3))
        raw.loc[k, "pressure_bar"] = raw.loc[k, "pressure_bar"].str.replace(".", ",")

    used = set()
    k_kelvin = pick(n, 14 * n // 790 or 1, used); used |= set(k_kelvin)
    raw.loc[k_kelvin, "temperature_C"] = [num(round(v + 273.15, 2)) for v in clean.loc[k_kelvin, "temperature_C"]]
    k_na = pick(n, 10 * n // 790 or 1, used); used |= set(k_na)
    raw.loc[k_na, "temperature_C"] = "n/a"
    k_empty = pick(n, 6 * n // 790 or 1, used); used |= set(k_empty)
    raw.loc[k_empty, "temperature_C"] = ""
    k_sensor = pick(n, 9 * n // 790 or 1)
    raw.loc[k_sensor, "vibration_mm_s"] = "-1"
    eighties = np.flatnonzero(clean["install_year"].between(1984, 1989).to_numpy())
    k_year = rng.choice(eighties, size=3 * n // 790 or 1, replace=False)   # 1987 -> 1897
    raw.loc[k_year, "install_year"] = [y[0] + y[2] + y[1] + y[3] for y in raw.loc[k_year, "install_year"]]

    # missing inspector (5 %)
    raw.loc[pick(n, n // 20), "inspector"] = ""

    # status written four ways
    status = clean["status"].to_numpy()
    raw["status"] = [rng.choice(["OK", "OK", "OK", "ok ", "Ok"]) if s == "OK"
                     else rng.choice(["Defect", "Defect", "defect", "NOK"]) for s in status]

    # what the clean version knows about the planted problems
    truth = pd.DataFrame(index=clean.index)
    truth["kelvin"] = clean.index.isin(k_kelvin)
    truth["temp_missing"] = clean.index.isin(np.r_[k_na, k_empty])
    truth["sensor_error"] = clean.index.isin(k_sensor)
    truth["year_typo"] = clean.index.isin(k_year)
    return raw, truth


def add_duplicates(raw, n_exact, n_hidden, first_new_id):
    """Exact copies of rows, and hidden copies: same inspection entered again
    with a new ID and the equipment ID written differently."""
    n = len(raw)
    exact = raw.iloc[pick(n, n_exact)].copy()
    hidden = raw.iloc[pick(n, n_hidden)].copy()
    new_ids = []
    for e in hidden["equipment_id"]:
        v = id_variant(e.strip().upper())
        while v == e:                                    # must look different
            v = id_variant(e.strip().upper())
        new_ids.append(v)
    hidden["equipment_id"] = new_ids
    hidden["inspection_id"] = [f"I-{first_new_id + i:05d}" for i in range(n_hidden)]
    # exact copies next to their original (a double export); hidden ones entered later, at the end
    out = pd.concat([raw, exact]).sort_index(kind="stable")
    return pd.concat([out, hidden], ignore_index=True)


def register():
    eq = make_equipment()
    clean = true_inspections(eq, pd.Timestamp("2026-01-01"), pd.Timestamp("2026-06-30"))
    clean.insert(0, "inspection_id", [f"I-{i:05d}" for i in range(1, len(clean) + 1)])

    raw, truth = make_messy(clean.drop(columns="inspection_id"))
    raw.insert(0, "inspection_id", clean["inspection_id"])
    raw = add_duplicates(raw, n_exact=25, n_hidden=15, first_new_id=len(clean) + 1)
    raw = raw.rename(columns={"pressure_bar": "pressure_bar "})       # space in the name
    raw.to_csv(OUT / "inspections_raw.csv", index=False)

    # the clean register: true values, unknown where the export lost them
    out = clean.copy()
    out["inspection_date"] = out["inspection_date"].dt.strftime("%Y-%m-%d")
    out.loc[truth["temp_missing"], "temperature_C"] = np.nan
    out.loc[truth["sensor_error"], "vibration_mm_s"] = np.nan
    out["inspector"] = raw.drop_duplicates("inspection_id").set_index("inspection_id") \
        .loc[out["inspection_id"], "inspector"].replace("", np.nan).to_numpy()
    out.to_csv(OUT / "inspections_clean.csv", index=False)

    # July: the same plant, a new export in a different format
    july = true_inspections(eq, pd.Timestamp("2026-07-01"), pd.Timestamp("2026-07-31"))
    raw7, _ = make_messy(july, decimal=",")
    raw7.insert(0, "inspection_id", [f"I-{len(clean) + 100 + i:05d}" for i in range(len(july))])
    raw7 = add_duplicates(raw7, n_exact=3, n_hidden=2, first_new_id=len(clean) + 100 + len(july))
    raw7 = raw7.rename(columns={"pressure_bar": "pressure_bar "})
    raw7.to_csv(OUT / "inspections_2026_07.csv", index=False, sep=";")
    return raw, out, raw7, truth


if __name__ == "__main__":
    make_people()
    make_signal()
    raw, clean, july, truth = register()
    print("people", len(pd.read_csv(OUT / "people.csv")))
    print("raw", raw.shape, "clean", clean.shape, "july", july.shape)
    print("failed share", (clean["failed_within_30d"] == "yes").mean().round(3))
