from pathlib import Path
import matplotlib.pyplot as plt
from load_data import load_csv
from analysis import revenue_by_month, revenue_by_category, numpy_block

ROOT = Path(__file__).resolve().parents[1]

def main():
    data = load_csv()
    output_dir = ROOT / "charts"
    output_dir.mkdir(exist_ok=True)

    # 1. Monthly revenue line chart
    monthly = revenue_by_month(data)
    fig, ax = plt.subplots(figsize=(11, 5))
    ax.plot(list(monthly.keys()), list(monthly.values()), marker="o")
    ax.set_title("Выручка по месяцам")
    ax.set_xlabel("Месяц")
    ax.set_ylabel("Выручка, руб.")
    ax.tick_params(axis="x", rotation=65)
    fig.tight_layout()
    fig.savefig(output_dir / "line_by_month.png", dpi=160)
    plt.close(fig)

    # 2. Revenue by category
    categories = revenue_by_category(data)
    ordered = sorted(categories.items(), key=lambda item: item[1], reverse=True)
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar([item[0] for item in ordered], [item[1] for item in ordered])
    ax.set_title("Выручка по категориям")
    ax.set_xlabel("Категория")
    ax.set_ylabel("Выручка, руб.")
    ax.tick_params(axis="x", rotation=20)
    ax.set_ylim(bottom=0)
    fig.tight_layout()
    fig.savefig(output_dir / "bar_by_category.png", dpi=160)
    plt.close(fig)

    # 3. Price distribution
    prices, quantities, _, _ = numpy_block(data)
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(prices, bins=20, edgecolor="black")
    ax.set_title("Распределение цен товаров")
    ax.set_xlabel("Цена, руб.")
    ax.set_ylabel("Количество записей")
    fig.tight_layout()
    fig.savefig(output_dir / "hist_price.png", dpi=160)
    plt.close(fig)

    # 4. Price versus quantity
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.scatter(prices, quantities, alpha=0.65)
    ax.set_title("Связь цены и количества")
    ax.set_xlabel("Цена, руб.")
    ax.set_ylabel("Количество, шт.")
    fig.tight_layout()
    fig.savefig(output_dir / "scatter_price_qty.png", dpi=160)
    plt.close(fig)

    print("Готово: четыре графика сохранены в папке charts/.")

if __name__ == "__main__":
    main()
