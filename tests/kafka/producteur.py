#!/usr/bin/env python3
"""CORRIGÉ (validation enseignant) — producteur.
Usage : python3 producteur.py [--limite 5000] [--debit 0]"""
import argparse, json, time
from collections import Counter
from confluent_kafka import Producer
import shopflow as sf

ap = argparse.ArgumentParser()
ap.add_argument("--fichier", default=sf.DONNEES)
ap.add_argument("--limite", type=int, default=0, help="0 = tout le fichier")
ap.add_argument("--debit", type=float, default=0, help="messages/s ; 0 = au plus vite")
a = ap.parse_args()

par_partition = Counter()
def accuse(err, msg):
    if err: print("erreur :", err)
    else: par_partition[msg.partition()] += 1

p = Producer({"bootstrap.servers": sf.BOOTSTRAP, "linger.ms": 5})
n = 0
for c in sf.charger(a.fichier):
    if a.limite and n >= a.limite: break
    # ÉTAPE 5 — choisissez la CLÉ du message (quel champ garantit l'ordre des commandes d'un client ?)
    cle = c["client_id"]
    # ÉTAPE 5 — publiez le message : p.produce(topic, key=..., value=..., on_delivery=accuse)
    p.produce(sf.TOPIC, key=cle, value=json.dumps(c), on_delivery=accuse)
    p.poll(0); n += 1
    if a.debit: time.sleep(1 / a.debit)
p.flush()
print(f"{n} messages publiés ; répartition par partition :", dict(sorted(par_partition.items())))
