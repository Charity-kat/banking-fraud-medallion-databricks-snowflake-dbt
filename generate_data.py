import json
import random
from datetime import datetime, timedelta
from pathlib import Path

import pandas as pd
from faker import Faker

fake = Faker()
Faker.seed(42)
random.seed(42)

OUT_DIR = Path("data")
OUT_DIR.mkdir(parents=True, exist_ok=True)

NUM_CUSTOMERS = 250
NUM_CARDS = 320
NUM_MERCHANTS = 80
NUM_TRANSACTIONS = 3000

# 1. Customers
customers = []
for i in range(1, NUM_CUSTOMERS + 1):
    customers.append({
        "customer_id": f"CUST_{i:04d}",
        "full_name": fake.name(),
        "email": fake.email(),
        "address": fake.address().replace("\n", ", "),
        "risk_tier": random.choices(["LOW", "MEDIUM", "HIGH"], weights=[0.75, 0.2, 0.05])[0],
        "created_at": fake.date_time_between(start_date="-2y", end_date="-30d").isoformat(),
    })

customers_df = pd.DataFrame(customers)
customers_df.to_csv(OUT_DIR / "customers.csv", index=False)

# 2. Cards
cards = []
for i in range(1, NUM_CARDS + 1):
    cust = random.choice(customers)
    cards.append({
        "card_id": f"CARD_{i:05d}",
        "customer_id": cust["customer_id"],
        "card_last4": f"{random.randint(0, 9999):04d}",
        "card_network": random.choice(["VISA", "MASTERCARD"]),
        "status": random.choices(["ACTIVE", "FROZEN"], weights=[0.95, 0.05])[0],
        "issued_at": fake.date_time_between(start_date="-1y", end_date="-10d").isoformat(),
    })

cards_df = pd.DataFrame(cards)
cards_df.to_csv(OUT_DIR / "cards.csv", index=False)

# 3. Merchants
categories = ["GROCERIES", "FUEL", "RESTAURANTS", "ONLINE_RETAIL", "TRAVEL", "CRYPTO_EXCHANGE", "GAMING"]
merchants = []
for i in range(1, NUM_MERCHANTS + 1):
    cat = random.choice(categories)
    merchants.append({
        "merchant_id": f"MERCH_{i:04d}",
        "merchant_name": fake.company(),
        "category": cat,
        "country": random.choices(["ZA", "GB", "US", "NG"], weights=[0.6, 0.2, 0.15, 0.05])[0],
        "is_high_risk": cat in {"CRYPTO_EXCHANGE", "GAMING"},
    })

merchants_df = pd.DataFrame(merchants)
merchants_df.to_csv(OUT_DIR / "merchants.csv", index=False)

# 4. Transactions + deliberate messy edge cases
base_time = datetime(2026, 12, 20, 8, 0, 0)
transactions = []
avg_spend_by_card = {c["card_id"]: round(random.uniform(150, 1800), 2) for c in cards}

for i in range(1, NUM_TRANSACTIONS + 1):
    card = random.choice(cards)
    merchant = random.choice(merchants)
    tx_time = base_time + timedelta(minutes=random.randint(0, 2880))
    amount = round(abs(random.gauss(avg_spend_by_card[card["card_id"]], 300)) + 10, 2)

    transactions.append({
        "transaction_id": f"TXN_{i:06d}",
        "card_id": card["card_id"],
        "customer_id": card["customer_id"],
        "merchant_id": merchant["merchant_id"],
        "merchant_category": merchant["category"],
        "amount": amount,
        "currency": "ZAR",
        "tx_timestamp": tx_time.isoformat(),
    })

# Inject duplicate transaction IDs
for _ in range(35):
    dup = random.choice(transactions).copy()
    transactions.append(dup)

# Inject negative amounts
for tx in random.sample(transactions, 25):
    tx["amount"] = -abs(tx["amount"])

# Inject null merchant categories
for tx in random.sample(transactions, 30):
    tx["merchant_category"] = None

# Inject sudden bursts (3+ transactions on one card within 2 minutes)
for _ in range(15):
    burst_card = random.choice(cards)
    burst_merchant = random.choice(merchants)
    burst_start = base_time + timedelta(hours=random.randint(1, 36))
    for b in range(4):
        transactions.append({
            "transaction_id": f"TXN_BURST_{random.randint(100000, 999999)}",
            "card_id": burst_card["card_id"],
            "customer_id": burst_card["customer_id"],
            "merchant_id": burst_merchant["merchant_id"],
            "merchant_category": burst_merchant["category"],
            "amount": round(random.uniform(2500, 12000), 2),
            "currency": "ZAR",
            "tx_timestamp": (burst_start + timedelta(seconds=b * 25)).isoformat(),
        })

random.shuffle(transactions)

# Save JSONL for Bronze ingestion
with open(OUT_DIR / "transactions.jsonl", "w", encoding="utf-8") as f:
    for row in transactions:
        f.write(json.dumps(row) + "\n")

print(f"Generated {len(customers)} customers, {len(cards)} cards, {len(merchants)} merchants, {len(transactions)} transactions in ./data")