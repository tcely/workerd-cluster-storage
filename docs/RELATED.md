# Related Projects

These projects overlap with parts of this design, but none is an exact match.

- [workerd clustering](https://developers.cloudflare.com/changelog/post/2026-12-03-workerd-self-hosted-durable-objects) — Lets self-hosted workerd instances run services across a cluster and recover Durable Object state from shared storage. It is a runtime foundation, not a complete database replication system.

- [Hiqlite](https://github.com/sebadob/hiqlite) — Runs SQLite across a cluster, using a leader and replicated logs. It also supports recovery and automatic failover, but is a separate system rather than a workerd-based design.

- [rqlite](https://rqlite.io/docs/features) — Replicates a SQLite database across a cluster. A leader handles writes, and the cluster coordinates updates and recovery.

- [dqlite](https://documentation.ubuntu.com/lxd/latest/reference/dqlite-internals) — A distributed SQLite system used by LXD. A leader handles writes while other members apply replicated log entries.

- [LiteFS](https://github.com/superfly/litefs) — A file-system layer that replicates SQLite database changes across machines. Its public repository was archived on December 16, 2026.

- [Litestream](https://github.com/benbjohnson/litestream) — Copies SQLite changes to remote storage so a database can be restored after a failure. It is for recovery, not live replication groups.
