#!/usr/bin/env python3
"""Chemin « Lambda » : recalcul batch du CA TTC par heure sur TOUT le fichier maître.
Usage : python3 batch.py --regle v2 --sortie vue_batch_v2.json"""
import argparse, time
from collections import defaultdict
import shopflow as sf

ap = argparse.ArgumentParser()
ap.add_argument("--fichier", default=sf.DONNEES)
ap.add_argument("--regle", choices=sf.REGLES, default="v2")
ap.add_argument("--sortie", default="vue_batch_v2.json")
a = ap.parse_args()

t0 = time.time(); vue = defaultdict(int); n = 0
for c in sf.charger(a.fichier):
    vue[sf.fenetre(c)] += sf.ttc_centimes(c, sf.REGLES[a.regle]); n += 1
sf.ecrire_vue(vue, a.sortie)
print(f"batch {a.regle} : {n} commandes, {len(vue)} fenêtres, {time.time()-t0:.2f} s -> {sf.sortie(a.sortie)}")
