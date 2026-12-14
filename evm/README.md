# EVM research | enforcement and cost

[Read the paper](../WHITEPAPER.md) · [Inspect the contracts](https://github.com/quantalith-io/quantum-vault/tree/main/contracts) · [Compare paired measurements](https://github.com/quantalith-io/benchmarks)

The reference policy binds ECDSA and ML-DSA-65 to a specific intent. An immutable factory emits the inputs for independently checking creation. Correct recovery still depends on finding old and migrated accounts and matching the current pair at a common anchor.

A lower gas figure for a different scheme changes the security question. The stateful LMS control needs non-reuse across backups. A bounded-request leanSPHINCS experiment failed to distinguish a joint rollback. Neither replaces the baseline here.

**Open question.** Can a freshness guarantee survive loss of every device without introducing a recovery service that can block an owner? A proposed answer must describe privately released signatures as well as confirmed transactions.
