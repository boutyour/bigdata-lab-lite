# TP Kafka — journal d'événements et rejeu (module M2421, TP01)

Scripts exécutés **dans le conteneur `kafka-client`** ; l'énoncé complet est fourni par l'enseignant.

```bash
make PROFILE=8 student-kafka-up       # démarre le courtier Kafka et le client Python
make PROFILE=8 student-kafka-shell    # ouvre un terminal dans tp/kafka-journal
python3 verifier_env.py
```

| Fichier | Rôle | À modifier ? |
|---|---|---|
| `shopflow.py` | constantes, règles de TVA v1/v2, fenêtre d'une heure, chemins | non |
| `verifier_env.py` | vérifie Kafka et le topic | non |
| `reinitialiser.py` | recrée le topic `commandes` vide et efface les vues | non |
| `producteur.py` | publie les commandes dans Kafka | **oui** |
| `consommateur.py` | construit la vue « CA TTC par heure » | **oui** |
| `batch.py` | recalcul batch sur le fichier (chemin Lambda) | non |
| `comparer.py` | compare deux vues | non |

Les fichiers sont montés en lecture seule : modifiez-les sur votre machine avec votre éditeur, le conteneur voit les changements. Les vues sont écrites dans `output/kafka/` du dépôt. Données : `datasets/shopflow/commandes.jsonl` (20 000 commandes fictives).
