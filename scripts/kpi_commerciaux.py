
import pandas as pd
from pathlib import Path

# Définir les chemins du projet
project_dir = Path(__file__).resolve().parents[1]
input_file = project_dir / "data" / "ventes.csv"
output_dir = project_dir / "output"

# Charger le dataset
df = pd.read_csv(input_file)

# Vérifier le chargement
print("Dataset chargé avec succès")
print("Dimensions :", df.shape)
print("Colonnes :", df.columns.tolist())


# Calcul des KPI commerciaux globaux

total_revenue = df["revenue"].sum()

total_orders = df["order_id"].nunique()

total_quantity_sold = df["quantity"].sum()

average_order_value = total_revenue / total_orders

average_selling_price = total_revenue / total_quantity_sold

print("\n===== KPI COMMERCIAUX GLOBAUX =====")

print(f"Total Revenue : {total_revenue:,.2f} DH")
print(f"Total Orders : {total_orders}")
print(f"Total Quantity Sold : {total_quantity_sold}")
print(f"Average Order Value : {average_order_value:,.2f} DH")
print(f"Average Selling Price : {average_selling_price:,.2f} DH")
# Calcul du chiffre d'affaires mensuel
df["order_date"] = pd.to_datetime(df["order_date"])

monthly_revenue = (
    df.groupby(df["order_date"].dt.to_period("M"))["revenue"]
    .sum()
    .sort_index()
)

monthly_growth = monthly_revenue.pct_change() * 100

print("\n===== REVENUE GROWTH =====")
print(monthly_growth)

# Analyses du chiffre d'affaires par dimension

revenue_by_region = df.groupby("region")["revenue"].sum().sort_values(ascending=False)

revenue_by_category = df.groupby("category")["revenue"].sum().sort_values(ascending=False)

revenue_by_product = df.groupby("product_name")["revenue"].sum().sort_values(ascending=False)

revenue_by_brand = df.groupby("brand")["revenue"].sum().sort_values(ascending=False)

print("\n===== REVENUE BY REGION =====")
print(revenue_by_region)

print("\n===== REVENUE BY CATEGORY =====")
print(revenue_by_category)

print("\n===== REVENUE BY PRODUCT =====")
print(revenue_by_product)

print("\n===== REVENUE BY BRAND =====")
print(revenue_by_brand)

# Préparer les KPI globaux dans un DataFrame

kpi_globaux = pd.DataFrame({
    "KPI": [
        "Total Revenue",
        "Total Orders",
        "Total Quantity Sold",
        "Average Order Value",
        "Average Selling Price"
    ],
    "Value": [
        total_revenue,
        total_orders,
        total_quantity_sold,
        average_order_value,
        average_selling_price
    ]
})

# Préparer le Revenue Growth
revenue_growth = monthly_growth.reset_index()
revenue_growth.columns = ["Month", "Growth_Percentage"]

# Préparer les analyses dimensionnelles
region_df = revenue_by_region.reset_index(name="Revenue")
category_df = revenue_by_category.reset_index(name="Revenue")
product_df = revenue_by_product.reset_index(name="Revenue")
brand_df = revenue_by_brand.reset_index(name="Revenue")


# Créer le dossier output s'il n'existe pas
output_dir.mkdir(parents=True, exist_ok=True)

# Définir le chemin du fichier Excel
excel_file = output_dir / "KPI_Commerciaux.xlsx"

# Exporter les résultats dans Excel
with pd.ExcelWriter(excel_file, engine="openpyxl") as writer:

    kpi_globaux.to_excel(writer, sheet_name="KPI_Globaux", index=False)

    revenue_growth.to_excel(writer, sheet_name="Revenue_Growth", index=False)

    region_df.to_excel(writer, sheet_name="Revenue_Region", index=False)

    category_df.to_excel(writer, sheet_name="Revenue_Category", index=False)

    product_df.to_excel(writer, sheet_name="Revenue_Product", index=False)

    brand_df.to_excel(writer, sheet_name="Revenue_Brand", index=False)

print(f"\nFichier Excel créé avec succès : {excel_file}")
