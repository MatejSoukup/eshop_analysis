class Prioritization:
    # Definice vah pro jednotlivé problémy
    WEIGHTS = {
        'review_issue_percent': 1,
        'delivery_issue_percent': 4,
        'offer_availability_percent': 3,
        'uncategorized_offer_percent': 2
    }

    def evaluate_shops(self, shops):
        df = shops.copy()

        # Inicializace skóre
        df['priority_score'] = 0.0

        for column, weight in self.WEIGHTS.items():
            if column in df.columns:
                # Použití procent, převedeno na 0-1 a násobeno váhou
                df['priority_score'] += (df[column] / 100) * weight
            else:
                # Pokud sloupec chybí, jen upozorníme a přeskočíme
                print(f"Upozornění: Sloupec '{column}' chybí a nebude zahrnut do skóre.")

        # Seřazení podle priority skóre sestupně
        return df.sort_values(by='priority_score', ascending=False)