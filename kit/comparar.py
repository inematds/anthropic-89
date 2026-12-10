#!/usr/bin/env python3
"""Compara rodadas pareadas A/B por entrega aprovada."""
import argparse
import csv
from decimal import Decimal, InvalidOperation
from pathlib import Path


def compare(path):
    pairs = {}
    metric = None
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        required = {"caso", "rodada", "versao", "passou", "metrica", "consumo", "segundos", "chamadas"}
        if not required.issubset(reader.fieldnames or []):
            raise ValueError("Cabeçalho incompleto. Veja exemplos/comparacao.csv.")
        for row in reader:
            key = (row["caso"], row["rodada"])
            version, passed = row["versao"], row["passou"]
            if not all(key) or version not in ("A", "B") or passed not in ("0", "1"):
                raise ValueError(f"Linha {reader.line_num}: informe caso, rodada, versão A/B e passou 0/1.")
            metric = metric or row["metrica"]
            if row["metrica"] != metric or metric not in {"tokens", "usd", "pp_cota"}:
                raise ValueError("Escolha uma única métrica: tokens, usd ou pp_cota.")
            values = tuple(Decimal(row[field]) for field in ("consumo", "segundos", "chamadas"))
            if any(not value.is_finite() or value < 0 for value in values):
                raise ValueError(f"Linha {reader.line_num}: informe valores finitos e não negativos.")
            if values[2] != values[2].to_integral_value():
                raise ValueError(f"Linha {reader.line_num}: chamadas deve ser inteiro.")
            pair = pairs.setdefault(key, {})
            if version in pair:
                raise ValueError(f"Rodada duplicada: {key} / {version}")
            pair[version] = (int(passed), *values)
    if not pairs or any(len(pair) != 2 for pair in pairs.values()):
        raise ValueError("Informe ao menos uma rodada com A e B para cada caso.")
    return metric, {
        version: tuple(sum(values) for values in zip(*(pair[version] for pair in pairs.values())))
        for version in ("A", "B")
    }, len(pairs)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    args = parser.parse_args()
    try:
        metric, totals, attempts = compare(args.csv)
    except (OSError, ValueError, TypeError, InvalidOperation, csv.Error) as error:
        parser.exit(2, f"Erro: {error}\n")
    unit_cost = {}
    for version, (passed, consumption, elapsed, calls) in totals.items():
        print(f"{version}: {passed}/{attempts} aprovadas | {consumption} {metric} | "
              f"{elapsed} s | {calls} chamadas")
        if passed:
            unit_cost[version] = consumption / passed
            print(f"  {unit_cost[version]:.4f} {metric} por entrega aprovada")
    if len(unit_cost) == 2 and unit_cost["A"] > 0:
        change = (unit_cost["B"] / unit_cost["A"] - 1) * 100
        print(f"Variação de B sobre A por entrega aprovada: {change:+.2f}%")
    else:
        print("Variação indisponível: são necessárias aprovações em A e B e uma base A positiva.")
    if totals["B"][0] < totals["A"][0]:
        print("B aprovou menos entregas. Revise as falhas antes de adotar a mudança.")


if __name__ == "__main__":
    main()
