import pandas as pd

class Eshop:
    def __init__(self):
        # Inicializace prázdného DataFrame
        self.shops = pd.DataFrame()

    # Metoda pro získání aktuálního stavu tabulky obchodů
    def get_shops(self):
        return self.shops

    # Metoda pro budování tabulky obchodů z načtených dat
    def build_shop_table(self, df_list, join_type='outer'):
        if not df_list:
            return

        # Pokud self.shops je prázdný, začneme první tabulkou
        if self.shops.empty:
            self.shops = df_list[0]
            df_list = df_list[1:]

        # Postupné merge podle shop_id
        for df in df_list:
            if 'shop_id' not in df.columns:
                print("Warning: 'shop_id' column not found in one of the dataframes. Skipping this dataframe.")
                continue
            self.shops = pd.merge(self.shops, df, on='shop_id', how=join_type)

            
         