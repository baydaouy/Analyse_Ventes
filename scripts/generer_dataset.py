
import pandas as pd
import random
from datetime import date, timedelta
from pathlib import Path

# 1. Reproductibilité des données
random.seed(42)

# 2. Définir les clients
customers = [
    (101, "Ahmed", "Casablanca", "Casablanca-Settat"),
    (102, "Sara", "Rabat", "Rabat-Salé-Kénitra"),
    (103, "Youssef", "Fès", "Fès-Meknès"),
    (104, "Salma", "Marrakech", "Marrakech-Safi"),
    (105, "Omar", "Tanger", "Tanger-Tétouan-Al Hoceïma"),
    (106, "Nadia", "Agadir", "Souss-Massa"),
    (107, "Karim", "Meknès", "Fès-Meknès"),
    (108, "Imane", "Oujda", "Oriental"),
    (109, "Amine", "Kénitra", "Rabat-Salé-Kénitra"),
    (110, "Meryem", "El Jadida", "Casablanca-Settat")
]

# 3. Définir les produits
products = [
    (201, "Laptop", "Informatique", "Lenovo", 8500, 6800),
    (202, "Smartphone", "Téléphonie", "Samsung", 4200, 3100),
    (203, "Casque", "Accessoires", "Sony", 900, 550),
    (204, "Clavier", "Informatique", "Logitech", 450, 250),
    (205, "Tablette", "Informatique", "Apple", 6000, 4700),
    (206, "Souris", "Accessoires", "HP", 180, 90),
    (207, "Écran", "Informatique", "Dell", 2400, 1800),
    (208, "Écouteurs", "Accessoires", "JBL", 650, 400)
]

# 4. Définir les autres variables
genders = ["Homme", "Femme"]
segments = ["Nouveau", "Régulier", "Premium"]
order_statuses = ["Livrée", "Expédiée", "En préparation"]
payment_methods = ["Carte bancaire", "PayPal", "Virement", "Paiement à la livraison"]
payment_statuses = ["Payé", "En attente"]
shipping_methods = ["Standard", "Express", "Point relais"]
marketing_channels = ["Facebook", "Instagram", "Google Ads", "TikTok", "Organique"]
campaigns = ["Summer Sale", "Black Friday", "Promo 2025", "Aucune"]
devices = ["Mobile", "Desktop", "Tablet"]

# 5. Générer les 20 transactions
data = []

for i in range(20):

    customer = random.choice(customers)
    product = random.choice(products)

    order_date = date(2025, 1, 1) + timedelta(days=random.randint(0, 364))

    quantity = random.randint(1, 5)
    discount = random.choice([0, 0.05, 0.10, 0.15, 0.20])

    unit_price = product[4]
    unit_cost = product[5]

    revenue = round(quantity * unit_price * (1 - discount), 2)
    profit = round(revenue - (quantity * unit_cost), 2)

    data.append({
        "order_id": 1001 + i,
        "order_date": order_date,
        "order_status": random.choice(order_statuses),

        "customer_id": customer[0],
        "customer_name": customer[1],
        "email": f"{customer[1].lower()}{customer[0]}@example.com",
        "age": random.randint(18, 65),
        "gender": random.choice(genders),
        "customer_segment": random.choice(segments),

        "city": customer[2],
        "region": customer[3],
        "country": "Maroc",

        "product_id": product[0],
        "product_name": product[1],
        "category": product[2],
        "brand": product[3],

        "quantity": quantity,
        "unit_price": unit_price,
        "discount": discount,
        "revenue": revenue,
        "unit_cost": unit_cost,
        "profit": profit,

        "payment_method": random.choice(payment_methods),
        "payment_status": random.choice(payment_statuses),

        "shipping_method": random.choice(shipping_methods),
        "shipping_cost": random.choice([20, 30, 40, 50, 60]),

        "marketing_channel": random.choice(marketing_channels),
        "campaign": random.choice(campaigns),
        "device": random.choice(devices)
    })

# 6. Créer le DataFrame
df = pd.DataFrame(data)

# 7. Créer le dossier data s'il n'existe pas
output_dir = Path("data")
output_dir.mkdir(parents=True, exist_ok=True)

# 8. Exporter le dataset
output_file = output_dir / "ventes.csv"
df.to_csv(output_file, index=False, encoding="utf-8-sig")

# 9. Afficher le résultat
print("Dataset généré avec succès !")
print(f"Nombre de lignes : {len(df)}")
print(f"Nombre de colonnes : {len(df.columns)}")
print(f"Fichier créé : {output_file}")
print(df.head())
