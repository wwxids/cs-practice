import csv
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parents[1]
DATA_FILE = PROJECT_DIR / "data" / "source.csv"
REQUIRED_COLUMNS = {"order_id", "order_date", "city", "category", "product", "price", "quantity"}

def load_csv(filepath=DATA_FILE):
    """Read sales records from CSV and validate the required columns."""
    rows = []
    with open(filepath, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        if reader.fieldnames is None:
            raise ValueError("CSV-файл пустой или не содержит заголовков.")
        missing = REQUIRED_COLUMNS - set(reader.fieldnames)
        if missing:
            raise ValueError("В CSV отсутствуют столбцы: " + ", ".join(sorted(missing)))
        for line_number, row in enumerate(reader, start=2):
            try:
                rows.append({
                    "order_id": row["order_id"].strip(),
                    "order_date": row["order_date"].strip(),
                    "city": row["city"].strip(),
                    "category": row["category"].strip(),
                    "product": row["product"].strip(),
                    "price": float(row["price"].replace(",", ".").strip()),
                    "quantity": int(row["quantity"].strip())
                })
            except (ValueError, AttributeError) as error:
                raise ValueError(f"Ошибка в строке {line_number}: {error}") from error
    if not rows:
        raise ValueError("В CSV нет строк с данными.")
    return rows

if __name__ == "__main__":
    records = load_csv()
    print(f"Успешно загружено записей: {len(records)}")
    print("Первая запись:", records[0])
