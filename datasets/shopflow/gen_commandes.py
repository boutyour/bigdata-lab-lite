#!/usr/bin/env python3
"""Génère le jeu de commandes ShopFlow (déterministe : même graine, même fichier).
Le fichier commandes.jsonl de ce dossier a été produit par : python3 gen_commandes.py"""
import argparse, json, random
from datetime import datetime, timedelta, timezone
from pathlib import Path

CATEGORIES = ["high-tech", "alimentation", "livres", "maison", "mode"]
POIDS = [3, 4, 2, 3, 3]

ap = argparse.ArgumentParser()
ap.add_argument("--n", type=int, default=20000)
ap.add_argument("--graine", type=int, default=42)
ap.add_argument("--sortie", default="commandes.jsonl")
a = ap.parse_args()

rnd = random.Random(a.graine)
debut = datetime(2026, 3, 1, tzinfo=timezone.utc)
duree_s = 3 * 24 * 3600                     # 3 jours d'activité
Path(a.sortie).parent.mkdir(parents=True, exist_ok=True)
instants = sorted(rnd.uniform(0, duree_s) for _ in range(a.n))
with open(a.sortie, "w", encoding="utf-8") as f:
    for i, t in enumerate(instants, 1):
        cat = rnd.choices(CATEGORIES, POIDS)[0]
        ht = int(rnd.lognormvariate(8.2, 0.9))          # centimes, médiane ≈ 36 €
        o = {"id": i, "ts": (debut + timedelta(seconds=t)).strftime("%Y-%m-%dT%H:%M:%SZ"),
             "client_id": f"C{rnd.randint(1, 300):04d}", "boutique": f"B{rnd.randint(1, 5)}",
             "categorie": cat, "montant_ht_centimes": max(ht, 500), "pays": "MA"}
        f.write(json.dumps(o, ensure_ascii=False) + "\n")
print(f"{a.n} commandes écrites dans {a.sortie}")
