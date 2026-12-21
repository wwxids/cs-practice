from collections import defaultdict
from pathlib import Path
import numpy as np
from load_data import load_csv

ROOT = Path(__file__).resolve().parents[1]

def calc_revenue(row):
    """Revenue for one CSV row: unit price multiplied by quantity."""
    return row["price"] * row["quantity"]

def total_revenue(data):
    return sum(calc_revenue(row) for row in data)

def revenue_by_category(data):
    totals = defaultdict(float)
    for row in data:
        totals[row["category"]] += calc_revenue(row)
    return dict(totals)

def revenue_by_month(data):
    totals = defaultdict(float)
    for row in data:
        month = row["order_date"][:7]
        totals[month] += calc_revenue(row)
    return dict(sorted(totals.items()))

def revenue_by_city(data):
    totals = defaultdict(float)
    for row in data:
        totals[row["city"]] += calc_revenue(row)
    return dict(totals)

def numpy_block(data):
    prices = np.array([row["price"] for row in data], dtype=float)
    quantities = np.array([row["quantity"] for row in data], dtype=int)
    above_average = prices[prices > prices.mean()]
    table = np.column_stack((prices, quantities))
    return prices, quantities, above_average, table

def main():
    data = load_csv()
    categories = revenue_by_category(data)
    months = revenue_by_month(data)
    cities = revenue_by_city(data)
    prices, quantities, above_average, table = numpy_block(data)

    total = total_revenue(data)
    best_category = max(categories, key=categories.get)
    best_month = max(months, key=months.get)
    best_city = max(cities, key=cities.get)

    lines = [
        f"Строк в файле: {len(data)}",
        f"Общая выручка: {total:,.2f} руб.",
        f"Самая доходная категория: {best_category} ({categories[best_category]:,.2f} руб.)",
        f"Самый доходный месяц: {best_month} ({months[best_month]:,.2f} руб.)",
        f"Город с максимальной выручкой: {best_city} ({cities[best_city]:,.2f} руб.)",
        f"Средняя выручка на строку (условный средний чек): {total / len(data):,.2f} руб.",
        f"Средняя цена товара: {prices.mean():,.2f} руб.",
        f"Максимальная цена товара: {prices.max():,.2f} руб.",
        f"Количество цен выше среднего: {len(above_average)}",
        f"Форма массива цен: {prices.shape}",
        f"Форма таблицы NumPy (цена, количество): {table.shape}",
        f"Первые три строки таблицы NumPy: {table[:3, :2].tolist()}",
        "",
        "Выручка по категориям:"
    ]
    lines.extend(f"{name}: {value:,.2f} руб." for name, value in sorted(categories.items(), key=lambda item: item[1], reverse=True))
    lines += ["", "Выручка по городам:"]
    lines.extend(f"{name}: {value:,.2f} руб." for name, value in sorted(cities.items(), key=lambda item: item[1], reverse=True))
    lines += ["", "Выручка по месяцам:"]
    lines.extend(f"{name}: {value:,.2f} руб." for name, value in months.items())

    results_dir = ROOT / "results"
    results_dir.mkdir(exist_ok=True)
    output = "\n".join(lines)
    (results_dir / "answers.txt").write_text(output, encoding="utf-8")
    print(output)
    print("\nРезультаты сохранены в results/answers.txt")

if __name__ == "__main__":
    main()
