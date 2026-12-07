#!/usr/bin/env python3
"""CORRIGÉ (validation enseignant) — consommateur. À COMPLÉTER aux endroits ÉTAPE 7 et 7.
Usage : python3 consommateur.py --groupe vue-v1 --regle v1 --sortie vue_v1.json
Le programme s'arrête quand plus aucun message n'arrive pendant 5 secondes."""
import argparse, json, time
from collections import defaultdict
from confluent_kafka import Consumer, KafkaError, KafkaException
import shopflow as sf

ap = argparse.ArgumentParser()
ap.add_argument("--groupe", required=True)
ap.add_argument("--regle", choices=sf.REGLES, default="v1")
ap.add_argument("--sortie", required=True)
a = ap.parse_args()

c = Consumer({"bootstrap.servers": sf.BOOTSTRAP, "group.id": a.groupe,
              "auto.offset.reset": "earliest",      # sans offset enregistré : lire depuis le début
              "enable.auto.commit": False})
c.subscribe([sf.TOPIC])
vue = defaultdict(int); n = 0; t0 = time.time(); dernier = time.time()
while time.time() - dernier < 5:
    msg = c.poll(1.0)
    if msg is None: continue
    if msg.error(): print(msg.error()); continue
    dernier = time.time()
    # ÉTAPE 7 — décodez le message (json.loads(msg.value())), puis ajoutez son montant TTC
    # à la fenêtre : vue[sf.fenetre(cmd)] += sf.ttc_centimes(cmd, sf.REGLES[a.regle])
    cmd = json.loads(msg.value())
    vue[sf.fenetre(cmd)] += sf.ttc_centimes(cmd, sf.REGLES[a.regle])
    n += 1
    if n % 1000 == 0:
        c.commit(asynchronous=False)                # ÉTAPE 8 — validez la position (offset) lue
        print(f"{n} messages, dernier offset p{msg.partition()}:{msg.offset()}")
try:
    c.commit(asynchronous=False)                    # valide les derniers offsets lus
except KafkaException as e:
    if e.args[0].code() != KafkaError._NO_OFFSET:   # rien de neuf à valider : normal
        raise
c.close()
sf.ecrire_vue(vue, a.sortie)
print(f"groupe {a.groupe}, règle {a.regle} : {n} messages, {len(vue)} fenêtres, {time.time()-t0:.2f} s -> {sf.sortie(a.sortie)}")
