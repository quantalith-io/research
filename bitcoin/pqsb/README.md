# Bitcoin PQSB and the missing state

**Negative recovery result and regtest observations** | Open Research edition 1

Two histories can have an identical unspent output even though only one permits safe use of a one-time signing key. Test that observation against the assumptions in three isolated Bitcoin experiments.

Start with [the two-spend trace](data/retained.json) and [the restoration argument](TECHNICAL.md).

## Reproduce

Use Python 3.11 or later with the standard library. Run offline with assertions enabled. Start in this subdirectory in an isolated directory without credentials.

```sh
python3 -B verify.py
```

Package rates of 4.65 and 9.30 sat/vB, a remaining 396,000 synthetic satoshis, and an ambiguous observation.

## Where the evidence ends

The accounting and observation collision are reproducible here. The original Core node, lock generator and credentials are excluded. There is no wallet or spending API. This material has not received an independent security audit. Use synthetic data only. Do not send funds or enter a real recovery phrase.

## Review and reuse

[Technical notes](TECHNICAL.md) · [References](REFERENCES.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)

Original work is offered under [Apache-2.0](LICENSE). See [NOTICE](NOTICE) for scope and exceptions. Cite the collective author QUANTALITH Research, this title, the exact revision and the experiment or figure you used.
