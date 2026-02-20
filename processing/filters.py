class Filters:
    # Filtr pro odstranění obchodů s dluhy
    def without_debt(shops):
        if 'ma_dluh' in shops.columns:
            return shops[(shops['ma_dluh'] == False) | (shops['ma_dluh'].isna())]
        return shops
    # Filtr pro recenze bez odpovědí
    def filter_review_issue(df, threshold=0):
        return df[df['review_issue_percent'] > threshold]

    # Filtr pro dostupnost nabídek
    def filter_offer_availability_issue(df, threshold=0):
        return df[df['offer_availability_percent'] > threshold]

    # Filtr pro nabídky mimo kategorii
    def filter_uncategorized_offer_issue(df, threshold=0):
        return df[df['uncategorized_offer_percent'] > threshold]

    # Filtr pro problémy s dopravou/výdejními místy
    def filter_delivery_issue(df, issue_type=None):

        # issue_type: None → všechny řádky s nějakým problémem
        #                   'vydejni_mista', 'doprava', 'both'

        if issue_type:
            return df[df['delivery_issue'] == issue_type]
        else:
            return df[df['delivery_issue'] != 'none']
