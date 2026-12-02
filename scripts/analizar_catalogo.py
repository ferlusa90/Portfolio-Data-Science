"""Reproduce comparaciones y descompone el cambio entre 2020 y 2025."""

from collections import defaultdict
from csv import DictReader
from pathlib import Path
from statistics import mean, median, quantiles


CSV = Path(__file__).resolve().parents[1] / "datos/vehiculos_2026-06-16.csv"
SUV_4WD = "Small Sport Utility Vehicle 4WD"


def motorizacion(row):
    """Clasifica por campos de origen para contrastar las cifras del modelo."""
    technology = row["atvType"].strip().upper()
    primary = row["fuelType1"].strip().upper()
    secondary = row["fuelType2"].strip().upper()
    if technology in {"FCV", "EFCV"} or primary == "HYDROGEN":
        return "Hidrógeno"
    if technology == "PLUG-IN HYBRID":
        return "Híbrido enchufable"
    if technology == "HYBRID":
        return "Híbrido"
    if technology == "EV" or primary == "ELECTRICITY":
        return "Eléctrico"
    if technology in {"CNG", "FFV", "BIFUEL (CNG)", "BIFUEL (LPG)"} or primary == "NATURAL GAS" or secondary == "E85":
        return "Combustible alternativo"
    if technology in {"", "DIESEL"} and primary in {"REGULAR GASOLINE", "PREMIUM GASOLINE", "MIDGRADE GASOLINE", "DIESEL"}:
        return "Combustión"
    return "Sin clasificar"


def agrupar(rows, column=None):
    groups = defaultdict(list)
    for row in rows:
        value = float(row["co2TailpipeGpm"]) if row["co2TailpipeGpm"] else -1
        if value >= 0:
            groups[row[column] if column else motorizacion(row)].append(value)
    return dict(groups)


def descomponer(initial, final):
    """Descomposición simétrica de la diferencia entre medias ponderadas."""
    if initial.keys() != final.keys():
        raise ValueError("Los dos años deben tener los mismos grupos de motorización.")
    initial_n = sum(map(len, initial.values()))
    final_n = sum(map(len, final.values()))
    composition = 0.0
    within_groups = 0.0
    for name in sorted(initial):
        p0, p1 = len(initial[name]) / initial_n, len(final[name]) / final_n
        m0, m1 = mean(initial[name]), mean(final[name])
        composition += (p1 - p0) * (m0 + m1) / 2
        within_groups += (m1 - m0) * (p0 + p1) / 2
    return composition, within_groups


def main():
    with CSV.open(newline="", encoding="utf-8") as source:
        rows = list(DictReader(source))

    initial = agrupar(row for row in rows if row["year"] == "2020")
    final = agrupar(row for row in rows if row["year"] == "2025")
    p0 = mean(value for group in initial.values() for value in group)
    p1 = mean(value for group in final.values() for value in group)
    composition, within = descomponer(initial, final)
    assert abs((p1 - p0) - (composition + within)) < 1e-8
    print(f"Variación media: {p1 - p0:.2f}; composición: {composition:.2f}; dentro de grupos: {within:.2f} g/milla")
    assert (round(p1 - p0, 2), round(composition, 2), round(within, 2)) == (-99.72, -106.80, 7.08)
    print("Catálogo por tecnología: 2020 -> 2025")
    for name in sorted(initial):
        print(f"{name}: {len(initial[name])} -> {len(final[name])}; media {mean(initial[name]):.2f} -> {mean(final[name]):.2f}")

    comparable = agrupar(row for row in rows if row["year"] == "2025" and row["VClass"] == SUV_4WD)
    assert {name: len(group) for name, group in comparable.items()} == {
        "Combustión": 134, "Eléctrico": 50, "Híbrido": 36, "Híbrido enchufable": 13,
    }
    print("SUV pequeños 4WD, año-modelo 2025: N, media, mediana y P25-P75")
    for name, group in sorted(comparable.items()):
        q1, _, q3 = quantiles(group, method="inclusive")
        print(f"{name}: {len(group)}, {mean(group):.2f}, {median(group):.2f}, {q1:.2f}-{q3:.2f}")

    brands = agrupar(rows, "make")
    small = sum(len(values) < 10 for values in brands.values())
    assert (small, len(brands["Pagani"]), len(brands["Koenigsegg"])) == (14, 4, 3)
    print(f"Marcas con N < 10: {small} de {len(brands)}")

    flex = [row for row in rows if row["atvType"] == "FFV"]
    assert len(flex) == 424 and {row["fuelType1"] for row in flex} == {"Regular Gasoline", "Premium Gasoline"}
    print("Flex-fuel con gasolina como combustible principal:", len(flex))


if __name__ == "__main__":
    main()
