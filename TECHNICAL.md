# Reader's guide

Run the structural check in the README. For cross-repository verification place research, quantum-vault, benchmarks and recovery side by side under those names and run `python3 -B verify.py --siblings`. This compares each cited artifact to the SHA256 in claims.json. A digest ties a statement to an edition. It does not certify truth.

Independent reproductions should state whether they checked arithmetic, executed code, reconstructed a ledger or reviewed a security assumption. For each disputed claim identify the row, observed behavior, assumptions held fixed and one changed variable. A discrepancy in one backend must not be generalized to all ledgers.

The paper is a research-only adaptation. It uses no financial projections, public wallet activity or production endorsement. The catalogue samples claims rather than attempting a complete machine-readable proof.
