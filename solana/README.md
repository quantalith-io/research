# Solana research | staged authorization

The design separates proof upload from settlement. A client must verify the program, current generation, proof roles and exact destination. Compare [the old and new transcripts](https://github.com/quantalith-io/quantum-vault/tree/main/solana) and the [benchmark checks](https://github.com/quantalith-io/benchmarks).

**Open question.** Which policy could route funds safely across several migrations if an intermediate active key has been lost? The published evidence covers a single hop. No claim is made for additional hops or arbitrary token extensions.
