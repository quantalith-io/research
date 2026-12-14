# Recovering authority across ledgers
## What a mnemonic, a verifier and a public history can establish

QUANTALITH Research | Technical preprint 1 | December 2026

### Abstract

We study a recovery question across three ledger models. If every device is lost, can a person with a recovery phrase identify a protected account, authenticate a replacement and spend without reusing signing material? Local EVM and Solana experiments support conditional recovery where ledger state identifies the current emergency authority. A Bitcoin research construction exposes a different limit. A privately disclosed one-time proof can leave no trace in the public view available after restoration. We publish a concrete counterexample, a verifier study and negative controls. The results are local and unaudited.

### 1. Threat model

Assume a future adversary able to break a conventional elliptic-curve signing key. We neither assert present capability nor predict an arrival date. The adversary may copy a device, replay an old backup, omit records from an index, interrupt a transition or obtain an old authorization. A compromised current emergency root is a separate failure case. Ordinary biometric authentication and local encryption do not change a ledger's acceptance rule.

Our conditional security argument assumes correct verification, authenticated chain state, independent key material and no alternate transfer path. A chain reorganization, compromised upgrade authority, malicious verifier, hidden token permission or broken consensus can invalidate those assumptions. Key exposure, ability to authorize an action and current asset ownership are separate observations.

### 2. A recovery test with three questions

**Identification.** Starting with a root and public protocol parameters, can the device enumerate every candidate? Knowing how to derive a key is insufficient when the lookup index omits an entire account.

**Authority.** Does the current ledger state bind both components of the reconstructed emergency identity? An event can establish a prior relationship without granting current authority. The proof must bind the replacement and its exact domain.

**Freshness.** Does restoration also determine whether an authorization was previously disclosed? This question matters for one-time keys and bounded-request schemes even if the chain rejects a second transaction with the same nonce.

The three questions give independent failure modes. A useful negative control changes one fact while holding the others fixed.

### 3. EVM experiment

The account combines ECDSA and ML-DSA-65. The signed intent commits to the chain, account, nonce, key epoch, deadline, action and payload under a fixed domain. Recovery requires distinct emergency credentials. The account receives a new active pair and a recovery pair bound to the incoming owner. The active pair is generated independently of the emergency root.

A factory event carries the account, salt and init code hash. A client checks CREATE2, implementation code, live policy and migration destination. This permits discovery of internally initiated creations when logs are complete. Legacy factories without the event may require trace reconstruction. A malicious provider can omit events even when a returned block hash is valid.

The recorded local lifecycle included rotations, recovery, migration and late forwarding. Simulated time cannot establish elapsed public waiting periods. Three event-emitting creations each used 1,964 more gas than their controls. Native, ERC20 and ERC721 transfer deltas were zero in that comparison.

### 4. Cost and security are separate outcomes

In a local Osaka lifecycle, thirteen actions consumed 16,371,206 gas with cached ML-DSA-65 and 3,969,077 with the experimental leanSPHINCS profile. These sums exclude setup and deployment. Four ML-DSA authority caches required another 33,054,240 gas in that scenario. The comparison changes the signature scheme and assumptions. It is not a like-for-like security result.

In a separate Anvil ABI trial, LMS H10 W4 consumed 366,844 then 329,063 gas for two native payments. The leanSPHINCS account consumed 284,317 then 252,320. These profiles differ in state assumptions, deployment and calldata. The LMS sample in the accompanying verifier package uses a different parameter set and cannot reproduce the gas numbers.

A separate batch of 32 native payments consumed 1,390,639 gas, versus 8,965,316 for the separate payments from the same starting state. Dividing by 32 measures the batch mean. Individual payments outside that batch incur their own authorization. An ordered list must bind every recipient and amount and reject malformed, reordered or replayed actions.

LMS uses stateful signing. Leaf reuse can occur before any transaction is visible. A separate local witness experiment with a bounded-request signer detected rollback of the main store while the reference remained current. Rolling back both reopened the old state. The test stopped before signing again. The cost results do not resolve this failure.

### 5. Bitcoin counterexample

The regtest studies used native experimental P2WSH outputs and synthetic amounts. A local node accepted an experimental payment and a distinct protected change lock. A later study retained change over two spends with three prepared locks and a shared witness. A separate child-fee experiment preserved the parent's proof while replacing a conventional child. These results establish a narrow execution property.

Consider a backup B and the public observation O of an unspent output at a fixed tip. In one history nothing happens after B. In another the owner releases a proof privately without broadcasting it. A restoration algorithm receives exactly (B,O) in both cases. Randomized recovery also has the same output distribution on identical inputs. It cannot certify non-use in the second history while guaranteeing immediate availability in the first. More confirmations cannot recover the missing event.

A design may retain additional evidence outside the restored snapshot or avoid one-time state. Either option changes an assumption. No conclusion about all possible Bitcoin quantum-resistant constructions follows from this example.

### 6. Solana experiment

A staged proof binds the vault, program, transaction context and role. During recovery the outgoing guardian remains installed while the current guardian, fresh active authority and incoming guardian demonstrate control. The final successful instruction installs both incoming authorities together.

An earlier local run left 2,222 test lamports at a migrated source after loss of its daily authority. A later program pinned the immediate destination and required the destination's hybrid authority to consolidate late deposits. In this second scenario the recipient received 9,333 test lamports and 900 raw Classic Token units. The reported 245 finalized receipts include twelve expected rejections and four token setup transactions. These are distinct scenarios. Counting receipts alone cannot establish that the policy is correct.

A second migration may introduce an unavailable intermediate authority. The one-hop result does not cover that route. Program identity, index completeness, real device isolation and network finality remain separate acceptance conditions.

### 7. Evidence and falsification

A useful independent reproduction would show an accepted operation after removal of a required authorization, a successful recovery from a stale pair, or an account omitted by an otherwise conforming discovery procedure. Report sensitive counterexamples privately. For performance claims, record the VM rules, initial state, cache preparation, calldata and number of successful operations. Include failures without treating them as successful payments.

This edition provides public-vector tests, compiler checks, an in-memory LMS execution, deterministic calculations and redacted observations. It omits raw ledgers, live identifiers and operational signers. A transcript projection cannot establish finality independently. The six records in [the evidence catalogue](claims.json) identify where each claim can be challenged. [References](REFERENCES.md) distinguish standards from research implementations.
