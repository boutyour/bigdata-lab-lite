#!/usr/bin/env python3
"""(Re)crée le topic 'commandes' vide (3 partitions) et efface les vues calculées.
Usage : python3 reinitialiser.py"""
import time
from confluent_kafka.admin import AdminClient, NewTopic
import shopflow as sf

admin = AdminClient({"bootstrap.servers": sf.BOOTSTRAP})
if sf.TOPIC in admin.list_topics(timeout=10).topics:
    admin.delete_topics([sf.TOPIC])[sf.TOPIC].result()
    while sf.TOPIC in admin.list_topics(timeout=10).topics:
        time.sleep(0.5)
admin.create_topics([NewTopic(sf.TOPIC, num_partitions=sf.PARTITIONS, replication_factor=1)])[sf.TOPIC].result()
for v in sf.SORTIES.glob("vue_*.json") if sf.SORTIES.exists() else []:
    v.unlink()
print(f"Topic '{sf.TOPIC}' recréé vide ({sf.PARTITIONS} partitions) ; vues effacées.")
