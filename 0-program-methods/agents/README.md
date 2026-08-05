# Agent profiles

Review profiles for automated or assisted critique, following the pattern used in the TRT programme.

| Profile | Trigger |
|---|---|
| [red-team](red-team.md) | Any claim moving to `epistemic_status: argued` or above; any promotion to `role: prediction` |
| [ledger-auditor](ledger-auditor.md) | Any change to the paper's §7 table or to a claim's `ledger_class` / `necessity` |

The mechanical checks in [`../ops/`](../ops/) catch *structural* violations — a missing classification, an unowned open row, an appraisal that has drifted from the ledger. They cannot catch a classification that is present, well-formed and **wrong**. That is what these profiles are for.
