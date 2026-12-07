# TP01 — HDFS

## Objectifs

- Comprendre l'organisation logique de HDFS.
- Manipuler fichiers et répertoires.
- Observer le NameNode et le DataNode.

## Démarrage

```bash
make PROFILE=8 hadoop-up
```

## Manipulations

```bash
docker compose -f compose.yaml -f profiles/8gb.yaml exec hadoop hdfs dfs -mkdir -p /tp01
docker compose -f compose.yaml -f profiles/8gb.yaml exec hadoop hdfs dfs -put -f /workspace/datasets/words.txt /tp01/
docker compose -f compose.yaml -f profiles/8gb.yaml exec hadoop hdfs dfs -ls /tp01
docker compose -f compose.yaml -f profiles/8gb.yaml exec hadoop hdfs dfs -cat /tp01/words.txt
```

Consulter ensuite l'interface NameNode sur http://localhost:9870.

## Validation

```bash
make PROFILE=8 test-hdfs
```

## Démonstration de réplication (profil plus)

Le profil `plus` démarre un deuxième DataNode. La validation copie un fichier
dans HDFS, fixe son facteur de réplication à 2, puis affiche les emplacements
des blocs. Le facteur par défaut du cluster reste à 1.

```bash
make PROFILE=plus student-cluster-up
make PROFILE=plus student-test-cluster
```

Le fichier de démonstration reste disponible dans HDFS à
`/tmp/cluster-replication-demo.txt`. La validation doit afficher un facteur de
réplication égal à `2` et au moins deux emplacements `DatanodeInfoWithStorage`
pour son bloc.
