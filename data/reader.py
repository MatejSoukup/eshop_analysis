from fileinput import filename
from pathlib import Path
import pandas as pd

class DataReader:
    # Metoda pro načítání dat z různých formátů
    def read_data(self, file_path):
        filename = Path(file_path)

        print(f"Attempting to read file: {filename}")

        if not filename.is_file():
            raise FileNotFoundError(f"File not found: {file_path}")
        
        suffix = filename.suffix.lower()

        if suffix == ".txt" and filename.stem.endswith(".csv"):
            suffix = ".csv"

        match suffix:
            case '.csv':
                    return self.read_csv(file_path)
            case '.json':
                    return self.read_json(file_path)
            case '.parquet':
                    return self.read_parquet(file_path)
            case _:
                    raise ValueError(f"Unsupported file format: {suffix}")
             
    # Metoda pro přejmenování sloupce s ID obchodu na jednotný název 'shop_id'
    def rename_shop_id(self, df, shop_id_column_name=None):
        shop_id_variants = ['shop_id', 'shopid', 'shop-id', 'shop id']

    # Pokud je explicitně zadán název sloupce pro shop_id, přidáme ho do seznamu variant
        if shop_id_column_name is not None:
            shop_id_variants.append(shop_id_column_name.lower())
            
        for col in df.columns:
            if col.lower() in shop_id_variants:
                df.rename(columns={col: 'shop_id'}, inplace=True)
        return df

    # Metody pro čtení jednotlivých formátů
    def read_csv(self, file_path, sep=';'):
        print(f"Reading CSV file: {file_path}")
        df = pd.read_csv(file_path, sep=sep)
        return self.rename_shop_id(df)
    
    def read_json(self, file_path):
        print(f"Reading JSON file: {file_path}")
        data = pd.read_json(file_path)
        shops_df = pd.json_normalize(data['shops'])
        if 'properties.ma_dluh' in shops_df.columns:
            shops_df = shops_df.rename(columns={'properties.ma_dluh': 'ma_dluh'})
        return self.rename_shop_id(shops_df, shop_id_column_name='id')

    def read_parquet(self, file_path):
        print(f"Reading Parquet file: {file_path}")
        df = pd.read_parquet(file_path)
        return self.rename_shop_id(df)
