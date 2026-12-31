# PVE Recovery Materials

The PVE recovery guide and `START-HERE.txt` are staged HIS copies derived from Rotom Support (RS). Their source text was checked against RS `main` at `35cb589924c9d30d79c71082ab086c927d88fd3b`; the mapped guide text is unchanged since the initial transfer baseline, and `START-HERE.txt` matches its RS source Git blob at that revision. `ONLINE-COMMAND.txt` is now generated from HIA candidate `5c96d024fee6e4ecbb86b993902eff296944754b` and intentionally points to its fail-closed launcher. HIA's paired recovery implementation is still unreleased. Its normal USB builder rejects unreleased sources; the candidate PR adds a separate, explicitly marked rehearsal-only mode tied to matching, clean, published HIA/HIS candidate branches. That mode does not enable online recovery or authorize a rehearsal. RS remains the active recovery and rollback reference until the HIA-aligned operator materials are reviewed, recovery media is verified, and a fresh-hardware rehearsal passes.

Keep the command and checklist available independently before a recovery event. Their source text says a full run on fresh replacement hardware remains unverified; follow the current RS procedure and its stop conditions. The candidate-only online command is intentionally unusable while HIA remains unreleased. Do not create real rehearsal media or run candidate recovery until the operator procedure defines the rehearsal target and safeguards and the candidate changes are accepted.

- [PVE Recovery: Online and USB Methods](PVE-Recovery-Online-and-USB-Methods.md)
- [Online Recovery Command](ONLINE-COMMAND.txt)
- [Start Here Checklist](START-HERE.txt)
