import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path

class Visualizer:

    # Rozdělení procentuálních problémů do kategorií pro lepší vizualizaci
    # 0-25%, 25-50%, 50-75%, 75-100%
    def _categorize_percent(series):

        series = pd.to_numeric(series, errors='coerce').fillna(0)
        bins = [0, 25, 50, 75, 100]
        labels = ['0-25%', '25-50%', '50-75%', '75-100%']
        return pd.cut(series, bins=bins, labels=labels, include_lowest=True)

    # Metoda pro vytvoření sloupcového grafu pro procentuální problémy
    def _bar_chart_percent(shops, column, title, ax):
        data = Visualizer._categorize_percent(shops[column])
        counts = data.value_counts().sort_index()
        counts = counts[counts > 0]
        if not counts.empty:
            counts.plot(kind='bar', ax=ax, color='skyblue')
            ax.set_title(f"Sloupcový graf – {title}")
            ax.set_xlabel("Procento problému")
            ax.set_ylabel("Počet obchodů")
            ax.tick_params(axis='x', rotation=0)

    # Metoda pro vytvoření koláčového grafu pro procentuální problémy
    def _pie_chart_percent(shops, column, title, ax):
        data = Visualizer._categorize_percent(shops[column])
        counts = data.value_counts().sort_index()
        counts = counts[counts > 0]
        if not counts.empty:
            counts.plot(kind='pie', autopct='%1.1f%%', ax=ax, colors=plt.cm.Pastel1.colors)
            ax.set_title(f"Kruhový graf – {title}")
            ax.set_ylabel("")

    # Metoda pro překlad kategorií problémů s dopravou pro lepší vizualizaci
    def _translate_delivery_issue(series):
        mapping = {
            'none': 'Bez\nproblému',
            'vydejni_mista': 'Problém s\nvýdejními místy',
            'doprava': 'Problém s\ndopravou',
            'both': 'Problém s\nobojím'
        }
        return series.fillna('none').map(mapping).fillna('Neznámé')

    # Metoda pro vytvoření sloupcového grafu pro kategorické problémy
    def _bar_chart_category(shops, column, title, ax):
        if column == 'delivery_issue':
            data = Visualizer._translate_delivery_issue(shops[column])
        else:
            data = shops[column].fillna('Neznámé')

        counts = data.value_counts().sort_index()
        counts = counts[counts > 0]
        if not counts.empty:
            counts.plot(kind='bar', ax=ax, color='orange')
            ax.set_title(f"Sloupcový graf – {title}")
            ax.set_xlabel("Kategorie problému")
            ax.set_ylabel("Počet obchodů")
            ax.tick_params(axis='x', rotation=0)

    # Metoda pro vytvoření koláčového grafu pro kategorické problémy
    def _pie_chart_category(shops, column, title, ax):
        if column == 'delivery_issue':
            data = Visualizer._translate_delivery_issue(shops[column])
        else:
            data = shops[column].fillna('Neznámé')

        counts = data.value_counts().sort_index()
        counts = counts[counts > 0]
        if not counts.empty:
            counts.plot(kind='pie', autopct='%1.1f%%', ax=ax, colors=plt.cm.Pastel2.colors)
            ax.set_title(f"Kruhový graf – {title}")
            ax.set_ylabel("")


    # Společná metoda pro zpracování všech grafů s možností zobrazení nebo exportu
    # Pro export je potřeba zadat složku, kam se grafy uloží. Pokud je show=True, grafy se zobrazí
    def _process_charts(shops, show=True, export_folder=None):
        # Procentuální problémy a jejich názvy pro grafy
        problems_percent = [
            ('review_issue_percent', 'Problém s recenzemi'),
            ('offer_availability_percent', 'Problém s nedostupnými nabídkami'),
            ('uncategorized_offer_percent', 'Problém s nezakategorizovanými nabídkami')
        ]

        # Kategorické problémy a jejich názvy pro grafy
        problems_category = [
            ('delivery_issue', 'Problém s dopravou')
        ]

        # Zpracování procentuálních problémů
        for col, title in problems_percent:
            if col not in shops.columns:
                continue
            if shops[col].dropna().sum() == 0:
                continue

            fig, axes = plt.subplots(1, 2, figsize=(12, 5))
            Visualizer._bar_chart_percent(shops, col, title, axes[0])
            Visualizer._pie_chart_percent(shops, col, title, axes[1])
            plt.tight_layout()

            if export_folder:
                Path(export_folder).mkdir(parents=True, exist_ok=True)
                plt.savefig(Path(export_folder) / f"{col}_charts.png")
                plt.close(fig)
            elif show:
                plt.show()
            else:
                plt.close(fig)

        # Zpracování kategorických problémů
        for col, title in problems_category:
            if col not in shops.columns:
                continue
            if shops[col].dropna().eq('none').all():
                continue

            fig, axes = plt.subplots(1, 2, figsize=(12, 5))
            Visualizer._bar_chart_category(shops, col, title, axes[0])
            Visualizer._pie_chart_category(shops, col, title, axes[1])
            plt.tight_layout()

            if export_folder:
                Path(export_folder).mkdir(parents=True, exist_ok=True)
                plt.savefig(Path(export_folder) / f"{col}_charts.png")
                plt.close(fig)
            elif show:
                plt.show()
            else:
                plt.close(fig)

    # Metoda pro zobrazení všech grafů
    def all_charts(shops):
        Visualizer._process_charts(shops, show=True)

    # Metoda pro export všech grafů do zadané složky
    def export_charts(shops, export_folder):
        Visualizer._process_charts(shops, show=False, export_folder=export_folder)