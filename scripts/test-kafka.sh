#!/usr/bin/env bash
# Validation du TP Kafka : topic, production, rejeu (v1 puis v2) et comparaison avec le batch.
# Utilise les corrigés de tests/kafka/ ; ne modifie pas les fichiers étudiants.
set -Eeuo pipefail
compose=$1
read -r -a cmd <<< "$compose"
run() { "${cmd[@]}" --profile kafka exec -T kafka-client "$@"; }
run python3 verifier_env.py
run python3 reinitialiser.py
run bash -c "PYTHONPATH=.:/tmp/py python3 /workspace/tests-kafka/producteur.py"
run bash -c "PYTHONPATH=.:/tmp/py python3 /workspace/tests-kafka/consommateur.py --groupe test-v1-\$\$ --regle v1 --sortie test_v1.json"
run bash -c "PYTHONPATH=.:/tmp/py python3 /workspace/tests-kafka/consommateur.py --groupe test-v2-\$\$ --regle v2 --sortie test_v2.json"
run python3 batch.py --regle v2 --sortie test_batch_v2.json
run python3 comparer.py test_v2.json test_batch_v2.json
echo "PASS: Kafka — rejeu Kappa identique au recalcul batch"
