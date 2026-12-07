# syntax=docker/dockerfile:1.7
# Client Python du TP Kafka (module M2421) : confluent-kafka préinstallé.
# Les scripts du TP sont montés depuis l'hôte (variable TP_DIR, dossier fourni avec le sujet) ; rien n'est copié dans l'image.
FROM python:3.12-slim
ARG CONFLUENT_KAFKA_VERSION=2.14.0
ENV PIP_ROOT_USER_ACTION=ignore \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PYTHONUNBUFFERED=1 \
    HOME=/tmp
RUN pip install --no-cache-dir "confluent-kafka==${CONFLUENT_KAFKA_VERSION}"
WORKDIR /workspace
CMD ["sleep", "infinity"]
