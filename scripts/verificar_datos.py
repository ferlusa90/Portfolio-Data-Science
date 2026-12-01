"""Verifica la captura EPA y reproduce las cifras publicadas en el README."""

from collections import Counter
from csv import DictReader
from hashlib import sha256
from pathlib import Path
from statistics import mean, median


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "datos" / "vehiculos_2026-06-16.csv"
EXPECTED_SHA256 = "804401fefdab16427d2f28c48824a931cff514f50cf8276dae1cdf88cd93e230"


def main():
    normalized = DATA.read_bytes().replace(b"\r\n", b"\n")
    assert sha256(normalized).hexdigest() == EXPECTED_SHA256, "Cambió la captura fijada."
    with DATA.open(encoding="utf-8", newline="") as source:
        rows = list(DictReader(source))

    assert len(rows) == len({row["id"] for row in rows}) == 15_455
    assert len({row["make"] for row in rows}) == 63
    assert {int(row["year"]) for row in rows} == set(range(2015, 2027))

    displacement = {float(row["displ"]) for row in rows if row["displ"]}
    assert {2.0, 3.5, 6.2}.issubset(displacement) and max(displacement) < 10

    technologies = Counter(row["atvType"] for row in rows)
    for technology, count in {"Hybrid": 1440, "Plug-in Hybrid": 424, "EV": 1373, "FCV": 41, "eFCV": 2}.items():
        assert technologies[technology] == count

    co2 = [float(row["co2TailpipeGpm"]) for row in rows]
    assert (min(co2), max(co2), median(co2)) == (0, 979, 385)
    assert round(mean(co2), 2) == 364.50

    for year, expected in (
        ("2020", (1258, 386.15, 399.49, 38)),
        ("2025", (1273, 286.43, 386.67, 326)),
    ):
        group = [row for row in rows if row["year"] == year]
        values = [float(row["co2TailpipeGpm"]) for row in group]
        observed = (len(group), round(mean(values), 2), round(mean(x for x in values if x > 0), 2),
                    sum(row["atvType"] == "EV" for row in group))
        assert observed == expected, (year, observed, expected)
        print(year, observed)
    print("Captura verificada: 15.455 configuraciones únicas, 63 marcas, 2015–2026.")


if __name__ == "__main__":
    main()
