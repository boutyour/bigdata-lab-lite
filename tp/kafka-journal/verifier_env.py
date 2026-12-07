#!/usr/bin/env python3
"""Vérifie l'environnement : Kafka joignable, topic 'commandes' présent."""
import sys
from confluent_kafka.admin import AdminClient
import shopflow as sf

try:
    meta = AdminClient({"bootstrap.servers": sf.BOOTSTRAP}).list_topics(timeout=5)
except Exception as e:
    sys.exit(f"ÉCHEC : Kafka injoignable sur {sf.BOOTSTRAP} ({e}). Vérifiez « make PROFILE=8 student-status ».")
print("Kafka joignable ; topics :", sorted(t for t in meta.topics if not t.startswith("__")))
t = meta.topics.get(sf.TOPIC)
print(f"Topic '{sf.TOPIC}' :", f"{len(t.partitions)} partition(s)" if t else "ABSENT : lancez python3 reinitialiser.py")
