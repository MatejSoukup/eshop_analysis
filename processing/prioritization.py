class Prioritization:
    # Definice vah pro jednotlivé problémy
    WEIGHTS = {
        'offer_availability_percent': 40,  # Produkt není dostupný - zákazník nemůže koupit
        'delivery_issue': 30,              # velmi důležité: obchod neposílá / není výdejní místo
        'review_issue_percent': 16,        # střední: nedostatečné odpovědi na recenze
        'uncategorized_offer_percent': 14  # střední: produkty mimo kategorii jsou hůře dohledatelné
    }   

    def evaluate_shops(self, shops):
        df = shops.copy()
        df['priority_score'] = 0.0

        # Funkce pro převod delivery_issue na procenta během výpočtu
        def delivery_to_percent(stav):
            if stav == "both":
                return 100.0
            elif stav in ["doprava", "vydejni_mista"]:
                return 50.0
            else:  # "none"
                return 0.0

        # Výpočet skóre
        for column, weight in self.WEIGHTS.items():
            if column in df.columns:
                if column == 'delivery_issue':
                    df['priority_score'] += df['delivery_issue'].apply(delivery_to_percent) * (weight / 100)
                elif 'percent' in column:
                    df['priority_score'] += (df[column] / 100) * weight
                else:
                    df['priority_score'] += df[column] * weight
            else:
                print(f"Upozornění: Sloupec '{column}' chybí a nebude zahrnut do skóre.")

            df['priority_score'] = df['priority_score'].round(4)

        return df.sort_values(by='priority_score', ascending=False)