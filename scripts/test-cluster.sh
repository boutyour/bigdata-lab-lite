#!/usr/bin/env bash
set -Eeuo pipefail
COMPOSE=${1:?compose command required}

echo '=== HDFS DataNode report ==='
report=
live=
report_status=0
attempt_limit=30
attempts_made=0
for ((attempt = 0; attempt < attempt_limit; attempt++)); do
  attempts_made=$((attempt + 1))
  if report=$($COMPOSE exec -T hadoop hdfs dfsadmin -report 2>&1); then
    report_status=0
    live=$(printf '%s\n' "$report" | awk '/^Live datanodes \(/ {value = $3; gsub(/[^0-9]/, "", value); print value; exit}')
    if [ -z "$live" ] || [ "$live" -ge 2 ]; then
      break
    fi
  else
    report_status=$?
    live=
    echo "WARNING: hdfs dfsadmin -report failed on attempt $attempts_made/$attempt_limit (exit $report_status)" >&2
  fi
  if [ "$attempts_made" -lt "$attempt_limit" ]; then
    sleep 2
  fi
done

if [ "$report_status" -ne 0 ]; then
  printf '%s\n' "$report" >&2
  echo "ERROR: hdfs dfsadmin -report failed after $attempts_made attempts (last exit status $report_status)" >&2
  exit 1
fi

printf '%s\n' "$report"
if [ -z "$live" ]; then
  echo 'ERROR: unable to determine number of live DataNodes' >&2
  exit 1
fi
if [ "$live" -lt 2 ]; then
  echo "ERROR: expected at least 2 live DataNodes, found $live" >&2
  exit 1
fi

echo "PASS: $live live DataNodes detected"

demo_path=/tmp/cluster-replication-demo.txt
echo "=== HDFS replication demonstration ==="
echo "HDFS path: $demo_path"
$COMPOSE exec -T hadoop hdfs dfs -mkdir -p /tmp
$COMPOSE exec -T hadoop hdfs dfs -put -f /workspace/datasets/words.txt "$demo_path"
$COMPOSE exec -T hadoop hdfs dfs -setrep -w 2 "$demo_path"

replication=$($COMPOSE exec -T hadoop hdfs dfs -stat %r "$demo_path")
if [ "$replication" != "2" ]; then
  echo "ERROR: expected replication factor 2 for $demo_path, found $replication" >&2
  exit 1
fi

fsck=$($COMPOSE exec -T hadoop hdfs fsck "$demo_path" -files -blocks -locations)
printf '%s\n' "$fsck"
locations=$(printf '%s\n' "$fsck" | awk '{ count += gsub(/DatanodeInfoWithStorage/, "") } END { print count + 0 }')
if [ "$locations" -lt 2 ]; then
  echo "ERROR: expected at least 2 block locations for $demo_path, found $locations" >&2
  exit 1
fi

echo "PASS: $demo_path has replication factor $replication and $locations block locations"
