"""Fonctions communes du TP Kafka (ne pas modifier).
Exécuté dans le conteneur kafka-client : make PROFILE=8 student-kafka-shell"""
import json, os
from pathlib import Path

BOOTSTRAP = os.environ.get("KAFKA_BOOTSTRAP", "kafka:9092")
TOPIC = "commandes"
PARTITIONS = 3
DONNEES = os.environ.get("SHOPFLOW_DATA", "/workspace/datasets/shopflow/commandes.jsonl")
SORTIES = Path(os.environ.get("SORTIES", "/workspace/output/kafka"))

def sortie(nom):
    """Chemin d'une vue : un nom simple est rangé dans SORTIES (output/kafka sur l'hôte)."""
    p = Path(nom)
    if p.is_absolute() or p.parent != Path("."):
        return p
    SORTIES.mkdir(parents=True, exist_ok=True)
    return SORTIES / p

# Règles de TVA (fictives, propres au cours) : taux en % selon la catégorie.
def tva_v1(categorie):
    """Version 1 (erronée) : 20 % pour tout."""
    return 20

def tva_v2(categorie):
    """Version 2 (corrigée) : taux réduits pour l'alimentation et les livres."""
    return {"alimentation": 10, "livres": 7}.get(categorie, 20)

REGLES = {"v1": tva_v1, "v2": tva_v2}

def ttc_centimes(commande, regle):
    """Montant TTC en centimes, en arithmétique entière (pas d'erreur d'arrondi flottant)."""
    return (commande["montant_ht_centimes"] * (100 + regle(commande["categorie"])) + 50) // 100

def fenetre(commande):
    """Fenêtre d'une heure : '2026-03-01T14' à partir de l'horodatage de l'événement."""
    return commande["ts"][:13]

def charger(chemin):
    with open(chemin, encoding="utf-8") as f:
        for ligne in f:
            yield json.loads(ligne)

def ecrire_vue(vue, chemin):
    sortie(chemin).write_text(json.dumps(dict(sorted(vue.items())), indent=1), encoding="utf-8")

def lire_vue(chemin):
    return json.loads(sortie(chemin).read_text(encoding="utf-8"))
