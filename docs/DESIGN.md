# Design

## Purpose and scope

This design describes a self-managing database replication system running on a
self-hosted workerd cluster. Each SQLite database is managed independently:
there are no cross-database transactions.

The system accepts concurrent write requests, records them in an ordered log,
and applies them to SQLite with a single-threaded writer. The log is the
recovery path for accepted operations; SQLite is the live database state.

## Cluster log and accepted operations

An accepted operation must be recoverable from any surviving cluster member
whose storage is intact. The cluster-wide log availability guarantee is
separate from a database replication group's snapshot-replication guarantee.

The system must preserve operation order and enough metadata to identify
progress and verify recovery. SQLite applies operations in order. After a
failure, the log can be replayed to recover operations not yet reflected in
the live database.

The loss boundary is destruction of the entire cluster together with failure
of all its storage.

## Database replication groups

Each database name maps to a replication group (RG) of at least three
self-hosted workerd members. Each RG member has a live SQLite database and
stores the database's latest basis snapshot.

The RG elects a leader. The leader is responsible for maintaining the
minimum group membership and ensuring that basis files are uploaded to the
configured external storage. It may delegate replication, snapshot, or upload
tasks to any suitable member.

The cluster may adopt a member into any RG, subject to a configured maximum
number of groups per member.

## Invitations and membership

An RG leader invites a prospective member. The member must acknowledge the
invitation with one of these outcomes:

- **Accepted:** the member becomes a pending participant.
- **Declined:** the leader may invite another member.
- **Ignored:** no acceptance is inferred; the leader may invite another
  member.

Acceptance does not immediately make the member an active RG member.
Membership takes effect after the member participates in and verifies the
next basis cycle. Until then, it does not count toward the RG's minimum
membership.

## Basis snapshots and checkpoints

A basis file is a consistent SQLite snapshot at a particular log sequence.
It is identified by a digest and checkpoint metadata, including the database
identity and sequence represented by the snapshot.

Each basis cycle produces a checkpoint record in the replicated log. The
record identifies the basis file and its digest. The latest basis snapshot
must be held and verified by at least three members of its RG.

A basis cycle is demanded for a database when any of these conditions holds:

1. An invitation to its RG is accepted.
2. There was log activity during the preceding hour.
3. Log activity exceeds the configured trigger condition.

An idle database with no accepted invitation and no log activity exceeding
the trigger condition does not cycle. If a cycle is already underway, further
triggers may be coalesced into it.

Retain the current checkpoint and up to three previous checkpoint records.
Once a newer checkpoint is verified on the required RG members, log entries
older than the retained checkpoint window may be **expunged**.

## External basis-file storage

An RG can upload its basis file to a configured storage service. This copy is
bootstrap redundancy only. It does not count toward RG membership, the
minimum of three members, or the cluster log guarantee.

An uploaded basis file can be used to create a new RG with zero members:
load and verify the basis file, then recover subsequent operations from any
surviving cluster member with intact storage. The external file alone restores
the database only to its checkpoint sequence.

External uploads may be delegated by the leader. Their status is tracked
separately from RG replication status.

## Recovery and self-management

The system automatically elects leaders, handles invitation outcomes,
maintains RG membership, performs basis cycles, uploads basis files, and
recovers databases from basis snapshots and logs. A replacement member does
not count toward the RG minimum until it has participated in and verified a
basis cycle.

A surviving cluster member's intact storage can provide the log needed to
restore an RG. External basis-file storage is a separate bootstrap mechanism,
not a member of that replication group.
