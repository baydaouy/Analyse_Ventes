
import pandas as pd
from pathlib import Path

# 1. Définir les chemins du projet
project_dir = Path(__file__).resolve().parents[1]
input_file = project_dir / "data" / "ventes.csv"
output_dir = project_dir / "output"

# 2. Charger le dataset
df = pd.read_csv(input_file)

# 3. Calculer le chiffre d'affaires par région
revenue_by_region = (
    df.groupby("region", as_index=False)["revenue"]
    .sum()
    .rename(columns={"revenue": "total_revenue"})
    .sort_values(by="total_revenue", ascending=False)
)

# 4. Identifier la région la plus performante
best_region = revenue_by_region.iloc[0]

# 5. Afficher les résultats
print("\nCHIFFRE D'AFFAIRES PAR REGION")
print(revenue_by_region.to_string(index=False))

print("\nREGION LA PLUS PERFORMANTE")
print(f"Région : {best_region['region']}")
print(f"Chiffre d'affaires : {best_region['total_revenue']:.2f} DH")

# 6. Exporter les résultats
output_dir.mkdir(parents=True, exist_ok=True)

output_file = output_dir / "chiffre_affaires_par_region.csv"
revenue_by_region.to_csv(output_file, index=False, encoding="utf-8-sig")

print(f"\nRésultats exportés dans : {output_file}")
