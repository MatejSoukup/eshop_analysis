from pathlib import Path

class Exporter:

    # Metoda pro export dat do různých formátů
    def export(shops, filename):
        if shops is None or shops.empty:
            raise ValueError("DataFrame je prázdný, není co exportovat.")

        path = Path(filename)

        # Vytvoří složku, pokud neexistuje
        if not path.parent.exists():
            path.parent.mkdir(parents=True, exist_ok=True)

        suffix = path.suffix.lower()
        print(f"Exportuji data do formátu: {suffix} | Cesta: {path}")

        # Rozhodnutí o formátu exportu na základě přípony souboru
        match suffix:
            case ".csv":
                shops.to_csv(path, index=False, sep=';')
            case ".json":
                shops.to_json(path, orient='records', force_ascii=False, indent=4)
            case ".parquet":
                shops.to_parquet(path, index=False)
            case _:
                raise ValueError(f"Nepodporovaný formát exportu: {suffix}")