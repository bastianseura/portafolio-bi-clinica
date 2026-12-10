"""Contrasta la demo pública con sus CSV ficticios. Requiere solo Python 3."""

import csv
from datetime import date
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
HORIZONS = (30, 60, 90)


def read_rows(name):
    with (ROOT / "datos" / name).open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def by_id(rows, key):
    index = {row[key]: row for row in rows}
    require(len(index) == len(rows) and "" not in index, f"ID vacío o duplicado en {key}")
    return index


def total(rows, field="monto_clp"):
    return sum(int(row[field]) for row in rows)


def forecast_check(rows, case):
    prefix = ("ingresos_base_clp", "pagos_base_clp") if case == "base" else (
        "ingresos_exigente_clp", "pagos_exigente_clp"
    )
    accum = []
    income = expense = 0
    for row in rows:
        income += int(row[prefix[0]])
        expense += int(row[prefix[1]])
        accum.append(income - expense)
    return [income, expense, income - expense, max(0, -min(accum))]


def verify():
    pages = (ROOT / "demo.html").read_text(encoding="utf-8")
    match = re.search(r"^const data = (\{.+\});$", pages, re.MULTILINE)
    require(match is not None, "No se encontraron los datos de la demo")
    dashboard = json.loads(match.group(1))
    payments = by_id(read_rows("pagos.csv"), "pago_id")
    bank = by_id(read_rows("banco.csv"), "movimiento_id")
    links = by_id(read_rows("conciliacion.csv"), "pago_id")
    scenarios = read_rows("escenarios.csv")
    transfers = {key for key, row in payments.items() if row["medio"] == "Transferencia"}
    require(transfers == links.keys(), "La conciliación no cubre todas las transferencias")
    linked_bank = set()
    for key, row in links.items():
        payment = payments[key]
        bank_id = row["movimiento_id"]
        require((row["fecha"], row["periodo"], row["monto_clp"]) ==
                (payment["fecha"], payment["periodo"], payment["monto_clp"]), f"Pago modificado {key}")
        if row["estado"] == "Pendiente":
            require(not bank_id and bool(row["revision"]), f"Pendiente inconsistente {key}")
            continue
        require(row["estado"] == "Conciliado" and bank_id in bank and bank_id not in linked_bank,
                f"Enlace bancario inválido {key}")
        movement = bank[bank_id]
        require(movement["referencia"] == key and movement["monto_clp"] == row["monto_clp"],
                f"Referencia o monto no coincide {key}")
        lag = date.fromisoformat(movement["fecha"]) - date.fromisoformat(payment["fecha"])
        require(lag.days == 1, f"Fecha bancaria inesperada en la demo {key}")
        linked_bank.add(bank_id)

    opening = 5_800_000
    for period, month in dashboard["months"].items():
        receipts = [row for row in payments.values() if row["periodo"] == period]
        moves = [row for row in bank.values() if row["periodo"] == period]
        pairs = [row for row in links.values() if row["periodo"] == period]
        gross = total(row for row in receipts if row["tipo"] == "Cobro")
        refunds = -total(row for row in receipts if row["tipo"] == "Devolución")
        net_channels = [total(row for row in receipts if row["medio"] == c) for c in dashboard["channels"]]
        require([gross, refunds, net_channels] == [month["gross"], month["refunds"], month["channels"]],
                f"{period} · recaudación")
        require(gross - refunds == sum(net_channels), f"{period} · bruto, devoluciones y neto")
        require([total(pairs), total(row for row in pairs if row["estado"] == "Conciliado"),
                 total(row for row in pairs if row["estado"] == "Pendiente")] ==
                [month["transfer"], month["matched"], month["pending"]], f"{period} · conciliación")

        external = [row for row in moves if row["categoria"] != "Traspaso interno"]
        internal = [row for row in moves if row["categoria"] == "Traspaso interno"]
        for ref in {row["referencia"] for row in internal}:
            pair = [row for row in internal if row["referencia"] == ref]
            require(len(pair) == 2 and len({row["cuenta"] for row in pair}) == 2 and total(pair) == 0,
                    f"{period} · traspaso {ref}")
        credits = [row for row in external if int(row["monto_clp"]) > 0]
        debits = [row for row in external if int(row["monto_clp"]) < 0]
        incoming, outgoing = total(credits), -total(debits)
        for category, amount in month["sources"].items():
            require(amount == total(row for row in credits if row["categoria"] == category),
                    f"{period} · origen {category}")
        for concept, amount in month["uses"].items():
            require(amount == -total(row for row in debits if row["concepto"] == concept),
                    f"{period} · uso {concept}")
        require(sum(month["sources"].values()) == incoming and sum(month["uses"].values()) == outgoing,
                f"{period} · apertura de orígenes y usos")
        closing = opening + incoming - outgoing
        require([opening, incoming, outgoing, closing] ==
                [month["opening"], month["inflows"], month["outflows"], month["closing"]],
                f"{period} · caja")
        opening = closing

        simulation = [row for row in scenarios if row["periodo"] == period]
        require([int(row["dia"]) for row in simulation] == list(range(1, 91)),
                f"{period} · días de simulación")
        base_receipts = total(row for row in credits if row["categoria"] == "Recaudación") * 103 // 100
        base_payments = -total(row for row in debits if row["categoria"] == "Egresos operacionales")
        for start in (0, 30, 60):
            window = simulation[start:start + 30]
            require(total(window, "ingresos_base_clp") == base_receipts, f"{period} · cobros base")
            require(total(window, "pagos_base_clp") == base_payments, f"{period} · compromisos base")
        for row in simulation:
            day = int(row["dia"])
            base_receipt, base_payment = int(row["ingresos_base_clp"]), int(row["pagos_base_clp"])
            require(int(row["ingresos_exigente_clp"]) == (base_receipt * 85 // 100 if 22 <= day <= 28 else base_receipt),
                    f"{period} · ingreso exigente día {day}")
            require(int(row["pagos_exigente_clp"]) == base_payment + (1_800_000 if day == 23 else 0),
                    f"{period} · egreso exigente día {day}")
        expected = [[days, forecast_check(simulation[:days], "base"), forecast_check(simulation[:days], "exigente")]
                    for days in HORIZONS]
        require(expected == month["forecast"], f"{period} · escenarios y caja inicial")
        print(f"{period} OK | recaudación, conciliación, caja y escenarios")
    print(f"{len(payments)} pagos y devoluciones | {len(bank)} movimientos | {len(links)} transferencias")


if __name__ == "__main__":
    verify()
