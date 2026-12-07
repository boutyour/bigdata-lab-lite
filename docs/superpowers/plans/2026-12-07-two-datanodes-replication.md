# Two DataNodes for HDFS Replication Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Demonstrate HDFS replication factor 2 across two DataNodes in the existing `PROFILE=plus` cluster mode.

**Architecture:** Keep `dfs.replication=1` globally and reuse the `hadoop` and `worker2` services enabled by the existing cluster commands. Extend the cluster validation script to upload the mounted sample, wait for replication factor 2, verify two block locations, and leave the sample available for inspection.

**Tech Stack:** Docker Compose, Make, Bash, Hadoop HDFS CLI, Markdown.

**Spec:** [2026-12-07-two-datanodes-replication-design.md](../specs/2026-12-07-two-datanodes-replication-design.md)

## Global Constraints

- Keep the second DataNode in the existing `PROFILE=plus` cluster demonstration.
- Make the demonstration create or set a file's replication factor to 2, then verify the block has replicas on both DataNodes.
- Leave the default `dfs.replication=1` and standard startup commands unchanged.
- Document how to start and validate the demonstration.

## Review Focus

- Fewer than two live DataNodes: the existing early failure must remain actionable and prevent the replication check from running.
- Replication not converged: wait for HDFS to reach factor 2 before deciding validation failed.
- Two replicas on one host or only a factor value reported: verify two block locations, not just the requested replication setting.
- Repeated demonstration runs: overwrite the fixed HDFS demo path safely and leave it inspectable.
- Normal startup behavior: preserve `dfs.replication=1` and keep standard profiles free of `worker2`.

---

### Task 1: Demonstrate and document HDFS block replication

**Files:**
- Modify: `scripts/test-cluster.sh`
- Modify: `docs/TP-01-HDFS.md`
- Modify: `README.md`

**Interfaces:**
- Consumes: Existing `scripts/test-cluster.sh` argument `$COMPOSE`, `/workspace/datasets/words.txt`, the cluster services `hadoop` and `worker2`, and existing `make PROFILE=plus cluster-up` / `student-cluster-up` commands.
- Produces: The extended cluster test leaves `/tmp/cluster-replication-demo.txt` in HDFS with replication factor 2 and reports the two block locations.

- [ ] **Step 1: Extend the cluster validation**

Update `scripts/test-cluster.sh` after its existing live-DataNode check to upload `/workspace/datasets/words.txt` to `/tmp/cluster-replication-demo.txt` with overwrite enabled, run `hdfs dfs -setrep -w 2`, assert `hdfs dfs -stat %r` returns exactly `2`, and inspect `hdfs fsck` block-location output to ensure at least two `DatanodeInfoWithStorage` locations are present. Keep the existing live-DataNode guard. Print the fsck output and the HDFS path so students can inspect it after validation.

- [ ] **Step 2: Run the cluster validation**

Run: `make PROFILE=plus student-cluster-up` followed by `make PROFILE=plus student-test-cluster`

Expected: PASS with at least two live DataNodes, replication factor 2, and two block locations. If Docker is unavailable, run `bash -n scripts/test-cluster.sh` and `make PROFILE=plus smoke` and report that the runtime validation could not be run.

- [ ] **Step 3: Document the demo flow**

Update `docs/TP-01-HDFS.md` with the `PROFILE=plus` startup and validation commands, the demo HDFS path, and the expected two-replica result. Update the existing README plus-profile description to make clear that its cluster command and validation demonstrate replication rather than merely starting a second DataNode.

- [ ] **Step 4: Verify documentation and standard behavior**

Run: `make PROFILE=plus smoke` and `git diff --check`.

Expected: PASS; `docker/runtime/hadoop/config/hdfs-site.xml` remains at replication factor 1 and no standard startup target is changed.
