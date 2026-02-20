from pathlib import Path

from data.reader import DataReader
from data.model import Eshop
from processing.rules import Rules
from processing.filters import Filters
from processing.prioritization import Prioritization
from output.exporter import Exporter
from output.vizualization import Visualizer

# Hlavní složka s daty
DATA_FOLDER = Path("eshop_analysis/data/datasets")
# Složka pro export
EXPORT_FOLDER = Path("eshop_analysis/data/exports")

# Funkce pro načítání, zpracování a export dat
def load_data(folder: Path):
    reader = DataReader()
    eshop = Eshop()

    if not folder.is_dir():
        raise FileNotFoundError(f"Složka neexistuje: {folder}")

    all_files = [
        f for f in folder.glob("*.*")
        if f.suffix.lower() in [".json", ".csv", ".parquet", ".txt"]
    ]


    print(f"Nalezeno {len(all_files)} souborů")

    df_list = []

    for file_path in all_files:
        try:
            df = reader.read_data(file_path)
            df_list.append(df)
            print(f"Načteno {file_path.name} | tvar: {df.shape}")
        except Exception as e:
            print(f"Chyba při čtení {file_path.name}: {e}")

    if df_list:
        eshop.build_shop_table(df_list, join_type="outer")

    return eshop.get_shops()

# Zpracování dat: aplikace pravidel, filtrů a prioritizace
def process_data(shops):
    if shops.empty:
        raise ValueError("DataFrame je prázdný.")

    shops = Filters.without_debt(shops)

    shops = Rules.has_review_issue_percent(shops)
    shops = Rules.has_delivery_issue(shops)
    shops = Rules.has_offer_availability_issue_percent(shops)
    shops = Rules.has_uncategorized_offer_issue_percent(shops)

    shops = Prioritization().evaluate_shops(shops)

    return shops

# Export dat do různých formátů
def export_data(shops):
    Exporter.export(shops, EXPORT_FOLDER / "prioritized_shops.csv")
    Exporter.export(shops, EXPORT_FOLDER / "prioritized_shops.json")
    Exporter.export(shops, EXPORT_FOLDER / "prioritized_shops.parquet")

# Hlavní funkce pro řízení celého procesu
def main():
    shops = load_data(DATA_FOLDER)
    shops = process_data(shops)

    export_data(shops)

    #Visualizer.all_charts(shops)
    Visualizer.export_charts(shops, EXPORT_FOLDER / "charts")

    print("\nTOP 10 prioritních shopů:")
    print(shops.head(10))


if __name__ == "__main__":
    main()