# Related Projects

These projects overlap with parts of this design, but none is an exact match.

- **workerd clustering**[^workerd] — Lets self-hosted workerd instances run services across a cluster and recover Durable Object state from shared storage. It is a runtime foundation, not a complete database replication system.

- **Hiqlite**[^hiqlite] — Runs SQLite across a cluster, using a leader and replicated logs. It also supports recovery and automatic failover, but is a separate system rather than a workerd-based design.

- **rqlite**[^rqlite] — Replicates a SQLite database across a cluster. A leader handles writes, and the cluster coordinates updates and recovery.

- **dqlite**[^dqlite] — A distributed SQLite system used by LXD. A leader handles writes while other members apply replicated log entries.

- **LiteFS**[^litefs] — A file-system layer that replicates SQLite database changes across machines. Its public repository was archived on December 16, 2026.

- **Litestream**[^litestream] — Copies SQLite changes to remote storage so a database can be restored after a failure. It is for recovery, not live replication groups.

[^workerd]: [Self-host Workers and Durable Objects with workerd clustering.](https://developers.cloudflare.com/changelog/post/2026-12-03-workerd-self-hosted-durable-objects)
[^hiqlite]: [Hiqlite project documentation.](https://github.com/sebadob/hiqlite)
[^rqlite]: [rqlite feature and use-case documentation.](https://rqlite.io/docs/features)
[^dqlite]: [LXD documentation: Dqlite internals.](https://documentation.ubuntu.com/lxd/latest/reference/dqlite-internals)
[^litefs]: [LiteFS project repository.](https://github.com/superfly/litefs)
[^litestream]: [Litestream project repository.](https://github.com/benbjohnson/litestream)
