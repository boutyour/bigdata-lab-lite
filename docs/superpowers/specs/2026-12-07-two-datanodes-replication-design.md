# Two DataNodes for HDFS replication demonstration

## Intent

Let students observe HDFS block replication across two DataNodes without increasing the resource use of the normal 8 GB and 16 GB profiles.

## Goals and constraints

- Keep the second DataNode in the existing `PROFILE=plus` cluster demonstration.
- Make the demonstration create or set a file's replication factor to 2, then verify the block has replicas on both DataNodes.
- Leave the default `dfs.replication=1` and standard startup commands unchanged.
- Document how to start and validate the demonstration.

## Non-goals

- Running two DataNodes in every profile.
- Changing the default replication factor for normal Hadoop exercises.

## Approaches

- **Dedicated `PROFILE=plus` demonstration (selected):** reuse `worker2`, explicitly request replication factor 2 for the demonstration file, and verify both replicas. This shows the desired behavior while retaining existing resource limits.
- **Two DataNodes by default:** enable the second node in all profiles. This raises memory use even for constrained student machines and changes normal startup, so it does not fit the repository's profile strategy.

## Implementation calls

Keep the existing `cluster-up` / `student-cluster-up` entry points and add a focused replication demonstration/validation using the existing cluster test flow. Do not change global Hadoop configuration. Update the relevant quick-start or HDFS documentation with the commands and expected result.
