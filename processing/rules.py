class Rules:
    # Pravidla pro identifikaci problémů v datech
    def has_review_issue_percent(df):
        # vypočítá procento recenzí bez odpovědi z celkového počtu recenzí
        df['review_issue_percent'] = ((df['recenzi'] - df['odpovedi_na_recenze']) / df['recenzi']) * 100
        # pokud je počet recenzí 0, nastavíme 0 %, aby nedošlo k dělení nulou
        df['review_issue_percent'] = df['review_issue_percent'].fillna(0)
        # nepřekračuje 100 %
        df['review_issue_percent'] = df['review_issue_percent'].clip(upper=100)
        # Zaokrouhlení na 4 desetinná místa pro lepší čitelnost
        df['review_issue_percent'] = df['review_issue_percent'].round(4)
        return df

    def has_delivery_issue(df):
        def classify_issue(row):
            has_pickup_issue = row['vydejni_mista'] <= 0
            has_shipping_issue = row['doprava'] <= 0

            if has_pickup_issue and has_shipping_issue:
                return "both"
            elif has_pickup_issue:
                return "vydejni_mista"
            elif has_shipping_issue:
                return "doprava"
            else:
                return "none"

        df['delivery_issue'] = df.apply(classify_issue, axis=1)
        return df

        
    def has_offer_availability_issue_percent(df):
        # vypočítá procento nabídek bez dostupnosti
        df['offer_availability_percent'] = (df['pocet_nabidek_bez_dostupnosti'] / df['celkem_nabidek']) * 100
        # pokud je celkem nabídek 0, nastavíme 0 %, aby nedošlo k dělení nulou
        df['offer_availability_percent'] = df['offer_availability_percent'].fillna(0)
        # nepřekračuje 100 %
        df['offer_availability_percent'] = df['offer_availability_percent'].clip(upper=100)
        # Zaokrouhlení na 4 desetinná místa pro lepší čitelnost
        df['offer_availability_percent'] = df['offer_availability_percent'].round(4)
        return df

    def has_uncategorized_offer_issue_percent(df):
        # vypočítá procento nabídek mimo kategorii
        df['uncategorized_offer_percent'] = (df['nabidek_mimo_kategorie'] / df['celkem_nabidek']) * 100
        # pokud je celkem nabídek 0, nastavíme 0 %, aby nedošlo k dělení nulou
        df['uncategorized_offer_percent'] = df['uncategorized_offer_percent'].fillna(0)
        # nepřekračuje 100 %
        df['uncategorized_offer_percent'] = df['uncategorized_offer_percent'].clip(upper=100)
        # Zaokrouhlení na 4 desetinná místa pro lepší čitelnost
        df['uncategorized_offer_percent'] = df['uncategorized_offer_percent'].round(4)
        return df