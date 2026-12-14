# Recovering authority across ledgers

**QUANTALITH Open Research — First Edition** · v1.0.0

[White paper](WHITEPAPER.md) · [Evidence](claims.json) · [Bitcoin PQSB](bitcoin/pqsb/README.md) · [EVM](evm/README.md) · [Solana](solana/README.md) · [Questions](OPEN-QUESTIONS.md)

**Technical preprint, edition 1**

When a device disappears, which facts can a replacement recover from a mnemonic and a public ledger? This paper compares three answers and identifies information that never reached consensus.

Start with the [white paper](WHITEPAPER.md) and [evidence catalogue](claims.json).

## Reproduce

Use Python 3.11 or later with the standard library. Run offline with assertions enabled. Start in the repository root in an isolated directory without credentials.

```sh
python3 -B verify.py
```

The structure check covers the claims catalogue and selected figures. Run `python3 -B verify.py --siblings` to validate all six cited hashes with the repositories side by side.

## Where the evidence ends

The claims index separates local observations, conditional arguments and unverified assumptions. Independent peer review remains open. This material has not received an independent security audit. Use synthetic data only. Do not send funds or enter a real recovery phrase.

## Review and reuse

[Technical notes](TECHNICAL.md) · [References](REFERENCES.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)

Original work is offered under [Apache-2.0](LICENSE). See [NOTICE](NOTICE) for scope and exceptions. Cite the collective author QUANTALITH Research, this title, the exact revision and the experiment or figure you used.

## Edition guide

[Methods](TECHNICAL.md) · [References](REFERENCES.md) · [Release notes](RELEASE.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [License](LICENSE) · [Notices](NOTICE)

[governance](https://github.com/quantalith-io/governance) · [quantum-vault](https://github.com/quantalith-io/quantum-vault) · [benchmarks](https://github.com/quantalith-io/benchmarks) · [recovery](https://github.com/quantalith-io/recovery) · [quantum-wallet-checker](https://github.com/quantalith-io/quantum-wallet-checker)

[QUANTALITH](https://quantalith.io) · [Organization](https://github.com/quantalith-io)
